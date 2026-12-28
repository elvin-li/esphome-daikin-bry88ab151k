# 大金 BRY88AB151K 接入、校准、蓝牙代理、米家同步与自动化实战教程 / Tutorials

无线刷机并连入 Wi-Fi 后，本文档带你完成 **Home Assistant / UniHome 接入**、**分布式小米蓝牙 Mesh `0x2A` 网关配置**、**可选米家 App 蓝牙同步（树色空气检测仪 / 温湿度计 3 Pro）**、**全传感器校准调优** 以及 **4 颗前面板角灯与物理按键自动化**。安装步骤见 [安装手册](INSTALL.md)，排查疑难见 [常见问题](FAQ.md)。

---

## 目录

1. [接入 Home Assistant 与 UniHome（四色空气光谱面板）](#1-接入-home-assistant-与-unihome四色空气光谱面板)
2. [变身全屋小米 BLE Mesh 网关（Active 蓝牙代理 + `0x2A ADV-TX`）](#2-变身全屋小米-ble-mesh-网关active-蓝牙代理--0x2a-adv-tx)
3. [可选：同步接入米家 App（树色空气检测仪 / 温湿度计 3 Pro）](#3-可选同步接入米家-app树色空气检测仪--温湿度计-3-pro)
4. [全传感器精校与调优实战（CO₂ / 颗粒物 / 温湿度 / TVOC / 甲醛）](#4-全传感器精校与调优实战co₂--颗粒物--温湿度--tvoc--甲醛)
5. [前面板 4 颗角灯、物理按键与 HA 自动化示例](#5-前面板-4-颗角灯物理按键与-ha-自动化示例)

---

## 1. 接入 Home Assistant 与 UniHome（四色空气光谱面板）

设备固化 Wi-Fi 上线后的前 **180 秒**内，会通过 `ondemand_mdns` 自动广播名为 **`daikin-bry88ab151k-<MAC末6位>`**（节点型号 `DAIKIN.BRY88AB151K`，180 秒后自动休眠节省内存，也可随时通过设备局域网 IP 直连）：

### 方式一：搭配 [UniHome](https://github.com/elvin-li/unihome)（强烈推荐）
1. 进入 **UniHome 面板 → 多生态 → ESPHome**（若 HA 添加了官方发现也会同步识别）。
2. 接入后在 UniHome 设备页将自动渲染 **大金空气质量专属可视化卡片**：
   - 包含 4 区间健康光谱条（CO₂ / PM2.5 / TVOC / AQI）、多单位 TVOC 换算（`ppb` / `µg/m³` / `mg/m³`）、CO₂ 180s 预热倒计时徽章，以及前面板 4 颗 LED / PM 采样开关与米家同步模式快捷控制。

### 方式二：接入 Home Assistant 原生 ESPHome 集成
1. 打开 Home Assistant **设置 → 设备与服务**，在开机 180 秒发现窗口内点击「已发现」卡片配置 **`daikin-bry88ab151k-xxxxxx`**（若已过 180 秒窗口，点击「添加集成 → ESPHome」填入路由器分配的设备 IP 即可）。
2. 提交后即可看到全部空气传感器、4 颗独立调光灯（`light`）、配置实体（`select` / `number` / `switch` / `button`）及 `Active Bluetooth Proxy`。

---

## 2. 变身全屋小米 BLE Mesh 网关（Active 蓝牙代理 + 边缘去噪 + `0x2A ADV-TX`）

大金检测仪内置 **ESP32-WROOM** 与常电 USB 电源，刷入本固件后本身就是一台满血增强型 ESPHome 蓝牙代理：
- 原生开启 **Active Bluetooth Proxy（独占 2 个主动连接槽）** 与 **`BLE Filter 蓝牙杂波过滤`（默认开启）**：在边缘零堆分配过滤非 iBeacon 的 Apple Continuity、Microsoft Swift Pair 与 Samsung 邻近广播杂波，同时 100% 放行 BTHome、Xiaomi BLE、SwitchBot、BLE Mesh 与 iBeacon 等全部智能家居蓝牙协议（如需临时抓包手机原始广播，可在配置页关闭该开关）；
- 原生内置 **[esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)** 的 `xiaomi_mesh_adv` 组件，暴露 **`send_mesh_pdu(pdu_hex)`** 与 **`send_raw_hex(hex_data)`** 原生 API 服务：
  - **搭配 [UniHome](https://github.com/elvin-li/unihome)**：UniHome 会自动识别每台大金检测仪上的 `send_mesh_pdu` 服务并纳入全屋 ESPHome 蓝牙代理池，免小米网关直接毫秒级控制全屋小米 BLE Mesh 灯具、开关、浴霸与插座；
  - **单独搭配 [esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)**：未安装 UniHome 时，安装该独立集成同样会自动把检测仪识别为 `ADV-TX (0x2A)` 广播发射节点。

---

## 3. 可选：同步接入米家 App（树色空气检测仪 / 温湿度计 3 Pro）

`v3.7.4` 内置经过双核并发加固的零降级米家蓝牙协议栈（`daikin_miot`），在**丝毫不影响 ESPHome 蓝牙代理与 `0x2A` Mesh 网关**的前提下，支持把大金的实时传感器数据同步进米家 App，用于触发米家云端/中枢智能场景与查看历史曲线。

### 3.1 三种运行模式（`Mijia Mode 米家蓝牙同步`）
- **`关闭`（默认）**：完全不发送米家广播、不初始化加密上下文，与纯 ESPHome 固件一致；
- **`树色空气检测仪`**（模拟 `shuse.airm.ss006`，推荐）：同步 **温度、湿度、CO₂、AQI、TVOC**（自动换算为 `mg/m³` 并限幅 `[0.00, 2.00]`）以及**甲醛**（仅当机身后侧插入 `ZE08-CH2O` 扩展模块时上报；未接模块时自动抑制甲醛字段，绝不上报假 `0`）；支持米家设置页内的 **「警示灯」开关**与机身前面板 4 颗角灯双向同步，并对齐官方最新固件号 `2.1.1_0024` 消除升级红点提示；
- **`温湿度计 3 Pro`**（模拟 `MJWSD07MMC`）：极简卡片同步 **温度、湿度、CO₂**。

### 3.2 绑定米家 App 步骤
1. **开启 3 分钟配对窗口**（任选一种方式）：
   - 在 HA / UniHome 将 **`Mijia Mode 米家蓝牙同步`** 切换为 `树色空气检测仪`（或 `温湿度计 3 Pro`），或点击 **`Mijia Pair 米家配对窗口`** 按钮；
   - 或直接用取卡针**快速三击背面 RESET 小孔**（若当前为 `关闭`，固件会自动切至 `树色空气检测仪` 并让系统角灯**闪烁 3 次**确认）。
2. **手机靠近添加**：打开手机蓝牙与米家 App（中国大陆地区），点击右上角 **`+` → 添加设备**，贴近检测仪等待扫描出 **「树色空气检测仪」**（或 **「小米温湿度计 3 Pro」**），按引导完成绑定（全程约 10 秒，内部完成 P-256 ECDH 标准认证并自动释放瞬时密钥内存）。
3. 绑定成功后，`Mijia Status 米家绑定状态` 会显示 `BOUND`；如需更换米家账号或切换另一种模拟机型，先在米家 App 删除原设备，再在 HA 点击 **`Mijia Unbind 解除米家绑定`** 后重新配对即可。

### 3.3 米家蓝牙网关上报 vs 手机蓝牙直连说明
- **日常稳态（通过家里的小米中枢 / 多模网关 / 小爱音箱蓝牙网关）**：绑定满 3 分钟后，固件自动切入不可连接 `ADV_TYPE_SCAN_IND` 模式，持续轮播 AES-128-CCM 加密的 **MiBeacon v5** 广播帧。家里的米家蓝牙网关收到后会自动更新**环境历史趋势曲线**并触发**米家智能场景**（例如 CO₂ > 1000 ppm 自动开米家新风）。
- **手机打开插件面板直连**：由于大金板载 ESP32 的蓝牙 MAC 并未在小米云端后台备案设备证书，米家 App 在仅通过蓝牙网关查看插件首页时不会回填实时大字（显示 `0`，但下方历史温度/气体曲线与米家自动化均正常运作）。当你需要在米家插件首页实时查看数值或开关「警示灯」时，只需**三击背面针孔**（或在 HA 点一下 **`Mijia Pair 米家配对窗口`**）唤醒 3 分钟可连接 GATT 窗口，手机靠近打开插件即可秒级直连刷新全部读数并双向控制警示灯。

---

## 4. 全传感器精校与调优实战（CO₂ / 颗粒物 / 温湿度 / TVOC / 甲醛）

- **CO₂ 手动校准与 ABC 自动基线**：
  - 日常家庭建议保持 **`CO2 ABC 自动基线校准`** 开启（传感器会以连续周期内最低值自动锚定室外 ~400 ppm 基线）；
  - 如需手动立刻校准：将检测仪放在通风阳台或室外**通电满 5 分钟以上**，确认 `CO2 Calib Ref 校准参考值` 为 `400 ppm`（或对照专业参考表填入 `400–1500 ppm`），点击 **`CO2 400ppm 校准`** 按钮即可。
- **温湿度微调（`Temperature Offset` / `Humidity Offset`）**：固件已内置原厂 Goff-Gratch 水汽混合比等湿物理补偿以及冷启动（$\tau = 450\text{ s}$）与连续风扇（$\tau_{\text{fan}} = 180\text{ s}$）热平衡曲线；若因摆放位置贴墙偏高，可在通电满 30 分钟热稳定后微调温度/湿度偏移滑块。
- **颗粒物采样周期（`PM Interval` & `Adaptive PM`）**：默认每 `5 min` 唤醒激光风扇采样一次以延长激光头寿命并降低机身自发热；开启 `Adaptive PM 自适应加密采样` 后，一旦 PM2.5 超过告警阈值会自动加密为 1 分钟快采，空气恢复洁净后自动退回 5 分钟巡检。

---

## 5. 前面板 4 颗角灯、物理按键与 HA 自动化示例

### 5.1 4 种灯光模式与背面针孔操作
- **`自动告警`（默认）**：超过阈值常亮，超过 `1.5×` 阈值 1 Hz 闪烁，亮度跟随主亮度滑块（`LED Brightness 1–100%`）；
- **`夜间微光`**：所有亮起通道压至 `6%` 线性亮度（Gamma 1.8）且完全禁止闪烁，睡眠无光污染；
- **`全灭免打扰`**：熄灭全部 4 颗角灯（与总开关及米家「警示灯」开关双向同步）；
- **`手动控制`**：在 HA 独立打开或调整任意单颗角灯时自动切换至此模式（同样经过 Gamma 1.8 平滑曲线）。
- **背面针孔三类手势**：
  - **短按（`0.15~2s`）**：在 `自动告警 → 夜间微光 → 全灭免打扰` 间循环切换，同时触发一次即时 PM 采样；
  - **三击**：开启 3 分钟米家蓝牙配对 / 手机直连窗口（系统灯三闪确认）；
  - **长按 `10s+`**（待四角灯急闪后松手）：清除已固化 Wi-Fi 与本地偏好并恢复首次配网模式。

### 5.2 实用 Home Assistant 自动化示例

#### 示例 A：23:00 自动切夜间微光，07:30 恢复自动告警
```yaml
alias: 大金空气检测仪夜间切微光
mode: single
triggers:
  - trigger: time
    at: "23:00:00"
    id: night
  - trigger: time
    at: "07:30:00"
    id: day
actions:
  - choose:
      - conditions:
          - condition: trigger
            id: night
        sequence:
          - action: select.select_option
            target:
              entity_id: select.daikin_bry88ab151k_xxxxxx_led_mode
            data:
              option: "夜间微光"
      - conditions:
          - condition: trigger
            id: day
        sequence:
          - action: select.select_option
            target:
              entity_id: select.daikin_bry88ab151k_xxxxxx_led_mode
            data:
              option: "自动告警"
```

#### 示例 B：室内 CO₂ 连续 3 分钟超过 1200 ppm 推送提醒
```yaml
alias: 卧室 CO2 超标通风提醒
mode: single
triggers:
  - trigger: numeric_state
    entity_id: sensor.daikin_bry88ab151k_xxxxxx_co2
    above: 1200
    for:
      minutes: 3
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: "空气质量提醒"
      message: "当前室内 CO₂ 已达 {{ states('sensor.daikin_bry88ab151k_xxxxxx_co2') }} ppm，建议开窗或开启新风。"
```
