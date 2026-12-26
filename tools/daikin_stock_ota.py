#!/usr/bin/env python3
"""Upload an ESP32 application through the Daikin SensorKit2 TCP OTA service.

Python 3 standard library only. Tested stock: SV.02.00.01.15, BRY88AB151K.
"""
import argparse
import hashlib
from pathlib import Path
import re
import socket
import struct
import time


MAX_PROBE_COUNT = 1000
VERSION_RE = re.compile(r'SV\.([0-9]{2})\.([0-9]{2})\.([0-9]{2})\.([0-9]{2})')


def _parse_version(value):
    match = VERSION_RE.fullmatch(value)
    if not match:
        raise ValueError('Version labels must have the form SV.02.00.01.16')
    a, b, c, d = (int(part) for part in match.groups())
    return a * 1_000_000 + b * 10_000 + c * 100 + d


def _format_version(num):
    a, rem = divmod(num, 1_000_000)
    b, rem = divmod(rem, 10_000)
    c, d = divmod(rem, 100)
    return f'SV.{a:02}.{b:02}.{c:02}.{d:02}'


def _format_network_error(error, host, stage, progress=None):
    prefix = f'{stage} failed'
    if progress:
        prefix = f'{prefix} ({progress})'
    if isinstance(error, ConnectionRefusedError):
        return (
            f'{prefix}: {error}. Hint: TCP 8555 on {host} is closed—confirm Wi-Fi '
            f"is on 'daikin!xxxxxxxx' and re-trigger rear RESET 3x (2-5s hold, <2s gap)."
        )
    if isinstance(error, (TimeoutError, socket.timeout)):
        if stage == 'final_ack':
            return (
                f'{prefix}: {error}. Hint: timed out waiting for final OK after '
                f'checksum; do NOT unplug immediately—wait ~15s to see if it reboots.'
            )
        return (
            f'{prefix}: {error}. Hint: Wi-Fi drop or AP unreachable at {host}:8555; '
            f'stay close to device, disable VPN/mobile data routing, and check power.'
        )
    if isinstance(error, (ConnectionResetError, BrokenPipeError, OSError, RuntimeError)):
        return (
            f'{prefix}: {error}. Hint: Wi-Fi/TCP link dropped during {stage}; '
            f'stock OTA writes the inactive slot, so verify power/Wi-Fi and retry.'
        )
    return f'{prefix}: {error}'


def _peer_host(sock):
    try:
        return sock.getpeername()[0]
    except OSError:
        return '<device>'


def receive(sock, count):
    data = bytearray()
    while len(data) < count:
        part = sock.recv(count - len(data))
        if not part:
            raise RuntimeError(
                f'Device closed the connection after {bytes(data)!r} (expected {count} bytes)'
            )
        data.extend(part)
    return bytes(data)


def exchange(sock, message, expected, quiet=False):
    sock.sendall(message)
    reply = receive(sock, len(expected))
    if reply != expected:
        raise RuntimeError(f'Unexpected response to {message!r}: {reply!r}')
    if not quiet:
        print(f'{message.decode()} -> {reply.decode()}', flush=True)


def upload(sock, image, version, quiet=False):
    total_start = time.monotonic()
    host = _peer_host(sock)
    stage = 'handshake'
    try:
        ok, reply, ending = probe(sock, version, quiet=quiet)
    except (OSError, RuntimeError) as error:
        raise RuntimeError(_format_network_error(error, host, stage)) from error
    if not ok:
        raise RuntimeError(
            f'Version {version} was rejected by device ({reply!r} / {ending}); pass a higher --version'
        )
    if not quiet:
        print(f'{version} -> {reply.decode()}', flush=True)
    acknowledged = 0
    last_percent = -10
    stage = 'transfer'
    transfer_start = time.monotonic()
    try:
        for offset in range(0, len(image), 1024):
            chunk = image[offset:offset + 1024]
            if chunk == b'End':
                raise RuntimeError('A three-byte End data block cannot be sent by this protocol')
            sock.sendall(chunk)
            block_ack = 0
            while block_ack < len(chunk):
                length, = struct.unpack('<I', receive(sock, 4))
                if not 0 < length <= len(chunk) - block_ack:
                    raise RuntimeError(f'Invalid ACK {length} at offset {offset}')
                block_ack += length
            acknowledged += block_ack
            percent = acknowledged * 100 // len(image)
            if not quiet and (percent >= last_percent + 10 or acknowledged == len(image)):
                print(f'ACK {acknowledged}/{len(image)} ({percent}%)', flush=True)
                last_percent = percent
    except (OSError, RuntimeError) as error:
        elapsed = time.monotonic() - transfer_start
        pct = acknowledged * 100 // len(image) if image else 0
        progress = f'{acknowledged}/{len(image)} bytes, {pct}%, {elapsed:.1f}s'
        raise RuntimeError(_format_network_error(error, host, stage, progress)) from error

    transfer_elapsed = max(time.monotonic() - transfer_start, 1e-6)
    rate_kbps = len(image) / 1024.0 / transfer_elapsed
    if not quiet:
        print(
            f'Payload sent: {len(image)} bytes in {transfer_elapsed:.2f}s ({rate_kbps:.1f} KB/s)',
            flush=True,
        )

    total = sum(image) & 0xffffffff
    while total > 255:
        total = (total & 255) + (total >> 8)
    checksum = (~total) & 255
    stage = 'final_ack'
    try:
        sock.sendall(b'End')
        # There is no End ACK. Keep the checksum out of the End TCP read.
        time.sleep(3)
        sock.sendall(bytes([checksum]))
        reply = receive(sock, 2)
    except (OSError, RuntimeError) as error:
        raise RuntimeError(
            _format_network_error(error, host, stage, '100% payload sent')
        ) from error
    if not quiet:
        print(f'Final response: {reply!r}', flush=True)
    if reply != b'OK':
        raise RuntimeError(
            f'OTA was rejected ({reply!r}); do not assume the new image booted'
        )
    total_elapsed = max(time.monotonic() - total_start, 1e-6)
    print(
        f'Transfer accepted in {total_elapsed:.2f}s ({rate_kbps:.1f} KB/s payload). '
        f'Verify the device version after reboot.',
        flush=True,
    )


def version_range(first, last):
    start = _parse_version(first)
    end = _parse_version(last)
    if start > end:
        raise ValueError('Use an ascending SV.xx.xx.xx.xx range')
    count = end - start + 1
    if count > MAX_PROBE_COUNT:
        raise ValueError(f'Version range too large ({count} labels; max {MAX_PROBE_COUNT})')
    return [_format_version(num) for num in range(start, end + 1)]


def probe(sock, version, quiet=False):
    """Only send the two handshake headers. Explicit 'No' (+ EOF or brief idle) is rejection."""
    exchange(sock, b'Kit2 Version Up', b'Okey', quiet=quiet)
    sock.sendall(version.encode('ascii'))
    reply = bytearray()
    prev_timeout = sock.gettimeout()
    shortened_timeout = False
    try:
        while len(reply) < 4:
            if reply == b'No' and not shortened_timeout:
                sock.settimeout(0.5)
                shortened_timeout = True
            try:
                part = sock.recv(4 - len(reply))
            except (TimeoutError, socket.timeout):
                if reply == b'No':
                    return False, bytes(reply), 'timeout'
                raise
            if not part:
                if reply == b'No':
                    return False, bytes(reply), 'EOF'
                raise RuntimeError(f'Incomplete version reply: {bytes(reply)!r} / EOF')
            reply.extend(part)
            if reply == b'ToDo':
                return True, bytes(reply), 'complete'
            if not any(value.startswith(reply) for value in (b'No', b'ToDo')):
                raise RuntimeError(f'Unexpected version reply: {bytes(reply)!r}')
    finally:
        if shortened_timeout:
            sock.settimeout(prev_timeout)
    raise RuntimeError(f'Unexpected version reply: {bytes(reply)!r}')


def probe_versions(host, versions, quiet=False):
    if not quiet:
        print('大金原厂版本标签探测：只握手，不发送固件；不会切换 Wi-Fi。', flush=True)
        print(f'范围：{versions[0]}～{versions[-1]}；间隔 2 秒；遇到 ToDo 或通信异常立即停止。', flush=True)
    rejected, accepted, failure = None, None, None
    try:
        for index, version in enumerate(versions):
            if index:
                time.sleep(2)
            if not quiet:
                print(f'测试 {version} ...', flush=True)
            try:
                with socket.create_connection((host, 8555), timeout=10) as sock:
                    sock.settimeout(20)
                    sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
                    ok, reply, ending = probe(sock, version, quiet=quiet)
            except (OSError, RuntimeError) as error:
                failure = RuntimeError(_format_network_error(error, host, 'handshake'))
                print(f'  通信异常，已停止：{failure}', flush=True)
                break
            if not quiet:
                print(f'  {"accepted" if ok else "rejected"}：{reply!r} / {ending}', flush=True)
            if ok:
                accepted = version
                break
            rejected = version
    finally:
        print('观察结果：', flush=True)
        print(f'  最高明确拒绝标签：{rejected or "未观察到"}', flush=True)
        print(f'  首个接受标签：{accepted or "未观察到"}', flush=True)
        if rejected and accepted:
            print(f'有条件推测当前版本：{rejected}', flush=True)
            print('  仅在“版本单调且只接受更高版本”的假设成立时有效，尚未直接读取确认。', flush=True)
        else:
            print('未形成相邻拒绝 / 接受边界，不能推测当前版本。', flush=True)
        print('边界不能证明已安装版本或固件兼容性。', flush=True)
        print('固件数据发送量：0 字节；不会据此自动执行刷写。', flush=True)
    if failure:
        raise RuntimeError('Version probe stopped on a communication error') from failure


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', type=Path, nargs='?')
    parser.add_argument('--sha256', help='Expected SHA256 from the publisher; required with image')
    parser.add_argument('--host', default='192.168.4.1')
    parser.add_argument('--version', help='Explicit stock protocol label higher than the installed version')
    parser.add_argument('--probe-versions', nargs=2, metavar=('FIRST', 'LAST'),
                        help='Probe an ascending SV.xx.xx.xx.xx range, handshake only; never uploads firmware')
    parser.add_argument('--check-only', action='store_true', help='Validate file without network access')
    parser.add_argument('-q', '--quiet', action='store_true', help='Reduce intermediate progress output')
    args = parser.parse_args()
    if args.probe_versions:
        if args.image or args.sha256 or args.version or args.check_only:
            parser.error('--probe-versions cannot be combined with an image, --sha256, --version or --check-only')
        try:
            versions = version_range(*args.probe_versions)
        except ValueError as error:
            parser.error(str(error))
        probe_versions(args.host, versions, quiet=args.quiet)
        return
    if not args.image or not args.sha256:
        parser.error('Upload/check requires image and --sha256; use --probe-versions FIRST LAST for a handshake-only probe')
    if not args.check_only and not args.version:
        parser.error('Upload requires an explicit --version higher than the installed stock label; probe mode never uploads')
    image = args.image.read_bytes()
    digest = hashlib.sha256(image).hexdigest()
    if not re.fullmatch(r'[0-9a-fA-F]{64}', args.sha256) or digest != args.sha256.lower():
        parser.error(f'SHA256 mismatch: actual {digest}')
    if (
        not 288 <= len(image) <= 0x180000
        or image[0] != 0xe9
        or image[12:14] != b'\0\0'
        or image[32:36] != b'\x32\x54\xcd\xab'
    ):
        parser.error('Expected an ESP32 application image no larger than 1.5 MiB, not factory.bin or bootloader.bin')
    if args.version and not VERSION_RE.fullmatch(args.version):
        parser.error('Version label must have the form SV.02.00.01.16')
    if image[-3:] == b'End' and len(image) % 1024 == 3:
        parser.error('Unsupported final three-byte End data block')
    print(f'Image: {len(image)} bytes; SHA256 {digest}', flush=True)
    if args.check_only:
        return
    print(f'Target: {args.host}:8555. Keep power connected throughout.', flush=True)
    try:
        sock = socket.create_connection((args.host, 8555), timeout=10)
    except OSError as error:
        raise RuntimeError(_format_network_error(error, args.host, 'connect')) from error
    with sock:
        sock.settimeout(20)
        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        upload(sock, image, args.version, quiet=args.quiet)


if __name__ == '__main__':
    try:
        main()
    except (OSError, RuntimeError) as error:
        raise SystemExit(f'ERROR: {error}')
