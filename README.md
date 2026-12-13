# 大金空气质量检测仪 BRY88AB151K — 【全程免拆机】无线直刷 ESPHome 固件 (`v3.4.0`)

**不用撬外壳、不用焊引脚、不用 USB 转 TTL 刷机线、不接任何电脑串口——原装机身插电，一根取卡针触发隐藏 Wi-Fi 即可全程无线首刷！**  
将大金（Daikin）家用空气质量检测仪 **`BRY88AB151K`** 直接无线升级为 **[ESPHome](https://esphome.io/) `2026.11.3` / ESP-IDF `5.5.6`** 固件，约 30 秒变成全能本地环境监测与蓝牙 Mesh 节点。

[![Release](https://img.shields.io/github/v/release/elvin-li/esphome-daikin-bry88ab151k?style=flat-square&label=Release)](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/tag/v3.4.0)
![Platform](https://img.shields.io/badge/Hardware-Daikin%20BRY88AB151K%20(ESP32)-2ea44f?style=flat-square)
![ESPHome](https://img.shields.io/badge/ESPHome-2026.11.3%20%7C%20IDF%205.5.6-41BDF5?style=flat-square)

[中文说明](#目录) · [English Summary](#english-summary) · [保姆级安装刷机手册](docs/INSTALL.md) · [校准与蓝牙教程](docs/TUTORIAL.md) · [常见问题 FAQ](docs/FAQ.md)

> 🔥 **一句话总结：真正免拆机 × 超低成本 ESPHome 神机**  
> - **零拆机门槛**：不需要拆开黏合/卡扣外壳，也不用找主板 `GPIO0 / RX / TX` 焊盘，新买二手到手插上自带 USB 电源线就能直接无线刷机；后续升级全部走 ESPHome 无线 OTA。  
> - **超高性价比 ESPHome 节点**：在二手渠道低成本即可入手，成品外壳内直接集齐 **ESP32-WROOM + `CM1106` 真红外 NDIR CO₂ + `PM2105/2005` 激光颗粒物 + `SGP30` TVOC + `HDC1080` 温湿度 + 4 颗独立 PWM 指示灯 + USB 电源线**——既是一台高精度 [ESPHome](https://esphome.io/) 环境监测站，更可直接化身 **[UniHome](https://github.com/elvin-li/unihome)** 与 Home Assistant 的常驻 **蓝牙代理 + 小米 BLE Mesh `0x2A` 广播网关节点**。

> **零凭据安全设计 & 纯预编译发布**：本仓库**不开放固件源码**，仅提供**直接编译好的零凭据稳定固件**（`.ota.bin` / `.factory.bin`）与刷机脚本。固件内**未内置任何 Wi-Fi 账号密码、静态 IP 或蓝牙密钥**；首次通电自动开放配置热点，输入并保存自家 2.4GHz Wi-Fi 后立即**持久化固化到 NVS Flash**，此后断电重启与后续升级均自动沿用。

---

## 目录

- [关联项目与生态选型](#关联项目与生态选型)
- [预编译固件直接下载（`v3.4.0`）](#预编译固件直接下载v340)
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
| **[ESPHome Daikin BRY88AB151K](https://github.com/elvin-li/esphome-daikin-bry88ab151k)**（当前项目） | 大金空气质量检测仪免拆机无线直刷 ESPHome 预编译固件 | 提供精准环境监测 + Active 蓝牙代理 + 小米 BLE Mesh `0x2A` 发射器硬件节点 |
| **[UniHome](https://github.com/elvin-li/unihome)** | 全屋多生态本地统一 HA 集成（15+ 品牌直连 / WebRTC / BLE Mesh / 能源 / AI） | **最佳搭档**：原生内置大金四色空气光谱可视化面板，并自动把每台检测仪纳入 ESPHome 蓝牙 Mesh 代理池 |
| **[ESPHome Xiaomi Mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)** | 用普通 ESP32 蓝牙代理免网关本地接入小米 BLE Mesh 1.0/2.0 与被动蓝牙 | 本固件直接内置其 `xiaomi_mesh_adv` 组件；不装 UniHome 时可单独装它对接本检测仪的 `0x2A` 发射能力 |
| **[XiaomiHub](https://github.com/elvin-li/xiaomihub)** | 小米中枢备网关、容灾接管与纯本地 BLE / Mesh 2.0 网关 | 支持将检测仪作为分布式 ESP32 从网关节点（`:6053`）接入 |
| **[ZhongHong Local VRF](https://github.com/elvin-li/zhonghong-local)** | 中弘中央空调 VRF `<1 ms` 零依赖 HA 集成 | 可结合检测仪 CO₂ / 温湿度读数联动中弘中央空调新风/制冷 |
| **[BE6500 Panel](https://github.com/elvin-li/be6500-panel)** | 小米 BE6500 / BE6500Pro OpenWrt `:7777` 面板 | 路由器端管理 ShellCrash 与小米中枢 `runc` 拆包省内存 |

---

## 预编译固件直接下载（`v3.4.0`）

> 前往 **[Releases v3.4.0](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/tag/v3.4.0)** 下载（下表支持一键直链下载）：

> ✨ **`v3.4.0` 全链路深度优化亮点**：
> - **温补与传感器热重启体验升级**：`CM1106`（CO₂）与 `ZE08-CH2O`（甲醛）识别软件/OTA 热重启（`ESP_RST_SW` 等），自动跳过 180s 冷机预热屏蔽实现重启秒出数（断电冷启仍严格保护 180s）；`HDC1080` 温湿度补偿新增连续 PM 风扇气流平滑过渡曲线（$\tau_{\text{fan}} = 180\text{ s}$），并在无符号 `millis()` 下安全跨过 49.7 天计时溢出。
> - **蓝牙 Mesh `0x2A` 发射与底层状态机加固**：`xiaomi_mesh_adv` 空闲时主动 `disable_loop()` 实现零后台轮询开销，新增 32 槽队列满载/并发发射保护与 300 ms Bluedroid GAP 超时看门狗重试机制；`daikin_led` 增加硬件 LEDC 占空比缓存与 `MODE_MANUAL` 异常掉电自愈，重启绝不黑灯失联。
> - **驱动通信与刷机工具健壮性提升**：`cm1106` 补全上电阻塞与 ABC 自动基线延迟下发；`pm_auto` 增加开关机同步宽限与停用时的激光/风扇彻底休眠；`daikin_stock_ota.py` 增强网络断开/超时/拒连分阶段诊断提示与 `--probe-versions` 上限保护。

| 文件 | 大小 | SHA-256 | 用途 |
| --- | --- | --- | --- |
| [`daikin-bry88ab151k-v3.4.0.ota.bin`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/download/v3.4.0/daikin-bry88ab151k-v3.4.0.ota.bin) | `1,297,184 B` | `a217b54b0dd8db3ec02941a947809b10ec39a76b3dd007095867d1fad06156b8` | **免拆机原厂无线首刷（TCP `8555`）**与后续无线 OTA |
| [`daikin-bry88ab151k-v3.4.0.factory.bin`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/download/v3.4.0/daikin-bry88ab151k-v3.4.0.factory.bin) | `1,362,720 B` | `b95dfc93f981b0afa0675eb158c839ac97f05c93b68044f1962445910fe4f360` | 可选拆机 USB 转 TTL 从 `0x0` 烧录完整 Flash |
| [`daikin_stock_ota.py`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/download/v3.4.0/daikin_stock_ota.py)（仓库同款 [`tools/daikin_stock_ota.py`](tools/daikin_stock_ota.py)） | `12,511 B` | `65e0ff997a7d6a243a606c55d07454355c15c852b5425a4e264d327c988a0321` | 原厂无线版本探测与发送工具（Python 3 标准库） |
| [`SHA256SUMS.txt`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/download/v3.4.0/SHA256SUMS.txt) | `290 B` | — | 全部产物 SHA-256 校验清单 |

---

## 核心特性

1. **免拆机原厂无线首刷 + 首次配网自动固化 SSID**：严格适配大金原厂 Bootloader（ESP-IDF v3.3 beta）与 1.5 MiB 双槽分区表；首次启动弹出 `daikin-bry88ab151k-<MAC末6位>` 开放热点，输入 2.4GHz Wi-Fi 后写入 NVS 永久保留，断网 60s 自动弹出救援热点。
2. **全传感器精校 & 扩展槽自动探测**：
   - **颗粒物（`PM2005` / `PM2105`）**：22/23 字节全帧 XOR 校验，自动识别型号与国标 `HJ 633-2012 AQI`，默认 5 分钟间歇休眠省电（超标自动 1 分钟快采）；
   - **CO₂（`CM1106`）**：屏蔽前 180s 物理预热期，支持 `400–1500 ppm` 任意参考浓度手动校准与 `CO2 ABC` 开关；
   - **温湿度（`HDC1080`） & TVOC（`SGP30`）**：Goff-Gratch 等湿物理补偿 + 冷启动 $\tau = 450\text{ s}$ 热平衡曲线 + 60s 滑动平均 TVOC；
   - **可选甲醛扩展（`ZE08-CH2O` / `BRY88HA111`）**：未接模块时开机自动隐藏并停用轮询，零后台开销。
3. **前面板 4 颗 LED 硬件 PWM + 背面针孔物理按键**：`1000 Hz` LEDC 调光（Gamma 1.8，零 Flash 磨损），支持自动告警 / 夜间微光（6% 不闪烁） / 全灭免打扰 / 手动控制 4 种模式；短按背面针孔切模式+即时采 PM，长按 10s+ 恢复出厂清配网。
4. **Active 蓝牙代理 + 小米 BLE Mesh `0x2A` ADV-TX 发射**：内置 [esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)（`xiaomi_mesh_adv`），暴露 `send_mesh_pdu(pdu_hex)`，可直接兼任 **[UniHome](https://github.com/elvin-li/unihome)** / HA 的分布式蓝牙网关节点。
5. **16 KiB NVS 耐久防护与低碎片堆内存优化**：5 分钟落盘节流、关 `cache_services`、`RTC SLOW` 安全模式计数，真实 8-bit 数据堆碎片率低至 `3%–5%`。

---

## 一、免拆机原厂无线 OTA 刷机速览

> ⚠️ **注意**：① 机身自带 USB 线**仅供电无数据**；② 刷机约 30 秒期间**切勿断电**；③ 无线首刷**只能使用 `.ota.bin`**，切勿传入 `.factory.bin`。完整排错步骤请看 **[保姆级安装手册 docs/INSTALL.md](docs/INSTALL.md)**。

1. **下载与校验**：从 [Releases v3.4.0](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/tag/v3.4.0) 下载 `daikin-bry88ab151k-v3.4.0.ota.bin`、`daikin_stock_ota.py` 与 `SHA256SUMS.txt`：
   ```bash
   python3 daikin_stock_ota.py daikin-bry88ab151k-v3.4.0.ota.bin \
     --sha256 a217b54b0dd8db3ec02941a947809b10ec39a76b3dd007095867d1fad06156b8 --check-only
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
   python3 daikin_stock_ota.py daikin-bry88ab151k-v3.4.0.ota.bin \
     --host 192.168.4.1 \
     --sha256 a217b54b0dd8db3ec02941a947809b10ec39a76b3dd007095867d1fad06156b8 \
     --version SV.02.00.01.21
   ```
   打印 `Final response: b'OK'` 后设备自动重启切换。
6. **首次上电固化 Wi-Fi**：连接新热点 **`daikin-bry88ab151k-<MAC末6位>`**（若未自动弹窗，浏览器打开 `http://192.168.4.1/`），保存自家 **2.4GHz Wi-Fi** 密码即可永久固化到 NVS。
7. **接入系统**：
   - 接入 **[UniHome](https://github.com/elvin-li/unihome)** 即可自动获得大金空气质量光谱可视化卡片，并纳为 ESPHome 蓝牙代理 + `0x2A` Mesh 网关节点；
   - 或在 Home Assistant **设置 → 设备与服务** 通过 mDNS 自动添加 **`daikin-bry88ab151k-xxxxxx`**（更多校准与自动化示例见 **[实战教程 docs/TUTORIAL.md](docs/TUTORIAL.md)**）。

---

## 二、可选：有线串口刷写（拆机 `factory.bin`）

手头有 3.3V USB 转 TTL 模块时，可短接 PCB `GPIO0` 与 `GND` 后通电进入 ROM Download 模式，先备份 4MB 原厂 Flash 再刷入 `.factory.bin`（详版步骤见 [docs/INSTALL.md](docs/INSTALL.md)）：

```bash
esptool --chip esp32 --baud 460800 read_flash 0 0x400000 daikin_stock_backup_4mb.bin
esptool --chip esp32 --baud 460800 write_flash -z 0x0 daikin-bry88ab151k-v3.4.0.factory.bin
```

---

## 三、硬件引脚与 4 颗 LED / 按键说明

### 1. 硬件外设引脚映射（`BRY88AB151K`）

| 外设 / 功能 | GPIO / 总线 | 参数 / 说明 |
| --- | --- | --- |
| 温湿度 (`HDC1080`) | `I²C1: SDA=GPIO19, SCL=GPIO21` | `0x40`；Goff-Gratch 等湿自热物理补偿 + 冷启动热平衡曲线 |
| TVOC (`SGP30`) | `I²C1: SDA=GPIO19, SCL=GPIO21` | `0x58`；`1 Hz` 基线驱动 + 60s 滑动平均每 15s 上报 |
| 颗粒物 (`PM2005` / `PM2105`) | `I²C0: SDA=GPIO23, SCL=GPIO22` | `0x28`；22/23B 全帧 XOR 校验，自动区分型号并休眠省电 |
| 二氧化碳 (`CM1106`) | `UART: RX=GPIO16, TX=GPIO17` | `9600 8N1`；`15s` 轮询，屏蔽前 180s 预热期 |
| 甲醛扩展 (`ZE08-CH2O` / `BRY88HA111`) | `UART: RX=GPIO5, TX=GPIO18` | `9600 8N1`；右后滑盖下 USB-A 接口，未接入自动隐藏并停用轮询 |
| 背面针孔按钮 | `GPIO34`（外部上拉，低电平触发） | 短按 `0.15~2s` 切换灯光模式并采样 PM；长按 `10s+` 恢复出厂 |
| 保留走线 | `GPIO26` | 主板内部走线，固件保持悬空不驱动 |

### 2. 前面板 4 颗角灯控制说明（1000 Hz 硬件 PWM + Gamma 1.8）

| 硬件通道 / 引脚 | HA 实体 | 默认自动模式（`LED Mode = 自动告警`）行为 |
| --- | --- | --- |
| `LEDC CH0 / GPIO25` | `System LED 状态灯` | 受 **`System LED 系统灯策略`** 控制（`仅断网闪烁` / `在线微光` / `始终关闭`） |
| `LEDC CH1 / GPIO4` | `CO2 LED 指示灯` | 超过 `CO2 Threshold` 常亮；超过 **`1.5×`** 阈值 1 Hz 闪烁告警 |
| `LEDC CH2 / GPIO32` | `TVOC LED 指示灯` | 取 `TVOC > 阈值` 与（若接甲醛）`CH2O > 阈值` 最高告警档；超 **`1.5×`** 闪烁 |
| `LEDC CH3 / GPIO33` | `PM2.5 LED 指示灯` | `PM2.5 > 阈值` 常亮，超 **`1.5×`** 闪烁；PM 模块停用时熄灭 |

---

## 高频问答精选（FAQ）

> 更多传感器调优、多台部署与异常排错请参阅 **[完整常见问题解答 docs/FAQ.md](docs/FAQ.md)**。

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
<summary><strong>5. 为什么刚开机 3 分钟 CO₂ 无读数、没有 PM1.0 或没有甲醛实体？</strong></summary>

① CO₂ 传感器 `CM1106` 有 180 秒物理预热保护期；② 若机身硬件为 `PM2005` 批次会自动隐藏无效的 `PM1.0` 保留位；③ 未在右后侧滑盖接入 `ZE08-CH2O` 甲醛扩展模块时，固件会自动隐藏相关实体且零后台轮询。
</details>

---

## 致谢、文档与使用说明

- **文档导航**：[保姆级安装刷机手册](docs/INSTALL.md) · [传感器校准、蓝牙代理与自动化教程](docs/TUTORIAL.md) · [完整 FAQ](docs/FAQ.md)
- **致谢参考**：硬件拆解与接口测量参考 [hasstech.cn](https://hasstech.cn/?p=1)；小米 BLE Mesh `0x2A` ADV-Bearer 组件来自 [elvin-li/esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)
- **使用说明**：本仓库仅发布**已编译好的零凭据二进制固件（`.ota.bin` / `.factory.bin`）**及配套刷机工具（`tools/daikin_stock_ota.py`），**不开源固件源代码**；免费供个人非商业学习与自用。

---

## English Summary

**Wirelessly flash the Daikin `BRY88AB151K` indoor air quality monitor to [ESPHome](https://esphome.io/) `2026.11.3` / ESP-IDF `5.5.6` with zero soldering or disassembly!**

- **Zero-Disassembly Stock Wi-Fi Flashing**: Trigger the hidden stock `daikin!xxxxxxxx` AP & TCP `:8555` service via the rear pinhole (`3 × 3s` holds), probe the accepted `SV.xx` label with `tools/daikin_stock_ota.py` (Python stdlib only), and upload `daikin-bry88ab151k-v3.4.0.ota.bin`. On first boot, connect to `daikin-bry88ab151k-<MAC6>` (`http://192.168.4.1/`) to persist your 2.4 GHz Wi-Fi into NVS Flash.
- **Calibrated Multi-Sensor Suite & v3.4.0 Hardening**: `CM1106` NDIR CO₂ (180s cold-boot guard with instant warm-reset bypass, `400–1500 ppm` manual calibration, `CO2 ABC` switch), `PM2005`/`PM2105` auto-detection with `HJ 633-2012 AQI` and 5-minute intermittent fan duty, `HDC1080` temp/humidity with Goff-Gratch, cold-start $\tau = 450\text{ s}$ & continuous-fan $\tau_{\text{fan}} = 180\text{ s}$ thermal compensation (49.7-day rollover safe), `SGP30` TVOC, optional `ZE08-CH2O` USB-A formaldehyde expansion (auto-hidden when absent), 4 × 1000 Hz PWM LEDs with zero-NVS duty cache, and **Active Bluetooth Proxy + `xiaomi_mesh_adv` (`0x2A` `send_mesh_pdu` with idle loop disable & 300 ms GAP watchdog)** ready for [UniHome](https://github.com/elvin-li/unihome) & [esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh).
- **Guides**: [Installation](docs/INSTALL.md) · [Tutorials](docs/TUTORIAL.md) · [FAQ](docs/FAQ.md). Pre-built zero-credential binaries only (`v3.4.0`); free for personal non-commercial use.
