# 097 - The Slow-Query Monitor（慢查询监控工厂任务）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `097 The Slow-Query Monitor.mp4` |
| **视频时长** | `01:19` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/software-factory`（`Ticket source`、`Trigger`、`Orchestrator`、`Runner`） |
| **前置 / 关联课次** | 上一课：[096 The Morning Rebase Solution](./096-the-morning-rebase-solution-晨间自动Rebase实战解答.md) ｜ 下一课：[098 The Slow-Query Monitor Solution](./098-the-slow-query-monitor-solution-慢查询监控实战解答.md) |
| **一句话结论（TL;DR）** | 1 分 19 秒白板布题短片：将软件工厂的输入从内部工单/定时维护拓展到**外部生产监控源**（数据库慢查询告警），抛出核心架构难题——如何在面对**触发频率完全不可预测、随时可能突发洪峰**的外部告警流时，将其安全转化为数据库索引/Schema 修复 PR，而不让突发告警瞬间打爆工厂并烧光 Token。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一段仅 **1 分 19 秒的纯白板出题短片**。画布上除了左侧固定的 5 色系统图例与标题外，仅在右侧摆了 1 个起点方块 `[Orchestrator] Receives an alert`，没有任何代码或实操演示。
- 看完本文档即可 100% 拿走本题背景、起点约束与自检维度；建议花 3–5 分钟自己在白板/纸上画出防洪峰、去重与派发链路，再直接进入 [098](./098-the-slow-query-monitor-solution-慢查询监控实战解答.md) 对照 Matt 的逐层演进解答。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:18` | 引入外部生产监控源（报错流、监控告警自动建单） | 可跳过：背景引入，一句话即可吸收 |
| `00:18–00:38` | 选定「数据库慢查询监控」场景：借助 Agent 补齐工程师的索引与 Schema 优化短板 | 可跳过：核心动机已完整收录于下文 |
| `00:38–01:03` | 摆出唯一起点节点 `[Orchestrator] Receives an alert` 并点出高频告警烧 Token 的隐患 | 可跳过：单节点草图已在下文 Mermaid 中完整还原 |
| `01:03–01:19` | 布置白板挑战：设计能扛住外部不可控高频输入的健壮流水线 | 可跳过：布题收尾，直接自己画图或看 [098](./098-the-slow-query-monitor-solution-慢查询监控实战解答.md) |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：前面的白板任务大多由人类贴标、Git 合并或固定时钟触发，节奏完全在工厂内部掌控之中；而真实线上应用普遍接有**外部监控源**（生产异常上报、APM、数据库慢查询监控）。本题目标（白板副标题）：**`Turn slow query monitor alerts into fix PR's`**（把数据库慢查询告警自动转化为修复 PR）。
- **核心观点与判断法则**：
  1. **用自主工厂补齐个人/团队专项盲区**：Matt 坦言自己并非专职数据库专家，经常需要帮助来发现缺失索引（missing indexes）或数据库 Schema/查询设计瓶颈；把慢查询监控接入软件工厂，等于给团队配了一名持续巡检的性能优化助手。
  2. **外部监控源的致命特征是“速率不可控”**：你永远不知道慢查询监控每天会 ping 多少次——平时风平浪静，一次流量尖峰或慢接口上线可能在几分钟内连发上百条告警。
  3. **核心设计约束（防“Slam and Destroy”）**：绝对不能“来一条告警就拉起一个 Runner”，否则高频推送会瞬间把算力与 Token 烧光，同时往仓库灌入大量重复低质 PR，直接摧毁工厂。
- **白板起点状态回放**：左侧 5 色图例（`Human` 紫 / `Ticket Tracker` 绿 / `Runner` 黄 / `Git Host` 橙 / `Orchestrator` 蓝）→ 右侧标题 `Slow Query Monitor` → 放置唯一初始节点 `[Orchestrator] Receives an alert` → 留白交由学员补全。
- **最容易漏掉的隐形细节**：起点故意把 `[Orchestrator] Receives an alert` 画成了**被动接收推送（Push）**的形态——这其实暗藏了一道架构“审题陷阱”：你不仅可以在 Orchestrator 侧做削峰缓冲，更应该反问**“我们真的必须被动接收推送吗？”**（答案将在 [098](./098-the-slow-query-monitor-solution-慢查询监控实战解答.md) 揭晓）。

---

## 🧠 核心脉络与深度拆解

### 1. 从“内部节奏”迈向“外部生产遥测输入”（`00:00–00:38`）

截至 [096](./096-the-morning-rebase-solution-晨间自动Rebase实战解答.md)，白板设计的任务均属于**内生触发**（人类在工单打标、PR 变动、或每日定时 Cron）。从本课开始，软件工厂首次接入了 **`Ticket source`（外部工单源 / 生产遥测）**：
- **典型外部源**：生产环境错误追踪（如 Sentry）、性能监控告警、或已与 Ticket Tracker 打通的自动报障集成。
- **为何选中“慢查询监控”作为代表场景**：
  - 信号高度具体且可操作（通常附带 SQL 语句、执行耗时、表名与调用栈）；
  - 修复动作与代码库强相关（补迁移脚本加索引、改 ORM 查询避免 N+1、优化 Schema 设计）；
  - 能直接弥补多数全栈/应用工程师“不是专职 DBA”的能力短板，持续把线上运行数据反哺为代码库演进。

### 2. 白板初始画布与核心架构矛盾（`00:38–01:19`）

视频中给出的起点极其克制——仅放置了一个蓝色的编排器入口节点：

```mermaid
flowchart TD
    S1["[Orchestrator]\nReceives an alert"]
    Q["???\n如何扛住不可预测的高频告警？\n如何去重、归类、过滤低优先级噪音？\n最终如何产出 Fix PR 与工单说明？"]

    S1 -. "设计挑战" .-> Q
```

**在动手画解答之前，必须先直面外部监控接入软件工厂的 4 重失控风险**：
1. **风暴放大（Token Burn）**：同一条未加索引的热点 SQL 在高峰期 1 分钟内可能触发 50 次慢查询告警；1:1 触发 Runner 会并行烧掉 50 倍 Token 去修同一个问题。
2. **工单泛滥（Duplicate Tickets）**：若没有与存量工单比对，同一根因会在 Ticket Tracker 里反复建出几十张重复卡片。
3. **噪音淹没（Low-Impact Churn）**：并非每一条慢查询都值得大动干戈开 PR（例如偶发一次的低频后台报表查询 vs 持续恶化的核心路径查询）；不分级就会让 Human Review 陷入疲劳。
4. **重复开 PR（Concurrent Fix Collision）**：如果昨天已经针对该慢查询开出了待审 PR，今天告警再次触发时，工厂必须知道“已有 PR 在途”，绝不能反复重开新 PR。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中白板起点与自检问题对照

```text
Title:    Slow Query Monitor
Subtitle: Turn slow query monitor alerts into fix PR's

Legend:
- [Human]          (Purple)
- [Ticket Tracker] (Green)
- [Runner]         (Yellow)
- [Git Host]       (Orange)
- [Orchestrator]   (Blue)

Initial Canvas Node:
- [Orchestrator] Receives an alert
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/in-progress/software-factory/SKILL.md` 与 `EXAMPLE-TASKS.md`：
- **术语精确归位（`Ticket source`）**：官方 `SKILL.md` 专门为本课这类外部监控输入定义了标准服务槽位——**`Ticket source`**（*"Anything outside the factory that creates tickets in the ticket tracker: a feedback button, a monitor, an error tracker, an inbox"*），并明确在 `_Avoid_` 中禁止称之为 `data source`、`trigger source` 或 `intake`（防止与 [068](./068-data-sources-为Agent接入数据源.md) 里供 Agent 主动查询的本地环境 `Data Sources` 混淆）。
- **核心架构约束完全一致**：官方 `SKILL.md` 的 `### Start slow` 强调 *"Every trigger is an accelerator. Accelerators without brakes make a slop cannon. Add one automated trigger at a time, throttled at first (one bug report in ten, a clock once a day)"*，正呼应本课反对“无节流直连告警”的立意。
- **官方第 6 条专属体检问句**：在 `SKILL.md` `### Question every task` 中，除了常规 5 问外，专门为 `Ticket source` 增设了第 6 问——**"What stops it filing the same ticket twice?"**（什么机制阻止它重复提交同一张工单？），这正是解决本题的胜负手。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Ticket source（外部工单源）** | 位于软件工厂外部、向工厂输入问题信号的系统（如应用内反馈按钮、慢查询监控、错误追踪器、收件箱）；因其速率不可控，必须配套限流与防重机制。 | `data source`, `trigger source`, `intake` |
| **Unthrottled Push Trigger（无节流推送触发）** | 反模式：将外部高频告警 Webhook 直接 1:1 绑定到 Runner 启动，导致突发流量瞬间打爆工厂算力、烧干 Token 并制造大量重复 PR。 | 直接称作“实时响应架构” |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **外部输入源永远默认是“敌意高频”的**：设计任何接入生产监控、报错流或用户反馈的工厂任务时，第一反应不是“怎么修 Bug”，而是“**如果它在 5 分钟内连发 500 次，我的账单和 PR 列表会怎样？**”
2. **自主工厂极擅长填补“高频但非核心专长”的工程盲区**：数据库索引优化、查询改写这类有清晰遥测输入与确定性验证手段的任务，非常适合用慢节奏异步工厂持续消化。
3. **先质疑前提节点，再画下游链路**：题目给了 `[Orchestrator] Receives an alert`，但高级架构师在白板练习时应敢于审视“是否该把 Push 改造成队列缓冲，甚至直接改成定时 Pull”。

### 动手画图前的自检清单（在看 `098` 解答前先试画）
- [ ] **节流 / 削峰**：你打算用什么机制把突发 100 条告警压成可控频率的批次？
- [ ] **聚类与去重**：多条告警指向同一条慢 SQL 或同一张表时，怎么合并？怎么避免和 Ticket Tracker 里已有的慢查询工单撞车？
- [ ] **优先级过滤**：所有慢查询都应该自动开 PR 吗？谁来裁决“轻微忽略/仅建单” vs “严重必须立刻修”？
- [ ] **状态记忆与防重开 PR**：因为 Runner 跑完即毁，工厂把“已追踪哪些慢查询、哪些已经开过 PR”记在哪个系统里？
- [ ] **人类重入点**：数据库索引变更或 Schema 迁移属于高风险/单向门（One-Way Door）操作，人类在哪一步审核并拍板合并？

---

## 🔍 批判性思考 & 时效性提醒

- **慢查询修复的真实难度高于普通代码 Bug（单向门警示）**：
  - 加索引或改 Schema 在大表生产库上可能触发锁表、写入放大或磁盘飙升（典型的 [037](./037-the-pr-skill-PR技能设计与合并风险评估.md) **One-Way Door** 高爆炸半径变更）。因此哪怕前端告警和代码修复全自动，**自动生成的 PR 也必须坚持人工审查（Human Review）**，并在仓库 `CODING_STANDARDS.md` 中写明在线加索引规范（如 PostgreSQL 强制 `CREATE INDEX CONCURRENTLY`、MySQL 走在线 DDL 工具等）。
- **警惕“仅看静态源码猜慢查询”的局限**：
  - 仅把一条慢 SQL 丢给只读仓库的 Runner，它能抓出明显的“缺索引”或“ORM N+1”，但面对依赖真实数据分布、表行数和执行计划（`EXPLAIN ANALYZE`）的复杂慢查询容易误判。实战中建议随告警遥测一并附带**脱敏后的执行计划、调用频次、P95 耗时与影响行数**，显著拉高修复 PR 的命中率。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- 上一课：[096 - The Morning Rebase Solution（晨间自动 Rebase 实战解答）](./096-the-morning-rebase-solution-晨间自动Rebase实战解答.md)
- 下一课：[098 - The Slow-Query Monitor Solution（慢查询监控实战解答）](./098-the-slow-query-monitor-solution-慢查询监控实战解答.md)
