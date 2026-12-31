# 大金 BRY88AB151K 全程免拆机无线刷机与有线救砖手册 / Installation Guide

本文档提供从开箱插电到无线首刷 ESPHome `v3.7.4`（ESPHome `2026.12.2` / ESP-IDF `6.1.1`）、首次配网固化 Wi-Fi 以及可选拆机串口烧录的保姆级教程。校准、蓝牙代理与米家 App 同步教程见 [实战教程](TUTORIAL.md)，常见报错排查见 [常见问题](FAQ.md)。

> 🧪 **`BRY88AA151K` 用户**：必须使用独立 Pre-release `v3.7.4-aa-preview.1` 中的 `daikin-bry88aa151k-v3.7.4.ota.bin`，不能使用本文示例中的 AB 文件。AA 版尚待实机验证，请先阅读 [AA 预览版说明](BRY88AA151K_PREVIEW.md)，然后沿用本文的原厂热点、版本探测和 `8555` 推送步骤，仅替换文件名与 SHA-256。

---

## 一、刷前准备与注意事项

> ⚠️ **刷机前必读 3 件事**
> 1. **自带 USB 线没有数据线是正常的**：机身自带那根 USB-A 电源线**仅接了 5V/GND 供电**，直接插电脑不会出现任何串口，无需购买刷机线，保持插在 5V 手机充电头或电脑 USB 口供电即可。
> 2. **切勿在无线刷机时传入 `.factory.bin`**：原厂 TCP `8555` 无线刷机只接受 ≤ 1.5 MiB 的应用镜像 **`daikin-bry88ab151k-v3.7.4.ota.bin`**；`.factory.bin` 仅供拆机 USB-TTL 从 `0x0` 烧录全片使用。
> 3. **刷机期间切勿断电**：进入原厂 OTA 会擦除备用分区槽，整个发送过程约 30 秒，请确保电源稳定。

你需要准备：
- 一台大金空气质量检测仪 **`BRY88AB151K`**；
- 一根手机取卡针（或细回形针）；
- 一台带 Wi-Fi 且安装了 **Python 3** 的电脑（macOS / Linux / Windows 均可，**无需 `pip install` 任何三方库**）。

---

## 二、方式一：全程免拆机原厂无线首刷（推荐）

### 第 1 步：下载固件并校验 SHA-256 完整性

前往本仓库 **[GitHub Releases](https://github.com/elvin-li/esphome-daikin-bry88ab151k)** 下载最新版（`v3.7.4`）的以下 3 个文件放在同一文件夹中：
- `daikin-bry88ab151k-v3.7.4.ota.bin`（`1,257,952 B`）
- `daikin_stock_ota.py`（仓库同款 [`tools/daikin_stock_ota.py`](../tools/daikin_stock_ota.py)）
- `SHA256SUMS.txt`（仓库同款 [`SHA256SUMS.txt`](../SHA256SUMS.txt)）

在终端先核对 SHA-256 与镜像结构（不会连网也不刷写）：

```bash
# macOS / Linux（Windows PowerShell 可先运行 Get-FileHash daikin-bry88ab151k-v3.7.4.ota.bin 核对）
cat SHA256SUMS.txt
python3 daikin_stock_ota.py daikin-bry88ab151k-v3.7.4.ota.bin \
  --sha256 9ab190f682317791c456ea31706c7c8a10e18ea1d4d2d2ec60945c1d26853189 \
  --check-only
```

看到 `Image: 1257952 bytes; SHA256 9ab190f682317791c456ea31706c7c8a10e18ea1d4d2d2ec60945c1d26853189` 即说明固件完整无误。

---

### 第 2 步：用取卡针唤醒原厂隐藏热点与 `8555` 端口

给检测仪插上电等待约 5 秒启动完毕，用取卡针轻按**机身背面的 RESET 小孔**：

```text
[按住 3 秒] ──(松开约 0.5 秒)──> [按住 3 秒] ──(松开约 0.5 秒)──> [按住 3 秒] ──> 松开！
```

> 🔑 **关键手势要点**：
> - 必须**连续 3 次**，每次按住 **2～5 秒**，两次之间松开间隔 **小于 2 秒**；
> - **快速短按 3 下** 或 **一直死按不放** 都**无法打开 `8555` 端口**（即使热点出现了，`8555` 依然会报 `Connection refused`）。

---

### 第 3 步：电脑连接大金原厂热点

打开电脑 Wi-Fi 列表，连接名为 **`daikin!xxxxxxxx`**（后缀为设备 MAC 十六进制字符）的热点：
- **默认密码**：`12345678`
- 连接后操作系统提示“无互联网连接”属正常现象，确认设备网关为 `192.168.4.1`（macOS / Windows 如同时插着网线也无影响）。

---

### 第 4 步：探测原厂可接受的版本标签（只握手不刷写）

大金原厂 Bootloader / OTA 只接受**严格高于当前已记录版本**的 `SV.xx.xx.xx.xx` 标签。先执行零写入探测命令：

```bash
python3 daikin_stock_ota.py --host 192.168.4.1 --probe-versions SV.02.00.01.15 SV.02.00.01.30
```

正常终端会每隔 2 秒探测一个版本号，遇到首个被接受的标签立即停下：

```text
测试 SV.02.00.01.20 ...
  rejected：b'No' / EOF
测试 SV.02.00.01.21 ...
  accepted：b'ToDo' / complete
观察结果：
  最高明确拒绝标签：SV.02.00.01.20
  首个接受标签：SV.02.00.01.21
```

记下输出的 **`首个接受标签`**（常见为 `.16` 或 `.21`，不同批次出厂固件版本不同；如果到 `.30` 仍全部 `rejected`，可把上限放宽到 `SV.02.00.01.99` 或试探 `SV.02.00.02.01`）。

> 💡 **中途断流重试提示（`SV.02.00.01.16` → `SV.02.00.01.17`）**：如果上一次原厂无线刷写在中途因电脑 Wi-Fi 断联而中断、设备仍在原厂 `daikin!` 固件下，原厂 OTA 可能已将上次传入的标签（例如 `SV.02.00.01.16`）记录为已尝试版本，再次传同一标签会返回 `b'No'`。此时重新执行第 4 步 `--probe-versions`，或直接将末位递增一位（如改传 `SV.02.00.01.17`）即可继续刷入。
>
> 若报 `[Errno 61] Connection refused`：说明 `8555` 端口未激活，回到第 2 步严格按 **3 次 × 3 秒长按** 重新触发并重连 `daikin!` 热点。

---

### 第 5 步：无线推送刷入 ESPHome 固件

把命令里的 `--version` 换成第 4 步实际测出的首个接受标签：

```bash
python3 daikin_stock_ota.py daikin-bry88ab151k-v3.7.4.ota.bin \
  --host 192.168.4.1 \
  --sha256 9ab190f682317791c456ea31706c7c8a10e18ea1d4d2d2ec60945c1d26853189 \
  --version SV.02.00.01.21
```

等待进度走到 `ACK 1257952/1257952 (100%)` 并输出 **`Final response: b'OK'`** 后，设备会自动重启切换到全新 ESPHome 固件（`daikin!` 原厂热点消失）。

---

### 第 6 步：首次通电配网并持久化固化 Wi-Fi

> 预编译固件内**未硬编码任何 Wi-Fi 账号密码**，需在首次上电时写入本机 NVS Flash 永久固化。

1. 设备重启约 5～10 秒后，用手机或电脑搜索开放 Wi-Fi 热点：**`daikin-bry88ab151k-<MAC末6位>`** 并连接。
2. 通常会自动弹出 Captive Portal 配网页面；若未自动弹出，关闭手机移动数据后在浏览器访问 **`http://192.168.4.1/`**。
3. 选择自家的 **2.4GHz Wi-Fi（ESP32 不支持 5GHz Wi-Fi）** 并输入密码点击保存。
4. ESPHome 会将凭据写入板载 **NVS Flash 永久固化** 并立即连入路由器：
   - 连上 Wi-Fi 后的前 **180 秒**内会自动开启 `ondemand_mdns` 局域网发现广播（180 秒后自动休眠省内存，也可随时用路由器分配的 IP 直连添加）；
   - 今后断电重启、后续通过 ESPHome / HA 无线升级固件，都会自动读取 NVS 中的 Wi-Fi 上线；
   - 若未来更换路由器或填错密码，设备连续 60 秒连不上 Wi-Fi 时会自动重新开放救援热点；也可长按背面 RESET 小孔 **10 秒以上**（看到 4 颗角灯急闪确认后松手）清除固化配置重新配网。

---

## 三、后续固件无线升级（OTA）

首刷完成连入家庭 Wi-Fi 后，再也不需要用取卡针或 `daikin_stock_ota.py`：
- 当仓库发布新版 `.ota.bin` 时，可通过 [UniHome](https://github.com/elvin-li/unihome)、ESPHome / Home Assistant 集成或 `esphome` OTA 工具直接无线推送更新，NVS 中已固化的 Wi-Fi 账号密码与米家绑定密钥均会自动沿用。

---

## 四、可选：拆机有线串口烧录（`factory.bin` / 救砖）

如果你手头有 **3.3V 电平 USB 转 TTL 模块** 并希望烧录完整 Flash（含引导区与分区表，或救援意外断电变砖设备）：

1. 断开电源，拆开外壳找到主板 PCB 上的 **`GPIO0`** 与 **`GND`** 焊盘并短接保持；
2. 交叉连接 TTL 模块：`TXD ↔ RXD`、`RXD ↔ TXD`、`GND ↔ GND`（3.3V 电平，切勿接 5V TTL）；
3. 接通电源（此时前面板 4 颗 LED 保持熄灭，说明成功进入 ESP32 ROM Download 模式）；
4. 使用 `esptool` 备份原厂固件并烧录 `daikin-bry88ab151k-v3.7.4.factory.bin`（SHA-256：`521584dcfb671c694f78f6d8d9260c41d57d2df5eb402506ab152d07d3e38113`）：

```bash
# 强烈建议先备份原厂 4MB 全片 Flash
esptool --chip esp32 --baud 460800 read_flash 0 0x400000 daikin_stock_backup_4mb.bin

# 刷入完整出厂镜像
esptool --chip esp32 --baud 460800 write_flash -z 0x0 daikin-bry88ab151k-v3.7.4.factory.bin
```

刷完后断开 `GPIO0-GND` 短接并重新上电，按第 6 步连接配网热点即可。
