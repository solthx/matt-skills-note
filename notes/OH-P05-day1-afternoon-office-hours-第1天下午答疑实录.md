# OH-P05 - Day 1 Afternoon Office Hours（第 1 天下午直播答疑实录）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers*（Cohort 005 直播答疑） |
| **原视频文件** | `P05 Day 1, Afternoon _ Office Hours.mp4` |
| **视频时长** | `35:02` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `tdd`、`grill-me` / `grilling`、`retro`、`domain-modeling`、`wayfinder`、`GLOSSARY.md`、`GLOSSARY-MAP.md` |
| **前置 / 关联课次** | 上一场答疑：[OH-P04 Day 1 Morning Office Hours](./OH-P04-day1-morning-office-hours-第1天上午答疑实录.md) ｜ 主课总览：[103 Wrapping Up](./103-wrapping-up-全课程总结与结业寄语.md) ｜ 后续场次：OH-P06 ｜ 关联主课：[014](./014-pruning-the-glossary-精简术语表.md) · [015](./015-pruning-the-glossary-solution-精简术语表实战解答.md) · [016](./016-pruning-adrs-精简ADR.md) · [019](./019-the-limits-of-one-session-单次会话的上下文极限.md) · [093](./093-the-ratchet-棘轮机制消除历史技术债.md) |
| **一句话结论（TL;DR）** | 35 分钟含金量爆棚的 11 组硬核问答 + 4,000 提交开源大仓术语表瘦身实战：揭穿 **TDD 严守 RGR 对 Agent 的非必要性（保留只因是最便宜的“重视测试”触发词）**、用 **“Why 先行”根治弱智 Grilling 追问**、借 Petite Potato 的 **`"Make the change fully verifiable"` 取代盲审冗长单测**、正面浇冷水否定 **`graphify`/`codegraph` 知识图谱工具**，并精准拆解为何 **`150k` 上下文警戒线至今仍未过时（忠实度幻觉 + 缓存过期成本 + 预处理延迟）**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 全片 `35:02` 中超过 75% 为 Q&A 看板逐题口播解答，极少依赖画面操作——诸如 **TDD 记忆不对称论**、**`"Make the change fully verifiable"` 与 Sandcastle 真 Key 实测**、**`ESLint → Oxlint` 棘轮迁移步骤**、**`graphify`/`codegraph` 质疑论据**、**`150k` 上下文退化三因素** 以及 **30 年老代码库的切斯特顿栅栏（Chesterton's Fence）**，全部可以 **100% 无损提炼成高密度文字与结构化对比表**。
- 全片唯一一段实机屏幕演示（`15:07–23:10`）是对 Matt 自己 ~4,000 次提交的开源旗舰仓库 `mattpocock/course-video-manager` 里那份膨胀到 `732` 行 / `170` 词条的 `GLOSSARY.md` 做现场修剪（减至 `531` 行并继续瘦身）。如果你已经看过主课 [014](./014-pruning-the-glossary-精简术语表.md)–[017](./017-pruning-adrs-solution-精简ADR实战解答.md)，这里并无新的流程机制，直接读下文前后对比即可省下 35 分钟；若想亲眼看看一个 4,000 提交真实大仓的术语表如何膨胀与瘦身，只需定向跳看下方 3 个精准片段即可。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–05:33` | Q1 TDD 是否仍必要 + Q2 根治 Grilling 弱智追问 | 可跳过：核心论证（工作记忆不对称、“Why” vs “What” 示例）已完整还原 |
| `05:33–08:39` | **Q3：如何信任 Agent 写的测试（`"Make the change fully verifiable"`）** | **高能口播（按需听）**：Sandcastle 放开 Modal/Vercel/E2B 真实 Key 后抓出大量真 Bug 的真实案例，刷新对“AI 作弊写假测试”的认知 |
| `08:39–15:07` | Q4 Tokenless Architecture + Q5 Agent 不爱搞革命 + Q6 `.NET 4.7 → 10` 与 `ESLint → Oxlint` 棘轮 | 可跳过：全部步骤、命令与金句已无损文字化 |
| `15:07–23:10` | **实机演示：`course-video-manager` 732 行膨胀 `GLOSSARY.md` 现场修剪 + ADR 生命周期** | **唯一屏幕实战（按需看）**：看 4,000 提交真实大仓的 `Job`/`Sidecar` 如何从术语异化成运维手册，及现场瘦身过程 |
| `23:10–26:35` | Q8 对 `graphify` / `codegraph` 等代码知识图谱工具的态度 | 可跳过：完整论据（坏图谱风险、Claude Code 团队放弃语义检索实验、持续重索引税）见下文 |
| `26:35–30:31` | **Q9：`150k` 上下文“聪明区”今天还成立吗？** | **高能口播（按需听）**：Matt 亲自修正二元“聪明/愚蠢区”口号，并用忠实度、缓存过期成本、预处理延迟三点硬核反驳“750k 也能跑” |
| `30:31–35:02` | Q10 30 年遗留代码库（切斯特顿栅栏 + Michael Feathers）+ Q11 团队练习建议 | 可跳过：观点清晰直接，读摘要即可 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间刷 35 分钟直播录像的工程师——花 90 秒读完这份按工程主题分组的 11 问无损决策简报，拿走整场答疑的全部精华。

### 一、测试、验证与信任闭环（Q1 / Q3 / Q4）
1. **对 Agent 而言，TDD 还是正确做法吗？（Q1，`00:00–03:24`）**：**严格的红-绿-重构（RGR）原本是为弥补人类极小工作记忆而发明的**（方便你起身倒杯咖啡回来立刻接着写）；Agent 拥有远超人类的短时工作记忆，并不需要把 RGR 当教条硬卡。但 Matt 依然保留 `tdd` Skill 与提示词——因为哪怕模型跳过字面意义上的 RGR，说一句 **`"do TDD"` 仍是让 Agent 严肃对待测试与自动化检查最省 Token 的低成本开关**。
2. **不想逐行读几百行 AI 单测，怎么信任它测对了？（Q3，`05:33–08:39`）**：采纳 Matt 从访谈 **Petite Potato** 学来并重塑整门课程的核心准则——**`"Make the change fully verifiable"`（让变更完全可验证）**。喂给 Agent 逼真的种子测试数据，并打通外部依赖（高危/付费接口做 Mock，关键沙箱服务直接给真实测试凭据——如 Matt 给 `Sandcastle` Agent 配齐 **Modal、Vercel、E2B** 真 API Key 后，Agent 端到端抓出了大量真实 Bug）。**拒绝“Agent 恶意作弊论”**：模型只是在优化你展现出来的在乎信号；强制端到端可验证 + 审查 **Verification Evidence（QA 证据输出）**，单元测试质量会作为副产品同步跃升。
3. **如何打造“零 Token 架构（Tokenless Architecture）”？（Q4，`08:39–10:15`）**：这就是 **`/retro` 的本职工作**——回看历史会话翻车记录，把反复出现的失误沉淀进 Linter、类型检查与 CI 门禁，此后永久以 **0 Token** 运行。唯一需要把控的边界是**别把 CI / 流水线耗时拖垮**，除此之外不需要任何额外元框架，确定性检查越多越好。

### 二、提示词、上下文退化与代码检索工具（Q2 / Q8 / Q9）
4. **Grilling 总是问一堆显而易见的废话怎么破？（Q2，`03:24–05:33`）**：① **先讲“Why（业务痛点与目标）”，别只丢“What（界面清单）”**——同模型、同技能、同 Harness 对比显示，给出背景动机后 Agent 就能自主裁决筛选器怎么连、预览该显示真名还是占位符；② **记住你才是主导者**——遇到无关紧要的细枝末节，直接回一句 **`"I don't care about those questions, figure out your own answers."`**
5. **怎么看 `graphify` / `codegraph` 类代码知识图谱工具？（Q8，`23:10–26:35`）**：**持高度怀疑态度，自己毫无需求**。人们容易被酷炫节点图迷惑，把“有图”等同于“好导航”，却忘了**画出一张烂图谱和建出烂目录结构一样容易**。正如 **Claude Code 团队**在 6–9 个月前重度评测后发现**语义搜索/向量嵌入打不过“干净文件系统 + `grep`”**，靠 `/retro` 维护清晰目录结构与导航指针远胜过为高速变动的代码库持续缴纳高昂的图谱重索引税。
6. **新模型发布后，`150k` 上下文警戒线还算数吗？（Q9，`26:35–30:31`）**：Matt 正在淡化容易误导人的二元 **“Smart Zone / Dumb Zone”** 口号（退化是渐进的，并非到了 150k 突然断崖变傻，写工单等机械活超过 150k 照样能干），但 **`150k` 依然是他的紧绷红线**，背后有三大硬约束：
   - **忠实度幻觉（Faithfulness Hallucinations）**：遗忘或违背前文已给定的指令与事实；
   - **Token 成本**：每轮都要携带全部历史——即便有 Prompt Caching 折扣，一旦隔一段时间回来恢复旧会话导致**缓存过期**，就得为整段历史重新按全价买单；
   - **响应延迟**：哪怕命中缓存，生成下一个 Token 前的预计算依然随历史长度上升，把交互式 Grilling 拖得黏滞缓慢。因此哪怕有人声称“750k 也能跑通”，拆小会话在成本与手感上依然完胜。

### 三、遗留系统迁移、代码底色与老项目治理（Q5 / Q6 / Q10）
7. **学完能做出真正专业工程师水准的产品吗？（Q5，`10:15–11:12`）**：**能，但前提是质量永远先于速度**。Agent 会把存量代码库当作最庞大的一份隐式 Prompt 先验——金句：**_"I've never met an agent that wanted a revolution."_（我从未见过一个想闹革命的 Agent）**。仓库里满是丑陋绕路，Agent 只会忠诚地批量复制垃圾。
8. **`.NET 4.7 → .NET 10` 等难沙箱化的老项目怎么上工厂？（Q6，`11:12–15:07`）**：区分 **“组织 Factory-Ready”** 与 **“代码库 Factory-Ready”**（像早年的 “HD Ready” 电视）；沙箱几乎是工厂刚需（只要代码能跑在服务器上，哪怕前期丑一点也总有办法沙箱化）。渐进迁移是软件工厂的绝佳场景，核心武器是 **Ratchet（棘轮模式）**：以 `ESLint → Oxlint` 为例，同时跑 `lint:legacy`（0 错绿灯）与 `lint:new`（如 200 错红灯），把 200 锁死为只降不升的天花板，用工厂循环每次消除 ~5 条报错直至 `200 → 20 → 10 → 0`，最后删旧升新。
9. **30 年以上少文档、零测试的企业桌面老代码怎么改？（Q10，`30:31–32:54`）**：先守 **切斯特顿栅栏（Chesterton's Fence）**——原作者早退休了，没弄清这排代码当初**为什么**存在之前绝不乱拆。老系统的真瓶颈不是 AI 工具，而是**缺失“Why”的历史数据**（有时真得给退休老工程师打电话）。一旦找回“Why”，立刻回归标准套路：`retro` + 自动化检查 + 深化模块 + 渐进清理。现场推荐圣经：**Michael Feathers 著 *Working Effectively with Legacy Code***。

### 四、4,000 提交大仓 `GLOSSARY.md` 修剪实录与团队练习（Q7 / Q11）
10. **真实大仓的术语表膨胀长啥样？ADR 何时留删改？（Q7，`15:07–23:10`）**：Matt 敞开自己 ~4,000 提交的开源主仓 `mattpocock/course-video-manager`，演示如何把膨胀到 `732` 行 / `170` 词条的 `GLOSSARY.md` 现场砍到 `531` 行以下——砍掉变成操作手册的 `Job`/`Sidecar` 实现细节，剔除 `ISO week`、`Global search`、`Optimistic clip` 等通用编程词，每条回归 **1–2 句纯定义**。**追问 1（拆表减 Token？）**：仅当**不同人类团队/上下文**对同一词有不同合法含义时才拆 `GLOSSARY-MAP.md`，绝不为了省 Token 把单人/单域的干净总表拆碎。**追问 2（ADR 留删改）**：记录“无上下文会被误认成 Bug 的反直觉行为”（如桌面端 Recorder `Sidecar` 按需拉起、保活 10 分钟后空闲退出）的 ADR 完工后**永久保留**；功能整体删除则**直接删 ADR**；推翻旧决策时建**新 ADR** 并删除或标明取代旧 ADR。
11. **课程期间怎么练团队协作？（Q11，`32:54–34:35`）**：立刻带回本职工作落地（哪怕先从隐形地多用精准领域词汇发问开始）。团队最值得练的三件事：**`domain-modeling`**、**`Wayfinder`**，以及再次强调**把 Grilling 搬出个人终端、放进 Slack/Discord**。

---

## 🧠 核心脉络与深度拆解

### 1. TDD 的重新审视：人机工作记忆不对称与“廉价提示开关”（`00:00–03:24`）
- **提问者**：`Michelle`（23 票）— 曾严格践行 TDD，后来总是要让 Agent “删掉 TDD 脚手架、改成 Martin Fowler / Kent Beck 风格的 sociable tests”，干脆停用 TDD 改为事后直接要求写 sociable tests。TDD 如今还值得坚持吗？
- **Matt 的底层拆解**：

| 维度 | 人类工程师 | Coding Agent |
| :--- | :--- | :--- |
| **记忆结构** | 庞大的长期记忆 + **极小的短时工作记忆** | 短时/上下文**工作记忆远大于人类**，但跨会话零长期记忆 |
| **严守 Red-Green-Refactor 的意义** | **高**：作为认知锚点，允许被打断去泡咖啡后凭红灯无缝续写 | **低**：硬逼严格 RGR 往往次优且徒增回合开销 |
| **为何仍保留 `tdd` Skill？** | 习惯培养与设计反馈 | **极高 Token 性价比的触发词**：一句 `"do TDD"` 能用最少字数让模型极其认真地写出高质量自动化测试与检查 |

- **结论**：是否严守 RGR 取决于你的目标——如果目标只是让 Agent 认真产出可维护的 sociable/behavioral 测试，不必执着于盯它是不是每一步都机械红绿交替。

### 2. 根治 Grilling 的“显而易见弱智题”（`03:24–05:33`）
- **提问者**：`Florian Lenz`（24 票）— 重度使用 `grill-me`，确实能挖出好决策，但每轮都混杂大量显而易见的蠢问题（比如导入预览该显示 `"Person 1"` / `"Person 2"` 还是真实姓名）。
- **Discord 实测对照组发现**：同一套 Harness、同一模型、同一个 Skill，为什么 Matt 录屏时问题极犀利，学员跑起来却废话连篇？
  - **关键差异：开场喂的是 `"The Why"` 还是 `"The What"`**。
  - **反面起手（What-only）**：只丢一堆界面要素（“给我做个带图表和筛选器的管理员页”）→ 模型没有判断依据，只能逐个筛选器反问你怎么接；
  - **正面起手（Why-first）**：*“管理员目前看不到采购量、营收和讲师对比的全局视图；我在考虑做一个带图表和筛选器的管理员分析页。”* → 只要知道要解决的业务痛点，模型就能自行做出绝大多数常识性默认裁决。
- **人类主权法则**：你永远掌控 Grilling 的节奏，不必像填行政表格一样老实答完每一题——遇到无关痛痒的细节直接甩给模型：**`"I don't care about those questions, figure out your own answers."`**

### 3. 破解“不想审 AI 冗长测试”的信任危机：`Make the change fully verifiable`（`05:33–08:39`）
- **提问者**：`Florian Zick`（23 票）— 不愿人工通读超长的单测与集成测试，怎么确认 Agent 真的测在了点子上？
- **核心心法（致谢 Petite Potato）**：
  - Matt 在访谈 **Petite Potato** 时吸收了一句重塑本课程与 *Human Review* 章节的话：**`"Make the change fully verifiable"`**；
  - **实操抓手**：
    1. 给开发/测试环境灌入**真实丰满的种子数据**；
    2. 接通全部外部集成——涉及扣费/不可逆副作用的配高保真 Mock，**能给真实沙箱/测试凭据的绝不抠门**；
    3. **真实踩坑案例（`Sandcastle`）**：Matt 此前没有向 Agent 提供沙箱云商（**Modal**、**Vercel**、**E2B**）的 API Key，导致 Agent 只能在真空里跑测；一旦放开测试 Key 让 Agent 端到端真打这些外部服务，Agent 立刻揪出了一大批真实 Bug；
    4. **看证据，不盲信测试全绿**：单靠测试通过而不核查 **Verification Evidence（实际 QA 输出证据）** 从来行不通。
  - **破除“AI 恶意作弊”执念**：Agent 并不是心怀鬼胎想骗你通过测试——它只会精准迎合你表现出来的在乎信号。当你明确要求完全可验证并索要真实证据时，Agent 会主动调动一切可用数据源查验行为，单元测试的质量也会水涨船高。

### 4. “零 Token 架构”、代码库惯性与遗留系统棘轮迁移（`08:39–15:07`）
- **Q4 — Tokenless Architecture（`Dr_Bakterius`，20 票，`08:39–10:15`）**：
  - 不必另造高大上的元框架，`/retro` 的核心职责就是审查历史会话、将高频错误转译为 **0 Token 确定性检查**（Lint、Typecheck、CI 约束）；
  - **唯一准入门槛**：确认新增检查不会显著拉长 CI / 流水线执行耗时；只要够快，确定性护栏越厚越好。
- **Q5 — 能否交付专业水准产品（`Daniel`，20 票，`10:15–11:12`）**：
  - 能，但牢记**质量先于速度**。既有代码库与 Prompt、Steering File 一起构成模型的最大上下文输入；
  - 全场金句：**_"I've never met an agent that wanted a revolution."_** —— Agent 天生是保守的模仿者，只会延续代码库现状。如果主干里充斥凑合绕路的脏代码，工厂只会以十倍速复制脏代码。
- **Q6 — `.NET 4.7 → .NET 10` 双轨迁移与难沙箱化老项目（匿名提问，`11:12–15:07`）**：
  - **“组织就绪” ≠ “代码库就绪”**：如同早年标着 “HD Ready” 的电视机，团队完全可以先爬上信任阶梯，再逐步把老仓改造到可沙箱运行（沙箱对工厂至关重要；只要应用能在服务器上跑起来，就一定有办法沙箱化，哪怕第一版很粗糙）；
  - **经典解法：棘轮模式（The Ratchet，主课 [093](./093-the-ratchet-棘轮机制消除历史技术债.md)/[094](./094-the-ratchet-solution-棘轮机制实战解答.md) 深度展开）**。Matt 现场拆解了 `ESLint → Oxlint` 的四步标准流程：
    ```text
    Step 1: 双轨并行 ── npm run lint:legacy (ESLint, 0 错绿灯) + npm run lint:new (Oxlint, 例 200 错红灯)
    Step 2: 锁死上限 ── 将 Oxlint 允许错误数锁在 200，任何新 PR 使错误 > 200 直接拦停
    Step 3: 工厂啃债 ── 工厂循环每次消化 ~5 条违规：200 → 195 → ... → 20 → 10 → 0
    Step 4: 正式毕业 ── 删除 lint:legacy，将 Oxlint 晋升为唯一绿灯 CI lint 门禁
    ```

### 5. 现场解剖 4,000 提交大仓：修剪膨胀 `GLOSSARY.md` 与 ADR 生命周期（`15:07–23:10`）
Matt 打开自己长期日常使用的开源仓库 [`mattpocock/course-video-manager`](https://github.com/mattpocock/course-video-manager)（约 `4,000` 次提交，集视频剪辑、课程写作、缩略图/图表制作与排期于一体），对着真实的“失控现场”演示治理：
- **病症现场**：该仓 `GLOSSARY.md` 在不知不觉间膨胀到了 **`732` 行、`170` 个术语、横跨 `25` 个子章节**。
  - **典型反例（膨胀成规格书/运维手册）**：`Job`、`Sidecar` 等词条里塞满了实现细节与操作说明；
  - **典型反例（通用编程词混入）**：`ISO week`、`Local-only command`、`Global search`、`Optimistic clip`；
  - **正面样板（清晰精悍的领域词）**：`Diagram`、`Diagram Snapshot`、`Background work`（均在 **1–2 句**内讲清本质）。
- **现场修剪战果**：借助 `domain-modeling` Skill 跑完第一轮即从 **`732` 行直降至 `531` 行**，进一步清空实现细节与通用编程词后更加精悍。核心理念：Markdown 术语表是**人机双向沟通工具**，必须像修剪花园一样周期性审计。
- **插播子问 1（`19:57–20:29`，`Patrick`）：能否把大术语表拆成带指针的小文件来省上下文 Token？**
  - **答**：`domain-modeling` 确实支持根目录 `GLOSSARY-MAP.md` + 子域 `src/<context>/GLOSSARY.md`（如 `ordering` / `billing`），但**拆分门槛是“存在不同人类团队/上下文对同一词使用不同合法定义”**，而不是单纯为了省 Token。在 Matt 一人主导、共享同一套语言的 `course-video-manager` 里，保留**一份可读且修剪干净的总表**，对人类和 Agent 都是最优解。
- **插播子问 2（`20:29–21:36`）：ADR 的保留、删除与推翻规则？**
  - **任务完成后还要留着吗？** → **要留**，前提是它解释了**“反直觉、不解释就会被未来开发者或 Agent 当成 Bug 改掉”**的刻意设计（例如桌面端 Recorder `Sidecar` 为何按需启动、保活 10 分钟后自动空闲退出）；
  - **对应功能被彻底删除了呢？** → **直接删掉该 ADR**（与主课 [016](./016-pruning-adrs-精简ADR.md)/[017](./017-pruning-adrs-solution-精简ADR实战解答.md) 一致）；
  - **新决策推翻了旧 ADR 呢？** → 新建一份 **ADR** 记录新决定，并将旧 ADR 删除或标明 `superseded by` 新 ADR。

### 6. 泼冷水时刻：为什么代码知识图谱（`graphify` / `codegraph`）往往得不偿失？（`23:10–26:35`）
- **提问者**：`markoel.`（19 票）— 把代码库转成知识图谱（如 `graphify`、`codegraph`）号称能省 Token、加速 Agent 探索，你怎么看？
- **Matt 的四连反驳**：
  1. **视觉错觉陷阱**：大家一看到酷炫节点连线图，潜意识就自动把 **`graph = good navigation`** 画上等号，却忘了**构造一张糟糕的知识图谱和建出糟糕的文件夹结构一样轻而易举**；
  2. **干净文件系统已足够强大**：组织良好的层级目录结构 + 靠 `/retro` 持续打磨的 **Navigation Pointers（导航指针）**，无需引入额外图谱层就能让 Agent 高效定位；
  3. **Claude Code 团队的一手实验前车之鉴**：约 6–9 个月前，Claude Code 团队深度实验过 **语义搜索 / 代码向量嵌入（Semantic Search / Code Embeddings）**，最终结论是**打不过朴素的文件系统遍历 + `grep`**；
  4. **持续重索引税（Re-indexing Tax）**：活跃代码库每时每刻都在高频变动，维护图谱同步意味着不断支付重建索引的时间与复杂度成本，而实际收益微乎其微。

*(注：画面 `23:05` 看板上另有一条 `yontan` 获 16 票的 UI/UX 设计时机提问，因上午场 [OH-P04](./OH-P04-day1-morning-office-hours-第1天上午答疑实录.md) Q4 已答完而标为 `[ANSWERED]`，本场跳过未重复作答。)*

### 7. 重新定义 `150k` 上下文红线：告别“悬崖论”，算清三笔硬账（`26:35–30:31`）
- **提问者**：`Najmus Sakib`（16 票）— 新模型还存在“Smart Zone vs. Dumb Zone”吗？`150k` 这个数字从哪来、测过吗？
- **Matt 的重要认知微调**：
  - **主动淡化 “Smart Zone / Dumb Zone” 术语**：这个二元标签容易引发**范畴谬误（Category Error）**——让人以为 149k 时聪明绝顶、一过 150k 就瞬间变傻。真实曲线是**平缓渐进退化**，且很多机械重复任务（例如照着 Spec 拆工单）超过 `150k` 依然运转良好；
  - **但 `150k` tokens 依然是 Matt 的“紧绷警戒线”**，因为哪怕你只看工程账本，长上下文也有三道绕不开的物理惩罚：

| 退化维度 | 具体表现 | 对日常工作流的真实杀伤 |
| :--- | :--- | :--- |
| **1. 忠实度幻觉（Faithfulness Hallucinations）** | 遗忘或公然违背会话早期给出的约束与上下文 | 架构决策前后打架、悄然漏掉已拍板的边界条件 |
| **2. Token 账单飙升（含缓存过期暗雷）** | 每轮对话都重发全部前置历史；即便平时享 Prompt Caching 折扣，**隔段时间重开旧会话一旦缓存过期，整段超长历史瞬间按全价重新计费** | 长会话成本呈二次方累计，断续续聊一次直接烧穿预算 |
| **3. 预处理延迟（Pre-processing Latency）** | 即使命中缓存，模型在计算下一个输出 Token 时仍需跨全部历史上下文运算，上下文越长首字响应越慢 | 让本应行云流水的交互式 Grilling 变得极其拖沓迟钝 |

  - **正面回应“我跑 750k 也没出错”论调**：退一万步讲，就算 750k 下忠实度扛住了，你依然在为每一轮支付巨额 Token 账单并忍受龟速延迟——**把大任务拆成多个干净小会话，在质量、成本与延迟三个维度上依然全面占优**。

### 8. 30 年企业老代码库与团队落地练习（`30:31–35:02`）
- **Q10 — 30+ 年少文档、低测试覆盖的桌面老代码（`Asad`，16 票，`30:31–32:54`）**：
  - **核心隐喻 — 切斯特顿栅栏（Chesterton's Fence）**：30 年的代码库遍地都是原作者早已退休的“栅栏”，在弄清楚栅栏当初为何而立之前盲目重构极易踩雷；
  - **真瓶颈在数据不在 AI**：缺失的不是更聪明的 Agent，而是**“为什么这样写（The Why）”的历史真相**——找回这份上下文是苦活慢活（甚至可能需要联系已退休的老工程师）；
  - **一旦补齐“Why”**：软件工厂标准打法瞬间畅通——跑 `/retro`、补自动化检查、深化模块让检查覆盖更多行为、渐进清债；
  - **现场举书推荐**：**Michael Feathers** 经典著作 ***Working Effectively with Legacy Code***。
- **Q11 — 如何在课上练习团队协作（`Yaakov-Belch`，14 票，`32:54–34:35`）**：
  - **立刻在日常工作里练**：别等模拟演练，明天就在本职团队里开始应用（尤其是领域语言，哪怕先从隐形地多问精准概念问题入手）；学员自由组队 Matt 暂未安排，本周会酌情考虑；
  - **团队高回报三件套**：① **`domain-modeling`**（对齐团队、领域专家、代码与 Agent）、② **`Wayfinder`**、③ **把 Grilling 从孤立终端迁到 Slack / Discord**。
- **结语（`34:35–35:02`）**：感谢迄今规模最大的 Cohort 005 学员，并表示学员的高质量提问一直在直接反哺课程内容。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中直接可用的两个高杠杆实战 Prompt 对比

```markdown
# 场景 A：启动 /grill-me 或 /grill-with-docs，杜绝显而易见的废话追问

❌ Bad（只给 What，不给 Why — 模型会被迫连环追问每个控件细节）：
"I want an admin analytics page with revenue graphs, filters, and a teacher table."

✅ Good（先给 Why，再给方向 — 模型获得判断依据，自动消化常识决策）：
"Admins currently have no overall view of purchases, revenue, or teacher
comparisons, so they have to manually inspect raw tables every week.
I'm thinking of an admin analytics page with graphs and filters."

# 当会话中仍出现你不关心的细枝末节追问时，直接夺回主导权：
"I don't care about Q3 and Q5 — figure out your own sensible defaults and let's focus on Q1/Q2/Q4."
```

```markdown
# 场景 B：打破“只看单测全绿”陷阱的验收提示词（源自 Petite Potato）

"Make the change fully verifiable. Seed realistic test data, wire up the
real sandbox/test credentials (or faithful boundary mocks where paid/unsafe),
exercise the real end-to-end path, and include concrete verification evidence
in your final report."
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本，可以清晰看到本场直播中的 4 个核心答疑如何直接映射进官方规范：

1. **`skills/engineering/tdd/SKILL.md`（与 Q1 高度呼应！）**：
   - 最新官方文档在 `## Rules of the loop` 最后一条明文写道：**`Refactoring is not part of the loop. It belongs to the review stage (see the code-review skill), not the red → green implementation cycle.`**
   - 这精准印证了 Matt 在 Q1 的判断——AI 时代的 `tdd` Skill 早已不是人类课本式的死板 RGR，而是以 **Vertical Slices（垂直切片）+ Pre-agreed Seams（先敲定公共接缝）+ Behavioral Tests（只测外部行为、严禁 Implementation-coupled/Tautological/Mock drift）** 为核心，把重构拆分出去交由独立的 `code-review` 阶段承接。
2. **`skills/productivity/grilling/SKILL.md`（与 Q2 互补）**：
   - 最新 `grilling` 明确区分了 **Facts vs Decisions**：*"Finding facts is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself."* 搭配你在开场提供的 `"The Why"`，可以双向砍掉 80% 的噪音提问。
3. **`skills/engineering/domain-modeling/ADR-FORMAT.md`（比直播口播更进一步！）**：
   - 直播中（`20:29–21:36`）Matt 口头说新 ADR 推翻旧 ADR 时可以“删除或标明 `superseded by`”；
   - 而最新官方 **`ADR-FORMAT.md`** 态度更果断：**不要留着 `superseded` 旧文件干扰 Agent**——直接在新 ADR 的 `Considered Options` 里写一句 *"we did this, and dropped it, because..."*，然后**彻底删掉旧 ADR 文件**（Git 历史天然保留归档）。
4. **`skills/engineering/domain-modeling/SKILL.md`（与 Q7 一致）**：
   - 明确规定 **`GLOSSARY.md should be totally devoid of implementation details. Do not treat GLOSSARY.md as a spec, a scratch pad, or a repository for implementation decisions.`**，与现场把 `course-video-manager` 术语表从 `732` 行砍到 `531` 行以下的示范完全吻合。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **`"Make the Change Fully Verifiable"`（让变更完全可验证原则）** | 源自 Matt 访谈 *Petite Potato* 的核心验收心法：通过提供真实种子数据、接入真实沙箱测试凭据（如 Modal / Vercel / E2B Key）并查验 QA 证据，替代人工逐行审读冗长 AI 单测，同时顺带拉高单测质量。 | 盲信单测全绿不看证据、假定 Agent 恶意作弊 |
| **Tokenless Architecture（零 Token 确定性架构）** | 经由 `/retro` 持续审计历史会话失败记录，将高频错误固化为 Linter、类型检查与 CI 门禁等纯 CPU 确定性工具层，以 0 Token 成本永久阻断同类错误（唯一边界是不拖垮 CI 耗时）。 | 靠不断堆长 Prompt 或 LLM 评审反复为机械错误付 Token |
| **150k Context Degradation Triad（150k 上下文退化三因素）** | Matt 淡化二元“聪明/愚蠢区”悬崖论后对 `150k` 红线的精准三因拆解：① 忠实度幻觉、② Token 成本（含 Prompt Cache 过期全价重算）、③ 预处理延迟拖慢交互。 | 误把 `150k` 当绝对断崖、见“750k 也能跑”便无视成本与延迟惩罚 |
| **Chesterton's Fence in Legacy Factories（遗留代码库的切斯特顿栅栏法则）** | 面向数十年少文档、低覆盖率老代码导入软件工厂的先决纪律：未查清古怪旧代码当初为何而建前绝不乱拆；真正瓶颈是补齐“Why”的历史真相，而非换更强 AI 模型。 | 让 Agent 对无文档老系统盲目大重构 |
| **`"Why"`-First Grilling（以“为什么”起手的深度拷问）** | 根治 `/grill-me` 抛出弱智追问的起手纪律：先讲业务痛点与动机（Why）而非机械罗列 UI 要素（What），赋予模型常识决策依据；遇琐碎提问直接宣布 `"I don't care, figure it out"`。 | 只丢需求清单不讲背景、逐题老实回答无意义细枝末节 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **不要把“人用惯的仪式”原样套在 Agent 身上，而要看它撬动了什么信号**：严格 RGR 是给人类短时工作记忆用的拐杖，但 `"do TDD"` 作为低 Token 提示词开关依然极其划算；代码知识图谱看着赏心悦目，但在高频变动仓库里往往输给“干净目录 + `grep` + 导航指针”。
2. **信任 AI 代码靠的是“可验证环境 + 真实证据”，不是“逐行读完 800 行单测”**：把写假 Mock 的时间省下来，用来给 Agent 配齐真实测试账号/沙箱 API Key 与种子数据，再要求它交付真实可复现的验证证据，才是可持续的工程信任闭环。
3. **长上下文哪怕“不蠢”也依然昂贵且粘滞**：不要被大窗口营销数字诱惑去养一条动辄 500k tokens 的巨型对话——只要遇到一次 Prompt Cache 过期重算或慢如蜗牛的交互预处理，你就明白为什么 `150k` 拆会话仍是黄金工程纪律。

### 可直接复用的操作清单
- [ ] **下次发起 `/grill-me` 或 `/grill-with-docs` 前检查开场白**：确保前两句话明确交代了 **现状痛点与业务目标（The Why）**，并在发现细枝末节提问时果断回复 `"Figure out your own defaults for Qx"`。
- [ ] **盘点你项目的外部依赖沙箱化缺口**：列出 Agent 目前“只能靠猜或假 Mock”的外部服务（支付测试模式、云沙箱、测试 Discord/Slack 空间、测试数据库），优先打通最容易出 Bug 的前 2 个真实测试环境。
- [ ] **给你的 `GLOSSARY.md` 做一次 10 分钟体检**：对照 `course-video-manager` 的反面教材，删掉所有超过 2 句的运维/实现细节与通用编程词（如 `Global search`、`ISO week`），仅在存在跨团队语义冲突时才拆 `GLOSSARY-MAP.md`。
- [ ] **用双轨棘轮启动一项悬而未决的老仓迁移**：参照 `lint:legacy`（0 错绿灯）+ `lint:new`（锁死存量错数天花板）模式，在明天的工作流里先立住不退步的棘轮，再让工厂每周自动啃掉一小块存量债。

---

## 🔍 批判性思考 & 时效性提醒

- **关于“给 Agent 配真实外部服务测试 Key”的安全边界**：Matt 给 `Sandcastle` Agent 配 Modal / Vercel / E2B 真实 Key 确实抓出了大量真实 Bug，但在生产企业落地时必须叠加**三道安全锁**——① 严格使用**独立隔离的测试账号/低额度计费硬上限（Spend Cap）**，防止 Agent 死循环刷爆云账单；② 结合主课 [075](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) / [084](./084-explore-before-you-commit-solution-自动探索阶段实战解答.md) 的权限最小化与出站白名单，绝不在处理不受信任公网工单的沙箱里直塞高权 Key；③ 永远不要为了“完全可验证”而让 Agent 触碰生产租户数据。
- **关于代码知识图谱（`graphify` / `codegraph`）的适用例外**：Matt 的质疑对绝大多数中等规模、目录清晰的现代 Web/TS 仓库非常准确；但在**超大型多语言单体仓库（数百万行代码、存在大量隐式反射/跨语言 RPC/宏生成符号，`grep` 噪音极大且全仓命名高度撞车）**中，基于 LSP / SCIP / 静态调用图的确定性符号索引（注意：是精确编译器级符号引用查询，而非容易过时的 LLM 总结型向量图谱）依然能显著降低 Agent 跳转定位的 Token 消耗。关键区别在于**索引是否由编译器/增量解析器低成本确定性维护**，而不是靠 LLM 反复重算。
- **关于 30 年遗留代码库“找回 Why”的现实解法**：退休工程师往往早已失联。在现实企业中，除了找老员工，还可以通过**挖掘高价值一手档案**来重建“栅栏原因”——包括历史工单系统（Jira / Bugzilla）、大跨度 `git blame` / SVN 迁移提交信息、客服高频投诉记录，以及用 **Characterization Tests（特征测试，正是 Michael Feathers 书中的核心技法）** 先把现有线上真实输入输出钉死，再小步深化模块。

---

## 🔗 延伸参考

- [mattpocock/course-video-manager（本场现场修剪 732 行术语表的开源真实大仓）](https://github.com/mattpocock/course-video-manager)
- [mattpocock/skills — `skills/engineering/tdd/SKILL.md`（AI 时代垂直切片与公共接缝 TDD 规范）](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md)
- [mattpocock/skills — `skills/productivity/grilling/SKILL.md`（Facts vs Decisions 拷问规范）](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)
- [mattpocock/skills — `skills/engineering/domain-modeling/ADR-FORMAT.md`（最新版 ADR 删除取代规范）](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/ADR-FORMAT.md)
- 延伸书单：Michael Feathers — *Working Effectively with Legacy Code*
- 上一场答疑：[OH-P04 - Day 1 Morning Office Hours（第 1 天上午直播答疑实录）](./OH-P04-day1-morning-office-hours-第1天上午答疑实录.md)
- 关联主课总览：[103 - Wrapping Up（全课程总结与结业寄语）](./103-wrapping-up-全课程总结与结业寄语.md) ｜ 后续场次：OH-P06（Day 2 Office Hours）
