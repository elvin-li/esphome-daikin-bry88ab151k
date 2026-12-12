# 大金空气质量检测仪 BRY88AB151K — 【全程免拆机】无线直刷 ESPHome 固件 (`v3.3.0`)

**不用撬外壳、不用焊引脚、不用 USB 转 TTL 刷机线、不接任何电脑串口——原装机身插电，一根取卡针触发隐藏 Wi-Fi 即可全程无线首刷！**  
将大金（Daikin）家用空气质量检测仪 **`BRY88AB151K`** 直接无线升级为 **[ESPHome](https://esphome.io/) `2026.11.3` / ESP-IDF `5.5.6`** 固件，约 30 秒变成全能本地环境监测与蓝牙 Mesh 节点。

> 🔥 **一句话总结：真正免拆机 × 超低成本 ESPHome 神机**  
> - **零拆机门槛**：不需要拆开黏合/卡扣外壳，也不用找主板 `GPIO0 / RX / TX` 焊盘，新买二手到手插上自带 USB 电源线就能直接无线刷机；后续升级全部走 ESPHome 无线 OTA。  
> - **超高性价比 ESPHome 节点**：在闲鱼等二手渠道用几十元超低成本即可入手，成品外壳内直接集齐 **ESP32-WROOM + `CM1106` 真红外 NDIR CO₂ + `PM2105/2005` 激光颗粒物 + `SGP30` TVOC + `HDC1080` 温湿度 + 4 颗独立 PWM 指示灯 + USB 电源线**——单买这些传感器模块成本都远超整机！刷入后既是一台高精度 [ESPHome](https://esphome.io/) 环境监测站，更可直接化身 **[UniHome](https://github.com/elvin-li/unihome)** 与 Home Assistant 的常驻 **蓝牙代理 + 小米 BLE Mesh 广播网关节点**。

> **零凭据安全设计 & 纯预编译发布**：本仓库**不开放固件源码**，仅提供**直接编译好的零凭据稳定固件**（`.ota.bin` / `.factory.bin`）与刷机脚本。固件内**未内置任何 Wi-Fi 账号密码、静态 IP 或蓝牙密钥**；首次通电自动开放配置热点，输入并保存自家 2.4GHz Wi-Fi 后立即**持久化固化到 NVS Flash**，此后断电重启与后续升级均自动沿用。

---

## 📦 预编译固件直接下载（`v3.3.0`）

> 前往 **[Releases v3.3.0](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/tag/v3.3.0)** 下载（下表支持一键直链下载）：

> ✨ **`v3.3.0` 体验与精度全面升级**：
> - **冷启动温升动态补偿 + 连续风道联动**：基于 `esp_reset_reason()` 区分冷上电（`ESP_RST_POWERON`）与热重启/OTA，冷开机按 $\tau = 450\text{ s}$ 热平衡曲线平滑释放温补避免刚通电偏低，并在切换 `PM Interval = 0`（激光风扇常转）时自动联动减少 `0.8 °C` 机身热积聚偏差。
> - **任意参考浓度手动校准 CO₂（`400–1500 ppm`）**：新增 `CO2 Calib Ref 校准参考值` 配置实体，支持室外 `400 ppm` 或室内高精参考表对标浓度一键校准 `CM1106`。
> - **HA 数据库写负载降低约 85% & 极速冷启动**：关闭未占用 I²C 地址上电探测扫描（`scan: false`），诊断上报周期延长至 `300s` 并默认隐藏冗余通用堆实体（保留 `Max Block` 与真实 8-bit `Free DRAM / DRAM Frag`），`WiFi RSSI` 采用 `heartbeat: 300s / delta: 3.0 dB` 触发。
> - （完整继承 `v3.2.x` 的 4 灯状态同步、BLE Mesh `0x2A` 防自锁、背面按键消抖与 10 秒恢复出厂等全部稳定特性。）

| 文件 | 大小 | SHA-256 | 用途 |
| --- | --- | --- | --- |
| [`daikin-bry88ab151k-v3.3.0.ota.bin`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/download/v3.3.0/daikin-bry88ab151k-v3.3.0.ota.bin) | `1,295,136 B` | `5ce5f8888f0b4252c5e331904e8a1d2b2c98cde2cb7b76e775ea32185b03a6ab` | **免拆机原厂无线首刷（TCP `8555`）**与后续无线 OTA |
| [`daikin-bry88ab151k-v3.3.0.factory.bin`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/download/v3.3.0/daikin-bry88ab151k-v3.3.0.factory.bin) | `1,360,672 B` | `a23c52d2605d4cc8043495dda3f5e94b173a0f6c510d0481da6b314d5a0558a7` | 可选拆机 USB 转 TTL 从 `0x0` 烧录完整 Flash |
| [`daikin_stock_ota.py`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/download/v3.3.0/daikin_stock_ota.py)（仓库同款 [`tools/daikin_stock_ota.py`](tools/daikin_stock_ota.py)） | `8,803 B` | `e148982e4f8f310fcd885ae2bfd625661bc9b8a0b447e45525871f73536a983b` | 原厂无线版本探测与发送工具（Python 3 标准库） |
| [`SHA256SUMS.txt`](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases/download/v3.3.0/SHA256SUMS.txt) | `290 B` | — | 全部产物 SHA-256 校验清单 |

---

## 核心特性

1. **免拆机原厂无线首刷 + 首次配网自动固化 SSID**
   - 严格适配大金原厂 Bootloader（ESP-IDF v3.3 beta）与 1.5 MiB（`1,572,864 B`）OTA 双槽分区表（强制 `sram1_as_iram: false`、`enable_ota_rollback: false`）。
   - 预编译镜像首次启动不带硬编码 Wi-Fi，自动弹出 `daikin-bry88ab151k-<MAC末6位>` 开放热点与 Captive Portal 选择配网页面；输入密码保存后写入 `NVS` 固定键值永久保留，断网 60s 自动弹出救援热点。
2. **全传感器精校 & 扩展槽自动探测**
   - **颗粒物（内置 I²C0 `0x28`）**：自研 `pm_auto` 组件校验完整 **22 / 23 字节 `0x16, 22` + 全帧 XOR**，开机自动区分 **`PM2005` / `PM2105`**（`PM2005` 自动隐藏保留位 `PM1.0`；`PM2105` 完整输出 `PM1.0 / PM2.5 / PM10`）与实时国标 **`HJ 633-2012 AQI`**；默认 **5 分钟间歇休眠省电**（风扇/激光占空比约 12%），超标自动切换 **1 分钟快采**。
   - **CO₂（UART `CM1106`）**：修复新版 ESPHome 把早期 V0.2 固件保留位 `DF3` 误判为 `Preheating` 导致不出数的问题；严格屏蔽开机前 **180s** 物理预热期、校验 `16 01 03 E6` 校准回执、防误自动校准，支持 **`400–1500 ppm` 任意参考浓度手动校准**（`CO2 Calib Ref 校准参考值`），并在 HA 提供 **`CO2 ABC 自动基线校准`** 开关（经常开窗通风建议开启，长年密闭内屋建议关闭）。
   - **温湿度（I²C1 `HDC1080`）**：移植大金原厂 **Goff-Gratch 饱和水汽压 + 水汽混合比等湿物理补偿方程**，并在冷上电阶段叠加 **$\tau = 450\text{ s}$ 热平衡曲线**与**连续 PM 风道 `-0.8 °C` 散热联动补偿**，消除刚开机温湿度偏低以及密闭机身长期自发热偏差。
   - **TVOC（I²C1 `SGP30`）**：基于实时绝对湿度补偿 + 基线定期保存 + **60s 滑动平均（每 15s 输出一次）**，显著抑制气流毛刺。
   - **可选甲醛扩展（UART `RX=GPIO5 / TX=GPIO18`）**：开机自动向右后侧滑盖下 USB-A 母口发送 `ZE08-CH2O` 查询；**未接甲醛模块时开机即自动隐藏相关实体且 `disable_loop()` 零后台开销**；插上模块重启即可自动识别。
3. **前面板 4 颗 LED 硬件 PWM + 背面针孔物理按键**
   - `1000 Hz` LEDC 硬件调光（Gamma 1.8 曲线），直接操作底层 PWM 寄存器，自动闪烁与夜灯调暗期间**零 Flash 擦写、零 HA API 状态刷屏**。
   - 支持 **自动告警 / 夜间微光（6% 不闪烁） / 全灭免打扰 / 手动控制** 4 种模式、**3 种系统 Wi-Fi 灯策略**、背面针孔短按切模式 + 立即采一次 PM、长按 10s+ 恢复出厂清配网。
4. **蓝牙代理 + 小米 BLE Mesh `0x2A` ADV-TX 发射**
   - 开启 ESPHome **Active Bluetooth Proxy**（可接入 Home Assistant / UniHome 监听被动蓝牙广播并代理 GATT 连接）。
   - 内置 [esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)（`xiaomi_mesh_adv`），暴露 **`send_mesh_pdu(pdu_hex)`** 原生 API 服务，可作为小米 BLE Mesh `0x2A` ADV-Bearer 广播发射节点。
5. **针对原厂 16 KiB NVS 与 ESP32 内存碎片的深度优化**
   - 原厂无线 OTA 保留的分区表中 `nvs` 分区总大小仅 **16 KiB（可用 12 KiB）**，本项目关闭 `bluetooth_proxy.cache_services`、把 `safe_mode` 计数移至 `RTC SLOW` 内存、关闭底层冗余 `CONFIG_ESP_WIFI_NVS_ENABLED`、拉长偏好落盘周期至 5 分钟，杜绝 NVS 写满变砖或频繁擦写。
   - 收紧 Wi-Fi / Bluedroid / LWIP 静态表，实测真实 8-bit 数据堆（`MALLOC_CAP_8BIT`）碎片率低至 **`3%–5%`**（可用 DRAM 约 `97–99 KiB`）。

---

## 一、免拆机原厂无线 OTA 刷机教程

> ⚠️ **注意事项**
> 1. 机身自带那根 USB-A 线**仅含 5V 供电线、无数据线**，直接插电脑不会出现串口，这是正常现象，无线刷机只需让它保持稳定供电即可。
> 2. 进入原厂 OTA 模式会擦除原厂备用分区槽；刷机期间（约 30 秒）**切勿断电**。
> 3. 请仅下载本仓库 Releases 中的 **`daikin-bry88ab151k-v3.3.0.ota.bin`**（≤ 1.5 MiB 原生应用镜像）进行原厂无线首刷，**切勿使用 `.factory.bin`**。

### 第 1 步：准备工具与固件
从本仓库 [Releases](https://github.com/elvin-li/esphome-daikin-bry88ab151k/releases) 下载以下 3 个文件放在同一目录：
- `daikin-bry88ab151k-v3.3.0.ota.bin`
- `daikin_stock_ota.py`
- `SHA256SUMS.txt`

先在终端核对镜像完整性与分片大小（使用 Python 3 标准库，无需 `pip install`）：

```bash
# macOS / Linux（Windows PowerShell 可用 Get-FileHash 替换或先查看 SHA256SUMS.txt）
cat SHA256SUMS.txt
python3 daikin_stock_ota.py daikin-bry88ab151k-v3.3.0.ota.bin --sha256 <SHA256SUMS中的64位校验和> --check-only
```

看到 `Image: ... bytes; SHA256 ...` 即校验通过。

### 第 2 步：用背面 RESET 孔唤醒原厂 OTA 热点与 `8555` 端口
保持设备正常插电开机（约 5 秒启动完毕），取一根取卡针轻按**机身背面的 RESET 小孔**：

1. **按住约 `3 秒`**，松开约 `0.5 秒`
2. **再按住约 `3 秒`**，松开约 `0.5 秒`
3. **再按住约 `3 秒`**，松开

> 🔑 **手势要点**：连续 3 次、每次按住 **2～5 秒**、每次松开间隔 **小于 2 秒**。**快速短按 3 下无法打开 TCP `8555` 端口**（即使设备热点出现了，`8555` 仍会返回 `Connection refused`）；也不能一直按着不松。

### 第 3 步：电脑连接大金原厂热点
打开电脑 Wi-Fi 列表，连接 **`daikin!xxxxxxxx`**（后缀为设备 MAC 相关十六进制字符）：
- **默认热点密码**：`12345678`
- 连接后系统提示“无互联网”属正常现象，确认电脑分配到的网关/设备地址为 `192.168.4.1`（如果电脑同时插着网线也没关系）。

### 第 4 步：探测原厂可接受的版本标签（只握手不刷写）
大金原厂协议只接受**严格高于当前已装原厂版本号**的 `SV.xx.xx.xx.xx` 标签。先执行零写入版本探测：

```bash
python3 daikin_stock_ota.py --host 192.168.4.1 --probe-versions SV.02.00.01.15 SV.02.00.01.30
```

终端会每隔 2 秒探测一次，遇到首个接受标签会立刻停下，输出类似：
```text
测试 SV.02.00.01.20 ...
  rejected：b'No' / EOF
测试 SV.02.00.01.21 ...
  accepted：b'ToDo' / complete
首个接受标签：SV.02.00.01.21
```
记下这个 **`首个接受标签`**（常见为 `.16` 或 `.21`，不同批次出厂版本不同）。

> 若这一步提示 `[Errno 61] Connection refused`：说明热点的 `8555` OTA 服务尚未激活，回到第 2 步严格按 **3 次 × 3 秒长按**重新触发，必要时重新连接一次 `daikin!` 热点即可。

### 第 5 步：推送刷入 ESPHome 固件
把 `--version` 换成第 4 步测出的首个接受标签：

```bash
python3 daikin_stock_ota.py daikin-bry88ab151k-v3.3.0.ota.bin \
  --host 192.168.4.1 \
  --sha256 <SHA256SUMS中的64位校验和> \
  --version SV.02.00.01.21
```

等待进度到 `ACK .../100%`，最后打印 **`Final response: b'OK'`** 后设备会自动重启切换到新固件（`daikin!` 原厂热点会随之消失）。

### 第 6 步：首次通电输入并固化自家 Wi-Fi SSID
1. 重启约 5～10 秒后，手机或电脑搜索并连接新的开放配网热点：**`daikin-bry88ab151k-<MAC末6位>`**。
2. 系统通常会自动弹出 Captive Portal 网页（若未自动弹出，浏览器手动打开 **`http://192.168.4.1/`**）。
3. 在列表中选择或手动输入自家的 **2.4GHz Wi-Fi SSID 与密码**，点击保存。
4. ESPHome 会立刻将 SSID 与密码写入板载 **NVS Flash 永久固化** 并重启/连入路由器：
   - **断电重启**、**后续通过 ESPHome / Home Assistant 无线更新固件**，都会直接读取 NVS 中固化的 Wi-Fi 自动上线，无需重新配网。
   - **日后更换路由器或填错密码**：若目标 Wi-Fi 60 秒连不上，设备会自动重新开启救援热点；也可长按背面 RESET 孔 **10 秒以上**（待 4 颗角灯急闪确认松手），清除已固化的 Wi-Fi 并恢复首次配网模式。

### 第 7 步：接入 ESPHome / Home Assistant / UniHome
- **强烈推荐搭配 [UniHome](https://github.com/elvin-li/unihome)（本地优先、超低延迟统一家居集成）**：
  - 设备联网后即可被 UniHome 自动发现并建立 `:6053` 长连接，把全部空气指标与 4 灯实体无缝桥接进 Home Assistant。
  - 更香的是，UniHome 的 **ESPHome 蓝牙 Mesh 代理池（`esphome_mesh`）** 会自动把这台设备纳为蓝牙代理节点：配合固件内置的 **[esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)**，每放一台低成本大金检测仪到不同房间，就等于多了一座**分布式全屋小米蓝牙 / Mesh 网关**——同时提供 `0x1828 GATT` 多节点就近漫游与 `send_mesh_pdu` `0x2A ADV-TX` 极速广播控制，还可按代理信号强度给新增蓝牙/Mesh 设备自动分房，彻底告别原厂网关死角！
- **独立接入 [ESPHome](https://esphome.io/) / Home Assistant 原生集成**：
  - 进入 Home Assistant「设置 → 设备与服务」，会自动通过 mDNS 发现 **`daikin-bry88ab151k-xxxxxx`**（`DAIKIN.BRY88AB151K`），点击添加即可完成全部传感器、四灯调节及 Active Bluetooth Proxy 接入。

---

## 关联推荐项目

| 项目 | 定位与亮点 | 链接 |
| --- | --- | --- |
| **UniHome** | 本地优先、亚 5ms 级多生态统一接入，内置 **ESPHome 蓝牙 Mesh 代理池**（支持 `0x1828 GATT` + `0x2A ADV-TX` 双链路级联、自动扫码入房与重置自愈） | [elvin-li/unihome](https://github.com/elvin-li/unihome) |
| **ESPHome Xiaomi Mesh** | 让任意普通 ESP32 [ESPHome](https://esphome.io/) 节点（如这台超低成本大金检测仪）低门槛拥有标准小米 BLE Mesh `0x2A` ADV-Bearer 广播发射能力 | [elvin-li/esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh) |
| **ESPHome** | 用一份 YAML 统一管理传感器、PWM 灯光、Captive Portal 固网配网、OTA 与蓝牙代理的开源硬件固件平台 | [esphome.io](https://esphome.io/) |

---

## 二、可选：有线串口刷写（拆机 `factory.bin`）

如果手头有 **USB 转 TTL 模块（3.3V 电平）** 并愿意拆开外壳，可直接刷入完整引导区镜像 `daikin-bry88ab151k-v3.3.0.factory.bin`：
1. 断开电源，将 PCB 上 **`GPIO0` 焊盘与 `GND` 短接并保持**；
2. 接好 TTL 模块 `TXD ↔ RXD`、`RXD ↔ TXD`、`GND ↔ GND`；
3. 通电上电（注意：此时前面板 LED 不会亮，表示已正确进入 ESP32 ROM Download 模式）；
4. 用 `esptool` 刷入（强烈建议先 `read_flash 0 0x400000 backup_4mb.bin` 备份原厂全片 Flash）：

```bash
esptool --chip esp32 --baud 460800 write_flash -z 0x0 daikin-bry88ab151k-v3.3.0.factory.bin
```

---

## 三、硬件引脚与 4 颗 LED / 按键说明

### 1. 硬件外设引脚映射（`BRY88AB151K`）

| 外设 / 功能 | GPIO / 总线 | 参数 / 说明 |
| --- | --- | --- |
| 温湿度 (`HDC1080`) | `I²C1: SDA=GPIO19, SCL=GPIO21` | `0x40`；位于进风口电源小板，软件已做混合比等湿物理自热补偿 |
| TVOC (`SGP30`) | `I²C1: SDA=GPIO19, SCL=GPIO21` | `0x58`；`1 Hz` 驱动基线算法 + 60s 滑动平均每 15s 上报 |
| 颗粒物 (`PM2005` / `PM2105`) | `I²C0: SDA=GPIO23, SCL=GPIO22` | `0x28`；22/23B 全帧 XOR 校验，自动识别型号并休眠省电 |
| 二氧化碳 (`CM1106`) | `UART: RX=GPIO16, TX=GPIO17` | `9600 8N1`；`15s` 轮询，屏蔽开机前 180s 预热期 |
| 甲醛扩展 (`ZE08-CH2O` / `BRY88HA111`) | `UART: RX=GPIO5, TX=GPIO18` | `9600 8N1`；右后滑盖下 USB-A 接口，未接入时开机自动隐藏并停用轮询 |
| 背面针孔按钮 | `GPIO34`（外部上拉，低电平触发） | 短按 `0.15~2s` 切换灯光模式并采样 PM；长按 `10s+` 恢复出厂 |
| 保留走线 | `GPIO26` | 主板内部走线，固件保持悬空不驱动 |

### 2. 前面板 4 颗角灯控制说明（1000 Hz 硬件 PWM + Gamma 1.8）

| 硬件通道 / 引脚 | HA 实体 | 默认自动模式（`LED Mode = 自动告警`）行为 |
| --- | --- | --- |
| `LEDC CH0 / GPIO25` | `System LED 状态灯` | 受 **`System LED 系统灯策略`** 控制：<br>• `仅断网闪烁`（默认）：配网热点开启每 2s 双闪，Wi-Fi 断开 1 Hz 闪烁，联网后熄灭<br>• `在线微光`：在线后以主亮度的 15% 常亮微光<br>• `始终关闭`：仅在触发救援热点时双闪提示 |
| `LEDC CH1 / GPIO4` | `CO2 LED 指示灯` | 超过 `CO2 Threshold` 常亮；超过 **`1.5×`** 阈值 1 Hz 闪烁告警 |
| `LEDC CH2 / GPIO32` | `TVOC LED 指示灯` | 取 `TVOC > 阈值` 与（若接甲醛模块）`CH2O > 阈值` 两者最高告警档；超 **`1.5×`** 1 Hz 闪烁 |
| `LEDC CH3 / GPIO33` | `PM2.5 LED 指示灯` | `PM2.5 > 阈值` 常亮，超 **`1.5×`** 1 Hz 闪烁；PM 模块停用时熄灭 |

- **4 种模式（`LED Mode 指示灯模式`）**：
  - `自动告警`：按传感器阈值与主亮度滑块（`LED Brightness 1–100%`）自动点亮/闪烁。
  - `夜间微光`：所有点亮通道压至 **6% 线性亮度（经 Gamma 1.8 曲线）** 且禁用闪烁。
  - `全灭免打扰`：关闭全部 4 颗角灯（与总开关 `LED 空气质量指示灯` 双向同步）。
  - `手动控制`：在 HA 独立打开或调节任意单颗角灯时自动进入该模式，4 颗灯全权交给 HA 开关与亮度调节。
- **物理按钮**：短按 `GPIO34`（`0.15~2s`）按 **`自动告警 → 夜间微光 → 全灭免打扰`** 循环切换，并在系统灯上用短暂脉冲提示当前切换档位，同时立即触发一次 PM 采样。

---

## 致谢与参考

- 硬件拆解与接口测量参考 [hasstech.cn](https://hasstech.cn/?p=1)
- 小米 BLE Mesh `0x2A` ADV-Bearer 组件：[elvin-li/esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)

## 发布与使用说明

本仓库仅发布**已编译好的零凭据二进制固件（`.ota.bin` / `.factory.bin`）**及配套刷机工具（`tools/daikin_stock_ota.py`），**不开源固件源代码**；免费供个人非商业学习与自用。
