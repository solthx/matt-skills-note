# OH-P04 - Day 1 Morning Office Hours（第 1 天上午直播答疑实录）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers*（Cohort 005 直播答疑） |
| **原视频文件** | `P04 Day 1, Morning _ Office Hours.mp4` |
| **视频时长** | `38:46` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `chief-of-staff`（官方仓库已演进为 `ea`）、`retro`、`pr`、`domain-modeling`、`/grill-with-docs`、`wayfinder`、`to-spec`、`to-tickets`、`implement-spec`、`sandcastle` |
| **前置 / 关联课次** | 主课总览：[103 Wrapping Up](./103-wrapping-up-全课程总结与结业寄语.md) ｜ 同日下场：[OH-P05 Day 1 Afternoon Office Hours](./OH-P05-day1-afternoon-office-hours-第1天下午答疑实录.md) ｜ 关联主课：[018](./018-qa-domain-language-领域语言答疑.md) · [036](./036-the-three-kinds-of-review-三种代码评审层级.md) · [037](./037-the-pr-skill-PR技能设计与合并风险评估.md) · [043](./043-why-retro-为什么需要复盘技能.md) · [074](./074-sandboxing-the-factory-为工厂构建安全沙箱.md) |
| **一句话结论（TL;DR）** | Cohort 005 首场高密度直播答疑（覆盖 12 组硬核实战问答 + 实验性技能实机演示）：拆解多仓工厂的 **Agent Repo 渐进披露架构**、反击代码指标崇拜的 **Goodhart 定律**、把失控感一分为二的 **Observability vs. Cognitive Debt**、现场演示并坦诚复盘 **`chief-of-staff`（现已重写为 `ea`）与 Karpathy 式 `"Write history, not the present"` 共享 Wiki**，并抛出录播课未讲的团队落地金句——**"Grill where your team already is"（把拷问搬进 Slack/Teams/Discord）**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 整场 `38:46` 直播中，12 组问答里有 9 组属于纯观点拆解与架构权衡（多仓布局、质量指标与 Goodhart 定律、独立开发者 ROI、UI 原型、认知负债、`/retro` 剪枝、Docker Sandboxes 对比、黑客松边界），**看下方分组精华简报与逐题拆解即可 100% 无损吸收，完全不必从头刷 40 分钟直播**。
- 但其中有 **3 个独家高能片段**（含录播主课里没有的实机演示、真实项目踩坑复盘与即兴团队洞察），若对相关议题感兴趣，建议按精确时间戳定向跳看：
  1. `12:24–22:48`：Matt 实机屏幕共享 `skills/in-progress/chief-of-staff/SKILL.md` 与自己同时维护 ~20 条长生命周期线程的多窗口布局，逐行讲解 Karpathy 式共享 Wiki 的防陈旧铁律，并极其坦诚地复盘 Opus 为何“无论怎么写 Prompt 都拒绝做战略思考”；
  2. `27:05–29:04`：结合正在使用的自研 Discord 答疑面板，拆解如何用「测试 Discord 服务器 + 应用 Bot + 模拟用户 Bot」双 Bot 靶场让 Agent 端到端压测真实生产链路；
  3. `34:23–38:46`：针对“软件工厂只适合独立开发者”的质疑，Matt 举起 *Software Engineering at Google* 正面回击，并给出录播主课之外的团队协作方案（在 Slack/Teams/Discord 里共享拷问 + 与 Agent 结对/群体编程）。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–12:24` | Q1–Q5（多仓 Agent Repo、质量指标、独立开发者、UI 设计与原型、可观测性 vs 认知负债） | 可跳过：全部判断法则、数字阈值与推荐技能名已 100% 无损文字化 |
| `12:24–22:48` | **实机演示：`chief-of-staff` Skill、20 线程布局与 Karpathy 共享 Wiki** | **值得跳看**：屏幕直览真实工作区布局与 `SKILL.md` 原文，听 Matt 复盘 Opus 战略思考翻车的真实体感 |
| `22:48–27:05` | 直播追问（Markdown 存部落知识 / 拒绝 Second Brain 标签）+ Q7 单向门安全评审 | 可跳过：结论高度凝练，读文字更省时 |
| `27:05–29:04` | **实战案例：Discord 答疑应用双 Bot 端到端自动 QA** | **值得跳看**：对照现场跑着的答疑面板，直观感受“双 Bot 仿真环境”如何释放 Agent 自测威力 |
| `29:04–34:23` | Q9–Q11（`retro` PR 举证与修剪、Docker Sandboxes vs Sandcastle、黑客松边界） | 可跳过：框架清晰，下文表格与法则已完全覆盖 |
| `34:23–38:46` | **Q12：团队级软件工厂与“在团队既有场域拷问对齐”** | **值得跳看**：录播主课未展开的即兴高能输出，感受 Matt 对团队工程文化的真实态度 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间刷 40 分钟直播录像的工程师——花 90 秒读完这份按主题分组的高密度 Q&A 决策简报，即可完整拿走全场的 12 组硬核答案与所有隐形细节。

### 一、架构、多仓与长期演进（Q1 / Q2 / Q9）
1. **多仓库工厂怎么做？（Q1，`00:00–02:22`）**：建一个独立的 **Agent Repo** 集中存放共享 Skills、`AGENTS.md`、指导文件与可选共享 Wiki，并在 `AGENTS.md` 中列出目标业务仓，授权 Agent 按需在沙箱中克隆多仓协同修改。**规模红线**：`<= 20` 个仓库可直接列在 `AGENTS.md`（Matt 本人做法）；若到 `~400` 仓，直接平铺会造成严重决策过载，必须改用**分层渐进披露（Progressive Disclosure）**（如 `"涉及 X 业务域的仓库请读文件 Y"`）。
2. **用什么指标防代码库长期腐化？（Q2，`02:22–04:48`）**：**警惕 Goodhart 定律**——任何代码质量指标一旦变成优化目标（如 `100%` 测试覆盖率、或机械用“行数/接口大小比”衡量深模块），Agent 都会精准钻空子刷分。软件工程界 30–50 年都没发明出完美指标；在 Agent 友好代码库最佳实践定型前，质量护栏靠的是课程模块 1–5（先稳刹车，因为给工厂踩油门很容易，靠刹车拉回质量极难）。
3. **怎么证明 `/retro` PR 真的有用？什么时候删规则？（Q9，`29:04–32:52`）**：哪怕学术界（新加坡大学与海德堡大学论文）也难以干净量化单个 `retro` 改动的效果。工程上按两类产物分治：① **Automated Checks**（Lint/类型/单测，纯 CPU、零 Token）只管持续叠加，百余条也不用急着删；② **Automated Review / Steering Files**（`CODING_STANDARDS.md`、`AGENTS.md`，吃 Token 且越长越不可靠）必须保持精瘦，靠持续运行 `/retro` 自我巡检清除 **No-ops**（如 `"make no mistakes"`）和 **Sediment（沉积物）**。

### 二、长线程管家、认知负债与 UI 瓶颈（Q4 / Q5 / Q6）
4. **建太多东西忘了自己造了啥怎么办？（Q5，`08:30–12:24`）**：把“失控感”切开成两条正交轴——① **“Agent 正在干什么？”**（开销、工具调用、卡壳效率）靠 **Observability 平台**（自建面板或 **Langfuse**）；② **“项目正在往哪走？”** 属于 **Cognitive Debt（认知负债）**，靠动手前 `/grill-with-docs` 对齐意图 + 与 Agent 共建 **`GLOSSARY.md`（Matt 点名为全课程回报率最高的单一实践）** 对冲。
5. **实验性 `chief-of-staff` Skill + Karpathy 共享 Wiki（Q6，`12:24–24:25`）**：为免去手动管理会话生命周期，受 **Grokbot** 与 **Claude Projects** 启发，按长期目标维护 **1 个持久主线程**（Matt 同时开 ~20 条：`Cohort 005`、`Sandcastle`、`Chess`、`Personal` 等）；一切重活下放给**干净上下文的后台 Subagent**，主线程仅传递**稀疏上下文指针**，从而可放心在 `125k–150k` tokens 时激进 `/compact`；长期记忆落在 Agent Repo 的**纯 Markdown 共享 Wiki**，死守 **“只写历史，不写现状（Write history, not the present）”**（全断言带日期、代码必附 `repo@commit`、禁裸写 `currently/now/is`、过期标 superseded 并定期 Wiki Lint）。**真实翻车实录**：在 Claude Code + Opus（medium effort）实测中，**战略思考表现“糟透了”**（哪怕明文要求双轨推进，模型依然只干战术活、几乎不主动提环境改进；自动 1/5 `retro` 也只是“还行不算惊艳”）。
6. **UI 画面设计与原型怎么嵌入工作流？（Q4，`06:16–08:30`）**：根本瓶颈是 **Agent“没有眼睛”**——文字极强，但对间距、排版层级、视觉权重仍欠缺人类审美判断。解法是在进 `/implement` 之前借助 **Wayfinder 做多轮原型迭代**，并辅以优秀外部设计技能（Matt 点名：**Impeccable**、**Emil Kowalski 的 skills**、设计工程师 **Vojta** 的技能集）。

### 三、QA 验证、安全底线、工具与边界（Q3 / Q7 / Q8 / Q10 / Q11）
7. **无人工逐行 Review 怎么保质量与安全？（Q7，`24:25–25:55`）**：用 `pr` Skill 内置的 **`Merge Danger`（单向门 vs 双向门）** 分级——双向门可低成本回滚，放手提速；**单向门**（破坏性数据库迁移、或可能打开数据/时间不可逆泄露窗口的安全变更）必须人工硬把关。
8. **工单实现后怎么自动 QA？（Q8，`25:55–29:04`）**：职责拆三段——`Implementer` 写代码 → `Reviewer` 自动审 Diff 并在浏览器里点击实测（替代大部分手工 QA）→ 人类仅对单向门抽检。**硬核案例**：Matt 为本场直播做的 Discord 答疑 App，专建了 **Dummy Discord 服务器 + 应用 Bot Token + 模拟用户第二 Bot Token**，让 Agent 拿着真实链路猛砸边界、自主修掉大量 Bug。
9. **适用边界快答（Q3 / Q10 / Q11）**：
   - **独立开发者值不值得做？（Q3）**：只要前期有时间预算就**值**——软件工厂不是重基建或脚手架，而是**可瞬间复用到后续所有项目的工程实践集合**，工程师正转型为 **Factory Engineer**；
   - **Docker Sandboxes vs `sandcastle`？（Q10）**：两者都在高速演进不好做细项对比；大方向上 **Docker Sandboxes 偏 `HITL` 人机协同**，**`sandcastle` 偏 `AFK` 无人值守**；
   - **黑客松/极限工期能用吗？（Q11）**：**不要用**——软件工厂是靠后续复利回本的长期投资，极限短周期会彻底翻转 ROI。

### 四、团队级软件工厂的破局点（Q12，`34:23–38:46`）
10. **团队里怎么落地？（Q12）**：驳斥“单人玩具”误解——单人只是便于录屏，**团队协作才是 Matt 真正最着迷的战场**（手持 *Software Engineering at Google*，并推荐 Cat Hicks 的 *The Psychology of Software Teams*）。最大瓶颈在早期对齐（终端 1 对 1 拷问一旦遇到只有同事懂的问题就会卡死），因此给出录播主课外的独家建议：**"Grill where your team already is"**——把拷问放进 **Slack / Teams / Discord**，随时 `@` 同事入场答疑并从共识线程直接触发实现，同时大幅增加**带 Agent 的结对编程与群体编程（Pair / Mob Programming）**。

---

## 🧠 核心脉络与深度拆解

### 1. 多仓库软件工厂与渐进披露缩放（`00:00–02:22`）
- **提问者**：`HummingBird`（53 票）— 当需求来自 `.md` 或 Jira、且涉及多个代码仓时，如何让同一座软件工厂感知全局？
- **Matt 的架构方案**：
  ```mermaid
  flowchart LR
      AR["Agent Repo（总控仓库）\nAGENTS.md + Skills + Steering + Shared Wiki"]
      R1["mattpocock/sandcastle"]
      R2["mattpocock/cohort-005-project"]
      RN["...（<= 20 仓直列；~400 仓按域渐进披露）"]
      AR -->|按需克隆进 Sandbox 跨仓协作| R1
      AR -->|按需克隆进 Sandbox 跨仓协作| R2
      AR -.->|域索引路由文件| RN
  ```
- **工程权衡**：
  - 单独维护一个 **Agent Repo**，将所有 Skills、`AGENTS.md`、指导规范与共享 Wiki 集中一处；
  - `AGENTS.md` 声明目标业务仓并允许 Agent 在沙箱内按需 `git clone` 开展跨仓修改；
  - **两档扩展上限**：`~20` 个仓以内直接列清单最清晰；若企业有 `~400` 个微服务仓，切忌全量塞进 `AGENTS.md`（会引发高昂的决策过载与注意力稀释），改用目录与索引路由做 **Progressive Disclosure**（例如：*“涉及 X 业务线的仓库列表与规范，请先读取 `domains/x.md`”*）。

### 2. 代码退化监控、Goodhart 定律与“先稳刹车”（`02:22–04:48`）
- **提问者**：`nguyenkhoi2190`（42 票）— 如何用指标和护栏防止工厂产出随时间腐化？
- **核心判断**：
  - 课程前五大模块（`Domain Language`、`Wayfinder`、`Review`、`Codebase Design`、`Feedback Loops`）的唯一共同使命就是**在踩油门之前把质量刹车建牢**——给软件工厂提速极容易，但质量一旦滑坡再想靠降速拉回来极难；
  - **Goodhart 定律的致命反噬**：*"When a measure becomes a target, it ceases to be a good measure."* 一旦把 `100%` 覆盖率、或机械的“实现行数 / 接口大小”之类指标交给 Coding Agent 当优化目标，Agent 会以人类想象不到的效率刷高指标同时产出毫无价值的垃圾测试或畸形抽象；
  - 软件工程历经 30–50 年依然没有完美的“代码库健康单一指标”；在 Agent 友好代码库的实践共识稳定之前，应以工程纪律代替伪量化 KPI。

### 3. 独立开发者的投入产出比：软件工厂是实践而非水泥厂（`04:48–06:16`）
- **提问者**：`rahuljordashe` — 一个人用 Claude Code 频繁起新 Web 应用，建软件工厂划算吗？
- **认知纠偏**：
  - 只要当下有前期时间预算，**非常值得**；
  - 关键在于破除对“Factory”一词的字面误解：软件工厂**不是**一座要重金浇筑的基础设施大楼，也**不是**一套死板的 Boilerplate 模板，而是**你随身携带、注入每个新仓库的一整套工程实践**。第一次打磨完后，复制到第 2、3、N 个新项目几乎零成本；
  - 开发者角色正在发生跃迁：从直接手工建产品的程序员，转型为 **Factory Engineer**——专注构建“制造产品的闭环”，让速度在未来所有项目上持续复利。

### 4. UI 画面设计、设计系统漂移与“无眼 Agent”应对（`06:16–08:30`）
- **提问者**：`Cláudio André`（28 票）— 按用户旅程画界面、做原型及用 CI 防 Design System Token 漂移，应该嵌在 `/grill-with-docs` → `/to-spec` → `/to-tickets` → `/implement` 的哪一环？
- **核心分析**：
  - **底层短板**：Agent **“没有眼睛（don't have eyes）”**。模型处理纯文本炉火纯青，虽然多模态识图能力在进步，但在视觉留白（spacing）、排版层级（typographic hierarchy）与元素相对权重（relative importance）等依赖人类审美直觉的判断上仍然明显偏弱；
  - **落地位置**：不要把设计压在纸面 Spec 里，而是在正式进入 `/implement` 之前，利用 **Wayfinder 的多轮原型迭代（Prototyping）** 结合自身前端直觉快速试错定稿；
  - **社区设计技能推荐**：Matt 特别推荐配合外部前端/设计工程师打磨的技能来补齐审美短板——**Impeccable**、**Emil Kowalski 的 skills**，以及设计工程师 **Vojta** 的技能集（Matt 曾在其 X/Twitter 分享）。

### 5. 失控感拆解：Observability vs. Cognitive Debt（`08:30–12:24`）
- **提问者**：`Orhan Özkerçin` — 让 AI Agent 造了太多东西之后，彻底失焦并忘了自己建过什么，怎么破？
- **Matt 的双轴诊断框架**：

| 失控维度 | 核心追问 | 问题本质 | 工程解药 |
| :--- | :--- | :--- | :--- |
| **运行态透明度** | *"What are my agents doing?"*（烧了多少费用、调了什么工具、在哪卡壳？） | **可观测性缺失** | 引入 **Observability Platform**（`Software Factory Part 2` 略讲，如自建监控面板或 **Langfuse**），同步观察实时运行与历史趋势 |
| **心智模型透明度** | *"Where is my project going?"*（代码库长成什么样了、产品方向在哪？） | **Cognitive Debt（认知负债）** | ① 编码前坚持 `/grill-with-docs` 明确意图；② 每个新功能持续与 Agent 共同打磨 **Domain Modeling & `GLOSSARY.md`** |

- **全课最高杠杆断言**：Matt 明确指出，**Domain Modeling（领域建模与术语表）是整门课程回报率最高的单一实践**——只要领域词汇始终牢牢攥在人机共用的手里，代码库就不会滑向失忆深渊。

### 6. 独家实机演示：`chief-of-staff` Skill、Karpathy 共享 Wiki 与真实踩坑复盘（`12:24–24:25`）
这段 12 分钟的屏幕共享与追问是本场含金量最高的独家干货：
1. **痛点来源（`12:38–14:39`）**：常规工作流需要频繁手动管理会话生命周期（新开 → 拷问 → 实现 → 清理/压缩）。受 **Grokbot** 与 **Claude Projects** 启发，Matt 尝试为每个长期目标维护**唯一一条持久主线程**——屏幕上展示他同时跑着 ~20 条目标线程，包括 `Cohort 005`、`AI Coding Crash Course`、`Sandcastle`、`Chess`、`Personal`。
2. **双轨授权与周期调度（`14:39–16:19`）**：
   - `disable-model-invocation: true`（仅允许人类显式启动）；
   - 将主线程设为该目标的 DRI（直接负责人），同时背负 **Tactical（推进眼前任务）** 与 **Strategic（改进环境与工作流）** 双轨职责，并可主动建议周期性 **Schedules**（如 `Personal` 每日晨会同步日历与待办；`Chess` 每周自动复盘棋局）。
3. **后台子 Agent 委派与激进压缩（`16:20–17:29`，`20:30–20:55`）**：
   - 主线程自身不干重活，全部派发给干净上下文窗口的 **Background Subagents**；
   - 主从之间严格用**稀疏上下文指针（Sparse Context Pointers）** 沟通（调研笔记、Commit、Wiki 页面路径）；
   - 因为核心记忆已落盘至共享 Wiki，Matt 可以在主线程长到 `125k–150k` tokens 时毫不心疼地执行激进 `/compact`。
4. **Karpathy 式共享 Wiki 与 `"Write history, not the present"`（`17:30–20:00`）**：
   - 存放于 **Agent Repo** 内（与 `AGENTS.md` 和 Skills 同仓）；
   - 借鉴 **Andrej Karpathy 的 LLM Wiki** 理念，并加上 Matt 最核心的防腐化规则——**只写历史，不写现状**：
     - 每条结论必须标注明确日期（例：`"On 2026-10-13, Matt decided..."`）；
     - 凡涉及代码行为，必须绑定仓库与精确 Commit（例：`"As of mattpocock/skills@abc1234, retro loads writing-for-agents in step 1."`）；
     - 禁止在没有日期或 Commit 的情况下对代码写 `"currently"`、`"now"` 或 `"is"`；
     - 事实变化时不覆写旧记录，而是追加新日期断言并将旧记录标为 `superseded`；定期运行 **Wiki Lint** 查矛盾与孤立页面。
5. **内嵌自动流程与毫不留情的实测批判（`20:00–22:48`）**：
   - 指令要求对约 **1/5** 的子 Agent 会话自动跑 `../retro/SKILL.md`（优先挑出错的会话，且由管家自主挑选改进项执行，不必每次问人）；大块需求自动走 `../to-spec/SKILL.md` → `../to-tickets/SKILL.md` → `../implement-spec/SKILL.md`；
   - **真实翻车复盘（Claude Code + Opus medium effort）**：
     - **战略思考（Strategic）表现“极差（really bad）”**——即便白纸黑字写进系统指令，模型依然一头扎进纯战术执行，几乎从不主动提出“该如何改造环境/工具链”；
     - 自动 `retro` 表现“尚可，但谈不上惊艳（okay, not amazing）”；
     - 尽管如此，它没有像 `loop-me` 或 3 个月未动的写作类技能那样被放进 `in-progress/` 等死，Matt 明确表示会持续打磨并正式发布（下文官方源码对照将揭示它后来如何被彻底重塑为 `ea`！）。
6. **直播聊天室 3 连追问（`22:48–24:25`）**：
   - `Jimmy`（`22:48–22:57`）：*部落知识（Tribal knowledge）存哪？* → 就是目录里的**纯 Markdown 文件**；
   - 观众评论（`22:57–23:44`）：*带日期的 Karpathy Wiki 算“第二大脑（Second Brain）”吗？* → Matt 明确反感“Second Brain”这个营销热词，他要的只是**能跨会话存活、且不绑定任何特定 Harness 的持久化上下文**；
   - 观众提问（`23:44–24:25`）：*这个技能是用 grilling + `writing-for-agents` 生成的吗？* → 不是。Matt 写全新技能的习惯是**第一版自己纯手写**，随后才让 Agent 补写了 Wiki 章节，并计划正式发布前再亲手重写一遍。

### 7. 无人工逐行审查下的质量与安全底线（`24:25–25:55`）
- **提问者**：Discord 匿名问题 — 当 Agent 自主编码后，过去靠人工 Review 和安全评审守住的底线怎么重建？
- **核心答复**：
  - 详见主课 Review 模块（[036](./036-the-three-kinds-of-review-三种代码评审层级.md)、[037](./037-the-pr-skill-PR技能设计与合并风险评估.md)）；
  - 核心分诊工具是 `skills/engineering/pr` 中显式编码的 **`Merge Danger`（单向门 vs 双向门）**：
    - **双向门（Two-way door）**：错了可秒级回滚，无需卡死在逐行人审；
    - **单向门（One-way door）**：破坏性数据库迁移，或任何可能制造**安全漏洞暴露窗口**的 PR（数据一旦泄露、时间一旦过去就彻底不可撤回），必须由人类严格设卡审批。

### 8. 工单完成后的自动化 QA 架构与双 Bot 实战案例（`25:55–29:04`）
- **提问者**：`Catalin`（29 票）— 工单写完后如何设计自动化 QA 验收？
- **三段式验收链路**：
  1. **Implementer Agent**：专注编码与确定性单测；
  2. **Reviewer Agent**：在独立上下文做自动审查，并**亲自打开浏览器点击真实运行中的 UI**，吃掉绝大部分原本靠人点的手工 QA；
  3. **Human**：仅做有针对性的抽检，火力集中在单向门风险区。
- **高能实战案例（`27:05–29:04`）**：
  - 本场直播用的实时答疑面板（`office-hours-discord-bot`，本地 Dev Server + 读取 `#cohort-005-office-hours` 的 Discord Bot）直接服务付费学员，容错极低；
  - Matt 没有让 Agent 对着假 Mock 自嗨，而是配齐了三件套：**① 隔离的 Dummy Discord 测试服务器 + ② 应用自身的 Bot Token + ③ 专门模拟学员发问和点赞投票的第二套 Bot Token**；
  - 把真实代码链路与高保真反馈数据全部交到 Agent 手里后，Agent 反复暴力压测边界并自主修复了大量真实 Bug，最终交付极其稳健。

### 9. `/retro` PR 的有效性验证与防膨胀自洁机制（`29:04–32:52`）
- **提问者**：`Gabe`（25 票）— *“Wait, what did you do?”* 当一个 `/retro` PR 修改了 Skill 或规则后，后续怎么证明它真起作用了？又该何时删除它？
- **工程分治法**：
  - 学术上（Matt 提到新加坡大学与海德堡大学的相关论文）试图严格评估类似 `retro` 改动的因果收益，结论相当混乱且难定论；
  - 实战中不必纠结精确归因，只需按 `retro` 产物的载体一分为二：

| `retro` 产出类型 | 代表载体 | 资源成本 | 增删治理策略 |
| :--- | :--- | :--- | :--- |
| **1. Automated Checks** | Lint 规则、Typecheck、确定性测试 | 纯 CPU，**0 Token** | **放心持续叠加**：堆几百条毫秒级确定性检查去约束 Agent 也无伤大雅，无需激进删除 |
| **2. Automated Review / Steering Files** | `CODING_STANDARDS.md`、`AGENTS.md` | **每轮烧 Token**，膨胀即降智 | **死守短小精瘦（svelte and short）**：持续审计剔除 **No-ops**（不改变行为的废话，如 `"make no mistakes"`）与 **Sediment**（代码/流程已演进但残存的旧规） |

  - **自洁闭环**：`/retro` 自身已被明确指令在复盘时顺带扫描 `AGENTS.md` 中的 No-ops 与 Sediment，因此**持续跑 `/retro` 会自动清洗掉早期 `retro` 留下的陈旧补丁**。

### 10. 工具与场景快答：Docker Sandboxes vs `sandcastle` 与黑客松边界（`32:52–34:23`）
- **Q10：Docker Sandboxes (`SBX`) vs `sandcastle`（`32:52–33:37`）**：
  - Matt 坦承目前给不出最新逐项对比：当初手写 `sandcastle` 是出于对早期 Docker Sandboxes 的不满，但此后 Docker Sandboxes 已迭代甚多，而 `sandcastle` v1 也正在酝酿大改；
  - **当下定位区分**：**Docker Sandboxes** 体验偏向 **Human-in-the-Loop（`HITL`）** 交互会话；**`sandcastle`** 专为 **Away-From-Keyboard（`AFK`）** 异步工厂场景而生。
- **Q11：黑客松与极短工期原型适合上软件工厂吗？（`33:37–34:23`）**：
  - **不适合，直接别用**。极端时间压缩会彻底改写短期产出与长期复利的 ROI 公式——软件工厂的本质是长期基础设施与习惯投资（让未来几十次 Agent 运行越跑越快越稳），拿来打 48 小时黑客松纯属本末倒置。

### 11. 团队级软件工厂：分布式 vs 集中式，以及“把拷问搬进群聊”（`34:23–38:46`）
- **提问者**：`fwal`（23 票）— 课程目前氛围偏独立开发者/小团队，后续会讲团队协作吗？团队落地究竟该选“每人本地 Claude + 共享仓库 Skills”的分布式，还是集中式工厂？
- **Matt 的重磅反击与未录播实战建议**：
  - **团队才是主场**：课程用单人演示纯粹是因为拍视频没有跨人沟通与 PR 排队噪音，但 Matt 真正最关心的是**团队场景**，因为团队才有最棘手的协作难题；
  - **推荐两本团队工程圣经**：现场举起 Titus Winters / Tom Manshreck / Hyrum Wright 著 ***Software Engineering at Google***（受 Titus Winters 做客 *Pragmatic Engineer* 访谈启发），并强推 **Cat Hicks** 的 ***The Psychology of Software Teams***；
  - **共享所有权**：`AGENTS.md`、Skills、Wiki 与工厂代码全部托管在团队共享的 Agent Repo（或业务子仓），把打磨 Automated Review 与 `retro` 规则变成持续的团队技术对话（例如直接拿本课程课节做团队周会讨论引子）；
  - **团队头号瓶颈 = Grilling（早期需求对齐）**：个人在终端里跟 Agent 1 对 1 拷问时，一旦 Agent 问出一个只有另一位同事或业务方才知道的问题，流程瞬间卡死；
  - **录播主课外的独家建议 — `"Grill where your team already is"`**：
    1. 把 Grilling 从孤立终端搬到团队每天泡着的 **Slack、Microsoft Teams 或 Discord** 里；
    2. 遇到跨领域问题直接 `@` 对应同事进线程回答，达成共享共识后直接从该线程点火启动实现；
    3. 大幅提高**带 Agent 的结对编程（Pair Programming）与群体编程（Mob Programming）** 比例，打破个人各自开窗带来的沟通孤岛、重建团队信任。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中演示的 `Write history, not the present` Wiki 铁律（精确还原）

```markdown
### Write history, not the present

The wiki is a historical record. It never claims to describe how things are now,
because it cannot keep up with the code.

- Date every claim: "On 2026-10-13, Matt decided..."
- When a claim concerns code, cite the commit it was true at, with its repo:
  "As of `mattpocock/skills@abc1234`, `retro` loads `writing-for-agents` in step 1."
- Write every claim about code with a date or commit beside it, never a bare
  "currently", "now" or "is".
- When something changes, add a new dated claim and mark the old one superseded.
  Leave the old one as written.
```

### 2. 与 `mattpocock/skills` 最新官方源码对照（重磅演进追踪！）

对照 `github.com/mattpocock/skills` 最新仓库快照，本场直播里 Matt 展示并吐槽的实验技能已经完成了他当时承诺的“亲手重写”：

| 对比维度 | 本场直播演示版（`skills/in-progress/chief-of-staff`） | 最新官方仓库演进版（[`skills/in-progress/ea/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/ea/SKILL.md)） |
| :--- | :--- | :--- |
| **技能命名与定位** | `chief-of-staff`（参谋长），设定为目标 DRI | 重命名为 **`ea`**（Executive Assistant，行政助理），明确 *"Decisions stay with the user"* |
| **战略思考痛点如何解决？** | 写明 **Tactical vs. Strategic 双轨职责**——Matt 实测吐槽 Opus **完全不做战略思考** | **彻底删掉空泛的“战略轨道”口号**！改为具体事件触发的 **`## After friction`** 机制：仅当任务遭遇真实摩擦（workaround / retry / blocked）时，回传结果后立即追问 *"what would have made that easier?"*，并将环境改进聚焦在 **Constrained interfaces / Data sources / Causes, not workarounds** 三大具体杠杆 |
| **共享 Wiki 机制** | Karpathy LLM Wiki + `"Write history, not the present"` + 定期 Lint | **完整保留并定型为三操作**：`Ingest`（吸收并更新相关页与 `index.md`）、`Query`（决策与派活前先查 `index.md`）、`Lint`（后台查矛盾/孤页/过时断言）；`Write history, not the present` 原文一字不差保留 |
| **后台委派与流程路由** | 后台 Subagent + 稀疏指针 + 约 1/5 `retro` + `to-spec` 链路 | 完整保留 `disable-model-invocation: true`、约 1/5 优先失败会话跑 `../retro/SKILL.md`（跳过最后问人步骤自主推进），以及大块需求走 `to-spec → to-tickets → implement-spec` |
| **多仓 `retro` 自我巡检** | 口播提到 `retro` 会清理 No-ops 与 Sediment | 最新 [`skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) 明确列出 **`No-ops`** 与 **`Global AGENTS.md`** 独立审计项，并将 `Coding standards` 严格分诊为「机械违规一律建确定性检查，仅主观判断留给 `CODING_STANDARDS.md`」 |

> **极佳的工程元示范**：Matt 发现抽象的“请你同时做战略思考”在模型上是典型的 **No-op**，于是把抽象角色要求降维成了**“观测到具体摩擦事件（retry/workaround/blocked）→ 触发三类具象环境提议”**的确定性条件触发器——这本身就是 `writing-for-agents` 的教科书级范例。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Agent Repo（Agent 专属总控仓库）** | 跨多仓库软件工厂的集中枢纽：统一存放共享 Skills、总纲 `AGENTS.md`、指导文档与持久化共享 Wiki，授权 Agent 按需将目标业务仓克隆至沙箱协同；超过 ~20 仓后改用按业务域分层的渐进披露索引。 | 强行合并多业务仓为巨型单仓、在 400 仓规模下把全部仓库平铺写进 `AGENTS.md` |
| **Cognitive Debt（认知负债）** | Coding Agent 高速产出大量代码后，人类开发者逐渐遗忘“到底建了什么、系统走向何方”的心智失控状态；与靠 Observability 监控“Agent 在干什么”正交，核心解药是前置 `/grill-with-docs` 与共建 `GLOSSARY.md`。 | `Tech Debt`（技术债在代码里，认知负债在人脑里） |
| **Write History, Not the Present（只写历史，不写现状）** | Karpathy 式 Agent 共享 Wiki 的防陈旧铁律：每条结论标注日期、代码断言必附 `repo@commit`、禁裸用 `currently`/`now`/`is`；事实变动时追加新条目并将旧条目显式标为 `superseded`，辅以周期性 Wiki Lint。 | 试图维护实时准确的“活架构文档”或无日期“Second Brain” |
| **Dual-Bot E2E Verification Harness（双 Bot 端到端仿真验证靶场）** | 验证高可靠实时互动应用（如 Discord Bot）的闭环测试模式：在隔离测试环境（Dummy Server）中同时提供被测应用 Bot 凭证与“模拟用户”第二 Bot 凭证，让 Agent 跑通真实生产链路并自主压测排障。 | 仅用内存假 Mock 替代外部通道、靠人工在正式群里手工点测 |
| **Grill Where Your Team Already Is（在团队既有协作场域拷问对齐）** | 团队级软件工厂破解早期对齐孤岛的实践：将孤立终端里的 1-on-1 拷问迁移到 Slack / Teams / Discord 线程中，随时 `@` 同事协同拍板并从共识线程启动实现，配合带 Agent 的结对/群体编程。 | 各自在本地终端闭门拷问、把软件工厂窄化为独立开发者工具 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **用“两分法”一次性解开所有 AI 工程治理死结**：失控感拆成 `Observability（Agent 在干啥）` vs `Cognitive Debt（项目去哪了）`；`/retro` 产物拆成 `Automated Checks（0 Token 可狂堆）` vs `Steering Files（烧 Token 须严控瘦身）`；PR 审批拆成 `One-way Door（人工死守）` vs `Two-way Door（放手提速）`。
2. **绝不给 LLM 写“请更聪明/更具战略眼光”的空头指令**：`chief-of-staff` 演进为 `ea` 的最大教训在于——不要要求模型凭空具备战略视野，而要绑定**具体可观测的摩擦事件（retry / workaround / blocked）** 与**三选一具体改法**。
3. **跨仓库、跨人协作的底层载体都是同一个“共享真源”**：多仓靠共享 **Agent Repo** + 渐进披露；跨会话记忆靠带 `日期 + repo@commit` 的 **纯 Markdown 共享 Wiki**；多人团队靠在 **Slack/Teams/Discord** 里把 Grilling 从单机终端拉回公共广场。

### 可直接复用的操作清单 / 配置模板
- [ ] **搭建跨多仓 Agent Repo 的渐进披露骨架**（超过 20 仓时立刻启用）：
  ```markdown
  # AGENTS.md (Agent Repo Root)
  You may clone target repositories into your sandbox on demand for cross-repo changes.
  - Core infra repos (<= 20): see inline list below.
  - Business domain repos (> 20): do NOT scan all repos. Read the domain index first:
    - Billing & Payments: `domains/billing.md`
    - Content & Courses: `domains/courses.md`
  ```
- [ ] **给自己的跨会话 Wiki / 决策笔记加上防陈旧硬规则**：把上方 `Write history, not the present` 四条规则直接写入 Agent Repo 的 `wiki/README.md`，并在每周定时任务里挂一次只读 `Wiki Lint` 巡检。
- [ ] **为下一个实时外部集成应用搭“双角色仿真环境”**：任何涉及 Bot、Webhook、支付或第三方回调的应用，先花 30 分钟配一套隔离 Sandbox + 模拟用户客户端凭证再让 Agent 动手，比事后手工 QA 省 10 倍时间。
- [ ] **把本周最复杂的一次 `/grill-with-docs` 拉进团队群聊或结对屏幕**：邀请产品/业务同事共同回答 Agent 抛出的前沿问题，同时拿本课提到的 `Merge Danger` 或 `retro` 话题做一次 20 分钟团队复盘。

---

## 🔍 批判性思考 & 时效性提醒

- **关于 Goodhart 定律与团队管理层的张力**：Matt 对“100% 覆盖率”和“深模块行数比”的警觉完全切中要害，但在中大型企业落地时，工程总监往往必须向高管汇报某种可见趋势。可行折中方案是**只用指标做“诊断型仪表盘”（如返工率、回滚率、PR 人工评论密度、CI 拦截频次），严禁将任何单一代码指标写入 Agent Prompt 或开发者绩效 KPI**——既保留趋势可观测性，又不触发 Goodhart 刷分效应。
- **关于 `ea`（原 `chief-of-staff`）的适用门槛**：维护 ~20 条长生命周期管家线程 + 共享 Wiki + 后台 Subagent，本质上是对“高并发多项目并行者”的进阶杠杆。如果你当前主攻单一仓库、连 `GLOSSARY.md` 和 `<= 3s` pre-commit 刹车还没站稳，**切忌一上来就追逐 `ea` / Karpathy Wiki**——正如 Matt 自己所言，先把单仓 `Domain Language`、`Review` 和 `Feedback Loops` 跑通，回报率高出一个数量级。
- **关于“在 Slack/Discord 里做 Grilling”的隐私与上下文陷阱**：将拷问搬到群聊虽能打通多人知识，但聊天室天然存在插科打诨、多线程串台和上下文噪音。落地时务必强制**“一需求一独立 Thread”**，且在达成共识后依然要沉淀为干净的 `GLOSSARY.md` / ADR / Spec，避免下游 Implementer 被数百条闲聊消息稀释注意力。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/ea/SKILL.md`（原 `chief-of-staff` 的最新官方演进版）](https://github.com/mattpocock/skills/blob/main/skills/in-progress/ea/SKILL.md)
- [mattpocock/skills — `skills/engineering/pr/SKILL.md`（`Merge Danger` 单向门/双向门规范）](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md)
- [mattpocock/skills — `skills/engineering/retro/SKILL.md`（`No-ops` 与确定性检查分诊）](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- 延伸书单：Titus Winters, Tom Manshreck & Hyrum Wright — *Software Engineering at Google*；Cat Hicks — *The Psychology of Software Teams*
- 关联主课总览：[103 - Wrapping Up（全课程总结与结业寄语）](./103-wrapping-up-全课程总结与结业寄语.md)
- 下一场答疑：[OH-P05 - Day 1 Afternoon Office Hours（第 1 天下午直播答疑实录）](./OH-P05-day1-afternoon-office-hours-第1天下午答疑实录.md) ｜ 后续场次：OH-P06（Day 2 Office Hours）
