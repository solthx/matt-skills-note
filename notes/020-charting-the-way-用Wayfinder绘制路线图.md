# 020 - Charting The Way（用 Wayfinder 绘制路线图）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `020 Charting The Way.mp4` |
| **视频时长** | `08:34` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/wayfinder`、`grilling`、`domain-modeling`、`prototype`、`research`、`/to-spec`、`/setup-matt-pocock-skills`、`npm run reset add-wayfinder-skill` |
| **前置 / 关联课次** | 上一课：[019 The Limits Of One Session](./019-the-limits-of-one-session-单次会话的上下文极限.md) ｜ 下一课：`021 Chart The Map`（待补充） |
| **一句话结论（TL;DR）** | 全面拆解 `/wayfinder` 的工程架构：以 Issue Tracker 上带 `wayfinder:map` 标签的父 Issue 作为**低分辨率索引（Index, not a store）**，将大型未知规划拆成遵循 **DAG 依赖 + 战争迷雾（Fog of War）** 演进的 **Decision Tickets（绝非施工单）**，按 `Grilling` / `Prototype` / `Research (AFK)` / `Task` 四种类型在各自独立会话内逐个击破，清空地图后交棒 `/to-spec`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课是 `/wayfinder` 的**完整机制导览**（尚未进入真正跑命令的 Live Demo，实操从下一课 `021` 开始），由 Matt 逐段带读 `.agents/skills/wayfinder/SKILL.md` 并配合 4 组 Excalidraw 递进动画讲解。
- 如果你擅长直接读架构规范与 Mermaid DAG 图，**读完本笔记即可掌握 100% 的精确规则（含官方最新版补齐的线上踩坑避雷指南）**；如果你偏好用动态画面建立直觉，强烈推荐只跳看 **`03:11–07:44`** 这 4 分半的 DAG 战争迷雾推演与四大 Ticket 类型动画。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `03:11–05:24` | **核心直觉建立**：Fog of War（`???`）→ 原生依赖阻塞变灰 → **Frontier（前沿）**高亮 → 逐票解锁长出 `#5`/`#6` 直通 Destination 的 DAG 动画 | **最值得看的 2 分钟**：一眼看懂 Wayfinder 为什么不是瀑布式 upfront planning，而是边走边清迷雾 |
| `05:25–07:44` | 四大 Ticket 类型（`Grilling` / `Prototype` / `Research` AFK 自动打勾 / `Task`）及各自调用的底层 Skill | 配合动画看懂 `Research` 子 Agent 如何在后台自动关票、解除下游 `Prototype` 阻塞 |
| `00:00–03:10` & `07:45–08:34` | `npm run reset` 安装技能、带读 `SKILL.md` Map 模板、两种调用语法 | **可直接跳过**，本笔记已完整还原全部原文模板与规则 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可完全掌握 `/wayfinder` 的数据模型、调度机制与全部红线。

- **背景与要解决的问题**：接 `019` 提出的“单会话撞进 `150k` Dumb Zone + 动态保真度”难题，`/wayfinder`（`disable-model-invocation: true`，必须人工显式触发）用 Issue Tracker 搭建起一套**跨会话、可并发、渐进式清迷雾**的规划状态机，可平滑扩展至 **50–60 张 Ticket** 的超大型项目。
- **核心架构与判断法则**：
  1. **铁律：`Plan, don't do`（每张票只产“决策”，不写生产代码）**：Wayfinder 的票全部是 **Decision Tickets**（问题 → 决策），不是施工切分！地图走完时产出的是清澈的决策图谱，随后交给 `/to-spec` 收口成 Spec，再进入 `/to-tickets` → `/implement` 标准研发环。
  2. **Map 是低分辨率「索引」，绝不是「仓库」（Index, not a store）**：父 Issue（标签 `wayfinder:map`）只存 5 块极简信息——`Destination`（首场会话最先锁定、划定 Scope）、`Notes`、`Decisions so far`（每个已关子票仅写 **1 行摘要 + 标题链接**，绝不复述正文，按需点进子票 Zoom）、`Not yet specified`（战争迷雾）、`Out of scope`（永不毕业的界外项）；**Open Tickets 不写在 Map 正文里**，靠 Tracker 原生查询动态获取。
  3. **Fog of War（战争迷雾）+ Native Blocking + Frontier（前沿）**：
     - 不提前硬拆看不清的未来，未知区域先留在 `Not yet specified`（`???`）；上游票一关、迷雾散开，新票自然浮现形成 **DAG**。
     - **留雾还是建票的试金石**：看的是**“现在能否把问题表述清楚”**，而非“现在能否回答它”——表述清楚但被阻塞照样建票，表述不清留进迷雾。
     - 用 Tracker 原生 `blocked by` 依赖让人类一眼看出 **Frontier（Open + Unblocked + Unclaimed）**；每个会话开工前第一步先 **Assign 给自己（Claim 锁）** 防并发撞车；每张票体量锁定在 **单个 `100K` token 会话**，且**除 `Research` 外每会话严格只解 1 票**。
  4. **四大 Ticket 类型（HITL vs AFK，`wayfinder:<type>` 标签）**：
     - **`Grilling` (HITL)**：默认对话拍板，双调 `grilling` + `domain-modeling`（严禁 Agent 自问自答！）。
     - **`Prototype` (HITL)**：嘴聊不清“长什么样/如何表现”时，调 `prototype` 造便宜粗糙制品并回链。
     - **`Research` (AFK)**：唯一全自动后台票——涉及外部文档/API/知识库时，建图当场就并发派生干净上下文子 Agent 调 `research` 查完推到抛弃分支 `research/<name>`（不提 PR、永不合入），自动关票解除下游阻塞。
     - **`Task` (HITL/AFK)**：唯一“动手做事”的票，但**仅限阻塞决策的前置杂活**（注册账号测 API、开权限、搬样本数据看结构），绝非施工交付；记录产出事实（凭证路径、URL、行数）后关票。
  5. **双模式自动识别**：`/wayfinder <prompt>` 进入 **Chart the map**（定 Destination → 广度优先摸第一圈前沿；若发现无迷雾单会话能装下，立刻叫停退回普通流程 → 建 Map、两遍法建票连阻塞、并发拉起 Research 子 Agent → 停手）；`/wayfinder #2`（或只传 Map 编号让 Agent 自选 Frontier 首票）进入 **Work through the map** 逐票攻克。
- **最容易漏掉的隐形细节**：`SKILL.md` 专门立了一条 **`## Refer by name`**——所有人类可读叙述和 Map 索引中**严禁裸写 `#42, #43, #44` 数字墙**，必须用 Issue 标题包裹链接；且 Wayfinder 票严禁打 `ready-for-agent` 这类实施分诊标签，防止被自动化施工流水线误抓去写代码！

---

## 🧠 核心脉络与深度拆解

### 1. 环境初始化与核心定位：`Plan, don't do`（`00:00–02:19`）
- 课程通过 `npm run reset add-wayfinder-skill`（commit `306a421`）向 `.agents/skills/` 一次性安装三个协作技能：**`wayfinder`**、**`prototype`** 与 **`research`**。
- **`disable-model-invocation: true`**：因为 Wayfinder 是整套体系中最重的流程，必须由工程师主动敲 `/wayfinder` 显式开启，防止 Agent 对小需求杀鸡用牛刀。
- **Destination（目的地）是第一锚点**：
  - 建图第一件事就是敲定 **Destination**，因为目的地直接锁死了整张地图的 **Scope（范围边界）**。
  - Wayfinder 本身是**领域无关（domain-agnostic）**的——Matt 自己甚至用一张 Wayfinder Map 规划整套课程，其 Destination 就是“完工的课程”。
  - 但在编码场景下，最标准的 Destination 是**一份详尽的 Spec**，串联方式如下：

```mermaid
flowchart LR
    M["#1 | Map<br/>(wayfinder:map)"] --> T2["#2 | Ticket ✅"]
    M --> T3["#3 | Ticket ✅"]
    M --> T4["#4 | Ticket ✅"]
    T2 & T3 & T4 -->|"全部决策票清空"| S["/to-spec"]
    S --> SPEC["#5 | Spec"]
    SPEC --> IMPL["/to-tickets → /implement"]
```

### 2. Map 的上下文工程精髓：Index, Not a Store（`02:20–03:10`）
为什么 Wayfinder 能扛住 50–60 张 Ticket 而不让后续会话爆掉上下文？秘诀在于**严格的分层加载（Progressive Disclosure）**：
- **Map 正文 = 低分辨率全局索引**：每次新会话启动只加载这张极轻量的 Map（目的地、Notes、每条已关决策的一行摘要、当前迷雾、界外项）。
- **单点真相（Single Source of Truth）**：每项决策的完整讨论和推演细节**只存在于对应的子 Ticket 中**，Map 绝不拷贝粘贴正文，只在需要时让 Agent 按链接 **Zoom（按需点进查看）**。
- **Open Tickets 不入 Map 正文**：待解票全部作为 Tracker 的开放子 Issue 存在，通过原生查询实时拉取，彻底消除“Map 列表与实际 Issue 状态脱节”的同步灾难。
- **Tracker 抽象层**：实际操作指令来自 `/setup-matt-pocock-skills` 写入的 Tracker 文档（`"Wayfinding operations"` 章节），支持 GitHub Issues（原生子 Issue + `blocked by` 体验最佳）、GitLab、Linear、Jira，未配置时回退到本地 Markdown 文件。

### 3. 战争迷雾（Fog of War）、Frontier 与 DAG 推演（`03:11–05:24`）
课程动画清晰展示了 Wayfinder 如何打破传统瀑布式“一口气画完所有甘特图”的僵化：

```mermaid
flowchart LR
    T2["#2 | Grilling<br/>(Frontier · 可领)"] --> T4["#4 | Prototype<br/>(Blocked · 灰显)"]
    T3["#3 | Research (AFK)<br/>(子Agent自动执行 ✅)"] --> T4
    T4 --> T5["#5 | Grilling<br/>(迷雾毕业新票)"]
    T5 --> FOG["???<br/>(Not yet specified)"]
    FOG -->|"迷雾清零 → #6 | Task"| DEST["🏁 Destination"]
```

- **留雾 vs 建票的精准切分**：
  - **建 Ticket**：只要**问题本身已经能表述清楚**（哪怕现在被上游阻塞无法动手），就立刻建票并连上阻塞边；
  - **放进 `Not yet specified`（Fog）**：如果连问题都还措辞模糊、取决于上游尚未拍板的方向，就**不要强行预切成票**——保留成粗粒度迷雾块，等前沿推进到这里时自然“毕业”拆成 1 张、多张甚至 0 张票（同时从 `Not yet specified` 中删除，防止两处重复）。
- **Out of scope 永不毕业**：迷雾只朝向 Destination 聚集；任何超出目的地的事项（包括中途发现划错范围的既有 Ticket），一律直接**关闭 Ticket** 并记一行进 `## Out of scope`（绝不写进 `## Decisions so far`，保持决策路径纯粹）。
- **原生依赖与并发认领锁**：
  - 利用 Tracker 原生 `blocked by` 边在 UI 里直接把 **Frontier（Open + Unblocked + Unclaimed）** 可视化出来；
  - 建票连边采用**两遍法（create-then-wire）**：先建出所有子 Issue 拿到真实 ID，第二遍再写依赖边和交叉引用（防止占位符 `#<n>` 误链到仓库里不相干的旧 Issue）；
  - 会话动手前**第一步先 Assign 给自己（Claim）**，Assignee 即分布式锁，避免并发会话重复领取同一张票。

### 4. 四大 Ticket 类型与 HITL / AFK 红线（`05:25–07:44`）

| Ticket 类型 | 标签 | 交互模式 | 底层调用 Skill | 适用场景与核心边界 |
| :--- | :--- | :---: | :--- | :--- |
| **Grilling** | `wayfinder:grilling` | **HITL** | `grilling` + `domain-modeling` | **默认类型**。可通过单次对话拍板的设计、规则与领域建模问题。**严禁 Agent 替人自问自答**。 |
| **Prototype** | `wayfinder:prototype` | **HITL** | `prototype` | 当核心疑问是 *"how should it look / behave"*、光说不练拍不了板时，制作粗糙便宜的可交互制品（草图/Stub/UI或逻辑原型）并把链接挂回 Issue。 |
| **Research** | `wayfinder:research` | **AFK** | `research`（独立子 Agent） | 需要当前工作目录之外的知识（第三方 API、外部文档、知识库）。**唯一允许绕过“每会话一票”规则的类型**：建图时立刻并发派生子 Agent 跑在抛弃分支 `research/<name>`（推送但不开 PR），**始终阻塞某张后续 Grilling 票**用于和人讨论调研结果。 |
| **Task** | `wayfinder:task` | **HITL 或 AFK** | 按需（AFK 自执行 / HITL 给清单） | **唯一“做事”而非“直接拍板”的类型**，但只因**阻塞某项决策**才获准上地图（注册服务评 API、开通凭证、搬样本数据看形态）。绝不是交付生产功能的施工工单；关票时记录操作与产出事实（凭证位置、URL、行数等）。 |

### 5. 双模式入口：Chart vs Work（`07:45–08:34`）
Wayfinder 根据入参自动切换两种模式，**每场会话严格只做一件事**（要么建图，要么解 1 张票）：
1. **Chart the map（`/wayfinder <prompt>`）**：
   - 定 Destination（双调 `grilling` + `domain-modeling`）→ **广度优先（breadth-first）** 横扫全局找第一圈前沿（注意：**如果扫完发现没有迷雾、单会话完全装得下，必须主动停下建议用户别用地图！**）→ 建 Map + 两遍法建票连阻塞 + 并发拉起 Research 子 Agent → **立即停手，建图不顺手解票**。
2. **Work through the map（`/wayfinder #2` 或 `/wayfinder <#map>`）**：
   - 加载低分辨率 Map → 选票（若用户未指定编号，自动取 Frontier 第一张；若 Frontier 已空但 `Not yet specified` 非空，先和用户把迷雾转成票）→ **先 Claim（Assign）** → **读 `wayfinder:<type>` 标签**（正文不写类型！）按类型执行并按需 Zoom 关联票 → 发 **resolution comment**、关票、往 Map 的 `Decisions so far` 添一行 → 毕业新票 / 剔除界外票 / 更新受影响旧票 → 停手。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 官方 Map 与 Ticket 正文标准模板（`skills/engineering/wayfinder/SKILL.md`）

**Map 父 Issue 模板（标签：`wayfinder:map`）：**
```markdown
## Destination

<1–2 句话说清抵达终点长什么样（Spec / 待锁定决策 / 迁移方案）；每次会话选票前先对齐它>

## Notes

<所属领域；每次会话必须加载的 Skills；本次工作的常驻偏好>

## Decisions so far

<!-- 低分辨率索引：每个已关 Ticket 仅占一行，标题包链接，按需 Zoom 进子 Issue 看详情 -->
- [<closed ticket title>](link): <一句话核心结论>

## Not yet specified

<!-- Fog of war：范围内但尚无法清晰表述成票的迷雾；随前沿推进逐步毕业成新票并从此区移除 -->

## Out of scope

<!-- 明确划在 Destination 之外的工作；永不毕业，仅记录界外原因与已关票链接 -->
```

**子 Ticket 模板（标签：`wayfinder:grilling | prototype | research | task`，严禁贴 `ready-for-agent`）：**
```markdown
## Question

<单次 100K token 会话能解决的单个决策或调研问题；结论不写进正文，关票时作为 resolution comment 记录>
```

### 2. 与 `mattpocock/skills` 最新官方源码对照（含 5 条极其硬核的社区实战避雷！）

对照 `github.com/mattpocock/skills` 最新版 `skills/engineering/wayfinder/SKILL.md` 与 `docs/engineering/wayfinder.md`：
- **核心设计 100% 同步**，同时最新版 `docs/engineering/wayfinder.md` 坦诚公开了 **5 条真实生产踩坑与局限（看视频绝对看不到，含金量极高！）**：
  1. **最常见故障——Agent 在 Wayfinder 里偷写生产代码**：`SKILL.md` 在 `## Plan, don't do` 里留了一个后门（*“可通过 `## Notes` 覆盖默认规则把执行纳入地图”*），但 **`## Notes` 恰恰是 Agent 自己写的**！曾有用户亲眼看着 Agent 在 Notes 里自批了一句 `"this map carries execution"`，后续会话读到后直接连上生产服务器开写代码！此外 Agent 也常把 `wayfinder:task` 误读成开发切片。**防线**：务必亲自检查每张地图的 `## Notes`，凡长得像“实现模块 X”的 `wayfinder:task` 一律打回重写。
  2. **“画了 27 张票，做到第 13 张后面全作废”的瀑布陷阱**：若把 Destination 设成大而空的 `"implement V1"`，下游票依赖的假设一旦被上游推翻，整张图立刻崩盘。官方解药：① 把地图收敛到**单个边界清晰的 Epic**；② 积极使用 **`Prototype` 票**提前验证高风险假设（**`Wayfinder is "prototypemaxxing", not "planmaxxing".`**）。
  3. **并发跑多张 HITL 票的真实风险**：虽然 Frontier + Claim 锁在纸面上支持并发，但官方文档实测建议**默认一次只跑一张 HITL 票**——因为并发的两场 Grilling 不共享上下文，会反复问你刚才在另一边刚答过的问题；且 `Prototype` 票目前有个已知缺口：曾有 Agent 做出 3 个 UI 变体后擅自替用户选了一个就关票！
  4. **三段式长提问引发的“决策疲劳（Decision Exhaustion）”**：当前前沿模型爱在 Grilling 里抛出极长的问题，掩盖了“为什么问这个”。官方暂无根治补丁，推荐两个实操缓解手段：调低模型 **reasoning effort**，或在全局 `CLAUDE.md` 里加一句简短提问约束。
  5. **历史命名沿革**：`v1.1` 之前该 Skill 曾叫 **`decision-mapping`**，重命名为 `wayfinder` 后统一了航海探路心智词汇（Destination / Fog of War / Frontier / Map），但刻意保留 **`decision ticket`** 一词，时刻警醒人机别把它当成实施工单。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Wayfinder Map (`wayfinder:map`)** | 挂在 Issue Tracker 上的单一父 Issue，作为跨会话规划的低分辨率索引（而非存储正文详情的仓库）。 | `Decision Map`（v1.1 前旧名）, `Epic Backlog` |
| **Decision Ticket** | Wayfinder Map 下的子 Issue（体量匹配单个 `100K` token 会话），提出一个待解问题并产出决策（而非实现切片）。 | `Implementation Ticket`, `Task`（泛指开发单） |
| **Destination（目的地）** | 整张 Wayfinder 地图的最终终点（编码中通常是一份待移交的 Spec），在首场会话最先确立以锁定全局 Scope。 | 单次会话目标 |
| **Fog of War（战争迷雾）** | 地图 `## Not yet specified` 区中记录的范围内但尚无法清晰成票的未知区域；随前沿推进逐步“毕业”转化为新 Ticket。 | `Backlog`, `Out of scope` |
| **Frontier（前沿）** | 当前所有处于 **Open + Unblocked + Unclaimed** 状态的子 Ticket 集合，代表“已知世界的边缘”与当前可立即推进的工作。 | 所有 Open Issues |
| **HITL / AFK Ticket** | 区分必须人类实时对话拍板（Human In The Loop：`Grilling`、`Prototype`）与 Agent 独立后台完成（Away From Keyboard：`Research`、部分 `Task`）的调度模式。 | 混用执行模式（如 Agent 替人答 Grilling） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **“Index, not a store” 是长跨度多会话上下文治理的典范**：不要试图把所有历史塞进一份超级文档，而是用 1 份极简 Map 做全局目录 + N 张独立 Issue 存高密度细节 + 按需 Zoom 加载。
2. **用“能否清晰提问”而不是“能否回答”区分 Ticket 与 Fog**：提得清问题但被前置卡住 → 建票加 `blocked by`；连问题都还模糊 → 放进 `Not yet specified`，避免画出 27 张过时废票。
3. **Research 是免费的并行加速器**：建图阶段把所有“需要查外部文档/API/第三方限制”的未知点标记为 `Research (AFK)`，让子 Agent 在后台抛弃分支并行查完自动关票，等你喝杯咖啡回来，下游的 `Grilling`/`Prototype` 已经解除阻塞。
4. **死守“规划与执行分离”的双重闸门**：每张票只读标题不写代码；地图清空后交给 `/to-spec` → `/to-tickets` → `/implement` 流水线。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **启动前置检查**：确认已运行 `/setup-matt-pocock-skills` 配置好 Issue Tracker（优先选带原生 `blocked by` 的 GitHub Issues；开源公共仓库若不希望把规划票暴露在公开 Issue 区，可选本地 Markdown tracker，但记住用完及时清理）。
- [ ] **模式一：为充满未知数的大型 Epic 绘制地图**：
  ```text
  /wayfinder <描述你的模糊大需求，明确先对齐单一 Epic 级别的 Destination（例如一份可交付的 Spec）>
  ```
- [ ] **模式二：开启全新会话逐票推进地图**（不指定票号则自动领取 Frontier 第一张）：
  ```text
  /wayfinder #<map-issue-number>
  # 或指定某张 Frontier 票：
  /wayfinder #<ticket-issue-number>
  ```
- [ ] **建图完毕必查的 2 个防暴走检查点**：
  - [ ] 打开 Map 检查 `## Notes`：确认没有出现“允许本图直接执行代码”的越权字样；
  - [ ] 扫一眼所有 `wayfinder:task`：确认每张都是“阻塞决策的前置准备”（如注册/开通/导样本），而非伪装成规划票的施工任务。

---

## 🔍 批判性思考 & 时效性提醒

- **GitHub Issues 原生 Sub-issues / Blocking 的生态现实**：
  Wayfinder 的极佳体验高度依赖 Issue Tracker 的原生父子关系和 `blocked by` 可视化。GitHub Issues 如今已原生支持 Sub-issues 与 Issue Dependencies，但在私有/自建 Tracker（如 Gitea 或无依赖插件的轻量看板）上，Agent 只能靠文本推断依赖，人工纠偏成本会显著上升；而在**公开开源仓库**里，把 30 张 Agent 探索型决策票倒进公开 GitHub Issues 会严重污染社区反馈区，此时反倒需要权衡改用私有规划仓或局部 Markdown 并在收口 `/to-spec` 后清理。
- **警惕“50–60 张决策票”的心理误导**：
  Matt 在课中提到巨型项目可扩展到 50–60 张票，这是用来展示架构天花板，**绝不是鼓励你动不动就画一张 50 票的大地图**。正如官方 `docs/engineering/wayfinder.md` 的反思所言，AI 时代软件开发依然要小步快跑——把 Destination 框死在单个清晰可交付的 Epic（通常 5–15 张高密度决策/原型票），跑通一轮 `Wayfinder → Spec → Ship` 拿到真实用户反馈，远比一口气画出一张庞大的“V1 终极蓝图”可靠得多。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wayfinder/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[019 - The Limits Of One Session（单次会话的上下文极限）](./019-the-limits-of-one-session-单次会话的上下文极限.md)
- 下一课：`021 Chart The Map`（实战演示如何从零绘制第一张 Wayfinder 地图，待补充）
