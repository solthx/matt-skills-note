# 030 - Prototype Ticket Solution（原型工单实战解答：Knock 技术探针与 5 个实战暗坑）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `030 Prototype Ticket Solution.mp4` |
| **视频时长** | `11:28` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/wayfinder`, `prototype`（`SKILL.md`）, `wizard`（model-invoked）, `scripts/prototype-knock-wizard.sh` |
| **前置 / 关联课次** | 上一课：[029 Prototype Ticket](./029-prototype-ticket-原型工单.md) ｜ 下一课：[031 Finish The Map](./031-finish-the-map-完成Wayfinder地图.md) |
| **一句话结论（TL;DR）** | 完整演示 `#21` Knock 技术探针从搭建到结案：用自然语言顺手唤起 `wizard` 建工作流、在 Knock 控制台迷路后交由 Agent 真调 API 做对比实验，一举证伪“Tenant 默认关闭”并倒逼出 **Cadence 用户同步写默认偏好** 的架构转向；随后在 `/prototype/knock` 做交互 QA 挖出 `seen ≠ read` 与 `batch/* 422` 陷阱，全程压在 `107k` Token（Smart Zone 内）将 5 条血泪暗坑与原型分支落盘回地图。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节非常扎实的 **Agile Spike（技术探针）真实排障实录**，但全片 `11:28` 中有近 3 分半（`02:02–05:25`）是 Matt 在 Knock 网页控制台里点击表单和找菜单的过程——如果你当下并不使用 Knock，全程盯屏看控制台点选会略显拖沓。
- **真正不可错过的是中间 4 分钟的高信号片段**：看 Agent 如何通过**真实 API 实验**证伪纸面假设（拆穿 Knock Tenant 默认偏好不生效、发现未 Commit 的 Workflow 导致 `categories: []`）、如何把架构优雅地转向 Cadence 侧写默认偏好，以及 Matt 在 `/prototype/knock` 里通过两轮肉眼交互 QA 连续纠偏，把“以为按钮坏了”转化成对 Knock `seen ≠ read` 语义与空数组 `422` 报错的深刻认知。主干看下方笔记，**按时间表跳看约 4 分钟精华片段**性价比最高。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:35` | `/wayfinder #21` 拉分支、抓 Knock 文档、建 `/prototype/knock` 并秒过 Check 1（`RS256` 签名 Token 实测 `200` vs `403`） | **可略看**：重点已记入无损总结；`00:42–01:09` 有关于 Wayfinder 省上下文的简短心得 |
| `01:35–02:02` | 一句自然语言触发 model-invoked `wizard` 生成 4 阶段工作流配置脚本 | **值得一看（27 秒）**：直观体会自然语言唤起内部工具 Skill 的丝滑感 |
| `02:02–05:25` | 跑向导 Stage 1–2 创建两个 Knock Workflow + Stage 3 在 `Preference center` 界面迷路 | **推荐跳过**：纯第三方 SaaS 控制台点击与找按钮，结论看笔记更省时 |
| `05:26–07:03` | **核心必看**：Agent 真调 API 抓出未提交 `categories: []`、证伪 Tenant Default、架构转向 Cadence 写用户默认偏好 + 容忍 `.catch(() => null)` 的原型代码哲学 | **全片含金量最高**：完美展现 Spike 为什么必须写实代码调真 API，纸面 Grill 绝不可能发现这些坑 |
| `07:35–09:38` | **核心必看**：在 `/prototype/knock` 实操交互 QA——两轮“以为按钮坏了”逼出 UI 反馈改进与 `seen ≠ read` / `422` 真相 | 直观感受高保真原型如何瞬间暴露理解偏差与 API 细微陷阱 |
| `09:38–11:28` | Check 4 完整 Opt-out → Opt-in 验通 + 在 `107k` Token 结案 `#21` 写回 5 条 Gotchas | **按需跳看 `10:21–11:28`**：看一份合格的 Prototype Resolution Comment 应该长什么样 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 11 分半技术探针课的全部硬核收获。

- **背景与要解决的问题**：接 `029`，在 `prototype/knock-spike` 分支上验证 `#21`（*Does Knock hold up against Cadence?*）的 4 条硬验收标准，决定是拍板采用 Knock 还是回退至 Courier。
- **核心观点与判断法则**：
  1. **Check 1（`RS256` 签名鉴权）零人工介入秒过**：Agent 建好抛弃路由 `/prototype/knock`（运行在 `localhost:5199/prototype/knock`），直接拿仅含公钥 + 服务端签发 `RS256` Token 实测 Knock API——用户 `2` 读自己 Feed 返回 `200`（带 `unseen_count`），跨权读用户 `5` 返回 `403`，无缝联动 DevUI 用户切换器。
  2. **自然语言按需召唤 `wizard`**：Checks 2–4 卡在 Knock 后台还没建 Workflow（触发报 `404 "workflow not found"`），Matt 不必手敲斜杠命令，只说一句 *"Could you create a wizard for me..."*，Agent 自主调用 `wizard` 生成 `scripts/prototype-knock-wizard.sh`（纯操作型 4 阶段，不写 `.env`），一步步引导建好 `discussion-reply`、`new-enrollment` 两个工作流并用临时用户自动验活后清理。
  3. **控制台迷路 → 交由 Agent 真调 API 做科学证伪**：Matt 在 Stage 3 找不到“环境默认偏好”入口（误入 `Preference center`，其实该页面只管托管偏好 UI，不管环境默认值）。Agent 接手用真实 API 排查后一连挖出三大真相：
     - **真相 A**：`new-enrollment` 的 category 改动未 Commit，线上实际是 `categories: []`，导致类别偏好完全匹配不到；
     - **真相 B（关键证伪）**：尝试用 `knock.tenants.set` 配 `cadence` Tenant 默认关闭再触发，**消息依然被送达了**——直接否决 Tenant 方案（*"I wouldn't rely on tenants"*）；
     - **真相 C（架构转向）**：改用**用户级偏好**写入 `enrollment -> in_app_feed: false` 后，Knock 直接不生成消息（完美阻断），Opt-in 翻 `true` 恢复送达。于是决策顺势转向：**由 Cadence 在 User Sync 时为每位讲师写入默认偏好**（唯一边界：未同步用户默认开启）。
  4. **原型代码刻意“跳过打磨”**：看到原型里写了 `.catch(() => null)` 吞错，Matt 强调这在正式 PR 评审中一定会被打回，但在 `prototype` 阶段是**受 Skill 明确鼓励的捷径**——不要在抛弃代码上浪费任何防御性工程精力。
  5. **两轮交互 QA 暴露两大隐蔽盲区**：① 点击 Reply 没反应？其实是通知发给了提问作者（如 Olivia Martinez），点击者屏幕没给反馈，且 Emma 的问题不在前 5 条——Agent 立刻把按钮改成 `Reply -> notify Olivia Martinez` 并补上 Toast/日志；② 点击 `Mark all seen` 列表没变暗？揭示 Knock 严格区分 **`seen`（打开列表清零 `unseen`）** 与 **`read`（逐条读完变暗并减 `unread`）**，且 `unseen === 0` 时再调 `batch/*` 传空 `message_ids` 会触发 Knock **`422` 报错**！
- **关键实战链路回放**：`/wayfinder #21`（建 `prototype/knock-spike`、过 Check 1）→ 自然语言唤起 `wizard` 建工作流 → Stage 3 迷路转交 Agent API 实测 → 抓出未 Commit category + 证伪 Tenant 默认偏好 → 架构转向 Cadence 用户同步写偏好 → `/prototype/knock` 两轮交互 QA（修盲区反馈 + 揭开 `seen ≠ read` 与 `422`）→ Marcus/Olivia/James 实测 Opt-out/Opt-in 闭环 → `107k` Token 收尾，把 5 条 Knock 暗坑与分支指针写回 `#21` 和 `#12`。
- **最容易漏掉的隐形细节**：
  - 结案时记录的第 5 条暗坑在生产中最容易造成数据灾难：**`users.setPreferences` 默认会整块覆盖（replace）用户的整份偏好集**，修改单个开关时**必须先读后合并（merge）再写回**！
  - 第 4 条框架暗坑：**Vite 不会把非 `VITE_` 前缀的 `.env` 变量注入 `process.env`**，所以服务端代码里要显式调用 `process.loadEnvFile(".env")`（或确保运行时加载机制一致）。

---

## 🧠 核心脉络与深度拆解

### 1. Wayfinder 原型起手与上下文效率红利（`00:00–01:58`）

- **自动认领与精准抓文档**：Claude Code 在 `prototype/knock-spike` 分支上安装 Knock Node SDK，精准抓取 3 篇官方文档（`/preferences/overview`、`28.2KB`；`/in-app-ui/security-and-authentication`、`15.2KB`；`/preferences/custom-preference-center`、`8.7KB`），耗时 `3m 30s`（仅 `66.6k` tokens / `7.0%`）即交付可运行的 `/prototype/knock` 并跑通 Check 1。
- **Matt 的省 Token 洞察（`00:42–01:09`）**：手搓 Grilling/Prototyping 时，工程师总得提心吊胆算计“什么时候该存状态、什么时候该 `/clear`”；而挂在 Wayfinder 地图下，每张票天然只拉自己需要的那一小块低分辨率上下文，决策写完立刻落盘回地图，单票完全压在 Smart Zone（最终结案仅 `107k` tokens）。
- **Model-Invoked `wizard` 的二次发威（`01:35–01:58`）**：由于 Checks 2–4 需要先在 Knock 控制台配 Workflow，Matt 用一句纯口语要求生成向导，Agent 耗时 `1m 11s`（`80.3k` tokens）产出 `scripts/prototype-knock-wizard.sh`，拆出 4 个纯动作阶段（不改 `.env`）：
  1. 建 `discussion-reply` 工作流（类别 `discussion`、`Cadence feed` 频道、Markdown 模板 `**{{ data.replierName }}** replied to your question in {{ data.lessonTitle }}`），Commit 到 Development 并用临时用户验活；
  2. 建 `new-enrollment` 工作流（类别 `enrollment`）；
  3. 去 `Platform -> Preferences` 配环境默认关闭 `enrollment` 的 `in_app_feed`；
  4. 端到端双流触发验证 + 自动清理临时 Knock 用户。

### 2. Stage 3 撞墙与“真 API 证伪”驱动的架构转向（`03:34–06:28`）

这是全课最能证明 **“Prototypemaxxing > Planmaxxing”** 的一段实战：

1. **第三方 UI 迷宫的真实摩擦（`03:34–04:51`）**：向导 Stage 3 指引去 `Platform -> Preferences`，但 Knock 后台把 `Preference center` 和 `Defaults` 拆成了左侧子菜单的两个独立 Tab，Matt 进了 `Preference center` 怎么点也找不到默认值开关。Matt 在此处顺口讨论了一个前沿权衡：**要不要让 Computer-Use Agent 去帮自己点第三方网页控制台？** 他持谨慎态度——给 Agent 开放可能产生真金白银扣费的外部云/SaaS 控制台操作权，风险远大于收益，因此“向导指引人工点 + Agent 走 API 验活”仍是更稳妥的分工。
2. **用实验代替猜测（`05:26–06:28`）**：Matt 放弃硬点 UI，直接把困惑贴给 Claude。Agent 没空口瞎猜，而是直接对 Knock API 做了三组对照实验（上下文仅涨到 `87.7k–91.0k` tokens）：

| 实验对象 | 实测结果 | 揭示的底层事实 |
| :--- | :--- | :--- |
| 检查刚建好的两个 Workflow 元数据 | `discussion-reply` 为 `["discussion"]`，但 `new-enrollment` 为 `[]` | **Workflow 的 Category 只有在 Commit 后才在运行时生效**；未提交的类别改完形同虚设 |
| 调 `knock.tenants.set` 设 `cadence` Tenant 默认关闭 `enrollment` 并带 `tenant: "cadence"` 触发 | Message 上确实挂了 Tenant，但**依然照常投递了** | 无论是套餐限制还是合并优先级问题，**Tenant 默认值机制在当前环境下不可靠，直接弃用** |
| 在单用户自己的 `default` Preference Set 写入 `enrollment -> in_app_feed: false` | Knock **根本不生成该消息**；改 `true` 后恢复投递 | **用户级默认偏好 100% 稳定可控**，且天然收归代码管理（免去每个环境手工在 Dashboard 抄一遍的运维坑） |

3. **顺水推舟的架构拍板**：Agent 给出两个选项——**选项 1（推荐）：由 Cadence 在同步用户到 Knock 时写入讲师的默认关闭偏好**（刚好衔接到地图中既有的 `User sync` 迷雾区）；选项 2：继续在后台盲找环境默认开关。Matt 当场拍板选项 1，并把 `cadence` 测试 Tenant 清理干净。

### 3. `/prototype/knock` 界面解剖与“允许偷懒”的原型纪律（`06:28–07:20`）

Agent 更新代码（`96.2k` tokens，耗时 `59s`）——用“讲师首次收到新注册通知时自动写入 `in_app_feed: false`”模拟未来的 User Sync——并通过类型检查。

- **刻意放低代码洁癖（`06:36–07:03`）**：看到代码里有 `.catch(() => null)` 这种静默吞异常的偷懒写法，Matt 特意点破：**如果你在审原型代码时忍不住去挑错误处理、抽象封装和单测，你就已经违背了原型纪律**。`prototype` Skill 明确要求跳过生产打磨，一切只为尽快拿到可交互验证结果。
- **典型 Behavior Prototype（行为探针）的 4 块自显状态面板（`07:03–07:20`）**：
  - 顶部警示条：`PROTOTYPE: Knock spike (#21). Throwaway. Switch users in the DevUI panel; the feed below re-authenticates as them.`
  - **区块 1（Signed user token）**：直接明文打印当前切换身份（如 `Liam Thompson (student), Knock user id 8`, `token sub = 8`）、越权攻击测试按钮（`Try another user's feed with my token (should fail)`）与前端读偏好按钮；
  - **区块 2（Trigger Discussion Reply）**：5 个回复触发按钮；
  - **区块 3（Headless feed，3 秒轮询）**：直接展示 `unread · unseen · total` 三个数字、`Mark all seen` 按钮，以及每条消息的 `seen`/`read` 状态和手动切换按钮；
  - **区块 4（Trigger new Enrollment）**：5 个注册触发按钮 + `opt-in-enrollment (me)` / `opt-out-enrollment (me)` / `reset-preferences (me)` + **完整 `my server-side preferences` JSON 实时打印**。

### 4. 两轮真实交互 QA：如何从“按钮坏了”挖出底层语义（`07:20–10:21`）

- **QA 回合 1（Check 2 反馈缺失）**：Matt 切到 `Sarah Chen`（`id 2`）狂点 5 个 Reply 按钮，再切去 `Emma Wilson`（`id 5`）却看到空列表，误以为按钮全坏了。Agent 一查定位双因：Emma 的问题太老没进最新 5 条，而且通知其实都成功发给了对应的提问者（如 `Olivia Martinez`, `id 7`），只是点击者视角零提示。修复立竿见影：把按钮文案改成显式带接收人的 **`Reply -> notify Olivia Martinez`** / **`Enroll -> notify Marcus Johnson`**，并追加 Toast 与事件日志。
- **QA 回合 2（Check 3 挖出 `seen ≠ read` 与 `422`）**：Matt 切到 `Olivia Martinez`（`unread 3 · unseen 3 · total 3`）点 `Mark all seen`，发现列表项没变灰、`read X` 没变，以为功能失效。Agent 查日志给出极有价值的接口语义澄清：
  - Knock 将 **`seen`（用户点开了铃铛/看到了列表，清 `unseen_count`）** 与 **`read`（用户已阅读单条，减 `unread_count` 并置灰）** 拆成两个正交状态；
  - 当 `unseen === 0` 时若再次点击触发 `batch/*` 传入空 `message_ids`，Knock 服务端会直接返回 **`422` 校验失败**！
  - Agent 立刻把按钮文案升级为 **`Mark all seen (N unseen; seen ≠ read)`** 并在 `unseen === 0` 时禁用按钮——**让原型 UI 自己把领域语义讲清楚**。
- **Check 4 完整闭环（`08:53–10:21`）**：切到讲师 `Marcus Johnson`（`id 3`），亲眼看到 JSON 里 `in_app_feed: false` → 切 Olivia 触发注册，Marcus 果然零新消息 → 切 Marcus 点 `opt-in-enrollment (me)` 翻成 `true` → 切 `James Park`（`id 6`）触发注册，切回 Marcus 立刻弹出第 3 条未读通知（`unread 3 · unseen 3 · total 3`），四项 Check 全绿！

### 5. `107k` Token 优雅结案：把 5 条生产级暗坑写进地图（`10:21–11:28`）

Matt 满意收口，要求保存全部学习收获回地图。Agent 关闭 `#21`（自动解除 `#20` 与 `#19` 的相关依赖），保留 `prototype/knock-spike` 分支，并在 `#21` 评论区沉淀了一份可直接喂给下游实施 Agent 的**黄金排雷清单**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中三段高杠杆 Steering Prompts

**① 遇到 SaaS 后台前置配置，顺手用自然语言唤起 `wizard`（`01:40`）：**
```text
Could you create a wizard for me to set up the thing I need for checks two to four?
```

**② 在第三方控制台卡壳时，果断停下人工盲点、交由 Agent 查 API 破局（`04:21`）：**
```text
I reached this stage and couldn't manage to operate the Knock UI. Can you assist me, or maybe even do it programmatically?
```

**③ QA 达标后及时在 Smart Zone 内结案归档（`10:22`，此时 `107k` tokens）：**
```text
Okay, I'm pretty happy with this prototype. I think we've done enough QA on it. Let's save our learnings back to the map.
```

### 2. Issue `#21` 结案评论中的 5 条生产级暗坑（完整原文还原）

```markdown
### Check 4 Verdict
Pass, with a caveat. If a user's own preferences turn the `enrollment` category's in-app feed off, Knock creates no message at all. Opting in turns it back on and delivery resumes.

### Where "off by default" lives
1. Environment default preference set: dashboard-only (no API, per-environment, workflow commits don't carry it; rows in "preference center" only control the preference UI, not defaults).
2. Tenant default (`knock.tenants.set` with `settings.preference_set`): Didn't work (`tenant: "cadence"` still delivered with default off). Don't rely on it.
3. What works: Cadence writes the default into each user's own `default` preference set (`enrollment -> in_app_feed: false`; opt-in sets `true`). Downside: unsynced users default to `on`.

### Gotchas for later tickets
1. A workflow's category only exists at runtime once the workflow is committed. Our first `new-enrollment` runs had `categories: []`, so the category preference had nothing to match.
2. Triggering a workflow that isn't committed returns a `404` (`"workflow not found"`).
3. Seen isn't read: marking items seen (the feed was opened) doesn't change `unread_count`. Calling `batch/*` with an empty `message_ids` returns a `422`.
4. Vite doesn't put non-`VITE_` `.env` values on `process.env`, so the prototype calls `process.loadEnvFile(".env")`.
5. `users.setPreferences` replaces the whole preference set by default. Merge with the existing set when changing one key.

Assets: branch `prototype/knock-spike`, route `/prototype/knock` (`app/routes/prototype.knock.tsx`).
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `skills/engineering/prototype/SKILL.md`、`LOGIC.md`、`UI.md` 与 `skills/engineering/wizard/SKILL.md`：

- **高度一致的执行纪律**：
  - 完美践行 `prototype/SKILL.md` 第 1、4、5、6 条：顶部显式 `PROTOTYPE` 抛弃标识、允许 `.catch(() => null)` 跳过打磨、每一步把完整 `token sub` 与 `my server-side preferences` JSON 直接渲染在屏幕上（**Surface the state**）、最后留在 `prototype/knock-spike` 分支作为 Primary Source 并在 Issue 留指针。
  - 完美体现 `wizard/SKILL.md` 的 *some stages are pure actions*（并非每个 Wizard 都必须写 `.env`，纯配置第三方控制台 + 跑自动化验活脚本同样适用）。
- **值得注意的实战边界差异（官方 Skill 尚未覆盖的第三形态）**：
  - 最新官方 `prototype/SKILL.md` 只有两分支：`LOGIC.md`（单文件纯内存 HTML 状态机）与 `UI.md`（多布局视觉变体对比）；而本课 `#21` 实质上是**“第三方 API 集成探针（Integration Spike）”**——既不能用纯内存 HTML（必须走后端真实签名与 Knock SDK），也不在乎 UI 美丑（只建了一个单变体测试台 `/prototype/knock`）。这说明在实战中，把 `SKILL.md` 的 6 条通用原则灵活套用到集成 Spike 上完全奏效，不必机械套用单文件 HTML 或 3 个 UI 变体。
  - 同时，Stage 3 踩坑也反向印证了 `wizard/SKILL.md` Step 2 的那句铁律：*"Where you don't actually know the current UI or the exact command, say so and ask the user or check the docs: never invent steps that may not exist."*——向导里只要有一步 UI 路径没核实，人类就会在 SaaS 控制台里浪费 2 分钟。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Surface the State（状态显性化）** | `prototype` Skill 核心原则之一：在每次操作或状态变更后，将关键内部状态（如 Token `sub`、服务端偏好 JSON、`unseen`/`unread` 计数）直接打印在界面上，让测试者肉眼验证内部变化。 | 隐藏在 Console 或靠猜 |
| **Seen vs Read（已看 vs 已读）** | Knock（及现代通知系统）的正交双状态：`seen` 表示用户打开了通知列表（清零铃铛红点 `unseen_count`）；`read` 表示用户阅读或操作了某一条通知（减 `unread_count` 并弱化样式）。 | 把 `seen` 和 `read` 混为一谈 |
| **Preference Set Replacement（偏好集整块覆盖陷阱）** | Knock `users.setPreferences` 的默认语义是整体替换而非局部 Patch；修改单个类别开关时必须先读出再合并写回，否则会静默擦除用户的其他偏好。 | 误以为是局部 `PATCH` |
| **User Sync（用户同步）** | Cadence 将本地用户（及后续头像、讲师默认关闭的 `enrollment` 偏好等）同步至第三方通知供应商（Knock）的机制，归属地图中的待细化迷雾区。 | 每次发通知时临时凑数据 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **真 API 探针的价值在于“证伪文档幻觉”**：纸面看 Knock 文档以为“配个环境默认值或 Tenant 默认值就行”，但真代码 5 分钟就证伪了 Tenant 默认值，还提前抓出了 `categories: []`、`users.setPreferences` 整块覆盖、空 `message_ids` 报 `422` 与 Vite 环境变量 5 颗大雷——每一颗放到正式编码阶段都够折腾半天。
2. **原型里的“按钮不好用”往往藏着真实的领域/API 语义**：不要随手略过 QA 里的任何一丝违和感；把 `Mark all seen` 改名为 `Mark all seen (N unseen; seen ≠ read)` 这种小反馈，能瞬间把人机认知对齐。
3. **审原型代码要学会“闭上一只眼”**：对 `.catch(() => null)`、缺少单测和硬编码列表视而不见，把精力 100% 聚焦在“这 4 个 Check 到底过没过、边界暗坑挖干净没有”。
4. **给第三方 SaaS 控制台保留人工防线**：在缺乏细粒度只读/沙箱权限之前，与其冒险放 Computer-Use Agent 去点可能扣费的外部后台，不如用 `wizard` 导引人类点击 + Agent 走 API 实测验活。

### 可直接复用的操作清单
- [ ] 做第三方 SDK / API 集成 Spike 时，在抛弃路由页面上强制放三类诊断组件：① 当前鉴权上下文（Token `sub` / 越权负测试按钮）；② 显式标注接收者的触发按钮 + Toast 回执；③ 服务端真实状态 JSON 面板。
- [ ] 在 SaaS 后台界面找配置卡壳超过 2 分钟时，立刻停止盲点，把卡点贴给 Agent 让它直接**写一段临时脚本调真 API 做对照实验**（验证可行性与备选方案）。
- [ ] 关闭原型工单时，强制要求 Agent 在 Resolution Comment 里列出一个 **`Gotchas for later tickets`** 小节，逐条记录运行时发现的 API 怪癖、框架环境变量坑与覆盖/合并语义。

```text
# 结束技术探针原型、沉淀排雷清单回地图的标准收尾 Prompt
我对这个原型的交互 QA 已经满意了。请把本次验证结论写回工单并更新 Wayfinder 地图：
1. 逐条给出每项 Check 的 Pass / Pass with caveat / Fail 结论；
2. 把所有实验证伪的方案（为什么不能用）与最终可行方案写清楚；
3. 单独列一个 `Gotchas for later tickets` 清单，汇总本次踩到的所有 API 行为怪癖、权限/覆盖语义与框架环境变量坑；
4. 把原型保留在当前 `prototype/<slug>` 分支并附上分支名与路由路径指针，不要合并进 `main`。
```

---

## 🔍 批判性思考 & 时效性提醒

- **关于 Knock “Defaults” 标签页的有趣乌龙**：细看 `030` 画面 `03:45` 会发现，Knock 控制台左侧 `Preferences` 菜单下其实有一个 `Defaults` 标签页就在 `Preference center` 旁边，但 Matt 和 Agent 都没点进去确认。不过这个“阴差阳错”反而导出了**工程上更优的架构**——把“讲师默认关闭注册通知”收归 Cadence 代码在 User Sync 时统一写入，彻底消灭了“开发/预发/生产环境每个 Knock 后台都要人工点一遍且无法进 Git 版本控制”的配置漂移风险！当然，代价是“从未同步过的用户会回退到默认开启”，这就倒逼后续 User Sync 必须在注册/登录或迁移时做全量兜底。
- **Computer-Use Agent vs `wizard` + API 的安全边界**：随着 2026–2027 年浏览器操控类 Agent 日趋成熟，很多工程师会想直接让 Agent 接管浏览器去配 AWS/Stripe/Knock。Matt 在 `04:29` 提出的安全直觉依然极其清醒——**凡是涉及绑卡、计费套餐、生产凭证与不可逆权限开关的外部控制台，人工最后点击 + 本地隔离脚本 + Agent 走受限 API 验活**，仍然是性价比与安全系数最高的工程组合。
- **何时该果断触发备选方案（Fallback）？**：`#21` 原本写了“任一 Check 失败就退回 Courier”，但 Check 4 拿到的是 **Pass with a caveat**（通过但换了实现机制：从环境默认改成用户级同步写入）。实战中要警惕两种极端：既不要死抠字面一有摩擦就推翻重选，也不要为了沉没成本强行把致命缺口包装成“小 caveat”——判断标尺很简单：**这个变通方案有没有破坏核心安全/成本/可维护性约束？** 本例不仅没破坏，反而让配置可代码化、可测试，是值得接受的 Pass with a caveat。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/prototype/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/SKILL.md)
- [mattpocock/skills — `skills/engineering/wizard/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/SKILL.md)
- [mattpocock/skills — `docs/engineering/prototype.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md)
- 上一课：[029 - Prototype Ticket（原型工单）](./029-prototype-ticket-原型工单.md)
- 下一课：[031 - Finish The Map（完成 Wayfinder 地图）](./031-finish-the-map-完成Wayfinder地图.md)
