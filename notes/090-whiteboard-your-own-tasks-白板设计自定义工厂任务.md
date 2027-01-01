# 090 - Whiteboard Your Own Tasks（白板设计自定义工厂任务）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `090 Whiteboard Your Own Tasks.mp4` |
| **视频时长** | `04:31` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/software-factory`（`.agents/skills/software-factory/SKILL.md`）、TLDraw（或 Excalidraw） |
| **前置 / 关联课次** | 上一课：[089 Choosing Your Infrastructure Solution](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md) ｜ 下一课：[091 Improve Codebase Architecture](./091-improve-codebase-architecture-定时自动改进代码架构.md) ｜ [092 Improve Codebase Architecture Solution](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) |
| **一句话结论（TL;DR）** | 从基础设施选型切入自定义工厂任务设计的 4 分半过渡课：重申 `Task` / `Trigger` / `Run` / `Runner` 规范定义（核心不变量：**Run 永不原地干等人类**），给出 5 色组件板 TLDraw 白板模板（`Human` / `Runner` / `Orchestrator` / `Ticket Tracker` / `Git Host`），并以 `Explore Tickets` 批量分组探索流示范“每步同时标明**动作 + 所在系统**、用 `...` 省略下游常规链路、并在脑中绑定 `089` 选定基础设施”的白板设计法。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节 **4 分 31 秒的章节过渡 + 白板工具介绍短片**，包含 1 分钟复述 `software-factory` 核心词汇、1 分半介绍如何复制 TLDraw 模板及缩放/拖拽快捷键，以及 1 分半走读一张简单的 `Explore Tickets` 示例图。
- 对日常使用 Coding Agent 的工程师而言，本课不需要看原视频操作 TLDraw 快捷键；真正值得带走的 4 条系统设计准则（Run 永不等待人类、节点必须绑定执行落位颜色徽章、善用 `...` 聚焦当前任务边界、把抽象框映射回已选定的具体云服务）以及完整的 `Explore Tickets` 流程图均已在下文无损还原。读完即可直接推进到 [091](./091-improve-codebase-architecture-定时自动改进代码架构.md) 与 [092](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:39` | 回顾 `software-factory/SKILL.md` 中的 `Task` / `Trigger` / `Run` / `Runner` 定义 | 可跳过：完整原文与避坑词已收录于下文与 [088](./088-choosing-your-infrastructure-工厂基础设施选型练习.md) |
| `00:39–02:27` | 复制 TLDraw 模板（`Copy to my workspace`）、5 色组件板与缩放/复制快捷键 | 可跳过：基础绘图工具操作，任意白板工具（Excalidraw/Mermaid/Miro）均可平替 |
| `02:27–03:48` | 走读右侧示例流 `Explore Tickets`（批量分组 → 派发 Subagent → 分支路由） | 可跳过：下文 Mermaid 图已 100% 完整还原每个节点与其所属系统徽章 |
| `03:48–04:31` | 提醒把抽象框映射回 `089` 选好的具体设施（Linear / Inngest / Daytona） | 可跳过：核心原则一句话即可吸收 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：在 `087`–`089` 敲定软件工厂的底层基础设施槽位后，下一步的核心问题是“**到底让工厂替我们干哪些活？**”。在把需求丢给 Coding Agent 写代码之前，Matt 刻意让学员暂时离开 IDE，回到白板练习**纯系统设计**。
- **核心观点与判断法则**：
  1. **严守 `software-factory` 四大执行词汇（消除设计讨论歧义）**：
     - **`Task`**（禁叫 `job`/`workflow`/`action`）：工厂执行的一类工作，定义一次、运行多次（如 `explore`、`implement`、`review`、`ratchet`），可针对工单、PR 或整个代码库。
     - **`Trigger`**：启动一次 Run 的事件（工单/代码库变更、编排器时钟、或另一次 Run）。
     - **`Run`**（禁叫 `session`）：某 Task 在单个 Runner 上从触发到结束的一次黑盒执行。**关键不变量：`A run never waits for a human`——Run 绝不挂起等待人类回复，而是直接结束释放算力，由人类后续修改 Ticket Tracker 或 Git Host 再触发一次全新的 Run**。
     - **`Runner`**：执行 Run 的一次性机器，跑完不留任何状态。
  2. **白板节点必须“动作 + 系统归属”成对出现**：TLDraw 模板内置 5 种颜色徽章——`Human`（紫）、`Runner`（黄/琥珀）、`Orchestrator`（蓝）、`Ticket Tracker`（绿）、`Git Host`（橙）。每个流程节点同时标明**做什么**以及**在哪个系统里发生**，一眼暴露跨服务边界与触发跳数。
  3. **善用 `...` 省略号划定设计边界**：当某条分支已经汇入成熟的下游标准流水线（例如 `implement → review`）时，用 `...` 截断收尾，避免每画一个新任务都把整条工厂画成蜘蛛网。
  4. **拒绝悬浮抽象，时刻脑内绑定真实基础设施**：画图时虽然贴着通用的系统标签，但每画一个框都要在脑子里对应回 `089` 选好的真实产品（例如 `Ticket Tracker` = **Linear**、`Orchestrator` = **自建 Inngest 编排**、`Runner` = **Daytona**），让系统设计落地到真实的 Webhook、超时与权限约束上。
- **示例流 `Explore Tickets` 完整链路回放**：`[Ticket Tracker]` 人类给多张票打 `agent:explore` 标签 → `[Orchestrator]` 调度一个 Runner → `[Runner]` 对多张票分组 → `[Runner]` 同一个 Runner 内为每组派发 Subagent → `[Runner]` 输出裁决（Verdict）→ **分支 A（需人工介入）**：`[Ticket Tracker]` 回写评论等待人类；**分支 B（简单确定项）**：`[Orchestrator]` 判定 easy call 发起实现 → `[Runner]` 执行实现 → `...`。
- **最容易漏掉的隐形细节**：在 AI 写代码越来越廉价的时代，Matt 反而刻意喊停让大家**离开 IDE、在白板上画框和箭头**——因为把业务动作拆到 5 个系统角色上（尤其是找准 **Human 在哪一步重入**、**哪一步该拆成独立新 Run**）属于纯系统设计问题，先在白板上把边界画清楚，再交给 Agent 落地才不会做成一团浆糊。

---

## 🧠 核心脉络与深度拆解

### 1. 承上启下：为什么先锁词汇，再离屏白板？（`00:00–00:39`）

Matt 打开 `.agents/skills/software-factory/SKILL.md`（Lines 7–22），在进入一系列自定义工厂任务练习前，先把四大执行概念钉死在共识里：
- 许多工程师初画工厂架构图时，很容易把“人类在本地用 Claude Code 聊天的 `session` 心智”套到远程工厂上——以为一个 Agent 跑在容器里卡住了就能弹窗问人类、等人类回完话再接着跑。
- `SKILL.md` 中对 **Run** 的定义直接划出了本地交互与自主工厂的根本分界线：
  > **"A run never waits for a human: it ends, and the human's later change to the ticket tracker or git host triggers a new run."**
- 这一条铁律决定了所有白板任务流都必须是**事件驱动、无状态接力**的：凡是碰到 `Human` 节点，其前后一定是两次彼此独立的 `Run`。

### 2. TLDraw 白板组件体系与画图纪律（`00:39–02:27`）

Matt 演示了如何从课程附带的只读 TLDraw 模板点击左上角 `...` → **`Copy to my workspace`** 复制到个人空间（明确表示用 Excalidraw 或任何顺手的白板工具完全等价），并展示左侧标准组件盘：

| 徽章角色 | 模板配色 | 代表的真实落位与职责 |
| :--- | :--- | :--- |
| **`Human`** | 紫色 | 人类工程师/产品经理的人工审核、拍板、打标或修改工单动作 |
| **`Runner`** | 黄色 / 琥珀色 | 一次性沙箱内执行的计算步骤（跑 Skill、分组、派发 Subagent、写代码、出 Verdict） |
| **`Orchestrator`** | 蓝色 | 接收 Trigger、调度新 Runner、路由分支条件、控制定时循环与并发 |
| **`Ticket Tracker`** | 绿色 | 贴标/委派触发、读取存量工单、创建新工单、回写评论 |
| **`Git Host`** | 橙色 | 推送分支、开启 Draft PR、代码评审与合并 |
| **`...`（省略节点）** | 中性 | 表示接续到既有成熟下游流水线（如常规 `implement → review`），保持单图聚焦 |

> **附：课中顺手演示的 TLDraw 常用操作（`02:02–02:20`）**：`Ctrl`/`Cmd` + 滚轮缩放画布、`Space` + 拖拽平移画布、选中组件后按住 `Alt` + 拖拽快速克隆复刻。

### 3. 逐帧拆解示例任务流：`Explore Tickets`（`02:27–03:48`）

模板右侧给出了一张完整的示例流程图——**`Explore Tickets`**（副标题：*"Explores tickets and gets them ready for implementation"*）：

```mermaid
flowchart TD
    S1["[Ticket Tracker]\nUser labels multiple tickets as agent:explore"]
    S2["[Orchestrator]\nSchedules a runner"]
    S3["[Runner]\nGroups tickets"]
    S4["[Runner]\nFor each group, dispatches a subagent\n(all on the same runner)"]
    S5["[Runner]\nDelivers a verdict"]
    BA["[Ticket Tracker]\nWrites back a comment to the ticket\n(Needs human input -> Run ends)"]
    BB1["[Orchestrator]\nIf it's an easy call, implement it"]
    BB2["[Runner]\nRunner goes and implements it"]
    OUT["... (standard downstream implement/review flow)"]

    S1 --> S2 --> S3 --> S4 --> S5
    S5 -- "需要人类确认" --> BA
    S5 -- "Easy call" --> BB1 --> BB2 --> OUT
```

**这张示例图示范了 3 个非常精妙的工厂白板技巧**：
1. **批处理 + 单 Runner 内并行扇出**：面对批量贴标的多张工单，先在同一个 Runner 里完成分组（`Groups tickets`），再按组派发 Subagent 并行探索，减少冷启动开销并能识别相关联的工单。
2. **明确区分“结果写回”与“跨 Run 接力”**：探索结论（Verdict）分流后，需要人类补充信息的分支只写回 `Ticket Tracker` 评论便彻底结束本次 Run；判定为 `easy call` 的分支则交还给 **`Orchestrator`** 由它另起炉灶调度下游实现 Runner，**绝不把探索和实现硬塞进同一个黑盒步骤里**。
3. **节点颗粒度恰到好处**：不纠结具体的 JSON 字段或 API 路径，只画清“谁触发 → 哪个系统干什么 → 在哪分叉 → 人类在哪介入”。

### 4. 把白板框锚定到你的真实基础设施（`03:48–04:31`）

课程最后反复叮嘱一个落地习惯：接下来做每一道白板练习时，不要把绿框、蓝框、黄框当成教科书抽象概念，而是边画边做**具体栈映射**——以 Matt 在 `089` 定下的方案为例：
- 看到 `[Ticket Tracker]` → 心里立刻浮现 **Linear**（靠委派/状态还是标签？Webhook 怎么推？）；
- 看到 `[Orchestrator]` → 心里立刻浮现 **Inngest + Fly.io Worker**（靠 `step.waitForEvent` 还是 Cron？）；
- 看到 `[Runner]` → 心里立刻浮现 **Daytona 沙箱**（单次启动要几秒？跑完就销毁，状态回写去哪？）。

只有这样，画完的白板图才能在后面无缝翻译成可直接交给 Coding Agent 实施的架构 Spec。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中展示的 `.agents/skills/software-factory/SKILL.md` 核心定义原文（`00:11–00:44`）

```markdown
A **software factory** is a system of agents that turns tickets, PRs and schedules into merged code, deployed on remote infrastructure the user chooses. This skill is the language for designing one. Use these terms, and only these, when discussing or whiteboarding a factory; when the user reaches for a word under _Avoid_, name the canonical term.

## Tasks and runs

**Task**:
A kind of work the factory performs, defined once and run many times: review, explore, implement, ratchet. A task may work on a ticket, a PR, or the codebase as a whole.
_Avoid_: job, workflow, action, as names for the task. A CI vendor's workflow file and its jobs are where a task is wired up, not the task.

**Trigger**:
The event that starts a run: a change in the ticket tracker or git host, a clock in the orchestrator, or another run.

**Run**:
One execution of a task on one runner, from its trigger to its finish, treated as a black box. A run triggers further runs either directly, through logic in the orchestrator, or by changing the ticket tracker or git host. A run never waits for a human: it ends, and the human's later change to the ticket tracker or git host triggers a new run.
_Avoid_: session
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/in-progress/software-factory/SKILL.md` 与 `EXAMPLE-TASKS.md`：
- **术语定义完全一致**：视频屏幕中展示的 `SKILL.md` 第 7–22 行与官方仓库当前版本逐字一致。
- **官方源码补充了“检验每一张白板图是否完整”的 5+1 自检清单**（位于 `SKILL.md` `### Question every task`，视频 `090` 未翻到该段，但在白板实战中极其好用）：
  1. **What triggers it?**（什么触发它？）
  2. **What does it do, and which services does it read and write?**（它做什么，读写哪几个服务槽位？）
  3. **What does it trigger next?**（它接下来触发什么？）
  4. **Where does a human re-enter?**（人类在哪个节点重新介入？）
  5. **What stops two runs doing the same work?**（什么机制防止两个 Run 重复干同一份活？）
  - *(若涉及外部 Ticket Source，加问第 6 题)*：**What stops it filing the same ticket twice?**（什么防止它重复建单？）
- **与 `EXAMPLE-TASKS.md` 的差异亮点**：官方 `EXAMPLE-TASKS.md` 收录了按业务痛点分类的 **9 种 Task + 2 种 Ticket Source**（`Explore`、`Implementer`、`Automated review`、`Rework`、`Decompose`、`Ratchet`、`Fix`、`Architecture`、`Retro`，以及 Feedback button 与 Production monitor）。其中 `EXAMPLE-TASKS.md` 的基础版 `Explore task` 是按单张票触发的，而视频 `090` 的白板示例进一步演进了**“多票聚合分组 + 单 Runner 内按组派发 Subagent”**的高阶批量变体。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Non-Waiting Run Invariant（运行永不等待人类铁律）** | 软件工厂的核心异步约束：单次 **Run** 绝不在 Runner 上阻塞等待人类输入，而是把问题写回 Ticket Tracker/Git Host 后立即结束释放算力，由人类后续变更触发一次全新的 Run。 | 长驻等待人工回复的交互式 `session` |
| **System-Tagged Whiteboarding（带系统归属的白板设计）** | 在系统设计白板中，强制每个流程节点同时标明“业务动作”与“执行归属系统”（`Human` / `Runner` / `Orchestrator` / `Ticket Tracker` / `Git Host` 5 色徽章），使跨服务边界、异步切换点与人工入口一目了然。 | 只写业务动词、不标执行落位的传统流程图 |
| **Ellipsis Boundary (`...` 省略边界)** | 白板设计中的范围收敛记号：当流程汇入已定义的标准下游工厂管道（如 `implement → review`）时，用 `...` 截断以免单张任务图失控膨胀。 | 在每张任务图里重复画完整条端到端工厂 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **在 Coding Agent 时代，画白板比写代码更稀缺也更值钱**：编码实现正快速商品化，而“如何设计一条职责清晰、跨服务异步解耦、人类在合适时机介入的任务流”是决定工厂是提效神器还是垃圾制造机的关键。
2. **用颜色徽章强迫自己思考“状态边界”**：凡是节点颜色从 `Runner` 跳到 `Ticket Tracker` 或 `Orchestrator`，就意味着一次跨网络边界的 API 写入、鉴权与幂等考验——画图时标清颜色，就能在写代码前提前发现架构漏洞。
3. **死守“Run 绝不等人类”**：只要你的草图里出现一个 `Runner` 框悬停着等待 `Human` 回复，立刻把它砍成两段——前一段写评论后终止释放沙箱，后一段由人类操作触发新 Run。

### 可直接复用的操作清单
- [ ] 在自己常用的白板工具（TLDraw / Excalidraw / Miro / FigJam）或 Mermaid 模板里，建好固定的 **5 色角色图例**（`Human` / `Runner` / `Orchestrator` / `Ticket Tracker` / `Git Host`）及 `...` 省略节点。
- [ ] 在画布角落写死团队在 `089` 选定的具体基础设施映射表（例如 `Ticket Tracker = Linear`、`Orchestrator = Inngest + Fly`、`Runner = Daytona`、`Git Host = GitHub`），画每一个框时顺手做现实性核验。
- [ ] 每画完一张自定义工厂任务图，立刻用 `software-factory/SKILL.md` 的 **5 问体检表**过一遍：
  - [ ] 触发条件（Trigger）是否明确？
  - [ ] 每个节点的读写服务与权限是否清晰？
  - [ ] 下游触发（或刻意终止）是什么？
  - [ ] 人类在哪里重入审批/拍板？
  - [ ] **防重入/防重复干活的机制画进去了吗？**

---

## 🔍 批判性思考 & 时效性提醒

- **关于示例图 `Explore Tickets` 里的一个潜在隐患（值得留心）**：
  - 视频 `090` 演示的 `Explore Tickets` 图把 `Groups tickets → For each group, dispatches a subagent` 全部放在**同一个 Runner** 里运行，最后对 `easy call` 交回 Orchestrator 派发新 Runner 去实现。这是一个非常聪明的边界划分——探索是只读轻上下文任务，合在同一 Runner 里开 Subagent 可以共享仓库检出与依赖安装；但若一次批量贴标 50 张工单，仍需在图里补上**分组批量上限**与**单组失败不影响其他组回写**的容错设计（否则单 Runner 超时会导致整批探索白跑）。
- **白板图 vs. 代码化图表（Mermaid）的协作取舍**：
  - TLDraw/Excalidraw 在头脑风暴阶段（个人思考与团队口头讨论）极顺手，但一旦任务流拍板并准备交给 Coding Agent 实现，把白板直接截图贴进对话（配合多模态模型）或转成带 `[Orchestrator]`/`[Runner]` 标注的 Mermaid 文本放入仓库 Spec，就能让 Agent 精准读取每一个跨服务跳转，无缝衔接 `/grill-me` 与 `/to-spec`。
- **生态时效性**：
  - 白板工具本身完全无锁定，TLDraw、Excalidraw 或 Mermaid 皆可；核心资产是 `software-factory/SKILL.md` 沉淀的 **5 角色分层心智模型**与 **5+1 灵魂拷问**，这套抽象独立于具体云厂商，生命周期极长。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- 上一课：[089 - Choosing Your Infrastructure Solution（工厂基础设施选型实战解答）](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md)
- 下一课：[091 - Improve Codebase Architecture（定时自动改进代码架构）](./091-improve-codebase-architecture-定时自动改进代码架构.md)
