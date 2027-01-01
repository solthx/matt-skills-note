# 029 - Prototype Ticket（原型工单：用隔离分支验证高风险技术选型）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `029 Prototype Ticket.mp4` |
| **视频时长** | `01:49` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/wayfinder`, `prototype`（`SKILL.md` / `LOGIC.md` / `UI.md`） |
| **前置 / 关联课次** | 上一课：[028 Task Ticket Solution](./028-task-ticket-solution-任务型工单实战解答.md) ｜ 下一课：[030 Prototype Ticket Solution](./030-prototype-ticket-solution-原型工单实战解答.md) |
| **一句话结论（TL;DR）** | 1 分 49 秒的作业布置与设计哲学导览短片：拆解 Wayfinder 原型工单 `#21`（验证 Knock 的 4 条硬验收标准与 Courier 兜底条款），确立原型会话“允许高 Token 消耗、直到决策全部落地才结案”的完成定义，并解释为何原型必须与调研文档一样活在脱离 `main` 的独立分支——既当下游实施的 Primary Source，又不让草稿代码冒充生产代码。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一段不到 2 分钟的**纯任务布置与核心原则交代短片**，没有任何现场 Coding 或人机拉扯过程；所有干货（Issue `#21` 的 4 项验证门槛、原型工单的 Definition of Done、以及脱离 `main` 的分支隔离模型）已 100% 完整还原在下方笔记中。
- 强烈建议**直接跳过原视频**，把时间留给下一课 [030 Prototype Ticket Solution](./030-prototype-ticket-solution-原型工单实战解答.md) 的 11 分钟真实排障与交互式 QA 实战。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:34` | 回顾 `#12` 地图状态（`5 / 9` 已关闭）与上一张 `#17` 凭证配置收尾 | **可跳过**：上方元信息与下文已完整列出地图目的地与约束 |
| `00:34–01:02` | 朗读 `#21` 的 4 条 Knock 验证门槛、解释原型的高 Token 迭代哲学并输入 `/wayfinder` 启动 | **可跳过**：验收原文与命令已在下方逐字保留 |
| `01:03–01:49` | 对比 `#13` 调研分支与原型隔离分支机制 | **可跳过**：分支隔离逻辑仅一句话，且 `mattpocock/skills` 最新文档阐述得比视频更透彻 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走这 1 分 49 秒视频的全部核心信息量。

- **背景与要解决的问题**：接上一课 `028` 刚完成 `#17`（注册 Knock 并配好 `.env` 开发密钥与 `KNOCK_FEED_CHANNEL_ID`），Wayfinder 地图 `#12` 已关闭 `5 / 9` 子工单。现在轮到执行 `wayfinder:prototype` 工单 **`#21`（`Does Knock hold up against Cadence?`）**，拿真实代码去压测暂定供应商 Knock 到底行不行，不行就立刻退回备选方案 **Courier**。
- **核心观点与判断法则**：
  1. **原型工单的本质是“用高保真换高质量人类反馈”**：文字讨论看不清的坑，拉起可交互原型就能一眼看穿；原型会话**天生就是 Token 消耗大户**，要做好在交互式 QA 中不断喊 *"no, don't like this, give me that instead"*（类似高强度 Vibe Coding）的心理准备。
  2. **结案门槛（Definition of Done）不是“原型跑起来了”**：绝对不要在 Agent 刚搭完第一版原型时就关闭工单；**必须等你对行为和设计的全部决策都改回原型、亲眼验到满意为止**，再把结论写回地图并关票。
  3. **四条可证伪的硬验收标准（#21）**：① 服务端签发 `RS256` 用户 Token 且随 DevUI 切换器实时切换 Feed；② Node SDK 真实触发一条目录内 Notification（如 Discussion Reply → 提问者）并送达；③ Headless Feed API 完整覆盖列表、未读数与标记已读/已看；④ `category × channel` 偏好能表达“默认关闭、手动 Opt-in”（如新 Enrollment → 讲师）。**任一项失败则重开选型、回退 Courier**，且本票只验供应商适配度、不管 Feed 视觉外观（那是 `#19` 的事）。
  4. **脱离 `main` 的分支隔离模型（与 Research 同构）**：正如调研工单 `#13` 只把结论摘要留在 Issue 评论里、完整报告存在 `research/notification-vendors` 分支的 `docs/research/notification-vendors.md` 中，原型代码同样活在脱离 `main` 的独立分支（如 `prototype/knock-spike`）上——既可供后续实施 Agent 随时查阅一手参考代码，又避免把无测试、跳校验的草稿代码混进 `main` 误导后续会话。
- **关键启动链路**：`确认 .env 就绪（#17 结案）` → `Claude Code 执行 /clear` → `/wayfinder https://github.com/ai-hero-dev/cohort-005-project/issues/21`。
- **最容易漏掉的隐形细节**：原型分支**绝不合并进 `main`，但也不删除**——它在 Wayfinder 体系里扮演“一手证据源（Primary Source）”角色，下游执行 `/to-spec` 或 `/implement` 时，Agent 可以通过 Issue 里的 Context Pointer 切去读原型分支上的真实调用细节，而不是仅靠一段容易失真的文字总结凭空猜 API。

---

## 🧠 核心脉络与深度拆解

### 1. 地图 `#12` 当前基线与边界重申（`00:00–00:34`）

视频开篇展示了父级地图 **`ai-hero-dev/cohort-005-project#12`**（`Wayfinder: In-app notifications for Cadence`，当前 `5 / 9` 子工单已关闭）的完整约束基线：

- **Destination**：产出 Cadence 生产级 Notifications 的 PRD Spec，通过**单一托管第三方供应商**交付，覆盖供应商选型、四大角色通知目录、各通知的投递渠道（Notification Feed + Web Push 和/或 Email）、用户偏好设置，以及 Notification Feed 在应用内的视觉与交互行为。
- **关键地图 `Notes` 约束**：
  - 严格遵守 `GLOSSARY.md`（`Notification`、`Notification Feed`；四大接收角色：`Student`、`Instructor`、`Platform Admin`、`Team Admin`）。
  - 生产级安全：面向供应商的真实单用户鉴权（如 Signed User Tokens），同时必须无缝兼容本地 DevUI 用户的实时切换。
  - 只用托管供应商（严禁自建）、须有开发可用的免费档、**必须使用 Headless Feed API 自绘 UI**（不依赖供应商现成 React 组件）。
  - **最小化注册原则**：选定一家靠谱供应商直接做原型验证，不做多家供应商大乱斗（no bake-off）。
  - `"push"` 仅指浏览器 Web Push（无原生移动 App）；Grilling 工单默认组合调用 `grilling` + `domain-modeling`。

### 2. 原型工单 `#21` 的精确边界与四项验收（`00:34–00:56`）

这是典型的**“带着可证伪断言上场”的 Spike 原型票**：
- **前置已解阻**：`#17`（*Sign up for the notification vendor and provision dev keys*）已在上一会话（`54.0k` tokens / `5.0%`）收尾，`.env` 已含 `KNOCK_FEED_CHANNEL_ID` 等全部开发凭据。
- **严格切分关注点**：`#21` 明确申明 *"This is about vendor fit, not the Feed's look; that belongs to What does the Notification Feed look like in Cadence?"*——把**技术可行性验证（`#21`）**和**交互视觉设计（`#19`）**拆成两张独立的 `wayfinder:prototype` 工单，防止单次原型发散成“大杂烩功能开发”。

### 3. Matt 的原型工单操作心法（`00:17–01:02`）

1. **为什么愿意为原型烧 Token**：在 [019 The Limits Of One Session](./019-the-limits-of-one-session-单次会话的上下文极限.md) 的保真度光谱中，`Prototyping` 比纸面 `Discussion` 高出三个台阶。看到真实运行的系统后，工程师给出的人类反馈质量会暴涨；因此 Matt 明确预期原型阶段会通过高频交互式 QA（类似 Vibe Coding）消耗大量 Token，这是用廉价探索成本换取下游生产实现的零返工。
2. **严守结案时机**：**构建完成 ≠ 工单完成**。第一版原型只是对话的起点，必须在你把所有发现、否决和拍板都实际体现到原型行为之后，才允许关票并把结论写回地图。

### 4. 与 Research 同构的分支隔离模式（`01:03–01:49`）

Matt 专门切回已关闭的调研票 `#13`（`Which hosted notification vendor fits Cadence?`，标签 `wayfinder:research`）做对照：

| 维度 | `wayfinder:research`（如 `#13`） | `wayfinder:prototype`（如 `#21`） |
| :--- | :--- | :--- |
| **Issue 评论存什么** | 精炼的最终结论摘要 + 指向分支文件的链接 | 验收结果（Pass/Fail + 踩坑备忘）+ 指向原型分支的链接 |
| **重资产放哪里** | 独立分支 `research/notification-vendors` 下的 `docs/research/notification-vendors.md` | 独立抛弃分支 `prototype/knock-spike` 下的原型路由与代码 |
| **是否合并回 `main`** | **永不合并**（无 PR） | **永不合并**（无 PR） |
| **核心设计意图** | 保持 `main` 目录干净，同时让后续会话可按需“变焦”查阅一手调研详情 | 让下游实施 Agent 可随时探查真实可运行的参考代码，同时**绝不让无测试草稿冒充生产代码污染 `main`** |

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实示例：Issue `#21` 原文与启动命令

**GitHub Issue `#21`（`wayfinder:prototype`，父级 `#12`）完整验收标准**：
```markdown
Does Knock hold up against Cadence? Knock is our provisional vendor (see Pick the notification vendor). Spike it against the real app, and confirm it only if all four checks pass:

1. **Signed user tokens**: our server signs an RS256 user token for whichever user the DevUI switcher selects, and the feed authenticates with it. Switching users switches the feed.
2. **Triggering**: the Node SDK triggers one real catalogue Notification (e.g. Discussion Reply → question author), and it shows up in that user's feed.
3. **Headless feed API**: it covers listing items, the unread count, and marking items read/seen.
4. **Preferences**: category × channel preferences can express an entry that is off by default and opt-in (new Enrollment → Instructor).

If any check fails, reopen the vendor choice and fall back to **Courier**. This is about vendor fit, not the Feed's look; that belongs to What does the Notification Feed look like in Cadence?.
```

**启动命令（Claude Code `v2.1.294` · Opus 5.5 · `auto mode on`）**：
```text
/clear
/wayfinder https://github.com/ai-hero-dev/cohort-005-project/issues/21
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版的 `skills/engineering/prototype/SKILL.md` 与 `docs/engineering/prototype.md`：

- **高度一致的核心设计**：
  - **问题决定形态（The question decides the shape）**：官方 `SKILL.md` 开篇即定义 *"A prototype is throwaway code that answers a question"*，并列出 6 条铁律：① 第一天就标明抛弃属性、② 一键启动、③ 默认无持久化、④ 跳过打磨（无测试/最小错误处理/无抽象）、⑤ 每次操作后显式展示完整状态、⑥ 结束后把结论写进永久位置，并把原型代码留在独立 `prototype/<name>` 分支上作为 **Primary Source**。
  - **为什么不再删除原型代码**：`docs/engineering/prototype.md` 专门解答了 *"Wait, isn't the prototype supposed to be deleted?"*——早期版本的确是“用完即删”，但实践发现**纯文字总结会丢失原型最核心的说服力与 API 细节**，下游接手会话的 Agent 缺少可运行参照物；因此新版演进为 **“不删也不合，留分支 + 留 Context Pointer”**。
- **官方最新源码补充的重要分化（课程本节尚未展开，将在 `030`/`032` 分别体现）**：
  - `prototype/SKILL.md` 将原型严格分为两大分支：
    1. **逻辑/状态机原型（`LOGIC.md`）**：回答 *"Does this logic / state model feel right?"* —— 最新版已从早期的终端脚本演进为**单文件可分享 HTML（零构建、零服务器、双击即开、含业务语言状态面板 + 自由操作按钮 + 分标签 Guided Walkthroughs）**，底层是与 DOM 彻底解耦的纯逻辑模块，验证完可直接提炼进生产代码。
    2. **界面原型（`UI.md`）**：回答 *"What should this look like?"* —— 默认在**现有真实页面（Sub-shape A）**上用 `?variant=` 和悬浮底部切换栏同时渲染 3–5 个**结构级差异**的变体，仅在无宿主页面时才新建 `/prototype/<name>`（Sub-shape B）。
  - 而在下一课 `030` 中，面对的其实是第三类工程场景——**第三方供应商技术探针（Integration Spike）**，Agent 会灵活复用 `SKILL.md` 的六大原则，在独立路由 `/prototype/knock` 上真实联调外部 API。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Throwaway Prototype（一次性验证原型）** | 为回答单一明确设计/技术问题而编写的非生产代码：跳过测试、打磨与抽象，追求极速试错；验证完毕后结论入主线，代码留独立 `prototype/<name>` 分支永不合并 `main`。 | `MVP`, `First Draft`, `Sales Demo` |
| **Primary Source（一手证据源）** | 相对于容易失真的二手文字总结，保留在独立分支（`research/<name>` 或 `prototype/<name>`）上可供后续 Agent 直接读取和复跑的原始调研文档或可运行原型代码。 | `Archive`, `Backup Branch` |
| **Context Pointer（上下文指针）** | 写在父地图或 Issue 评论中的低分辨率索引链接（如指向某分支路径或闭合子票），允许新会话按需“变焦”拉取细节而不污染主上下文。 | 把全文/代码直接粘贴进 Issue 正文 |
| **Integration Spike（技术探针）** | 源自敏捷工程的限时技术可行性验证（如 `#21` 拿真实 App 压测 Knock 的 4 条硬门槛），目标是验证假设与暴露外部依赖暗坑，而非交付最终功能。 | `Feature Implementation`, `POC 强转上线` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **没有明确问题的原型就是烧钱的 Vibe Coding**：动工前必须像 `#21` 一样写死“回答什么问题 + 哪几条算通过 + 失败了怎么回退（如退回 Courier）”，且绝不把“技术可行性验证”和“UI 视觉设计”塞进同一张原型票。
2. **原型代码“不删、不合、留指针”**：合并进 `main` 会把无测试无错误处理的脏代码带进生产；直接删掉则会让下一个接手实现的 Agent 只能盲读二手总结——**独立 `prototype/<name>` 分支 + Issue 链接**是两全解法。
3. **结案看“决策落地”不看“代码跑通”**：把第一版原型当成交互式评审台，反复 QA 直到你对所有行为满意再关闭工单。

### 可直接复用的操作清单
- [ ] 在建 `wayfinder:prototype` 工单（或单独发起 `/prototype`）前，强制写清三件事：**① 单一待解问题**、**② 可证伪的 3–5 条 Check**、**③ 明确排除的 Out of Scope（如技术 Spike 不管视觉，UI 原型不接真写库）**。
- [ ] 确认原型在独立 `prototype/<slug>` 分支开发，并在页面顶部挂上醒目的 `PROTOTYPE — Throwaway` 横幅，防止误判为正式页面。
- [ ] 结案时执行两步归档：① 把结论与踩坑写进 Issue 评论并附上分支链接；② 切回干净的 `main` 再开下一张票。

```text
# 独立发起技术探针（Spike）原型时的可复用 Prompt 模板
在独立分支 `prototype/<slug>` 上构建一个一次性原型，只回答以下问题：<一句话问题>。
验收标准（全部通过才算验证成功，任一失败请直接给出阻塞证据）：
1. <可实测 Check 1>
2. <可实测 Check 2>
3. <可实测 Check 3>
明确排除（Out of Scope）：不做视觉打磨、不写测试、不做过度抽象，只保证能跑通并在界面上把核心状态完整打印出来供我交互 QA。
```

---

## 🔍 批判性思考 & 时效性提醒

- **严防 Agent “幻觉推荐 `/prototype`”**：官方 `docs/engineering/prototype.md` 专门警示了一个常见陷阱——由于 `prototype` 是个很讨喜的词，当设计明明已经在对话里敲定时，不熟悉流程的 Agent 仍常顺嘴建议“下一步咱们先跑个 `/prototype` 吧”。记住边界：**能聊清楚的就聊，已经定好的直接 `/implement`，只有“聊不透/必须眼见为实”的单一问题才开原型。**
- **严防“全应用原型”滑向技术债灾难**：千万不要把本课的单一问题原型误解为“先让 AI 把整个 App 原型全画出来再慢慢改”。全应用原型没有自然终止点，跳过测试与错误处理的草稿代码几乎必然会在工期压力下直接漂移成生产代码。
- **团队协作中的分支治理小建议**：当仓库里积累了十几条 `prototype/*` 和 `research/*` 分支时，Git 分支列表会略显杂乱。如果团队有 CI/预览部署钩子（如 Vercel/Cloudflare Preview），记得在 CI 规则中忽略 `research/*` 分支，并对 `prototype/*` 做好命名规范与里程碑级归档策略（或用 Git Tag 替代长期活分支）。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/prototype/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/SKILL.md)
- [mattpocock/skills — `docs/engineering/prototype.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[028 - Task Ticket Solution（任务型工单实战解答）](./028-task-ticket-solution-任务型工单实战解答.md)
- 下一课：[030 - Prototype Ticket Solution（原型工单实战解答）](./030-prototype-ticket-solution-原型工单实战解答.md)
