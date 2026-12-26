# 大金空气质量检测仪 BRY88AB151K — 【全程免拆机】无线直刷 ESPHome 固件 (`v3.6.0`)

**不用撬外壳、不用焊引脚、不用 USB 转 TTL 刷机线、不接任何电脑串口——原装机身插电，一根取卡针触发隐藏 Wi-Fi 即可全程无线首刷！**  
将大金（Daikin）家用空气质量检测仪 **`BRY88AB151K`** 直接无线升级为 **ESPHome `2026.12.2` / ESP-IDF `6.1.1`** 固件，约 30 秒变成全能本地环境监测、蓝牙 Mesh 网关与可选米家蓝牙同步节点。

[中文说明](#目录) · [English Summary](#english-summary) · [保姆级安装刷机手册](docs/INSTALL.md) · [校准、蓝牙与米家同步教程](docs/TUTORIAL.md) · [常见问题 FAQ](docs/FAQ.md)

> 🔥 **一句话总结：真正免拆机 × 超低成本 ESPHome 神机**  
> - **零拆机门槛**：不需要拆开黏合/卡扣外壳，也不用找主板 `GPIO0 / RX / TX` 焊盘，新买二手到手插上自带 USB 电源线就能直接无线刷机；后续升级全部走 ESPHome 无线 OTA。  
> - **超高性价比 ESPHome 节点**：在二手渠道低成本即可入手，成品外壳内直接集齐 **ESP32-WROOM + `CM1106` 真红外 NDIR CO₂ + `PM2105/2005` 激光颗粒物 + `SGP30` TVOC + `HDC1080` 温湿度 + 4 颗独立 PWM 指示灯 + USB 电源线**——既是一台高精度 ESPHome 环境监测站，可化身 **[UniHome](https://github.com/elvin-li/unihome)** 与 Home Assistant 的常驻 **蓝牙代理 + 小米 BLE Mesh `0x2A` 广播网关节点**，还支持**可选零降级同步接入米家 App**。

> **零凭据安全设计 & 纯预编译发布**：本仓库**不开放固件源码**，仅提供**直接编译好的零凭据稳定固件**（`.ota.bin` / `.factory.bin`）与刷机脚本。固件内**未内置任何 Wi-Fi 账号密码、静态 IP 或蓝牙密钥**；首次通电自动开放配置热点，输入并保存自家 2.4GHz Wi-Fi 后立即**持久化固化到 NVS Flash**，此后断电重启与后续升级均自动沿用。

---

## 目录

- [关联项目与生态选型](#关联项目与生态选型)
- [预编译固件直接下载（`v3.6.0`）](#预编译固件直接下载v360)
- [核心特性](#核心特性)
- [一、免拆机原厂无线 OTA 刷机速览](#一免拆机原厂无线-ota-刷机速览)
- [二、可选：有线串口刷写（拆机 `factory.bin`）](#二可选有线串口刷写拆机-factorybin)
- [三、硬件引脚与 4 颗 LED / 按键说明](#三硬件引脚与-4-颗-led--按键说明)
- [高频问答精选（FAQ）](#高频问答精选faq)
- [致谢、文档与使用说明](#致谢文档与使用说明)
- [English Summary](#english-summary)

---

## 关联项目与生态选型

| 项目 | 定位与职责 | 与大金检测仪的协同关系 |
| --- | --- | --- |
| **[ESPHome Daikin BRY88AB151K](https://github.com/elvin-li/esphome-daikin-bry88ab151k)**（当前项目） | 大金空气质量检测仪免拆机无线直刷 ESPHome 预编译固件 | 提供精准环境监测 + Active 蓝牙代理 + 小米 BLE Mesh `0x2A` 发射器 + 可选米家蓝牙同步硬件节点 |
| **[UniHome](https://github.com/elvin-li/unihome)** | 全屋多生态本地统一 HA 集成（15+ 品牌直连 / WebRTC / BLE Mesh / 能源 / AI） | **最佳搭档**：原生内置大金四色空气光谱可视化面板，并自动把每台检测仪纳入 ESPHome 蓝牙 Mesh 代理池 |
| **[ESPHome Xiaomi Mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)** | 用普通 ESP32 蓝牙代理免网关本地接入小米 BLE Mesh 1.0/2.0 与被动蓝牙 | 本固件直接内置其 `xiaomi_mesh_adv` 组件；不装 UniHome 时可单独装它对接本检测仪的 `0x2A` 发射能力 |

---

## 预编译固件直接下载（`v3.6.0`）

> 请在本仓库 GitHub **Releases（`v3.6.0`）** 页面下载对应预编译产物，并对照仓库根目录 [`SHA256SUMS.txt`](SHA256SUMS.txt) 校验完整性：

> ✨ **`v3.6.0`（ESPHome `2026.12.2` / ESP-IDF `6.1.1`）重大升级亮点**：
> - **ESP-IDF `6.1.1` 内核重构与体积再降 41 KB**：全面升级至 ESPHome `2026.12.2` 与 ESP-IDF `6.1.1`，以底层零槽位 `ble_device_base` AES-CCM 取代 mbedTLS CCM，结合 `ondemand_mdns`（仅在启动/重连前 60s 开放 mDNS 发现，稳态自动休眠节省内存并消除局域网组播唤醒），在新增完整米家蓝牙协议栈的同时将 `.ota.bin` 压缩至 **`1,255,280 B`**，严格兼容原厂 ESP-IDF v3.3 beta 引导区（`sram1_as_iram: false`）。
> - **可选零降级米家 App 原生蓝牙接入（`daikin_miot`）**：默认 `关闭`（零广播/零堆占用）；可按需切换为 **「树色空气检测仪」**（`shuse.airm.ss006`，同步温湿度 / CO₂ / AQI / TVOC / 可选甲醛，支持米家 App 内 **「警示灯」开关**与机身前面板 4 颗角灯双向联动，对齐官方最新 `2.1.1_0024` 版本号消除固件升级红点，未插 `ZE08` 模块时自动抑制无效甲醛槽位）或 **「温湿度计 3 Pro」**（`MJWSD07MMC`，同步温湿度 / CO₂）。支持背面 RESET 孔**三击**一键唤醒 3 分钟米家配对与手机蓝牙直连窗口。
> - **蓝牙代理 / Mesh `0x2A` 网关与米家同步零冲突共存**：独立预留第 3 个 BLE 从机连接槽服务米家手机直连（严格按 `link_role == 1` 隔离，绝不挤占 `bluetooth_proxy` 的 2 个主动连接槽）；绑定后稳态以非连接 `ADV_TYPE_SCAN_IND` 发送 MiBeacon v5 加密广播供小米中枢/多模网关采集历史曲线与触发米家智能场景，并在 `xiaomi_mesh_adv` 发送 P0 `0x2A` Mesh 指令时零延迟让出射频、空闲即自动恢复。

| 文件 | 大小 | SHA-256 | 用途 |
| --- | --- | --- | --- |
| `daikin-bry88ab151k-v3.6.0.ota.bin` | `1,255,280 B` | `c4be1155c61e3360c1e718f399e97856ddefcdb67c96d5dd02070396dff45d3c` | **免拆机原厂无线首刷（TCP `8555`）**与后续无线 OTA |
| `daikin-bry88ab151k-v3.6.0.factory.bin` | `1,320,816 B` | `a0a68ea0d6585e03229307cc7cd313fa2e72e702bbcd0660791acf7e3a9e767b` | 可选拆机 USB 转 TTL 从 `0x0` 烧录完整 Flash |
| [`tools/daikin_stock_ota.py`](tools/daikin_stock_ota.py) | `12,511 B` | `65e0ff997a7d6a243a606c55d07454355c15c852b5425a4e264d327c988a0321` | 原厂无线版本探测与发送工具（Python 3 标准库） |
| [`SHA256SUMS.txt`](SHA256SUMS.txt) | `290 B` | — | 全部产物 SHA-256 校验清单 |

---

## 核心特性

1. **免拆机原厂无线首刷 + 首次配网自动固化 SSID**：严格适配大金原厂 Bootloader（ESP-IDF v3.3 beta）与 1.5 MiB 双槽分区表；首次启动弹出 `daikin-bry88ab151k-<MAC末6位>` 开放热点，输入 2.4GHz Wi-Fi 后写入 NVS 永久保留，断网 60s 自动弹出救援热点。
2. **全传感器精校 & 扩展槽自动探测**：
   - **颗粒物（`PM2005` / `PM2105`）**：22/23 字节全帧 XOR 校验，自动识别型号与国标 `HJ 633-2012 AQI`，默认 5 分钟间歇休眠省电（超标自动 1 分钟快采）；
   - **CO₂（`CM1106`）**：冷上电屏蔽前 180s 预热期（OTA/软件热重启自动免等待秒出数），支持 `400–1500 ppm` 任意参考浓度手动校准与 `CO2 ABC` 开关；
   - **温湿度（`HDC1080`） & TVOC（`SGP30`）**：Goff-Gratch 等湿物理补偿 + 冷启动 $\tau = 450\text{ s}$ 与连续风扇 $\tau_{\text{fan}} = 180\text{ s}$ 热平衡曲线 + 60s 滑动平均 TVOC；
   - **可选甲醛扩展（`ZE08-CH2O` / `BRY88HA111`）**：未接模块时开机自动隐藏并停用轮询，零后台开销。
3. **前面板 4 颗 LED 硬件 PWM + 背面针孔多手势控制**：`1000 Hz` LEDC 调光（Gamma 1.8，零 Flash 磨损），支持自动告警 / 夜间微光（6% 不闪烁） / 全灭免打扰 / 手动控制 4 种模式；背面针孔 **短按**切灯光模式+即时采 PM，**三击**开启 3 分钟米家配对/手机直连窗口，**长按 10s+** 恢复出厂清配网。
4. **Active 蓝牙代理 + 小米 BLE Mesh `0x2A` 发射 + 可选米家蓝牙同步**：内置 [esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)（`xiaomi_mesh_adv` P0 广播仲裁）与 `daikin_miot`（Standard Auth P-256 ECDH + MiBeacon v5 + Spec v2 GATT `0xFE95`），兼任 **[UniHome](https://github.com/elvin-li/unihome)** / HA 分布式蓝牙网关的同时可按需同步数据至米家 App。
5. **16 KiB NVS 耐久防护、按需 mDNS 与低碎片堆优化**：5 分钟落盘节流、8192 帧计数器块预留、`ondemand_mdns` 60s 发现窗口、`RTC SLOW` 安全模式计数，真实 8-bit 数据堆碎片率长期稳定在低位。

---

## 一、免拆机原厂无线 OTA 刷机速览

> ⚠️ **注意**：① 机身自带 USB 线**仅供电无数据**；② 刷机约 30 秒期间**切勿断电**；③ 无线首刷**只能使用 `.ota.bin`**，切勿传入 `.factory.bin`。完整排错步骤请看 **[保姆级安装手册 docs/INSTALL.md](docs/INSTALL.md)**。

1. **下载与校验**：从本仓库 Releases（`v3.6.0`）下载 `daikin-bry88ab151k-v3.6.0.ota.bin`、`daikin_stock_ota.py` 与 `SHA256SUMS.txt`：
   ```bash
   python3 daikin_stock_ota.py daikin-bry88ab151k-v3.6.0.ota.bin \
     --sha256 c4be1155c61e3360c1e718f399e97856ddefcdb67c96d5dd02070396dff45d3c --check-only
   ```
2. **唤醒原厂 OTA 热点与 `8555` 端口**：插电启动约 5 秒后，用取卡针按**背面 RESET 孔 3 次、每次按住 2～5 秒、松开间隔 < 2 秒**（快按 3 下无法打开 `8555` 端口）。
3. **连接原厂热点**：连接电脑 Wi-Fi **`daikin!xxxxxxxx`**（默认密码 `12345678`，设备网关 `192.168.4.1`）。
4. **零写入探测接受版本号**：
   ```bash
   python3 daikin_stock_ota.py --host 192.168.4.1 --probe-versions SV.02.00.01.15 SV.02.00.01.30
   ```
   记下终端输出的 **`首个接受标签`**（常见如 `SV.02.00.01.16` 或 `SV.02.00.01.21`）。
5. **推送刷入固件**（把 `--version` 换成第 4 步测出的标签）：
   ```bash
   python3 daikin_stock_ota.py daikin-bry88ab151k-v3.6.0.ota.bin \
     --host 192.168.4.1 \
     --sha256 c4be1155c61e3360c1e718f399e97856ddefcdb67c96d5dd02070396dff45d3c \
     --version SV.02.00.01.21
   ```
   打印 `Final response: b'OK'` 后设备自动重启切换。
6. **首次上电固化 Wi-Fi**：连接新热点 **`daikin-bry88ab151k-<MAC末6位>`**（若未自动弹窗，浏览器打开 `http://192.168.4.1/`），保存自家 **2.4GHz Wi-Fi** 密码即可永久固化到 NVS。
7. **接入系统**：
   - 接入 **[UniHome](https://github.com/elvin-li/unihome)** 即可自动获得大金空气质量光谱可视化卡片，并纳为 ESPHome 蓝牙代理 + `0x2A` Mesh 网关节点；
   - 或在开机/重连 60 秒 mDNS 广播窗口内在 Home Assistant **设置 → 设备与服务** 自动发现（或填入设备 IP 手动添加）**`daikin-bry88ab151k-xxxxxx`**（校准、米家蓝牙绑定与自动化示例见 **[实战教程 docs/TUTORIAL.md](docs/TUTORIAL.md)**）。

---

## 二、可选：有线串口刷写（拆机 `factory.bin`）

手头有 3.3V USB 转 TTL 模块时，可短接 PCB `GPIO0` 与 `GND` 后通电进入 ROM Download 模式，先备份 4MB 原厂 Flash 再刷入 `.factory.bin`（详版步骤见 [docs/INSTALL.md](docs/INSTALL.md)）：

```bash
esptool --chip esp32 --baud 460800 read_flash 0 0x400000 daikin_stock_backup_4mb.bin
esptool --chip esp32 --baud 460800 write_flash -z 0x0 daikin-bry88ab151k-v3.6.0.factory.bin
```

---

## 三、硬件引脚与 4 颗 LED / 按键说明

| 模块 / 外设 | ESP32 引脚 | 接口 / 协议 | 功能与按键手势说明 |
| --- | --- | --- | --- |
| `CM1106` 红外 CO₂ | `GPIO16` (RX) / `GPIO17` (TX) | UART `9600` | 冷启屏蔽 180s 预热期，热重启秒出数，支持 `400–1500 ppm` 校准 |
| `PM2005` / `PM2105` 颗粒物 | `GPIO23` (SDA) / `GPIO22` (SCL) | I2C `0x28` | 自动识别型号，默认 5 分钟间歇采样，超标自动 1 分钟快采 |
| `HDC1080` 温湿度 + `SGP30` TVOC | `GPIO19` (SDA) / `GPIO21` (SCL) | I2C `100 kHz` | Goff-Gratch + 双时间常数热平衡补偿；SGP30 基线持久化 |
| `ZE08-CH2O` 选配甲醛扩展 | `GPIO5` (RX) / `GPIO18` (TX) | 右后滑盖 USB-A 母口 (`9600`) | 未接入时启动自动隐藏实体并关闭轮询 |
| 前面板 4 颗角灯 | `GPIO25` (系统) / `GPIO4` (CO₂) / `GPIO32` (TVOC) / `GPIO33` (PM2.5) | `1000 Hz` LEDC PWM | 支持自动告警 / 夜间微光 (6%) / 全灭免打扰 / 手动控制 |
| 背面 RESET 针孔键 | `GPIO34`（外部上拉，低电平触发） | 多手势物理按键 | **短按 (`0.15~2s`)**：切换灯光模式 + 立即采样 PM；**三击**：开启 3 分钟米家蓝牙配对/直连窗口；**长按 `10s+`**：四角灯急闪后恢复出厂清配网 |

---

## 高频问答精选（FAQ）

<details>
<summary><strong>1. 自带 USB 线插电脑完全不识别串口，怎么刷机？</strong></summary>

原装自带 USB 线只有 5V 供电没有数据线，属正常现象。无需拆机接串口线，保持插电供电，通过背面针孔 3 次长按开启原厂 Wi-Fi 热点与 `8555` 端口，无线执行 `daikin_stock_ota.py` 即可。
</details>

<details>
<summary><strong>2. 连上 <code>daikin!</code> 热点执行脚本报 <code>[Errno 61] Connection refused</code> 怎么办？</strong></summary>

说明 `8555` 服务尚未激活。务必用取卡针连续 **3 次长按（每次 2～5 秒、间隔小于 2 秒）** 重新触发（快按 3 下无效），再重连 `daikin!` 热点探测。
</details>

<details>
<summary><strong>3. <code>--probe-versions</code> 全部提示 <code>rejected</code> 怎么办？</strong></summary>

当前出厂版本高于 `.30`，把范围上限放大后再探测即可，例如：`--probe-versions SV.02.00.01.15 SV.02.00.01.99`（或试 `SV.02.00.02.01 SV.02.00.02.20`）。
</details>

<details>
<summary><strong>4. 以后换路由器、改 Wi-Fi 密码或搬家怎么重新配网？</strong></summary>

目标 Wi-Fi 断联 60 秒会自动重新弹出 `daikin-bry88ab151k-*` 救援热点；也可长按背面 RESET 孔 **10 秒以上**（待 4 颗角灯急闪松手）清除已固化的 Wi-Fi 重新配置。
</details>

<details>
<summary><strong>5. 开启米家蓝牙同步后，会影响它作为蓝牙代理和小米 BLE Mesh 网关吗？</strong></summary>

**完全不会。** 固件为米家 GATT 直连单独预留了第 3 个 BLE 从机连接槽（严格隔离 `link_role == 1`），`bluetooth_proxy` 的 2 个主动连接槽完整保留；日常稳态采用非连接 `ADV_TYPE_SCAN_IND` 发送 MiBeacon v5 加密广播，遇到 `xiaomi_mesh_adv` 发送 `0x2A` Mesh 控制指令时 0 ms 优先抢占发射、结束后自动恢复。详细绑定与直连说明见 [docs/TUTORIAL.md](docs/TUTORIAL.md)。
</details>

---

## 致谢、文档与使用说明

- **文档导航**：[保姆级安装刷机手册](docs/INSTALL.md) · [传感器校准、蓝牙代理与米家同步教程](docs/TUTORIAL.md) · [完整 FAQ](docs/FAQ.md)
- **致谢参考**：小米 BLE Mesh `0x2A` ADV-Bearer 组件来自 [elvin-li/esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)；米家 BLE Standard Auth / Spec v2 协议参考 [miot-ble-sdk](https://github.com/haohaozi328-arch/miot-ble-sdk) 与 [airm_daikin_ss006](https://github.com/Van64-A/airm_daikin_ss006)
- **使用说明**：本仓库仅发布**已编译好的零凭据二进制固件（`.ota.bin` / `.factory.bin`）**及配套刷机工具（`tools/daikin_stock_ota.py`），**不开源固件源代码**；免费供个人非商业学习与自用。

---

## English Summary

**Wirelessly flash the Daikin `BRY88AB151K` indoor air quality monitor to ESPHome `2026.12.2` / ESP-IDF `6.1.1` (`v3.6.0`) with zero soldering or disassembly!**

- **Zero-Disassembly Stock Wi-Fi Flashing**: Trigger the hidden stock `daikin!xxxxxxxx` AP & TCP `:8555` service via the rear pinhole (`3 × 3s` holds), probe the accepted `SV.xx` label with `tools/daikin_stock_ota.py` (Python stdlib only), and upload `daikin-bry88ab151k-v3.6.0.ota.bin` (`1,255,280 B`). On first boot, connect to `daikin-bry88ab151k-<MAC6>` (`http://192.168.4.1/`) to persist your 2.4 GHz Wi-Fi into NVS Flash.
- **ESP-IDF `6.1.1`, Optional Mijia BLE Sync & Full Gateway Coexistence (`v3.6.0`)**: Rebuilt on ESPHome `2026.12.2` / ESP-IDF `6.1.1` with zero-slot `ble_device_base` AES-CCM and 60s `ondemand_mdns`. Includes optional zero-degradation Xiaomi Mijia BLE sync (`关闭` default / `树色空气检测仪` `shuse.airm.ss006` with bidirectional warning-light LED control / `温湿度计 3 Pro` `MJWSD07MMC`, 180s pairing/direct window via rear pinhole triple-click) alongside **Active Bluetooth Proxy (2 dedicated client slots) + `xiaomi_mesh_adv` (P0 `0x2A` `send_mesh_pdu` GAP arbiter)** for [UniHome](https://github.com/elvin-li/unihome) & [esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh).
- **Guides**: [Installation](docs/INSTALL.md) · [Tutorials](docs/TUTORIAL.md) · [FAQ](docs/FAQ.md). Pre-built zero-credential binaries only (`v3.6.0`); free for personal non-commercial use.
