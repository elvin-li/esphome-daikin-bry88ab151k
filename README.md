# 大金空气质量检测仪 BRY88AB151K — 【全程免拆机】无线直刷 ESPHome 固件 (`v3.7.4`)

**不用撬外壳、不用焊引脚、不用 USB 转 TTL 刷机线、不接任何电脑串口——原装机身插电，一根取卡针触发隐藏 Wi-Fi 即可全程无线首刷！**  
将大金（Daikin）家用空气质量检测仪 **`BRY88AB151K`** 直接无线升级为 **ESPHome `2026.12.2` / ESP-IDF `6.1.1`** 固件，约 30 秒变成全能本地环境监测、蓝牙 Mesh 网关与可选米家蓝牙同步节点。

[中文说明](#目录) · [English Summary](#english-summary) · [保姆级安装刷机手册](docs/INSTALL.md) · [AA 预览版](docs/BRY88AA151K_PREVIEW.md) · [校准、蓝牙与米家同步教程](docs/TUTORIAL.md) · [常见问题 FAQ](docs/FAQ.md)

> 🧪 **`BRY88AA151K` 完整功能预览版已开放测试**：AA 与 AB 的温湿度/TVOC、按键和 CO₂ 灯硬件定义不同，请仅从 Pre-release **[`v3.7.4-aa-preview.1`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/tag/v3.7.4-aa-preview.1)** 下载 `daikin-bry88aa151k-*.ota.bin`。该版本已通过完整编译与自动测试，但尚待 AA 实机验证；刷前请阅读 [AA 预览版说明与回报清单](docs/BRY88AA151K_PREVIEW.md)。

> 🔥 **一句话总结：真正免拆机 × 超低成本 ESPHome 神机**  
> - **零拆机门槛**：不需要拆开黏合/卡扣外壳，也不用找主板 `GPIO0 / RX / TX` 焊盘，新买二手到手插上自带 USB 电源线就能直接无线刷机；后续升级全部走 ESPHome 无线 OTA。  
> - **超高性价比 ESPHome 节点**：在二手渠道低成本即可入手，成品外壳内直接集齐 **ESP32-WROOM + `CM1106` 真红外 NDIR CO₂ + `PM2105/2005` 激光颗粒物 + `SGP30` TVOC + `HDC1080` 温湿度 + 4 颗独立 PWM 指示灯 + USB 电源线**——既是一台高精度 ESPHome 环境监测站，可化身 **[UniHome](https://github.com/elvin-li/unihome)** 与 Home Assistant 的常驻 **蓝牙代理 + 小米 BLE Mesh `0x2A` 广播网关节点**，还支持**可选零降级同步接入米家 App**。

> **零凭据安全设计 & 纯预编译发布**：本仓库**不开放固件源码**，仅提供**直接编译好的零凭据稳定固件**（`.ota.bin` / `.factory.bin`）与刷机脚本。固件内**未内置任何 Wi-Fi 账号密码、静态 IP 或蓝牙密钥**；首次通电自动开放配置热点，输入并保存自家 2.4GHz Wi-Fi 后立即**持久化固化到 NVS Flash**，此后断电重启与后续升级均自动沿用。

---

## 目录

- [关联项目与生态选型](#关联项目与生态选型)
- [`BRY88AA151K` 完整功能预览版](#bry88aa151k-完整功能预览版)
- [预编译固件直接下载（`v3.7.4`）](#预编译固件直接下载v374)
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
| **[ESPHome Daikin BRY88AB151K](https://github.com/elvin-li/esphome-daikin-bry88ab151k)**（当前项目） | 大金空气质量检测仪免拆机无线直刷 ESPHome 预编译固件 | 提供精准环境监测 + 边缘去噪 Active 蓝牙代理 + 小米 BLE Mesh `0x2A` 发射器 + 可选米家蓝牙同步硬件节点 |
| **[UniHome](https://github.com/elvin-li/unihome)** | 全屋多生态本地统一 HA 集成（15+ 品牌直连 / WebRTC / BLE Mesh / 能源 / AI） | **最佳搭档**：原生内置大金四色空气光谱可视化面板，并自动把每台检测仪纳入 ESPHome 蓝牙 Mesh 代理池（支持 `0x2A` 强信号单发空口裁剪） |
| **[ESPHome Xiaomi Mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)** | 用普通 ESP32 蓝牙代理免网关本地接入小米 BLE Mesh 1.0/2.0 与被动蓝牙 | 本固件直接内置其 `xiaomi_mesh_adv` 组件；不装 UniHome 时可单独装它对接本检测仪的 `0x2A` 发射能力 |

---

## `BRY88AA151K` 完整功能预览版

`BRY88AA151K` 不能使用下方 AB 稳定版固件。AA 版的 HDC1080 与颗粒物模块共用 `GPIO23/22` I²C，TVOC 是 `GPIO34` ADC 上的 TGS2602，背键为 `GPIO19`，CO₂ 灯为 `GPIO5`。误刷 AB 固件会让温度、湿度和 TVOC 持续显示 `nan`/`unknown`。

现提供独立 Pre-release **[`v3.7.4-aa-preview.1`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/tag/v3.7.4-aa-preview.1)**：

| 文件 | 大小 | SHA-256 | 用途 |
| --- | ---: | --- | --- |
| `daikin-bry88aa151k-v3.7.4.ota.bin` | `1,262,160 B` | `320374c9a01d82d307884f593c8affc443577bf67b5c54aec721e7918beba932` | 原厂无线首刷或现有 ESPHome OTA |
| `daikin-bry88aa151k-v3.7.4.factory.bin` | `1,327,696 B` | `d04b667e656825233d7d19a7dc4b6dfb0353448a121a9e1d85ae27e2fc8ff406` | 仅供拆机串口烧录 |

AA 预览版保留 CO₂、PM2005/PM2105 自动识别、四色灯、蓝牙代理、小米 BLE Mesh、米家同步与 OTA，并新增 TGS2602 45 秒预热、动态清洁空气基线和热重启 RTC 基线恢复。该版本已通过完整编译、镜像/凭据检查和自动测试，但**尚待 AA 实机验证**。刷机步骤、硬件差异和反馈清单见 [`docs/BRY88AA151K_PREVIEW.md`](docs/BRY88AA151K_PREVIEW.md)。

---

## 预编译固件直接下载（`v3.7.4`）

> 请在本仓库 GitHub **Releases（`v3.7.4`）** 页面下载对应预编译产物，并对照仓库根目录 [`SHA256SUMS.txt`](SHA256SUMS.txt) 校验完整性：

> ✨ **`v3.7.4`（ESPHome `2026.12.2` / ESP-IDF `6.1.1`）BTDM 控制器 MAC+载荷去重、31B 原始 BLE 广播直发与零闪存磨损架构**：
> - **BTDM 控制器级 `MAC + 广播载荷` 硬件扫描去重 + 双通道零堆广播发射（`send_mesh_pdu` & `send_raw_hex`）**：启用 `CONFIG_BTDM_SCAN_DUPL_TYPE_DATA_DEVICE=y`（3 秒周期刷新，同时保持 `CONFIG_BTDM_BLE_MESH_SCAN_DUPL_EN=n` 确保多跳 `0x2A` Mesh 状态帧零漏包，在 HCI 底层提前过滤重复静态传感器广播、保护传感器立即变帧 0ms 直通）；`xiaomi_mesh_adv` 自适应高速连发阈值优化至 **2 分片**（多属性 `0x038F` 指令延迟直降 ~40%），修复 `STOPPING` 看门狗超时后的队列自愈接续，并新增零堆分配 **`send_raw_hex(hex_data)`** 31 字节原始 BLE LTV 广播发射能力（原生支持 **[UniHome](https://github.com/elvin-li/unihome) `v1.3.0+`** 美的 HomLux 等蓝牙风扇/灯具双帧控制）。
> - **严格“仅配置修改落盘、零日志闪存写入”NVS 寿命策略**：全量封死 CoreDump 与崩溃日志写 Flash（`CONFIG_ESP_COREDUMP_ENABLE_TO_NONE=y`，崩溃回溯与 `safe_mode` 计数 100% 驻留 `RTC_NOINIT` SRAM，串口 `baud_rate: 0` + `level: WARN`）；`SGP30` 的 `eCO₂/TVOC` 基线迁移至带 32-bit Murmur3 校验印章的 `RTC_NOINIT` 内存桥（OTA / 热重启无缝恢复、冷上电自清零，彻底消灭周期性 NVS 擦写）；米家帧计数器预留步长提升 4 倍至 `32768`（未启用米家同步时 **0 次 NVS 写入**），仅在用户主动更改配置项时由 `5min` 节流合并写入一次。
> - **零堆分配边缘 BLE 杂波过滤器（`BLE Filter 蓝牙杂波过滤`，默认开启）**：在 `bluetooth_proxy` 序列化 API Protobuf 与 TCP 发送之前，直接在边缘丢弃非 iBeacon 的 Apple Continuity（`0x004C`）、Microsoft Swift Pair（`0x0006`）、Samsung 邻近广播（`0x0075`）及空匿名帧，同时 100% 无损放行 BLE Mesh（`0x29`/`0x2A`/`0x2B`）、全部 Service Data（`0xFE95`/`0x1828`/`0xFCD2`/`0x181A` 等）、Service UUID、带名称设备、Apple iBeacon 与 IoT 厂商帧（`0x038F` 小米、`0x0969` SwitchBot 等），大幅削减 Wi-Fi/lwIP 发送队列抖动与 HA 主机事件循环负载。
> - **连续运行态 DRAM 扩容、10ms I2C 总线超时自愈与分池真实碎片遥测**：精简 Bluedroid `BTU` 任务栈（`8192 -> 5120`，直接多释放 **`+3,072 B`** 运行态连续 8-bit DRAM，稳态可用数据内存突破 `~101.8 KB`），收敛 lwIP TCP `TIME_WAIT/FIN_WAIT` 回收窗口（`15s / 8s`）与双 I2C 总线 `10ms` 抗干扰超时恢复；延续 `v3.7.1` 逐 TLSF 物理池 `heap_caps_walk` 真实数据堆碎片遥测与双层无感内存自愈守护，`.ota.bin` 体积精简在 **`1,257,952 B`**（留出 `315,344 B` / `20.1%` 分区余量）。

| 文件 | 大小 | SHA-256 | 用途 |
| --- | --- | --- | --- |
| `daikin-bry88ab151k-v3.7.4.ota.bin` | `1,257,952 B` | `9ab190f682317791c456ea31706c7c8a10e18ea1d4d2d2ec60945c1d26853189` | **免拆机原厂无线首刷（TCP `8555`）**与后续无线 OTA |
| `daikin-bry88ab151k-v3.7.4.factory.bin` | `1,323,488 B` | `521584dcfb671c694f78f6d8d9260c41d57d2df5eb402506ab152d07d3e38113` | 可选拆机 USB 转 TTL 从 `0x0` 烧录完整 Flash |
| [`tools/daikin_stock_ota.py`](tools/daikin_stock_ota.py) | `13,049 B` | `a92b59d7d16f6290ece857cd2acd0e9ad6ab9f1167eee435f493f0640c3ecca7` | 原厂无线版本探测与发送工具（Python 3 标准库，支持不关连接 `No` 0.5s 快返） |
| [`SHA256SUMS.txt`](SHA256SUMS.txt) | `290 B` | — | 全部产物 SHA-256 校验清单 |

---

## 核心特性

1. **免拆机原厂无线首刷 + 首次配网自动固化 SSID**：严格适配大金原厂 Bootloader（ESP-IDF v3.3 beta）与 1.5 MiB 双槽分区表；首次启动弹出 `daikin-bry88ab151k-<MAC末6位>` 开放热点，输入 2.4GHz Wi-Fi 后写入 NVS 永久保留，断网 60s 自动弹出救援热点。
2. **全传感器精校 & 扩展槽自动探测**：
   - **颗粒物（`PM2005` / `PM2105`）**：22/23 字节全帧 XOR 校验，自动识别型号与国标 `HJ 633-2012 AQI`，默认 5 分钟间歇休眠省电（超标自动 1 分钟快采），`10ms` I2C 总线超时保护与异常掉线 `15 s` 冷却退避；
   - **CO₂（`CM1106`）**：全非阻塞异步 UART 接收，冷上电屏蔽前 180s 预热期（OTA/软件热重启自动免等待秒出数），支持 `400–1500 ppm` 任意参考浓度手动校准与 `CO2 ABC` 开关；
   - **温湿度（`HDC1080`） & TVOC（`SGP30`）**：Goff-Gratch 等湿物理补偿 + 冷启动 $\tau = 450\text{ s}$ 与连续风扇 $\tau_{\text{fan}} = 180\text{ s}$ 热平衡曲线 + 60s 滑动平均 TVOC + `RTC_NOINIT` 零闪存磨损基线跨热重启桥接；
   - **可选甲醛扩展（`ZE08-CH2O` / `BRY88HA111`）**：未接模块时开机自动隐藏并停用轮询，零后台开销。
3. **前面板 4 颗 LED 硬件 PWM + 背面针孔多手势控制**：`1000 Hz` LEDC 调光（全模式统一 Gamma 1.8，零 Flash 磨损），支持自动告警 / 夜间微光（6% 不闪烁） / 全灭免打扰 / 手动控制 4 种模式；背面针孔 **短按**切灯光模式+即时采 PM，**三击**开启 3 分钟米家配对/手机直连窗口，**长按 10s+** 恢复出厂清配网。
4. **边缘去噪 Active 蓝牙代理 + 小米 BLE Mesh `0x2A` 发射 + 可选米家蓝牙同步**：内置零堆分配 `BLE Filter 蓝牙杂波过滤` 开关、[esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)（`xiaomi_mesh_adv` P0 跨核广播仲裁）与 `daikin_miot`（Standard Auth P-256 ECDH + MiBeacon v5 + Spec v2 GATT `0xFE95`），兼任 **[UniHome](https://github.com/elvin-li/unihome)** / HA 分布式蓝牙网关的同时可按需同步数据至米家 App。
5. **零日志闪存写入、16 KiB NVS 极致耐久与低碎片堆优化**：零 Flash CoreDump/日志、SGP30 基线与 `safe_mode` 纯驻留 RTC SRAM、仅配置变更 5 分钟合并落盘、米家 32768 帧步长预留、`ondemand_mdns` 180s 防抖发现窗口 + 双层堆内存无感自愈守护，真实 8-bit 数据堆碎片率长期稳定在极低位。

---

## 一、免拆机原厂无线 OTA 刷机速览

> ⚠️ **注意**：① 机身自带 USB 线**仅供电无数据**；② 刷机约 30 秒期间**切勿断电**；③ 无线首刷**只能使用 `.ota.bin`**，切勿传入 `.factory.bin`。完整排错步骤请看 **[保姆级安装手册 docs/INSTALL.md](docs/INSTALL.md)**。

1. **下载与校验**：从本仓库 Releases（`v3.7.4`）下载 `daikin-bry88ab151k-v3.7.4.ota.bin`、`daikin_stock_ota.py` 与 `SHA256SUMS.txt`：
   ```bash
   python3 daikin_stock_ota.py daikin-bry88ab151k-v3.7.4.ota.bin \
     --sha256 9ab190f682317791c456ea31706c7c8a10e18ea1d4d2d2ec60945c1d26853189 --check-only
   ```
2. **唤醒原厂 OTA 热点与 `8555` 端口**：插电启动约 5 秒后，用取卡针按**背面 RESET 孔 3 次、每次按住 2～5 秒、松开间隔 < 2 秒**（快按 3 下无法打开 `8555` 端口）。
3. **连接原厂热点**：连接电脑 Wi-Fi **`daikin!xxxxxxxx`**（默认密码 `12345678`，设备网关 `192.168.4.1`）。
4. **零写入探测接受版本号**：
   ```bash
   python3 daikin_stock_ota.py --host 192.168.4.1 --probe-versions SV.02.00.01.15 SV.02.00.01.30
   ```
   记下终端输出的 **`首个接受标签`**（常见如 `SV.02.00.01.16` 或 `SV.02.00.01.21`；若此前某次原厂无线刷写在中途断流中断，设备仍在原厂固件时重刷需改用下一递增标签如 `SV.02.00.01.16` → `SV.02.00.01.17`，重新跑一次 `--probe-versions` 即可自动定位）。
5. **推送刷入固件**（把 `--version` 换成第 4 步测出的标签）：
   ```bash
   python3 daikin_stock_ota.py daikin-bry88ab151k-v3.7.4.ota.bin \
     --host 192.168.4.1 \
     --sha256 9ab190f682317791c456ea31706c7c8a10e18ea1d4d2d2ec60945c1d26853189 \
     --version SV.02.00.01.21
   ```
   打印 `Final response: b'OK'` 后设备自动重启切换。
6. **首次上电固化 Wi-Fi**：连接新热点 **`daikin-bry88ab151k-<MAC末6位>`**（若未自动弹窗，浏览器打开 `http://192.168.4.1/`），保存自家 **2.4GHz Wi-Fi** 密码即可永久固化到 NVS。
7. **接入系统**：
   - 接入 **[UniHome](https://github.com/elvin-li/unihome)** 即可自动获得大金空气质量光谱可视化卡片，并纳为 ESPHome 蓝牙代理 + `0x2A` Mesh 网关节点；
   - 或在开机/重连 180 秒 mDNS 广播窗口内在 Home Assistant **设置 → 设备与服务** 自动发现（或填入设备 IP 手动添加）**`daikin-bry88ab151k-xxxxxx`**（校准、米家蓝牙绑定与自动化示例见 **[实战教程 docs/TUTORIAL.md](docs/TUTORIAL.md)**）。

---

## 二、可选：有线串口刷写（拆机 `factory.bin`）

手头有 3.3V USB 转 TTL 模块时，可短接 PCB `GPIO0` 与 `GND` 后通电进入 ROM Download 模式，先备份 4MB 原厂 Flash 再刷入 `.factory.bin`（详版步骤见 [docs/INSTALL.md](docs/INSTALL.md)）：

```bash
esptool --chip esp32 --baud 460800 read_flash 0 0x400000 daikin_stock_backup_4mb.bin
esptool --chip esp32 --baud 460800 write_flash -z 0x0 daikin-bry88ab151k-v3.7.4.factory.bin
```

---

## 三、硬件引脚与 4 颗 LED / 按键说明

| 模块 / 外设 | ESP32 引脚 | 接口 / 协议 | 功能与按键手势说明 |
| --- | --- | --- | --- |
| `CM1106` 红外 CO₂ | `GPIO16` (RX) / `GPIO17` (TX) | UART `9600` | 非阻塞异步接收，冷启屏蔽 180s 预热期，热重启秒出数，支持 `400–1500 ppm` 校准 |
| `PM2005` / `PM2105` 颗粒物 | `GPIO23` (SDA) / `GPIO22` (SCL) | I2C `0x28` | 自动识别型号，默认 5 分钟间歇采样，超标自动 1 分钟快采 |
| `HDC1080` 温湿度 + `SGP30` TVOC | `GPIO19` (SDA) / `GPIO21` (SCL) | I2C `100 kHz` | Goff-Gratch + 双时间常数热平衡补偿；SGP30 基线 `RTC_NOINIT` 零闪存磨损保持 |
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
<summary><strong>3. <code>--probe-versions</code> 全部提示 <code>rejected</code> 或重试上次的 <code>.16</code> 被拒怎么办？</strong></summary>

当前出厂版本高于 `.30` 时把范围上限放大后再探测即可，例如：`--probe-versions SV.02.00.01.15 SV.02.00.01.99`（或试 `SV.02.00.02.01 SV.02.00.02.20`）。若上次刷写 `SV.02.00.01.16` 中途因 Wi-Fi 断流中断，原厂可能已登记 `.16`，重试请改传下一递增标签 `SV.02.00.01.17`。
</details>

<details>
<summary><strong>4. 以后换路由器、改 Wi-Fi 密码或搬家怎么重新配网？</strong></summary>

目标 Wi-Fi 断联 60 秒会自动重新弹出 `daikin-bry88ab151k-*` 救援热点；也可长按背面 RESET 孔 **10 秒以上**（待 4 颗角灯急闪松手）清除已固化的 Wi-Fi 重新配置。
</details>

<details>
<summary><strong>5. 开启米家蓝牙同步或蓝牙杂波过滤后，会影响蓝牙代理和小米 BLE Mesh 网关吗？</strong></summary>

**完全不会。** 边缘 `BLE Filter 蓝牙杂波过滤` 仅丢弃无智能家居载荷的手机/电脑邻近杂波（非 iBeacon Apple/Microsoft/Samsung 帧），100% 放行全部 BLE Mesh、Service Data、iBeacon 与智能设备广播；米家 GATT 直连独占第 3 个从机连接槽（`link_role == 1`），`bluetooth_proxy` 的 2 个主动连接槽完整保留，遇到 `xiaomi_mesh_adv` 发送 `0x2A` Mesh 控制指令时 0 ms 优先抢占发射。详细说明见 [docs/TUTORIAL.md](docs/TUTORIAL.md)。
</details>

---

## 致谢、文档与使用说明

- **文档导航**：[保姆级安装刷机手册](docs/INSTALL.md) · [AA 完整功能预览版](docs/BRY88AA151K_PREVIEW.md) · [传感器校准、蓝牙代理与米家同步教程](docs/TUTORIAL.md) · [完整 FAQ](docs/FAQ.md)
- **致谢参考**：小米 BLE Mesh `0x2A` ADV-Bearer 组件来自 [elvin-li/esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)；米家 BLE Standard Auth / Spec v2 协议参考 [miot-ble-sdk](https://github.com/haohaozi328-arch/miot-ble-sdk) 与 [airm_daikin_ss006](https://github.com/Van64-A/airm_daikin_ss006)
- **使用说明**：本仓库仅发布**已编译好的零凭据二进制固件（`.ota.bin` / `.factory.bin`）**及配套刷机工具（`tools/daikin_stock_ota.py`），**不开源固件源代码**；免费供个人非商业学习与自用。

---

## English Summary

**Wirelessly flash the Daikin `BRY88AB151K` indoor air quality monitor to ESPHome `2026.12.2` / ESP-IDF `6.1.1` (`v3.7.4`) with zero soldering or disassembly!**

- **BRY88AA151K Preview**: A separate, model-specific `v3.7.4-aa-preview.1` prerelease is available for hardware using HDC1080 on the shared GPIO23/22 I²C bus and analog TGS2602 TVOC on GPIO34. It has passed build and automated validation but still needs device testing. Never flash the AB image onto an AA unit; see the [AA preview guide](docs/BRY88AA151K_PREVIEW.md).

- **Zero-Disassembly Stock Wi-Fi Flashing**: Trigger the hidden stock `daikin!xxxxxxxx` AP & TCP `:8555` service via the rear pinhole (`3 × 3s` holds), probe the accepted `SV.xx` label with `tools/daikin_stock_ota.py` (Python stdlib only), and upload `daikin-bry88ab151k-v3.7.4.ota.bin` (`1,257,952 B`). On first boot, connect to `daikin-bry88ab151k-<MAC6>` (`http://192.168.4.1/`) to persist your 2.4 GHz Wi-Fi into NVS Flash.
- **BTDM MAC+Payload Scan Dedup, Zero-Heap 31B Raw ADV TX & Zero-Flash-Wear Architecture (`v3.7.4`)**: Built on ESPHome `2026.12.2` / ESP-IDF `6.1.1` with controller-level `DATA_DEVICE` (MAC+payload) scan deduplication (`3s` refresh, `BLE_MESH_SCAN_DUPL_EN=n`), strict config-only NVS writes (`0` Flash logging/coredumps, `RTC_NOINIT` SGP30 eCO2/TVOC baseline bridge, `32768`-step Mijia `fcnt` reserve), zero-alloc edge BLE advertisement spam filter (`BLE Filter 蓝牙杂波过滤`), `+3,072 B` runtime contiguous DRAM, per-bank `heap_caps_walk` DRAM fragmentation telemetry, and 180s `ondemand_mdns`. Coexists seamlessly with **Active Bluetooth Proxy (2 dedicated client slots) + `xiaomi_mesh_adv` (P0 `0x2A` `send_mesh_pdu` 2-seg fast burst & `send_raw_hex` 31B BLE ADV GAP arbiter)** for [UniHome](https://github.com/elvin-li/unihome) & [esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh).
- **Guides**: [Installation](docs/INSTALL.md) · [Tutorials](docs/TUTORIAL.md) · [FAQ](docs/FAQ.md). Pre-built zero-credential binaries only (`v3.7.4`); free for personal non-commercial use.
