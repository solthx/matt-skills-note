# 092 - Improve Codebase Architecture Solution（定时自动改进代码架构实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `092 Improve Codebase Architecture Solution.mp4` |
| **视频时长** | `05:48` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/improve-codebase-architecture`（`SKILL.md`）、`/software-factory`、TLDraw |
| **前置 / 关联课次** | 上一课：[091 Improve Codebase Architecture](./091-improve-codebase-architecture-定时自动改进代码架构.md) ｜ 下一课：`093`（自定义工厂任务白板进阶练习） ｜ 关联认知：[019 The Limits of One Session](./019-the-limits-of-one-session-单次会话的上下文极限.md) |
| **一句话结论（TL;DR）** | 5 分 48 秒高密度白板演进实战：从最简每日架构巡检流起步，逐步加装**标签化存量工单查重 + 开源工单数熔断刹车（`>5` → 适配多候选扇出调为 `>20`、周期调为每 2 天）**与三大油门/刹车旋钮；再并排推演激进的 `(no human)` 变体，一针见血揪出**在同一个 Runner 上下文里顺手实现大型架构重构会撞进 "Dumb Zone"** 的致命硬伤。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节节奏紧凑、逻辑推演非常干脆的 **5 分 48 秒 Live Whiteboarding 解答课**。两张最终架构图、3 枚可调速度旋钮以及所有工程权衡均已在下文通过 Mermaid 与结构化对比完整还原；但如果你平时习惯设计自主 Agent 工作流，**强烈建议按下方时间戳花 3 分钟跳看两段核心演进过程**：
  1. 看 Matt 如何在画完初版“乐观流程图”后，立刻顺着真实故障模式（**每日重复提单** + **无人处理撑爆积压**）反推加装标签去重与熔断开关，并在回看 `SKILL.md` 发现多候选输出后当场联动微调阈值；
  2. 看 Matt 在尝试把人类审核移到 PR 阶段（`(no human)` 变体）时，如何现场自查并指出**“把大型重构塞进同一 Runner 的 Subagent 里做，会直接把上下文撑爆跌进 Dumb Zone”**——这种一边画白板一边做上下文容量估算的直觉，正是高频 Coding Agent 工程师最该内化的系统设计素养。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:54` | 从零搭出初版保守链路（每日定时 → 跑技能 → 建票 → 人审贴标 → 下游实现） | 可跳过：基础乐观流，看下文 Mermaid 即可秒懂 |
| `00:54–03:16` | **加装防重/熔断刹车 + 翻查 `SKILL.md` 发现多候选扇出 + 调校 3 大油门/刹车旋钮** | **推荐跳看（2m22s）**：直观感受如何从“纸面可行”迭代成“边界有界（Bounded）的稳健系统” |
| `03:39–05:21` | **构建 `(no human)` 激进变体 + 现场批判定点实现撞进 "Dumb Zone" 的致命缺陷** | **推荐跳看（1m42s）**：看清“同 Runner 串联”与“经 Orchestrator 拆新 Runner”的本质上下文差异 |
| `05:21–05:48` | 左右两图最终同屏对照与小结 | 可跳过：核心对比已整理进下文表格 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60–90 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：接续 `091` 布题，在白板上把 `/improve-codebase-architecture` 设计成一条由编排器定时循环驱动的自主工厂任务，既能持续帮代码库“爬坡加深”，又不会因为无人值守变成失控制造重复工单与烂 PR 的“垃圾大炮”。
- **核心观点与判断法则**：
  1. **定时工厂任务的两大必装刹车（缺一不可）**：
     - **标签化存量查重（Deduplication Context）**：每次创建的新工单都打上专属标签（如 `improve-codebase-architecture`），并在每次定时 Run 启动跑技能**之前**先把已有架构工单全部拉进来喂给 Runner——否则每天都会产出 *"endless versions of the same ticket again and again and again"*。
     - **存量工单熔断开关（Circuit-Breaker Stop Condition）**：在 Runner 开头硬插一道 `Stop if >N existing tickets`——只要人类因为忙于发版不再消化/关闭这些架构票，工厂就**自动踩死刹车暂停产出**，直到人类重新关掉旧票才自动恢复。
  2. **按真实技能输出形态联动调校 3 大速度旋钮（Knobs）**：
     - 翻看 `.agents/skills/improve-codebase-architecture/SKILL.md` 确认它单次输出**多个候选重构**（约 3–6 个），因而改为“每候选建一张带标签工单（one per candidate）”，并同步联动调节 3 个旋钮使系统始终**有界（Bounded）**：
       1. **循环频率（Loop Frequency）**：从 `Once per day` 调慢为 **`Once per 2 days`**；
       2. **熔断库存阈值（Stop Threshold）**：从 `>5` 放宽到 **`>20` 张存量未关架构票**（匹配单次 3–6 票的扇出量级）；
       3. **Runner 内候选质量门槛（Candidate Quality Bar）**：在提示词里收紧过滤条件（例如 *"only give us really strong candidates"*，对应 `SKILL.md` 中的 `Strong` 徽章）。
  3. **把人工门禁后移到 PR 的 `(no human)` 变体及其致命暗坑**：
     - 激进方案让 Runner 自己对候选做 Verdict 三路分流：全部候选仍落票留档、需人拍板的等人类审票、判定 `ready-to-go` 的**直接由 Runner 立即实现并开 PR 等人类审 PR**。
     - **核心架构批判（"Dumb Zone" 陷阱）**：大型架构重构本就极度吃上下文；如果在跑完扫描与裁决的**同一个 Runner 上下文窗口里**直接开 Subagent 动手实现，极易撑破上下文上限跌入 **"Dumb Zone"**！相比之下，左图保守流由人类贴标交回 **Orchestrator 为每张票单独拉起全新干净的 Runner**，既控住了人工节奏，又保住了每次实现的 Smart Zone 质量。
- **白板演进链路回放**：`初版每日单票乐观流` → `识别重复建单 & 积压失控两大隐患，补上查存量票 + 标签 + >5 熔断` → `核对 SKILL.md 发现多候选扇出，调为每 2 天 / >20 熔断 / 每候选建票` → `并排画激进 (no human) 变体，当场揪出同 Runner 做重重构跌入 Dumb Zone 的缺陷`。
- **最容易漏掉的隐形细节**：在激进的 `(no human)` 分流方案里，哪怕是判定 `ready-to-go` 直接开 PR 的候选，Matt 依然坚持**同步在 Ticket Tracker 里为其创建带标签工单（分支 1）**——因为只有把所有历史提议（不管是否自动实现）统一沉淀进带标签的 Ticket 历史，下一次定时运行拉取存量票时才不会失忆重复推荐！

---

## 🧠 核心脉络与深度拆解

### 1. 第一稿：最简每日保守流（`00:00–00:54`）

Matt 先画出一条干净的“乐观基准线”：
- `[Orchestrator]` 每天启动一次 Runner → `[Runner]` 运行 `/improve-codebase-architecture` → `[Ticket Tracker]` 创建新工单 → `[Human]` 审阅工单 → `[Ticket Tracker]` 给看中的工单贴标签 → `[Orchestrator]` 派生下游 `implement` Agent → `...`。
- **关于 HTML 报告的务实取舍（`00:20–00:40`）**：虽然原版 `/improve-codebase-architecture` 会输出一份精美的 HTML 报告（更花哨的做法是顺手把 HTML 部署到某个托管地址），但工厂流最核心的诉求是**把建议准确推到人类面前并进入可追踪状态**，因此优先落盘到 `Ticket Tracker` 建票即可，下游标准实现流直接用 `...` 省略。

### 2. 第二稿：装上“去重”与“熔断”两道保命刹车（`00:54–01:38`）

画完初版后，Matt 立刻进入**对抗性故障推演（What breaks after 10 days?）**，当场补上两条关键护栏：
1. **防重复推荐（Deduplication）**：
   - 给该流程产出的所有工单打上专属标签（标记源自 `improve-codebase-architecture`）；
   - 在 Runner 启动后、真正运行架构扫描**之前**，先加一步 **`[Ticket Tracker]` `Fetches existing codebase architecture tickets`**，把历史已建架构票作为上下文交给 Runner，彻底避免日复一日重复建议同一个重构。
2. **防积压失控（Auto-Pause Circuit Breaker）**：
   - 紧接拉取存量票之后，插入硬短路节点 **`[Runner]` `Stop if >5 existing tickets`**。
   - **工程妙处**：这个判断相当于一个**自调节背压阀门（Backpressure Valve）**——团队重视重构时持续评审关闭旧票，工厂就源源不断补给；一旦团队冲刺大版本两周顾不上理它，存量触及上限，工厂自动静默停机，**一分钱模型 Token 都不多烧，也不制造任何工单噪音**。

### 3. 第三稿：回查 `SKILL.md` 校准多候选扇出与 3 大调速旋钮（`01:38–03:16`）

这一步极能体现优秀工程师的习惯——**画图时不凭记忆猜技能行为，立刻切回 VS Code 核对 `.agents/skills/improve-codebase-architecture/SKILL.md`（Lines 32–41）**：
- 确认技能通过查找接缝泄漏、难测接口与 **Deletion Test**，输出落在 `$TMPDIR/architecture-review-<timestamp>.html` 的可视化报告（Tailwind CDN + Mermaid CDN + 手工 CSS/SVG 编辑图），并且**一次扫描会产出多个候选（通常 3–6 个）**。
- 由此立刻修正架构图与 3 枚可调速度旋钮，使系统在真实扇出倍率下依然严格**有界（Bounded）**：
  - 将写工单步骤改为 **`Create new labelled tickets (one per candidate)`**（也可改为在 Runner 内精选只吐 1 个最优候选）；
  - **旋钮 1 — 循环频率**：`Once per day` → **`Once per 2 days`**；
  - **旋钮 2 — 熔断上限**：`Stop if >5 existing tickets` → **`Stop if >20 existing tickets`**（适应每次 3–6 票的产出节奏）；
  - **旋钮 3 — 质量过滤线**：在 Runner 提示词中提高入票标准（例如只保留 `Strong` 级别的强推荐候选）。

```mermaid
flowchart TD
    O1["[Orchestrator]\nOnce per 2 days, spawn a runner"]
    T1["[Ticket Tracker]\nFetches existing codebase architecture tickets"]
    R1["[Runner]\nStop if >20 existing tickets (自动熔断刹车)"]
    R2["[Runner]\nRun /improve-codebase-architecture\n(结合存量工单去重 + 质量门槛过滤)"]
    T2["[Ticket Tracker]\nCreate new labelled tickets\n(one per candidate)"]
    H1["[Human]\nReviews the ticket"]
    T3["[Ticket Tracker]\nLabels the ticket (放行选中项)"]
    O2["[Orchestrator]\nSpawns fresh implement runners"]
    OUT["... (每张票独立干净上下文实现 -> review)"]

    O1 --> R1
    T1 --> R1
    R1 -- "<=20 张，继续" --> R2 --> T2 --> H1 --> T3 --> O2 --> OUT
```

### 4. 第四稿：并排压测激进方案 `(no human)` 与 "Dumb Zone" 现场抓包（`03:16–05:48`）

为了演示“人类介入时机”的架构权衡，Matt 在右侧并排复制并改造出一套激进变体——**`/improve-codebase-architecture (no human)`**（更准确地说，是把人类门禁从 **Ticket 阶段** 延后到 **PR 阶段**）：

```mermaid
flowchart TD
    O1["[Orchestrator]\nOnce per 2 days, spawn a runner"]
    T1["[Ticket Tracker]\nFetches existing codebase architecture tickets"]
    R1["[Runner]\nStop if >20 existing tickets"]
    R2["[Runner]\nRun /improve-codebase-architecture"]
    R3["[Runner]\nGives verdict on which ones are\nready for implementation"]

    B1["[Ticket Tracker]\nCreate new labelled tickets\n(one per candidate, 保留全量防重记录)"]
    B2["[Ticket Tracker]\nFor tickets needing human review,\nalso create tickets"]
    H2["[Human]\nReviews the ticket"]
    B3["[Runner] ⚠️ Dumb Zone 风险点\nFor ready-to-go tickets,\nimplement immediately"]
    G3["[Git Host]\nCreates a PR for each ticket"]
    H3["[Human]\nReviews the PR"]

    O1 --> R1
    T1 --> R1
    R1 --> R2 --> R3
    R3 --> B1
    R3 -- "需人工决策" --> B2 --> H2
    R3 -- "Ready-to-go" --> B3 --> G3 --> H3
```

#### 全片最锋利的架构诊断（`04:22–04:45`）
把右图画到 `[Runner] For ready-to-go tickets, implement immediately` 时，Matt 立刻停下来指出了一个极具隐蔽性的缺陷：
- **架构重构不是小修小补**：`/improve-codebase-architecture` 产出的往往是跨多文件、大颗粒度的深模块重构方案，**极其消耗上下文窗口**；
- **同 Runner 串行/子 Agent 实现的致命伤**：此时该 Runner 已经装满了全仓探索记录、存量工单列表、多个候选方案分析与 Verdict 推理；再让它在**同一个 Runner 实例里**直接动刀实现多个重构，极易把主/子上下文推过健康线跌进 **[Dumb Zone](./019-the-limits-of-one-session-单次会话的上下文极限.md)**！
- **更优的修正思路**（正好印证了 `090` 的 `Explore Tickets` 模式）：即便你真的想要自动把 `ready-to-go` 的架构票送去实现，也应该让当前 Runner **仅负责建票并打上 `agent:implement` 标签（或向 Orchestrator 发事件）**，由 **Orchestrator 为每一张票各自拉起一个全新、干净、隔离的独立 Runner** 去执行 TDD 实现与冷启动 Review！

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中左右双方案架构权衡总览（`05:01–05:48`）

| 对比维度 | 左图：保守版 `/improve-codebase-architecture` | 右图：激进版 `/improve-codebase-architecture (no human)` |
| :--- | :--- | :--- |
| **定时触发与刹车** | 每 2 天一次 + 查存量标签票 + `>20` 熔断停止 | 完全相同（刹车层零妥协） |
| **人类首道介入点** | **Ticket 阶段**（看建议挑单并贴标） | **PR 阶段**（直接审可运行代码 Diff；仅疑难项留票给人看） |
| **Token 成本控制** | **优**：只为人类明确拍板要做的候选花实现 Token | **较差**：可能为人类最终不会合并的重构白烧大量实现 Token |
| **上下文健康度** | **优**：贴标后由 Orchestrator 每票起全新干净 Runner | **原图存在隐患**：同 Runner 内顺手实现大型重构易掉进 **Dumb Zone**（须改为经 Orchestrator 派发独立 Runner 修复） |
| **适用信任阶段** | 工厂刚上线、刹车还在磨合期（推荐默认起点） | 确定性检查（含 `dependency-cruiser`、变异测试）与冷启动 Automated Review 高度成熟之后 |

### 与 `mattpocock/skills` 最新官方源码对照

对照 `skills/engineering/improve-codebase-architecture/SKILL.md`、`docs/engineering/improve-codebase-architecture.md` 与 `skills/in-progress/software-factory/EXAMPLE-TASKS.md`：
- **课中翻查的 `SKILL.md` 原文 100% 吻合最新官方仓库**：包括 `### 1. Explore` 中的接缝泄漏检查、难测接口与 **Deletion Test**，以及 `### 2. Present candidates as an HTML report` 里的 `$TMPDIR/architecture-review-<timestamp>.html`、Tailwind/Mermaid CDN 与手工 CSS/SVG 编辑图示要求。
- **官方最新源码中三个值得补入生产白板的强约束**：
  1. **用官方强度徽章量化“第 3 个旋钮”**：最新 `SKILL.md` 明确把候选分为 `Strong` / `Worth exploring` / `Speculative` 三档，且官方文档点明 *“If every candidate in a report is `Speculative`, the skill found nothing.”* ——因此在工厂 Runner 里，第 3 枚旋钮（质量门槛）可以直接写成确定性硬过滤：**仅提取 `Strong` 级别候选建票；若零个 `Strong` 则静默退出不建单**。
  2. **把“人工否决”沉淀为 ADR 形成永久防重记忆**：最新 `SKILL.md` 第 70 行规定，若人类因承重原因拒绝某重构建议，应写入 `docs/adr/` 防止未来重提。放到本课工厂流里，这意味着不仅要拉取“**未关闭（Open）**的架构票”，还必须考虑**已关闭/被拒（Declined/Closed）的架构票**，或要求人类在关闭不采纳的建议票时顺手挂一个轻量 ADR，否则下次跑完一关票它又会卷土重来！
  3. **多候选切票与 `EXAMPLE-TASKS.md` 的粒度差异**：官方 `EXAMPLE-TASKS.md` 的极简 `Architecture task` 是一晚只汇总成 **1 张 Ticket**（减少 Ticket Tracker 碎片化），而本课 `092` 改为 **1 候选 1 票（配 `>20` 上限）**，方便人类对每项独立贴标放行给下游 Implementer；团队可按自身习惯二选一。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Backlog Circuit Breaker（存量熔断刹车）** | 在定时工厂任务启动初期查询带专属标签的存量未决工单数，一旦超过阈值（如 `>5` 或 `>20`）立即终止运行并自动暂停，待人类消化关票后自恢复的背压保护机制。 | 无上限定时持续建单 |
| **Label-Based Deduplication Context（基于标签的存量去重上下文）** | 为特定定时任务产出的所有工单打上统一来源标签，并在每次新一轮扫描前拉取全部存量标签工单喂给 Runner，防止周期性任务反反复复提出相同建议。 | 寄希望于 LLM 跨 Run 自己记得提过什么 |
| **Factory Tuning Knobs（工厂调速旋钮）** | 显式内建在任务设计中、用于按需切换油门与刹车的三个可控参数：**循环频率**（Loop Frequency）、**熔断上限**（Stop Threshold）与**候选质量门槛**（Candidate Quality Bar）。 | 硬编码固定节拍 |
| **Bounded Factory System（有界工厂系统）** | 通过存量熔断、去重与人工门禁，在数学上保证最坏情况下也不会产出失控数量工单或 PR 的自主任务拓扑。 | 敞口式无限循环 Agent |
| **Same-Runner Dumb Zone Trap（同执行器愚蠢区陷阱）** | 在已装满扫描/调研/多方案对比上下文的同一个 Runner 内直接动手实现大型重构，导致上下文迅速溢出、推理退化的架构反模式；应拆回 Orchestrator 为每张票起全新隔离 Runner。 | 把“扫描 + 决策 + 重型编码”全塞进单次 Run |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **所有定时（Cron）工厂任务出厂必配“三件套”**：**专属来源标签 + 扫描前查存量去重 + 存量超限立即熔断**——缺少任意一件，定时循环都会在两周内把你的工单系统变成垃圾场。
2. **把“速度旋钮”显式写成配置变量**：循环频率（每天 vs 每 2 天）、库存熔断线（`>5` vs `>20`）、质量过滤阈值（只留 `Strong`），让团队随时能像调阀门一样平滑收放工厂吞吐量。
3. **重型任务绝不共享 Runner 上下文**：凡是涉及“先分析多个候选、再动手写大重构代码”的流程，永远遵循 **`扫描 Run（建票/派事件）→ Orchestrator → 独立实现 Run`** 的异步接力结构，誓死守住每次实现的 Smart Zone。
4. **先跑稳左图（Ticket 人工门禁），再按需解锁右图（PR 人工门禁）**：在确定性架构护栏（`dependency-cruiser`、完整单测、变异测试）和冷启动 Automated Review 真正赢得信任之前，把人类审核留在建票环节是最省 Token 也最保护团队注意力的策略。

### 可直接复用的操作清单
- [ ] **给你的定时架构巡检任务加上 4 道生产级护栏**：
  - [ ] **零成本前置短路（确定性）**：先查存量带 `factory:architecture` 标签的未关工单是否 `> N`（如 `20`），超限直接退出，**在调用任何 LLM 之前就把刹车踩死**（比放到 Runner 内让 LLM 决定停止更省钱且 100% 确定）；
  - [ ] **增量去重上下文**：把近期 Open **以及最近 30 天内 Closed/Declined** 的同标签工单标题与关闭原因注入扫描提示词，杜绝“刚拒完明天又提”；
  - [ ] **严格质量过滤**：在自动化包装 Prompt 中覆写 `/improve-codebase-architecture` 的交互停顿，要求仅输出 `Strong` 级候选的结构化 JSON（不含 `Speculative`），若为空则安静退出；
  - [ ] **异步解耦下游实现**：无论走人工贴标还是自动放行，实现阶段一律交回 **Orchestrator 为每张票起独立全新 Runner**，严禁在扫描 Runner 里原地开码。

```text
# 定时工厂 Runner 包装 Prompt 片段参考（改造 HITL 技能用于 AFK 定时巡检）
你正在无人值守的定时工厂 Runner 中运行 /improve-codebase-architecture 的探索阶段。
1. 请跳过打开本地浏览器和交互式 Grilling 循环，不要修改任何业务代码。
2. 先阅读以下既有带 `factory:architecture` 标签的 Open 及近期 Declined 工单列表，以及仓库中的 GLOSSARY.md 与 docs/adr/，严禁重复提出已被覆盖或被明确否决的建议：
   <EXISTING_ARCHITECTURE_TICKETS>
3. 严格按 codebase-design 术语与 Deletion Test 扫描近期 git log 热点，仅保留推荐强度为 `Strong` 的加深候选（若无 Strong 候选则输出空数组）。
4. 输出结构化 JSON 数组（每项包含 title、files、problem、solution、locality_leverage_wins、mermaid_before_after），由外层 Worker 统一负责在 Ticket Tracker 中建票并打标。
```

---

## 🔍 批判性思考 & 时效性提醒

- **一个立刻能落地的结构升级：把 `Stop if >20` 从 `[Runner]` 挪到 `[Orchestrator]`**：
  - 视频 `092` 的白板里把 `Stop if >20 existing tickets` 画成了一个黄色的 `[Runner]` 节点。但在真实生产栈（如 `089` 的 Inngest + Fly.io Worker + Daytona）里，**绝不应该为了做一次整数比较（`count > 20`）专门启动一台 Daytona 沙箱**！把“拉取存量带标签工单数 + 判断 `>20` 短路退出”直接放在轻量的 **Orchestrator / Fly.io Worker 短步骤**里完成，既零沙箱冷启动费用，又能保证熔断判断 100% 确定性（不依赖 LLM 守规矩）。
- **“关票即重提”的隐藏回环漏洞**：
  - 本课只演示了拉取 *existing（未关闭）* 架构票来去重，但实战中常遇到另一种情况：人类看了一眼建议票觉得“这辈子都不打算重构这块”直接点了 Close / Won't Fix——结果两天后存量列表里没它了，定时巡检又把一模一样的建议重新建了一遍！解法双管齐下：**查重范围扩展为“全部 Open + 最近 N 天 Closed/Won't Fix 的带标签票”**，且对长期有效的技术否决按 `improve-codebase-architecture/SKILL.md` 规范落一份 3 行 **Load-bearing Rejection ADR** 永久锁死。
- **单票汇总 vs. 多票扇出的团队心理博弈**：
  - 每 2 天往团队 Linear/Jira 里一口气倾倒 3–6 张新架构票，即便有 `>20` 上限，对某些快节奏产品团队依然会造成“看板视觉压迫感”。如果团队对工单噪音极度敏感，推荐起步时采用官方 `EXAMPLE-TASKS.md` 的保守配置：**每周一次、每次最多挑 Top 1 个 `Strong` 候选建 1 张票，存量熔断设成 `>3`**，等团队尝到甜头后再慢慢往大调旋钮。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/improve-codebase-architecture/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md)
- [mattpocock/skills — `skills/engineering/improve-codebase-architecture/HTML-REPORT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/HTML-REPORT.md)
- [mattpocock/skills — `docs/engineering/improve-codebase-architecture.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/improve-codebase-architecture.md)
- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- 关联前课：[019 - The Limits of One Session（单次会话的上下文极限）](./019-the-limits-of-one-session-单次会话的上下文极限.md) ｜ [055 - The improve-codebase-architecture Skill（代码库架构改进技能）](./055-the-improve-codebase-architecture-skill-代码库架构改进技能.md)
- 上一课：[091 - Improve Codebase Architecture（定时自动改进代码架构）](./091-improve-codebase-architecture-定时自动改进代码架构.md)
- 下一课：`093`（自定义工厂任务白板进阶练习）
