# BRY88AA151K 完整功能预览版

> **预览状态**：此固件已通过配置校验、完整编译、镜像结构与哈希校验、1.5 MiB 原厂 OTA 槽限制检查、凭据/局域网地址/本机路径扫描以及宿主单测，但仍需要 `BRY88AA151K` 用户进行首轮实机验证。稳定版 `BRY88AB151K v3.7.4` 不受影响。

## 下载

请从 GitHub **Pre-release `v3.7.4-aa-preview.1`** 下载与机身铭牌完全一致的 AA 文件：

| 文件 | 大小 | SHA-256 | 用途 |
| --- | ---: | --- | --- |
| `daikin-bry88aa151k-v3.7.4.ota.bin` | `1,262,160 B` | `320374c9a01d82d307884f593c8affc443577bf67b5c54aec721e7918beba932` | 原厂无线首刷或现有 ESPHome 无线升级 |
| `daikin-bry88aa151k-v3.7.4.factory.bin` | `1,327,696 B` | `d04b667e656825233d7d19a7dc4b6dfb0353448a121a9e1d85ae27e2fc8ff406` | 仅供拆机 USB-TTL 从 `0x0` 烧录 |

同时下载 `daikin_stock_ota.py` 与 `SHA256SUMS.txt`。无线刷机只能使用 `.ota.bin`，切勿把 `.factory.bin` 发送到 TCP `8555`。

## 为什么必须使用 AA 专版

AA 与 AB 的 CO₂、颗粒物和 ESP32 主控相近，但以下硬件不同：

| 外设 | `BRY88AA151K` 预览版 | `BRY88AB151K` 稳定版 |
| --- | --- | --- |
| HDC1080 温湿度 | 与 PM 共用 I²C `GPIO23/22` | 独立 I²C `GPIO19/21` |
| TVOC | TGS2602 模拟传感器，ADC `GPIO34` | SGP30，I²C `GPIO19/21` |
| 背面按键 | `GPIO19` | `GPIO34` |
| CO₂ 指示灯 | `GPIO5` | `GPIO4` |
| ZE08 甲醛扩展 | 不支持，`GPIO5` 已被 CO₂ 灯使用 | 支持 |

给 AA 设备刷 AB 固件会导致温度、湿度和 TVOC 持续显示 `nan`/`unknown`，并造成按键与指示灯映射错误。

## 已保留的完整功能

- CM1106 CO₂ 与 PM2005/PM2105 自动识别；
- HDC1080 温湿度补偿；
- TGS2602 冷启动 45 秒预热、动态清洁空气基线、手动基线校准和热重启 RTC 基线恢复；
- 四颗 PWM 指示灯与短按、三击、长按手势；
- Active Bluetooth Proxy、Xiaomi BLE Mesh `0x2A`/原始广播发送；
- 可选米家温湿度计 3 Pro / 树色空气检测仪同步；
- 零凭据首次配网、ESPHome OTA、按需 mDNS 和内存守护。

## 从现有 ESPHome 固件升级

如果设备已经刷过本仓库的 AB 固件，可直接用 ESPHome OTA 上传 AA `.ota.bin`，不会清除已有 Wi-Fi 配置：

```bash
esphome upload \
  --file daikin-bry88aa151k-v3.7.4.ota.bin \
  --device <设备局域网IP>
```

也可通过 Home Assistant / ESPHome Dashboard 的手动 OTA 上传功能选择同一个 `.ota.bin`。

## 从原厂固件无线首刷

触发原厂 `daikin!xxxxxxxx` 热点与 TCP `8555` 后，先校验镜像：

```bash
python3 daikin_stock_ota.py daikin-bry88aa151k-v3.7.4.ota.bin \
  --sha256 320374c9a01d82d307884f593c8affc443577bf67b5c54aec721e7918beba932 \
  --check-only
```

再按 [安装手册](INSTALL.md) 探测设备接受的 `SV.xx.xx.xx.xx` 标签，并把其中的 AB 文件名换成 AA 文件名：

```bash
python3 daikin_stock_ota.py daikin-bry88aa151k-v3.7.4.ota.bin \
  --host 192.168.4.1 \
  --sha256 320374c9a01d82d307884f593c8affc443577bf67b5c54aec721e7918beba932 \
  --version <探测到的首个接受标签>
```

刷入后配网热点名称为 `daikin-bry88aa151k-<MAC末6位>`。

## 首轮实机验证清单

1. 启动 60 秒后，温度、湿度与 TVOC 均应从 `unknown`/`nan` 变为有限数值；CO₂ 冷上电仍需约 180 秒预热。
2. 在 HA 中启用默认隐藏的 `TVOC Raw Voltage 原始电压` 诊断实体，确认读数为 `0.01–3.60 V` 范围内的有限值。
3. 软件热重启后，TVOC 应使用 RTC 基线快速恢复，无需再次完整等待 45 秒。
4. 短按背键应切换灯光模式并立即采样 PM；三击应开启米家配对窗口；长按 10 秒应触发恢复出厂设置。
5. 确认系统、CO₂、TVOC、PM2.5 四颗角灯对应正确。
6. 如 TVOC 长期偏移，可在清洁、通风环境稳定一段时间后按一次 `TVOC 基线校准`，再观察至少 10 分钟。

请在 [AA 适配反馈 issue #3](https://github.com/elvin-li/esphome-daikin-bry88ab151k/issues/3) 回复以下信息：设备铭牌型号、升级前固件版本、冷启动 1/5/15 分钟的温湿度/TVOC、TVOC 原始电压、PM 型号，以及按键和指示灯结果。不要发布 Wi-Fi 密码、家庭局域网 IP、API 密钥或蓝牙绑定密钥。
