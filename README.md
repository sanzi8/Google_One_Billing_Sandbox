# Google One Billing Sandbox Lite (`Google_科研院_漏洞沙盒`)

纯本地离线运行的 **Google One / Google Play 历史 8 大经典结算机制全景复刻 & 三层后台代码运行态推演沙盒**（免验证公开版，零模拟器依赖、零网络请求、零扣款风险）。

100% local, offline interactive sandbox replaying 8 historical Google One / Google Play billing mechanisms with a 1:1 Play checkout UI simulator and a 3-layer inferred backend state inspector.

---

## 核心特性 / Features

- **1:1 真实收银台画面还原**：支持深色模拟器原色 / 浅色白底手机截图原色一键切换，极简幻灯片式操作（支持分步演进、自动连播与多结局分支实时切换）。
- **三层后台代码运行态解剖台**：每一步均实时展示推测的后台状态灯、关键内存变量与伪代码执行路径：
  1. **Play Acquire 结算网关层**：同步入场校验、锚点对齐、残值/按小时拆零计费、旧单 `SUPERSEDED` 标记
  2. **Google One 权益状态机层**：`items[0]` 首位判定、`max_expiry_ts` 水位线、`last_sku_ptr` 表层指针、`paymentState`
  3. **Async Reconciler 盘后异步风控层**：`GetOffers` 反查、多子项并发 `revoke` 乐观锁 CAS 丢包竞态、分拆行撤单
- **零门槛开箱即用**：无需 Frida、无需 ADB、无需 Root 模拟器；即使本机未安装 Python，也可直接双击启动并在浏览器打开 `core/sandbox.html`。
- **中英双语支持**：CLI 菜单按 `l` 随时切换简体中文 / English。

---

## 快速开始 / Quick Start

1. 从 [Releases](https://github.com/sanzi8/Google_One_Billing_Sandbox/releases) 下载最新 `Google_科研院_漏洞沙盒.zip`（或直接 `git clone` 本仓库）；
2. 解压后双击根目录 **`一键启动_漏洞沙盒.bat`** 或 **`Start_Sandbox.bat`**；
   - 若本机已安装 Python 3.9+，将进入中英双语交互菜单：
     - `[1]` 在默认浏览器打开离线可视化交互沙盒
     - `[2]` 命令行速览 8 大历史结算机制与成因摘要
     - `[3]` 杂七杂八交流地
     - `[l]` 切换中英文
   - 若本机未安装 Python，可直接输入 `1` 在浏览器中直接打开 `core/sandbox.html`。

---

## 覆盖的 8 大历史机制 / 8 Historical Mechanisms Covered

| 编号 | 机制名称 | 核心原理摘要 |
| --- | --- | --- |
| BUG 01 | 经典三步法 | 合单锁 30 天锚点 → `mode=3` 替换（首位遮蔽）→ 无 Token 剥离激活 |
| BUG 02 | 临期锚点 1 日卡 | 距每月锚点临期窗口用 `KEEP=6` 挂载，按比例拆零计费 |
| BUG 03 | 多项同车孤儿 | 8~12 项并发撤单触发乐观锁 CAS 冲突与表层指针错位 |
| BUG 04 | 折 1 天 + 多线塞单 | 旧单被 `SUPERSEDED` 销毁后三层回滚竞态导致多结局分化 |
| BUG 05 | 跳板双主线 & 拆行扣损 | 替身绕过静态校验，盘后账单按行分拆退大留小 |
| BUG 06 | 平行计数 & `paymentState` | 平行通道独立计数与 `paymentState=1` 穿透试用状态锁 |
| BUG 07 | 正价虚增残值折算 | `mode=5` 读取目录标价而非实付金额计算残值抵扣天数 |
| BUG 08 | 早期无反查直出单 | 早期缺少 `GetOffers` 反查直信出单，事后批处理清退与秒退上线 |

---

## 免责声明 / Disclaimer

本项目仅为**纯本地离线静态模拟与技术原理教学演示**，不包含任何联网请求、Hook 脚本或实操工具，仅供学习分布式计费系统状态机设计与并发风控演进原理使用。
