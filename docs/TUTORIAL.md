# 大金 BRY88AB151K 接入、校准、蓝牙代理与自动化实战教程 / Tutorials

无线刷机并连入 Wi-Fi 后，本文档带你完成 **Home Assistant / UniHome 接入**、**分布式小米蓝牙 Mesh `0x2A` 网关配置**、**CO₂ / 温湿度 / PM2.5 / TVOC / 甲醛校准调优** 以及 **4 颗前面板角灯与物理按键自动化**。安装步骤见 [安装手册](INSTALL.md)，排查疑难见 [常见问题](FAQ.md)。

---

## 目录

1. [接入 Home Assistant 与 UniHome（四色空气光谱面板）](#1-接入-home-assistant-与-unihome四色空气光谱面板)
2. [变身全屋小米 BLE Mesh 网关（Active 蓝牙代理 + `0x2A ADV-TX`）](#2-变身全屋小米-ble-mesh-网关active-蓝牙代理--0x2a-adv-tx)
3. [全传感器精校与调优实战（CO₂ / 颗粒物 / 温湿度 / TVOC / 甲醛）](#3-全传感器精校与调优实战co₂--颗粒物--温湿度--tvoc--甲醛)
4. [前面板 4 颗角灯、物理按键与 HA 自动化示例](#4-前面板-4-颗角灯物理按键与-ha-自动化示例)

---

## 1. 接入 Home Assistant 与 UniHome（四色空气光谱面板）

设备固化 Wi-Fi 上线后，会通过 mDNS 自动广播名为 **`daikin-bry88ab151k-<MAC末6位>`**（节点型号 `DAIKIN.BRY88AB151K`）：

### 方式一：搭配 [UniHome](https://github.com/elvin-li/unihome)（强烈推荐）
1. 进入 **UniHome 面板 → 多生态 → ESPHome**（若 HA 添加了官方发现也会同步识别）。
2. 接入后在 UniHome 设备页将自动渲染 **大金空气质量专属可视化卡片**：
   - 包含 4 区间健康光谱条（CO₂ / PM2.5 / TVOC / AQI）、多单位 TVOC 换算（`ppb` / `µg/m³` / `mg/m³`）、CO₂ 180s 预热倒计时徽章，以及前面板 4 颗 LED / PM 采样开关快捷控制。

### 方式二：接入 Home Assistant 原生 ESPHome 集成
1. 打开 Home Assistant **设置 → 设备与服务**，在「已发现」卡片中点击配置 **`daikin-bry88ab151k-xxxxxx`**。
2. 提交后即可看到全部空气传感器、4 颗独立调光灯（`light`）、配置实体（`select` / `number` / `switch`）及 `Active Bluetooth Proxy`。

---

## 2. 变身全屋小米 BLE Mesh 网关（Active 蓝牙代理 + `0x2A ADV-TX`）

大金检测仪内置 **ESP32-WROOM** 与常电 USB 电源，刷入本固件后本身就是一台满血增强型 ESPHome 蓝牙代理：
- 原生开启 **Active Bluetooth Proxy**：可为 Home Assistant BTHome、Xiaomi BLE、SwitchBot 等全部蓝牙集成提供被动扫描与 GATT 连接代理；
- 原生内置 **[esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)** 的 `xiaomi_mesh_adv` 组件，暴露 **`send_mesh_pdu(pdu_hex)`** 原生 API 服务：
  - **搭配 [UniHome](https://github.com/elvin-li/unihome)** 或 **[esphome-xiaomi-mesh](https://github.com/elvin-li/esphome-xiaomi-mesh)** 时，会自动被识别并点亮绿色 **`0x2A ADV-TX`** 标记；
  - 即使全屋只有单火墙壁开关（无 `0x1828` 常电节点），也能直接用这台检测仪毫秒级直发 `0x2A` 广播控全屋开关；
  - 在不同房间（客厅 / 主卧 / 书房）各放一台，还可参与多代理 RSSI 信号定位，自动将新接入的蓝牙/Mesh 设备分配到对应房间！

> **重要避坑**：将检测仪接入 HA 官方 ESPHome 集成（或 UniHome ESPHome 管理）后，**切勿**再到 `esphome-xiaomi-mesh` 的手动直连 `:6053` 代理池里重复填一次它的 IP，否则会触发广播订阅槽位冲突。

---

## 3. 全传感器精校与调优实战（CO₂ / 颗粒物 / 温湿度 / TVOC / 甲醛）

### 3.1 二氧化碳（`CM1106` NDIR 真红外）
- **开机 180 秒物理预热（热重启秒出数）**：冷上电前 3 分钟固件自动屏蔽不稳定读数，属正常现象；`v3.4.0` 起软件/OTA 热重启自动识别并跳过 180 秒等待，升级后数秒即可恢复出数。
- **是否开启 `CO2 ABC 自动基线校准` 开关**：
  - **经常开窗通风的客厅 / 书房**：建议**开启**（`CM1106` 会以连续几天内的最低浓度作为 `400 ppm` 洁净空气基线自动校正漂移）。
  - **长年密闭或极少开窗的卧室 / 地下室**：建议**关闭**，以免连续多天无人降不到 `400 ppm` 导致基线越校越偏低。
- **手动精确校准（`v3.3.0+` 支持 `400–1500 ppm` 任意参考值）**：
  1. 若放在室外通风处（洁净空气），保持 **`CO2 Calib Ref 校准参考值`** 为 `400 ppm` 通风 15 分钟以上；若有另一台高精度参考仪对比（如对比仪读数为 `620 ppm`），可直接把参考值设为 `620`；
  2. 按下校准按钮实体，固件会写入参考值并严格校验 `16 01 03 E6` 校准回执。

### 3.2 颗粒物（内置 `PM2005` / `PM2105` + `HJ 633-2012 AQI`）
- **自动区分型号**：不同生产批次主机内置 `PM2005` 或 `PM2105`。开机后固件会读取 22/23 字节帧并自动识别——`PM2005` 自动隐藏无效的 `PM1.0` 保留位；`PM2105` 完整输出 `PM1.0 / PM2.5 / PM10`。
- **间歇省电 & 超标快采**：默认每 **5 分钟** 唤醒风扇采一次（延长激光头寿命与降低功耗，占空比约 12%），当检测到超标时自动切为 **1 分钟快采**。也可在 HA 里手动调整 `PM Module` 模式或 `PM Interval`。
- **联动温补**：`v3.3.1` 修复了未接 PM 模块或切换 `停用并隐藏` 且 `PM Interval = 0` 时的 `-0.8 °C` 连续风扇温补误减，切换模式时即时重算温湿度补偿。

### 3.3 温湿度（`HDC1080`）与冷启动热平衡
- 固件移植了大金原厂 **Goff-Gratch 饱和水汽压 + 水汽混合比等湿物理补偿方程**，并在 `ESP_RST_POWERON` 冷上电阶段叠加 **$\tau = 450\text{ s}$ 热平衡曲线**；`v3.4.0` 进一步在持续/间歇风扇切换时引入 **$\tau_{\text{fan}} = 180\text{ s}$ 平滑气流温补过渡**（并支持 49.7 天 `millis()` 无缝跨零）。
- 刚插电前 15 分钟温湿度会随机身达到热稳态缓慢微调，属于物理热平衡过程；如需微调个体差异，请在稳定工作 30 分钟后再调节温度/湿度偏移滑块。

### 3.4 TVOC（`SGP30`）与可选甲醛扩展（`ZE08-CH2O` / `BRY88HA111`）
- **`SGP30` TVOC**：由实时绝对湿度补偿 + 基线定期保存 + 60s 滑动平均每 15s 输出一次。全新或长期断电后首次通电，基线建立约需 12 小时才会趋于平稳。
- **扩展甲醛模块**：机身右后侧滑盖下方预留了一个 USB-A 接口（接 `GPIO5` / `GPIO18` 串口）。
  - 未插入官方扩展模块时，固件开机自动隐藏甲醛实体并调用 `disable_loop()` 实现 **零后台轮询开销**；
  - 插入原厂 `BRY88HA111` 或兼容 `ZE08-CH2O` 模块后**重新上电**，甲醛读数实体即自动出现。

---

## 4. 前面板 4 颗角灯、物理按键与 HA 自动化示例

### 4.1 4 种灯光模式与背面针孔操作
- **`自动告警`（默认）**：超过阈值常亮，超过 `1.5×` 阈值 1 Hz 闪烁，亮度跟随主亮度滑块（`LED Brightness 1–100%`）；
- **`夜间微光`**：所有亮起通道压至 `6%` 线性亮度（Gamma 1.8）且完全禁止闪烁，睡眠无光污染；
- **`全灭免打扰`**：熄灭全部 4 颗角灯（与总开关双向同步）；
- **`手动控制`**：在 HA 独立打开或调整任意单颗角灯时自动切换至此模式。
- **背面针孔短按（`0.15~2s`）**：在 `自动告警 → 夜间微光 → 全灭免打扰` 间循环切换，同时触发一次即时 PM 采样；**长按 `10s+`**（待四角灯急闪后松手）清除已固化 Wi-Fi 并恢复首次配网模式。

### 4.2 实用 Home Assistant 自动化示例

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
