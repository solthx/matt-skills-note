# 🎓 10 小时高密度冲刺教材与助教上课大纲（`013–103` + Office Hours）

> **学员起点**：已完成 `001–012`（Crash Course + Domain Language 前半段），日常高频使用 Coding Agent（Claude Code / Codex / Cursor 等），追求**工程级心智模型与落地杠杆**，跳过基础操作与废话。
> **冲刺目标**：在 **10 小时（600 分钟，含 64 分钟科学休息）** 内，借助助教的**「定向导学 → 0~k 题通关考核 → 纠偏入档 → 解锁下一课」**硬门禁机制，彻底吃透全部 91 节核心课（`013–103`）+ 6 场 Live Office Hours（`OH-P04`–`OH-P09`），做到能直接在真实仓库落地。

---

## ⚙️ 一、助教上课与闯关机制（TA Classroom Protocol）

本套伴学机制借鉴课程原著 `/teach` Skill 的认知科学原则（**Fluency ≠ Storage Strength**、**Desirable Difficulty 必要难度**、**Retrieval Practice 主动提取**、**Spacing 间隔回捞**、**Zone of Proximal Development 最近发展区**）：

```mermaid
flowchart LR
    A["1. 助教派发当前单元<br/>精确学习方式 + 跳看时间戳 + 聚焦提示"] --> B["2. 学员看视频 / 读笔记<br/>随时可中断提问答疑"]
    B --> C{"学员回复<br/>「看完了」"}
    C --> D{"本单元作业数<br/>k = 0 ?"}
    D -- "是 (k=0)" --> E["助教 2 句收束锚点<br/>记录进度并直接放行"]
    D -- "否 (k=1..2)" --> F["3. 助教出题（不翻笔记作答）<br/>情景判断 / 机制还原 / 跨模块回捞"]
    F --> G["4. 学员作答 → 助教严格批改<br/>Pass / Partial / Miss"]
    G --> H{"是否达标通过?"}
    H -- "未达标 / 有盲区" --> I["指出误区 + 精简追问 1 轮<br/>（或学员主动输入「跳过继续」）"]
    I --> G
    H -- "达标通过" --> J["5. 更新 PROGRESS.md<br/>若出现关键认知/纠偏写入 LEARNING-RECORDS.md"]
    J --> E
    E --> K["🔓 解锁下一单元"]
```

### 核心课堂规则
1. **单单元聚焦，严禁剧透跳级**：助教每次只布置**当前 1 个教学单元**（`U01`–`U52`）。在未完成当前单元的 `k` 道考核前，**不会提前解锁下一单元**（防止“看懂了”的流畅错觉掩盖没记住的真相）。
2. **`0 ~ k` 有限作业制（`k ≤ 2`）**：
   - **`k = 0`**：导论定调、纯选配或过场课（如 `036`、`046`、`076`、`103`，以及所有已折叠进 Solution 单元的 1 分钟 Problem 作业布置短片）——**不考废题**，确认读完后助教给 2 句锚点直接进下一单元。
   - **`k = 1`**：单核心概念/实操单元——1 道直击要害的**场景决策或机制题**（30–90 秒口头/短段即可答完，不写长文）。
   - **`k = 2`**：关键 `🔴 必看视频`、架构转折点或 **🏆 模块收官 Boss 单元**——含 1 道核心应用题 + 1 道**跨课/跨模块间隔回捞题（Spaced Callback）**。
3. **不翻笔记凭脑子答（Retrieval Practice）**：回答考核题时尽量**合上笔记直接写你的第一反应与判断依据**，哪怕只写关键词/要点也行；答错反而是建构长期记忆的最佳时刻。
4. **随时可用的课堂指令**：
   - `开始上课` / `继续上课`：读取 [`PROGRESS.md`](./PROGRESS.md)，立刻派发当前未通关单元。
   - `看完了` / `读完了`：触发本单元 `k` 道考核题（若 `k=0` 则直接收束并进入下一单元）。
   - `举个例子` / `没太懂 XXX`：暂停计时与考核，助教结合本仓 `notes/` 与 [`TEXTBOOK.md`](./TEXTBOOK.md) 拆解到懂。
   - `开急速模式`：若时间紧张，允许将 `🟡` 视频全部降级为仅读 `⚡ 无损精华总结`、`🔴` 视频 1.5x 倍速看，**但绝不跳过 `k` 题检索考核**。
   - `跳过这道题` / `先记着继续`：允许人工强行放行，但助教会在 [`LEARNING-RECORDS.md`](./LEARNING-RECORDS.md) 记为待回捞盲区，在下个模块 Boss 考里复测。
   - `查进度` / `今天先到这`：汇报已完成单元、用时偏差、薄弱点，并保存状态到 [`PROGRESS.md`](./PROGRESS.md)。

---

## ⏱️ 二、10 小时（600 分钟）全局时间预算总览

> **算账验证**：全部 91 节核心课原片总长 `412 分钟`，6 场 Office Hours 原片 `269 分钟`（合计 `11.3 小时` 裸看视频时间，还没算思考与内化）。通过 **「13 节 🔴 原片必看（116m）+ 29 节 🟡 精准时间戳跳看（~45m）+ 55 节 🟢 与 OH 只读 ⚡ 无损精华总结 + 75 道高频检索考核 + 64m 强制休息」**，把吸收密度拉满到 10 小时内：

| 时段 Block | 覆盖模块与课号 | 单元范围 | 课数 | 作业题数 | 学习 + 考核 | 强制休息 | 累计用时 |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Block 1** | 模块 1：领域语言、Glossary 与 ADR 收官（`013–018`） | `U01–U04` | 6 | 5 题 | `42m` | `8m` | `0h 50m` |
| **Block 2** | 模块 2：Wayfinder、原型与 Spec → Impl（`019–035`） | `U05–U14` | 17 | 16 题 | `108m` | `10m` | `2h 48m` |
| **Block 3** | 模块 3：三层评审、`/pr`、`/code-review`、`/retro`（`036–045`） | `U15–U19` | 10 | 7 题 | `50m` | `22m` 🍱 | `4h 00m` |
| **Block 4** | 模块 4：遗留代码拯救、深模块、Seams 与重构（`046–057`） | `U20–U26` | 12 | 10 题 | `82m` | `8m` | `5h 30m` |
| **Block 5** | 模块 5：自动化检查、Lint、变异测试与数据源（`058–072`） | `U27–U33` | 15 | 11 题 | `72m` | `8m` | `6h 50m` |
| **Block 6A** | 模块 6 上：GitHub Actions 五站自主工厂（`073–086`） | `U34–U41` | 14 | 12 题 | `73m` | — | `8h 03m` |
| **Block 6B** | 模块 6 下：生产基建 5 槽位 + 6 大工业任务 + 收官（`087–103`） | `U42–U49` | 17 | 9 题 | `69m` | `8m` | `9h 20m` |
| **Block 7** | 模块 7：Office Hours 精华萃取（`OH-P04`–`OH-P09`）+ 毕业 Boss | `U50–U52` + `FINAL` | 6 | 5 题 | `40m` | — | **`10h 00m`** |
| **总计** | **全课程 `013–103` + 6 场 Office Hours（100% 全覆盖）** | **52 单元 + 毕业考** | **97** | **75 题** | **`536m`** | **`64m`** | **`600m`** |

> **如何配合 [`TEXTBOOK.md`](./TEXTBOOK.md) 使用**：每进入一个新的 Block 前，先花 **1 分钟** 扫一眼 [`TEXTBOOK.md`](./TEXTBOOK.md) 对应模块的知识骨架图与速查表，建立“地图感”再进具体课次。

---

## 📋 三、逐单元上课节奏表（`U01` → `FINAL`）

> **图例**：
> - `🔴 全片必看`：优先看原视频（可开 1.25x），看完快速扫一眼笔记的「官方源码对照」与「核心取舍」。
> - `🟡 笔记 + 跳看`：先读笔记顶部 `⚡ 无损精华总结`（90 秒），再只点开表格标注的精确时间戳看视频高能段。
> - `🟢 只读笔记`：完全跳过原视频，读完笔记 `⚡ 无损精华总结`（必要时扫一眼核心表格）即可。
> - **Problem+Solution 合并原则**：1–2 分钟的纯布题视频（Problem）均已折叠进对应的 Solution 单元，扫一眼布题 TL;DR（0 作业）后直接进入 Solution，避免碎片化打断。

---

### Block 1 · 模块 1：领域语言、Glossary 与 ADR 收官（`013–018` · `42m` + `8m` 休）

| 单元 | 包含课次（点击直达笔记） | 学习方式 & 精准时间戳 | 预计用时 | 作业 `k` | 通关掌握目标 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`U01`** | [`013` Writing an ADR Solution](../notes/013-writing-an-adr-solution-编写ADR实战解答.md) | `🔴 全片必看`（`12:55`） | `18m` | `2` | 掌握“沟通发涩 → Scenario Testing”、泛词双边限定、以及用真实代码反推 ADR 三门槛 |
| **`U02`** | [`014` Pruning Glossary](../notes/014-pruning-the-glossary-精简术语表.md)（扫 TL;DR）+ [`015` Solution](../notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) | `🟡 笔记 + 跳看` `015`：`05:06–07:13` | `9m` | `1` | 会一刀砍掉实现词与硬编码数值，并在 50/50 命名纠结时用代码词频 + 零破窗拍板 |
| **`U03`** | [`016` Pruning ADRs](../notes/016-pruning-adrs-精简ADR.md)（扫 TL;DR）+ [`017` Solution](../notes/017-pruning-adrs-solution-精简ADR实战解答.md) | `🟡 笔记 + 跳看` `017`：`03:53–04:09` | `8m` | `1` | 理解为何必须**删旧 ADR**而非标 `Deprecated`，以及如何审 diff 拦下 AI 往 `AGENTS.md` 塞废约定 |
| **`U04`** | [`018` Q&A: Domain Language](../notes/018-qa-domain-language-领域语言答疑.md) + **🏆 M1 Boss** | `🟢 只读笔记` | `7m` | `1` | 掌握“前缀 → `GLOSSARY-MAP.md` 限界上下文”、术语变更在 `to-spec` 前合入，完成 M1 综合实战 |

> ☕ **强制休息 1（`8m`）**：离开屏幕喝水走动，清空工作记忆。

---

### Block 2 · 模块 2：跨会话规划、Wayfinder、原型与 Spec → Implement（`019–035` · `108m` + `10m` 休）

| 单元 | 包含课次（点击直达笔记） | 学习方式 & 精准时间戳 | 预计用时 | 作业 `k` | 通关掌握目标 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`U05`** | [`019` The Limits Of One Session](../notes/019-the-limits-of-one-session-单次会话的上下文极限.md) | `🟢 只读笔记` | `5m` | `1` | 说清 `150k` Dumb Zone 为何救不回来、手动拆分的 Catch-22 与 5 级保真度光谱 |
| **`U06`** | [`020` Charting The Way](../notes/020-charting-the-way-用Wayfinder绘制路线图.md) | `🟡 笔记 + 跳看` `03:11–07:44` | `11m` | `2` | 吃透 `/wayfinder` 三大铁律（Plan don't do / Map 是索引非仓库 / 战争迷雾 DAG）与 4 类决策票 |
| **`U07`** | [`021` Chart The Map](../notes/021-chart-the-map-绘制Wayfinder地图.md)（扫 TL;DR）+ [`022` Solution](../notes/022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) | `🔴 全片必看` `022`（`07:42`） | `14m` | `2` | 掌握首场绘图会话“锁死 Destination + 广度拷问不深挖 + 派发 AFK Research 落临时分支”的节奏 |
| **`U08`** | [`023` Grilling Ticket](../notes/023-grilling-ticket-拷问决策工单.md)（扫 TL;DR）+ [`024` Solution](../notes/024-grilling-ticket-solution-拷问决策工单实战解答.md) | `🟡 笔记 + 跳看` `024`：`01:23–02:07` | `7m` | `1` | 牢记即使只用 `5%` 上下文也必须 `/clear` 换新票，体验低上下文下抓术语偏差与迷雾毕业成新票 |
| **`U09`** | [`025` Grilling Ticket 2](../notes/025-grilling-ticket-2-拷问决策工单2.md)（扫 TL;DR）+ [`026` Solution](../notes/026-grilling-ticket-2-solution-拷问决策工单2实战解答.md) | `🟡 笔记 + 跳看` `026`：`00:09–03:23` | `7m` | `1` | 识别“错位保真度”（拒绝在纸面上盲锁第三方服务），会用 Prototypemaxxing 动态扩图并设兜底 |
| **`U10`** | [`027` Task Ticket](../notes/027-task-ticket-任务型工单与Wizard技能.md)（扫 TL;DR）+ [`028` Solution](../notes/028-task-ticket-solution-任务型工单实战解答.md) | `🔴 全片必看` `028`（`05:11`） | `11m` | `1` | 掌握 `wayfinder:task` 边界、`wizard` 密钥零进上下文隔离法与零泄露验活（含 PTY 4,095 字节坑） |
| **`U11`** | [`029` Prototype Ticket](../notes/029-prototype-ticket-原型工单.md)（扫 TL;DR）+ [`030` Solution](../notes/030-prototype-ticket-solution-原型工单实战解答.md) | `🟡 笔记 + 跳看` `030`：`05:26–07:03`、`07:35–09:38` | `11m` | `2` | 掌握技术探针原型“写死 4 条硬验收、脱离 `main`、证伪文档假设并把排雷清单写回工单”闭环 |
| **`U12`** | [`031` Finish The Map](../notes/031-finish-the-map-完成Wayfinder地图.md)（扫 TL;DR）+ [`032` Solution](../notes/032-finish-the-map-solution-完成Wayfinder地图实战解答.md) | `🔴 全片必看` `032`（`11:55`） | `17m` | `2` | 掌握 UI 原型多变体 + `Seed 100` 压测 + 主动降维收口、防供应商锁死护栏与扫零 `Not yet specified` |
| **`U13`** | [`033` Spec → Implement](../notes/033-spec-to-implement-从Spec到实现.md)（扫 TL;DR）+ [`034` Solution](../notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) | `🔴 全片必看` `034`（`11:39`，核心 `05:18–09:18`） | `17m` | `2` | 贯通 `/to-spec` → `/to-tickets` 纵向并发切片 → `/implement-spec` Worktree 并发，以及何时改用单真相源脚本让 Agent 爬山 |
| **`U14`** | [`035` Grill vs Wayfinder vs Ship First](../notes/035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md) + **🏆 M2 Boss** | `🟢 只读笔记` | `8m` | `2` | 牢记开局“二选一”（One-Shot vs `/grill-with-docs`），Wayfinder 仅作逃生舱；完成 M2 Boss + M1 回捞 |

> ☕ **强制休息 2（`10m`）**：模块 2 信息密度极高，彻底走开 10 分钟让大脑巩固 DAG 与保真度模型。

---

### Block 3 · 模块 3：三层评审体系、`/pr`、`/code-review` 与 `/retro`（`036–045` · `50m` + `22m` 午休）

| 单元 | 包含课次（点击直达笔记） | 学习方式 & 精准时间戳 | 预计用时 | 作业 `k` | 通关掌握目标 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`U15`** | [`036` The Three Kinds Of Review](../notes/036-the-three-kinds-of-review-三种代码评审层级.md) | `🟢 只读笔记` | `3m` | **`0`** | 建立三道刹车（Automated Checks → Automated Review → Human Review）全局心智图，**无作业直接放行** |
| **`U16`** | [`037` The PR Skill](../notes/037-the-pr-skill-PR技能设计与合并风险评估.md) + [`038`](../notes/038-running-the-pr-skill-运行PR技能练习.md)（扫）+ [`039` Solution](../notes/039-running-the-pr-skill-solution-运行PR技能实战解答.md) | `🟡 笔记 + 跳看` `039`：`00:00–00:35`、`01:45–03:13` | `13m` | `2` | 掌握 Human Review 的 **Speed × Priority** 双轴、单/双向门 × 爆炸半径评估，以及烂 PR 先打回自动审查的分诊术 |
| **`U17`** | [`040` The `/code-review` Skill](../notes/040-the-code-review-skill-双轴代码审查技能.md) + [`041`](../notes/041-testing-out-the-code-review-skill-试用代码审查技能.md)（扫）+ [`042` Solution](../notes/042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md) | `🟡 笔记 + 跳看` `042`：`02:44–04:44` | `13m` | `2` | 吃透双轴并行审查（Standards + Spec）、`AGENTS.md` vs `CODING_STANDARDS.md` 职责分家与 `and fix what you find` |
| **`U18`** | [`043` Why Retro](../notes/043-why-retro-为什么需要复盘技能.md) | `🟢 只读笔记` | `6m` | `1` | 掌握 Human Review 第三透镜 **Make It Matter**（永不留两次相同评论）与“机械进检查、判断进规范”分流律 |
| **`U19`** | [`044` Trying Out Retro](../notes/044-trying-out-retro-试用复盘技能练习.md)（扫 TL;DR）+ [`045` Solution](../notes/045-trying-out-retro-solution-试用复盘技能实战解答.md) + **🏆 M3 Boss** | `🔴 全片必看` `045`（`07:16`） | `15m` | `2` | 掌握留流程导向 PR 评论、严禁无脑套用 `/retro` 建议、清主干坏范例与 Branded Types 升维；完成 M3 Boss + M2 回捞 |

> 🍱 **中场大休 / 午休（`22m` · 已满 4 小时）**：前半程结束！已拿下领域语言 + 规划 + 评审三大基石。吃饭/闭目养神，下半场主攻**代码库架构 + 确定性护栏 + 自主软件工厂**。

---

### Block 4 · 模块 4：拯救遗留代码、深模块、Seams 与架构重构（`046–057` · `82m` + `8m` 休）

| 单元 | 包含课次（点击直达笔记） | 学习方式 & 精准时间戳 | 预计用时 | 作业 `k` | 通关掌握目标 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`U20`** | [`046` Rescuing A Legacy Codebase](../notes/046-rescuing-a-legacy-codebase-拯救遗留代码库.md) | `🟢 只读笔记` | `3m` | **`0`** | 锚定“代码库即 Agent 运行环境；Agent 天生战术编程，人类必须补位战略编程”，**无作业直接放行** |
| **`U21`** | [`047` A Language For Good Codebases](../notes/047-a-language-for-good-codebases-好代码库的通用语言.md) | `🟡 笔记 + 跳看` `02:55–04:52`、`07:10–08:06` | `13m` | `2` | 吃透 `codebase-design` 核心词表、深 vs 浅模块与信息隐藏如何从结构上消灭同义反复烂测试 |
| **`U22`** | [`048` Searching Shallow Modules](../notes/048-searching-for-shallow-modules-寻找浅模块练习.md)（扫）+ [`049` Solution](../notes/049-searching-for-shallow-modules-solution-寻找浅模块实战解答.md) | `🟡 笔记 + 跳看` `049`：`00:35–03:07` | `10m` | `1` | 会用 **The Deletion Test（删除测试）** 区分透传垃圾（删除内联）、重复拼装（向上加深）与合法小模块 |
| **`U23`** | [`050` Seams & Adapters](../notes/050-seams-and-adapters-接缝与适配器.md) + [`051`](../notes/051-making-legacy-code-testable-让遗留代码可测试.md)（扫）+ [`052` Solution](../notes/052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md) | `🟡 笔记 + 跳看` `052`：`00:39–02:15`、`04:15–04:58` | `14m` | `2` | 掌握 **Seam** 注入（`db` / `now`）与 Adapter 分诊（内存 SQLite 胜过虚空 Repository），以及“先过接口再动工”护栏 |
| **`U24`** | [`053` Enforcing Module Boundaries](../notes/053-enforcing-module-boundaries-强制模块边界.md) + [`054` Solution](../notes/054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) | `🔴 全片必看` `054`（`06:15`） | `14m` | `2` | 掌握用 `dependency-cruiser` 物理锁死多入口+私有子目录+测试走入口，以及**红队验活抓包 Agent 漏写规则** |
| **`U25`** | [`055` `improve-codebase-architecture`](../notes/055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) + [`056` Solution](../notes/056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md) | `🟡 笔记 + 跳看` `056`：`00:55–03:37` | `10m` | `1` | 理解 `git log` YAGNI 热点筛选、严禁早产接口的只读诊断报告，以及 `Request → Viewer` 纯值边界抽象 |
| **`U26`** | [`057` `implement-spec` For Refactors](../notes/057-implement-spec-for-refactors-用implement-spec做架构重构.md) + **🏆 M4 Boss** | `🔴 全片必看` `057`（`11:16`） | `18m` | `2` | 掌握 3 路并行 **Design It Twice** 合成 Hybrid 接口 + Spec DAG 大规模重构；完成 M4 Boss + M3 回捞 |

> ☕ **强制休息 3（`8m` · 已满 5.5 小时）**：深吸一口气，下一个 Block 是把“软约束”全面锻造成“硬确定性护栏”的核心章节。

---

### Block 5 · 模块 5：自动化检查、Lint、变异测试与数据源闭环（`058–072` · `72m` + `8m` 休）

| 单元 | 包含课次（点击直达笔记） | 学习方式 & 精准时间戳 | 预计用时 | 作业 `k` | 通关掌握目标 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`U27`** | [`058` Feedback Loops](../notes/058-making-bad-code-nearly-impossible-让坏代码几乎不可能出现.md) + [`059`](../notes/059-pruning-coding-standards-精简编码规范文档.md)（扫）+ [`060` Solution](../notes/060-pruning-coding-standards-solution-精简编码规范文档实战解答.md) | `🟡 笔记 + 跳看` `060`：`00:25–01:35`、`03:50–05:35` | `12m` | `2` | 牢记“确定性永远胜过非确定性”，会清 `CODING_STANDARDS.md` 沉积物（421→111 行）、善用 Gist 暂存计划与拆分 Skill 两半 |
| **`U28`** | [`061` First Automated Checks](../notes/061-our-first-automated-checks-第一批自动化检查.md) + [`062` Solution](../notes/062-our-first-automated-checks-solution-第一批自动化检查实战解答.md) | `🔴 全片必看` `062`（`07:45`） | `15m` | `2` | 吃透 Pre-Commit 胜过 Per-Edit、`5,000` Token 单文件限制 + **报错即动态 `AGENTS.md`**、`<3s` 预算与 Soft Gate vs CI Hard Gate |
| **`U29`** | [`063` Speeding Up Checks](../notes/063-speeding-up-our-automated-checks-加速自动化检查.md) | `🟡 笔记 + 跳看` `02:00–03:57` | `7m` | `1` | 掌握工具链换代（Biome + TS7 别名 + `depcruise --cache`）、避开 `depcruise` 静默 0 模块失效与移除 Vitest 保 `<1s` |
| **`U30`** | [`064` Custom Lint Rule](../notes/064-writing-a-custom-lint-rule-编写自定义Lint规则.md)（扫）+ [`065` Solution](../notes/065-writing-a-custom-lint-rule-solution-编写自定义Lint规则实战解答.md) | `🟢 只读笔记` | `7m` | `1` | 掌握用 `oxlint` 白名单自定义 AST 规则（`sql.raw()` 拦截动态串但放行静态模板）且报错自带正向替换指引 |
| **`U31`** | [`066` Mutation Testing](../notes/066-mutation-testing-变异测试实战.md)（扫）+ [`067` Solution](../notes/067-mutation-testing-solution-变异测试实战解答.md) | `🟡 笔记 + 跳看` `067`：`00:38–02:18` | `10m` | `2` | 掌握 Diff-Hunk 级变异测试反制 Agent 假绿水测试、放过无害等价变异体，以及放进 `AGENTS.md` 而非 `pre-commit` 的定位 |
| **`U32`** | [`068` Data Sources](../notes/068-data-sources-为Agent接入数据源.md) + [`069`](../notes/069-diagnosing-bugs-系统化Bug诊断循环.md)（扫）+ [`070` Solution](../notes/070-diagnosing-bugs-solution-系统化Bug诊断实战解答.md) | `🟡 笔记 + 跳看` `070`：`00:38–02:18` | `11m` | `1` | 吃透四层模型（`Model→Harness→Agent→Environment`）与 `/diagnosing-bugs` 铁律：**造出红灯闭环前严禁猜根因** |
| **`U33`** | [`071` Verifying Frontend Apps](../notes/071-verifying-frontend-apps-前端应用自动化验证.md)（扫）+ [`072` Solution](../notes/072-verifying-frontend-apps-solution-前端应用自动化验证实战解答.md) + **🏆 M5 Boss** | `🟡 笔记 + 跳看` `072`：`01:12–01:59` | `10m` | `2` | 掌握 `agent-browser`“读 DOM 拿是非、截图作 PR 证据”与 `AGENTS.md` 指针分层；完成 M5 Boss + M4 回捞 |

> ☕ **强制休息 4（`8m` · 已满 6h50m）**：所有「刹车」全部装配完毕！接下来 2.5 小时正式点火建造自主 **Software Factory**。

---

### Block 6 · 模块 6：自主 Software Factory 全链路、基础设施与 6 大工业任务（`073–103` · `142m` + `8m` 休）

#### Part 6A：GitHub Actions 教学级五站工厂（`073–086` · `73m`）

| 单元 | 包含课次（点击直达笔记） | 学习方式 & 精准时间戳 | 预计用时 | 作业 `k` | 通关掌握目标 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`U34`** | [`073` Our Factory's Goal](../notes/073-our-factorys-goal-软件工厂的目标与信任阶梯.md) + [`074` Sandboxing](../notes/074-sandboxing-the-factory-为工厂构建安全沙箱.md) | `🟢 只读笔记` | `9m` | `2` | 掌握 **Brakes→Accelerators**、Trust Ladder + Tokens-to-Value、五站自动合并红线，以及“本地 HITL / 远程沙箱 AFK（1 server = 1 bot）” |
| **`U35`** | [`075` Secrets & Permissions](../notes/075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) | `🟡 笔记 + 跳看` `00:56–01:31`、`03:50–04:40` | `7m` | `1` | 掌握为何必须配 `FACTORY_PAT` 打破 `GITHUB_TOKEN` 禁链式触发限制，以及 `explore`/`apply` 步级 Token 隔离 |
| **`U36`** | [`076` Running Your Own Agent](../notes/076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md) | `🟢 只读笔记` | `2m` | **`0`** | 知道换自有模型改 `.sandcastle/.../common.ts` 单点 + `cherry-pick` 防覆盖即可，**无作业直接放行** |
| **`U37`** | [`077` First Implementer](../notes/077-your-first-implementer-你的第一个自动实现者.md)（扫）+ [`078` Solution](../notes/078-your-first-implementer-solution-第一个自动实现者实战解答.md) | `🟡 笔记 + 跳看` `078`：`03:02–05:21` | `9m` | `1` | 理解单标签 `agent:implement` 跑通全套 Husky + 测试 + 变异 + 浏览器三视图却仍锁在 `Draft PR` 的原因 |
| **`U38`** | [`079` Splitting Build/Review](../notes/079-splitting-build-from-review-分离构建与审查阶段.md)（扫）+ [`080` Solution](../notes/080-splitting-build-from-review-solution-分离构建与审查实战解答.md) | `🔴 全片必看` `080`（`06:42`） | `12m` | `2` | 吃透**冷启动 Reviewer 刻意不读 PR 描述**的去偏原理、抓包 `.oxlintrc` 偷豁免，以及 `Rules wanted` 直喂 `/retro` |
| **`U39`** | [`081` Retro A Run](../notes/081-retro-a-run-对自主工厂运行做复盘.md)（扫）+ [`082` Solution](../notes/082-retro-a-run-solution-自主工厂运行复盘实战解答.md) | `🔴 全片必看` `082`（`08:46`） | `14m` | `2` | 掌握远程工厂 Actions 日志跨 Run `/retro`：用代码拼评消重复、化解 Hook/Reviewer 内战、拦截 AI 乱保内联注释 |
| **`U40`** | [`083` Explore Before Commit](../notes/083-explore-before-you-commit-提交前先做自动探索.md) + [`084` Solution](../notes/084-explore-before-you-commit-solution-自动探索阶段实战解答.md) | `🟡 笔记 + 跳看` `084`：`03:10–06:14` | `10m` | `2` | 掌握外部脏输入禁直通 `Implement`、双层防 Prompt 注入 + 读写分离 + Zod `strictObject` 与批量并发只读去重 |
| **`U41`** | [`085` Chaining Factory](../notes/085-chaining-the-whole-factory-串联整条软件工厂流水线.md) + [`086` Solution](../notes/086-chaining-the-whole-factory-solution-串联整条软件工厂实战解答.md) | `🔴 全片必看` `086`（`04:51`） | `10m` | `2` | 贯通 `Intake → Explore(三元 Verdict) → Implement → Review` 全链路、`FACTORY_PAT` 禁 `\|\| true` 假绿，见证激进 Reviewer 抓包作弊 |

#### Part 6B：生产基础设施 + 6 大工业任务白板设计 + 收官（`087–103` · `69m`）

| 单元 | 包含课次（点击直达笔记） | 学习方式 & 精准时间戳 | 预计用时 | 作业 `k` | 通关掌握目标 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`U42`** | [`087` Infra 5 Slots](../notes/087-what-infrastructure-do-i-need-软件工厂基础设施五要素.md) + [`088`](../notes/088-choosing-your-infrastructure-工厂基础设施选型练习.md)（扫）+ [`089` Solution](../notes/089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md) | `🔴 全片必看` `089`（`13:21`，重点 `02:26–04:39`、`06:32–08:06`、`11:25–13:21`） | `21m` | `2` | 掌握工厂 5 槽位（Runner 极度可丢弃、P1=Runner+Orchestrator、P2=Observability）、实时核价防过时、以及 3 次关键人类否决 AI |
| **`U43`** | [`090` Whiteboard Tasks](../notes/090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) + [`091`](../notes/091-improve-codebase-architecture-定时自动改进代码架构.md)（扫）+ [`092` Solution](../notes/092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) | `🟡 笔记 + 跳看` `092`：`00:54–03:16` | `9m` | `1` | 牢记 **`A run never waits for a human`**、标签查重 + 存量工单熔断，以及为何不能在同 Runner 内顺手做重重构 |
| **`U44`** | [`093` The Ratchet](../notes/093-the-ratchet-棘轮机制消除历史技术债.md)（扫）+ [`094` Solution](../notes/094-the-ratchet-solution-棘轮机制实战解答.md) | `🟢 只读笔记` | `6m` | `1` | 吃透棘轮三件套：`>5` 在途熔断、`On merge spawn another` 自适应拉式油门、`lint:all`/`lint:strict` 零失败自动毕业 PR |
| **`U45`** | [`095` Morning Rebase](../notes/095-the-morning-rebase-晨间自动Rebase任务.md)（扫）+ [`096` Solution](../notes/096-the-morning-rebase-solution-晨间自动Rebase实战解答.md) | `🟢 只读笔记` | `6m` | `1` | 掌握 1-to-N 扇出、零 Token 确定性脚本前置试跑、`--force-with-lease` 及不可解/Superseded 贴 `blocked` 斩死循环 |
| **`U46`** | [`097` Slow-Query Monitor](../notes/097-the-slow-query-monitor-慢查询监控工厂任务.md)（扫）+ [`098` Solution](../notes/098-the-slow-query-monitor-solution-慢查询监控实战解答.md) | `🟡 笔记 + 跳看` `098`：`02:05–03:43` | `7m` | `1` | 掌握生产遥测自愈模式：**Pull 优于 Push**（防告警洪峰烧 Token）+ 存量聚类去重 + `mild`/`severe` 分级派单 |
| **`U47`** | [`099` Prototyping](../notes/099-prototyping-工厂自动化原型生成.md)（扫）+ [`100` Solution](../notes/100-prototyping-solution-工厂自动化原型实战解答.md) | `🟡 笔记 + 跳看` `100`：`00:35–02:35` | `7m` | `1` | 掌握多轮异步原型环：禁合 Draft PR 自动预览 + `@agent` 追评重入，确立“原型即高保真 Spec 绝不直合” |
| **`U48`** | [`101` Factory Implement Spec](../notes/101-implement-spec-工厂级Implement-Spec设计.md)（扫）+ [`102` Solution](../notes/102-implement-spec-solution-工厂级Implement-Spec实战解答.md) | `🟡 笔记 + 跳看` `102`：`02:11–05:17` | `10m` | `2` | 吃透压轴 `v2` 并发架构：确定性代码算 Frontier + 每票独立 Runner 扇出 + 远端分支/评论外化笔记 + 汇聚屏障 + 专用 Merger Runner |
| **`U49`** | [`103` Wrapping Up](../notes/103-wrapping-up-全课程总结与结业寄语.md) | `🟢 只读笔记` | `3m` | **`0`** | 消化 Matt 对 6 大支柱的终极认知修正（Wayfinder 是油门、Review 是头号瓶颈），**无作业直接进入 Block 7** |

> ☕ **强制休息 5（`8m` · 已满 9h20m）**：核心 91 课（`013–103`）全部通关！最后 40 分钟萃取 6 场 Live Office Hours 里录播没讲的黄金实战洞察 + 终极毕业考。

---

### Block 7 · 模块 7：Live Office Hours 精华萃取 & 结业终极考（`OH-P04`–`OH-P09` · `40m`）

> **策略**：6 场直播原片总长 `4.5 小时`，在 10 小时冲刺内**绝不从头看原片**！统一只读每篇笔记顶部的 `⚡ 无损精华总结` + 关键 Q&A 结论（每两场 10 分钟），仅对特别戳中你痛点的 1 个专题按时间戳点看。

| 单元 | 包含课次（点击直达笔记） | 学习方式 | 预计用时 | 作业 `k` | 通关掌握目标 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **`U50`** | [`OH-P04` Day 1 上午](../notes/OH-P04-day1-morning-office-hours-第1天上午答疑实录.md) + [`OH-P05` Day 1 下午](../notes/OH-P05-day1-afternoon-office-hours-第1天下午答疑实录.md) | `🟢 读两篇 ⚡ 无损精华总结` | `10m` | `1` | 掌握 `150k` 红线三大硬约束（忠实度 + 缓存过期 + 预处理）、Why 先行、共享 Wiki（写历史不写现状）与多仓渐进披露 |
| **`U51`** | [`OH-P06` Day 2 上午](../notes/OH-P06-day2-morning-office-hours-第2天上午答疑实录.md) + [`OH-P07` Day 2 下午](../notes/OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md) | `🟢 读两篇 ⚡ 无损精华总结` | `10m` | `1` | 吃透 CodeHealth `9.5–10.0` 断崖、黑灯工厂因有状态代码库投毒的结构性失效、Home Repo 与 `personal-wiki` 模式 |
| **`U52`** | [`OH-P08` Day 3 上午](../notes/OH-P08-day3-morning-office-hours-第3天上午答疑实录.md) + [`OH-P09` Day 3 下午](../notes/OH-P09-day3-afternoon-office-hours-第3天下午答疑实录.md) | `🟢 读两篇 ⚡ 无损精华总结` | `10m` | `1` | 掌握非编码委托 `VECTOR` 6 步法、“Comments Considered Harmful”四分类棘轮清理与 Chesterton's Fence 护栏 |
| **`FINAL`** | **🏆 结业终极架构实战考（全课程融会贯通）** | 闭卷实战设计 | `10m` | `2` | 针对你的真实项目/团队，综合 6 大模块 + OH 产出可直接周一开工的 **4 周落地架构方案与刹车清单** |

---

## 🔗 配套教材导航
- **压缩精华导读与决策速查表**：[`study/TEXTBOOK.md`](./TEXTBOOK.md)
- **全课程 74 题分层闯关题库（含隐藏评分要点）**：[`study/QUIZ-BANK.md`](./QUIZ-BANK.md)
- **个人实时进度与闯关状态看板**：[`study/PROGRESS.md`](./PROGRESS.md)
- **个人认知沉淀与薄弱点记录（ADR 风格）**：[`study/LEARNING-RECORDS.md`](./LEARNING-RECORDS.md)
- **助教执行规范 Skill**：[`.agents/skills/course-ta/SKILL.md`](../.agents/skills/course-ta/SKILL.md)
- **235 词中英核心术语表**：[`GLOSSARY.md`](../GLOSSARY.md)
