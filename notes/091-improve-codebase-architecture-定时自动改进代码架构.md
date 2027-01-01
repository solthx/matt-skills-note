# 091 - Improve Codebase Architecture（定时自动改进代码架构）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `091 Improve Codebase Architecture.mp4` |
| **视频时长** | `01:48` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/improve-codebase-architecture`、`/software-factory`、Orchestrator Loops（Cron / Scheduled Triggers） |
| **前置 / 关联课次** | 上一课：[090 Whiteboard Your Own Tasks](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) ｜ 下一课：[092 Improve Codebase Architecture Solution](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) ｜ 关联技能：[055 The improve-codebase-architecture Skill](./055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) |
| **一句话结论（TL;DR）** | 1 分 48 秒首道白板布题短片：引入编排器的**定时循环触发（Orchestrator Loops / Cron）**能力，要求在 TLDraw 中设计一条“每天运行一次 `/improve-codebase-architecture` 产出架构改进建议”的工厂任务流——重点思考**终态落 PR 还是落 Ticket、人类在何处介入，以及如何内建“油门与刹车”旋钮让工厂慢启动、防失控**；完整解答与双方案对比全在 `092`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节纯粹的 **1 分 48 秒 Problem / 练习布置视频**，画布从头到尾保持空白（仅展示标题 `/improve-codebase-architecture` 与左侧组件盘），没有放置任何流程节点——真正的白板搭建、去重熔断设计以及保守 vs. 激进方案对比全部在下一课 [092](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md)。
- 对高频使用 Coding Agent 的工程师而言，本课浓缩了 1 个新触发原语（**Orchestrator Loops / 定时循环**）与 1 条极具穿透力的软件工厂铁律（**先慢后快，确认刹车好使再踩油门**）。花 60 秒看完本笔记即可直接带着下面三个思考题动手草拟自己的流程图，然后无缝进入 `092` 对照复盘。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:38` | 回扣 Codebase Design 章节，引入编排器定时循环（Cron/Loops）能力 | 可跳过：一句话核心概念，下文已完整提炼 |
| `00:38–01:17` | 练习布置与开放设计问题（落 Ticket 还是 PR？人类在哪介入？） | 可跳过：纯布题说明，具体思考清单见下文 |
| `01:17–01:48` | 工厂限速金句（*"starts slow... make sure your brakes are functioning properly"*）与油门/刹车变量思考题 | 可跳过：原话与设计原则已完整保留于下文 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：在 `055`–`057` 中，我们用 `/improve-codebase-architecture` 以手动 HITL 方式定期扫描代码库加深机会（Walking Up the Hill）；但单靠人工记起来才跑，架构维护很容易被业务排期挤掉。现在进入软件工厂白板实战第一题：如何把这项周期性架构体检**自动化编排进工厂**？
- **核心观点与判断法则**：
  1. **引入新触发原语：Orchestrator Loops（定时循环触发）**：编排器不仅能响应外部 Webhook（如工单贴标、PR 提交），还能按固定节奏（每天一次、每小时一次、甚至每分钟一次）自动拉起 Runner，进而写回 Ticket Tracker 或在 Git Host 开 PR。
  2. **三道开放设计考题**：在白板上构思一条“每天提供一组代码库架构改进建议”的任务流时，必须明确回答：
     - **输出载体**：落盘为 **`Ticket Tracker` 里的工单**，还是直接落盘为 **`Git Host` 里的 PR**？
     - **人工重入点**：**`Human`** 在哪一步介入审查，审查完之后做什么动作触发下游？
     - **调速旋钮（Knobs / Variables）**：在设计中埋下哪些可调参数，让你未来既能**踩油门（Accelerator）**提速，也能在产出过快淹没团队时**踩刹车（Brakes）**降速？
  3. **软件工厂第一安全定律（慢启动、先验刹车）**：
     > *"A good software factory starts slow, in my opinion, so that you can see it working, so that you make sure your brakes are functioning properly."*
- **练习执行路径**：在 TLDraw（或任意白板）上以 `/improve-codebase-architecture`（*"Once a day, provides a set of recommendations for repo improvement."*）为题，用 5 色角色块画出你的定时任务流，重点标出人工门禁、去重/限流刹车与可调速度旋钮（完成后对照 `092` 检验）。
- **最容易漏掉的隐形细节**：结合 `mattpocock/skills` 官方 `docs/engineering/improve-codebase-architecture.md` 的一个隐藏特性——**`/improve-codebase-architecture` 几乎从不会告诉你“代码库没问题”**（只要跑就会倾向于产出候选重构）。这意味着一旦把它接上每天自动触发的 Cron **却没有设计去重与库存上限刹车**，你的工厂会在一周内瞬间退化成一台制造海量重复工单或垃圾重构 PR 的 **"Slop Cannon（垃圾大炮）"**！

---

## 🧠 核心脉络与深度拆解

### 1. 从“被动响应事件”到“主动定时巡检”（`00:00–00:38`）

在 Part 1 中，我们的工厂任务（`explore`、`implement`、`review`）几乎全是由**外部业务事件**（人类打标签、提 PR、写评论）被动触发的。而在真实工程团队里，还有一大类极具复利价值的工作——**主动维护型任务（Proactive Maintenance）**，它们没有外部用户来提单，必须靠 **Orchestrator 的时钟循环（Cron / Loops）** 驱动：
- 定时周期性运行（每天一次、每小时一次，甚至每分钟一次）；
- 自动派生 Runner 扫描代码库状态；
- 按需将发现推送到 Ticket Tracker（排队等决策）或 Git Host（直接发起变更 PR）。

本练习把之前已经打磨成熟的 `/improve-codebase-architecture` 技能（详见 [055](./055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) 与 [056](./056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md)）作为第一条定时工厂流，把“持续爬坡式架构保养（Walking Up the Hill）”变成无人值守的日常节拍。

### 2. 练习核心：三条必须提前拍板的系统设计轴（`00:38–01:48`）

Matt 在画布上刻意不放任何方块，只用鼠标轻点左侧的 `Orchestrator` 和 `Ticket Tracker` 提示思考方向，留出三条非常经典的设计权衡轴供学员自行思考：

| 设计维度 | 保守取向（慢启动 / 稳刹车） | 激进取向（高自治 / 踩油门） | 背后要扛住的风险 |
| :--- | :--- | :--- | :--- |
| **1. 产出落脚点** | 在 **`Ticket Tracker`** 建建议工单 | 直接在 **`Git Host`** 动手实现并开 PR | 直接开 PR 看似省一步，但会大量烧 Token、制造冲突 PR 并轰炸人工 Code Review 队列 |
| **2. 人类介入时机** | 提前在 **Ticket 评审阶段**介入，人类挑出值得做的打标放行 | 延后到 **PR Review 阶段**介入，甚至默认全部由 Agent 自决实现 | 过晚介入容易在错误方向上浪费整个实现周期；过早介入若缺乏过滤也会造成人工审票疲劳 |
| **3. 速度控制变量（油门 vs. 刹车）** | 降低定时频率 + 限制存量工单熔断 + 提高候选质量门槛 | 提高定时频率 + 放宽库存阈值 + 放开自动串联下游实现 | 缺乏“自动暂停刹车”时，一旦团队忙于发版两周没顾上看单，定时循环会把 Backlog 彻底淹没 |

### 3. 核心工程哲学：没有刹车的加速器就是“垃圾大炮”（`01:17–01:48`）

Matt 借本课抛出整套 Part 2 工厂任务设计的总纲：
- **永远先慢启动（Start Slow）**：把初始节拍放慢到肉眼可观察的程度，亲眼看着它跑通、确认每一道刹车机制（限流、熔断、质量门禁、人工审批）确实“能咬住车轮”，再逐步松开节流阀踩油门。
- 思考工厂任务时，**不要只画“正常成功路径（Happy Path）”，必须显式设计可调节的速度变量（Knobs）**——否则一旦工厂产出速度超过人类消化速度，整个团队就会对工厂产生信任危机并直接关停它。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 本课画布题目与思考自检框架

```text
Title:    /improve-codebase-architecture
Subtitle: Once a day, provides a set of recommendations for repo improvement.

动手白板前必答 4 问：
1. Trigger 是什么？（如：每日定时 Cron）
2. 跑完 /improve-codebase-architecture 后，产物写进 Ticket Tracker 还是 Git Host？
3. 如果连跑 10 天都没人理它，怎么避免每天重复提一模一样的重构建议、以及把工单池塞爆？
4. 哪几个旋钮（Knobs）可以用来随时调快（油门）或调慢（刹车）？
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `skills/in-progress/software-factory/SKILL.md`、`EXAMPLE-TASKS.md` 与 `docs/engineering/improve-codebase-architecture.md`：
- **官方 `SKILL.md` 把本课金句浓缩成了更犀利的警句（`### Start slow`）**：
  > **"Every trigger is an accelerator. Accelerators without brakes make a slop cannon."**
  > 官方明确列出了三道正交刹车：**Automated checks**（类型/Lint/测试确定性门禁）、**Automated review**（冷启动独立审查）、**Human review**（人工合并审批并反哺前两层），并强调每次只开一个自动触发器且默认限流（如十分之一抽样或每日一次时钟），所有循环必须设硬次数上限。
- **官方 `EXAMPLE-TASKS.md` 的极简基准版（`## The codebase drifts` → `Architecture task`）**：
  - `Trigger`: 夜间时钟（a nightly clock）；
  - `Does`: 扫描近期变更找出重构候选，并合并提交为 **一张 Ticket**；
  - `Triggers`: **无（nothing）**——由人类挑出候选并打标，再启动常规实现流水线。
  - *(对比预告：在下一课 [092](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) 中，Matt 还会在此基础上进一步演化出“查存量工单去重 + `>5`/`>20` 熔断停止 + 每候选单票 vs. 无人工直出 PR”两种更细腻的变体！)*
- **官方 `docs/engineering/improve-codebase-architecture.md` 隐藏的实战坑点**：
  1. **永远偏向“找点毛病”**：官方 FAQ 明确承认 *"Will it ever tell me the codebase is fine? Rarely."*——因此定时任务必须依赖报告里的强度徽章（`Strong` / `Worth exploring` / `Speculative`）过滤，**全都是 `Speculative` 就代表什么都不该建单**。
  2. **原生技能是交互式 HITL 设计的**：`/improve-codebase-architecture` 默认生成本地临时 HTML 报告后停下来问用户 *"Which of these would you like to explore?"* 并进入 Grilling。放进无人值守的远程 Runner 时，必须在包装脚本/Prompt 中明确覆写交互行为（只做扫描与结构化输出，跳过 Grilling 与本地浏览器打开）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Orchestrator Loop（编排器定时循环）** | 由 Orchestrator 内部时钟（Cron，如每日/每小时/每分钟）驱动的周期性触发机制，用于持续执行架构体检、依赖/Lint 棘轮迁移（Ratchet）等主动维护型工厂任务。 | 纯外部事件 Webhook 触发 |
| **Accelerator vs. Brakes（油门与刹车）** | 软件工厂节拍控制的核心隐喻：任何自动化 Trigger 都是踩油门的加速器，必须配套确定性检查、库存熔断阈值、去重与人工门禁等刹车装置，先慢启动验证刹车有效再逐步提速。 | 无节流全自动并发 |
| **Slop Cannon（垃圾大炮）** | `software-factory/SKILL.md` 形象命名的反模式：给自主工厂装上高频自动触发器（油门）却缺少限流、去重与三层评审刹车时，系统持续高速生产重复工单与低质噪音 PR 的失控状态。 | 高产工厂 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **自动化触发器不是越快越好，先验刹车再踩油门**：把日更定时任务接进软件工厂前，先问“如果全队休假两周没人看工单，它会干出什么蠢事？”——把答案直接画成流程里的刹车节点。
2. **定时维护任务是软件工厂最容易被低估的复利杠杆**：除了被动响应需求与 Bug，利用编排器定时循环把 `/improve-codebase-architecture`、Lint 棘轮（Ratchet）与定时复盘变成后台心跳，代码库才会越跑越健康。
3. **把 HITL 技能搬上 AFK 工厂，先解决“产出载体与交互截断”**：原本供人类在终端对话、看本地 HTML 的技能，搬上远程定时 Runner 时必须明确产物落盘到 Ticket Tracker 还是 Git Host，以及人类在哪一步重新接棒。

### 可直接复用的操作清单
- [ ] 在看 `092` 之前，花 5 分钟在白板（或纸上）用 5 色角色块画出你自己的 `/improve-codebase-architecture` 定时任务流：
  - [ ] 标清定时触发频率（如 `Once per day`）；
  - [ ] 标清“防止每天重复提同一重构建议”的数据读取步骤；
  - [ ] 标清“如果团队两周没处理，自动暂停”的熔断条件；
  - [ ] 选定你的产物形态（单票汇总 / 每候选一票 / 直接开 PR）与人类介入节点；
  - [ ] 在图旁列出 2–3 个可随时调大/调小的速度旋钮（Knobs）。

---

## 🔍 批判性思考 & 时效性提醒

- **为什么定时架构扫描极易陷入“无用功噪音”？**
  - `/improve-codebase-architecture` 的设计初衷包含“扫描近期 `git log` 热点（YAGNI Hot Spots）”。如果你的仓库处于低频维护期、一周都没几个实质性提交，按固定日历跑 `Once per day` 必然会逼着模型反复挖掘低价值微重构甚至翻旧账。实战中除了下一课会讲到的“存量工单数熔断”和“过滤仅保留 `Strong` 级候选”外，还可以加一道极便宜的**确定性前置短路检查（Pre-flight Gate）**：**若自上次架构巡检以来 `main` 分支新增代码提交数（或改动行数）低于阈值，直接零 Token 跳过本次 Run**！
- **HTML 可视化报告在远程工厂中的折中处理**：
  - 本地跑 `/improve-codebase-architecture` 最大的亮点之一是带 Tailwind/Mermaid/SVG 的 Before/After 视觉 HTML 报告；但搬进远程无头 Runner 写 Linear/GitHub 工单时，普通工单系统无法直接内嵌完整 HTML。实操中要么让 Runner 将视觉对比降级为工单原生的 **Mermaid 代码块 + 精炼结构化卡片**，要么把生成的自包含 HTML 顺手上传静态托管/Artifact 并在工单里贴一条只读预览链接。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/improve-codebase-architecture/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md)
- [mattpocock/skills — `docs/engineering/improve-codebase-architecture.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/improve-codebase-architecture.md)
- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- 关联前课：[055 - The improve-codebase-architecture Skill（代码库架构改进技能）](./055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) ｜ [056 - The improve-codebase-architecture Skill Solution（代码库架构改进技能实战解答）](./056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md)
- 上一课：[090 - Whiteboard Your Own Tasks（白板设计自定义工厂任务）](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md)
- 下一课：[092 - Improve Codebase Architecture Solution（定时自动改进代码架构实战解答）](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md)
