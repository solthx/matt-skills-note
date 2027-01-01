# 102 - Implement Spec Solution（工厂级 Implement Spec 实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `P02 102 Implement Spec Solution.mp4` |
| **视频时长** | `06:38` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/implement-spec`、`/to-tickets`、`/improve-codebase-architecture`、`/software-factory`、TLDraw |
| **前置 / 关联课次** | 上一课：[101 Implement Spec](./101-implement-spec-工厂级Implement-Spec设计.md) ｜ 下一课：[103 Wrapping Up](./103-wrapping-up-全课程总结与结业寄语.md) ｜ 关联架构：[087 What Infrastructure Do I Need](./087-what-infrastructure-do-i-need-软件工厂基础设施五要素.md) / [092 Improve Codebase Architecture Solution](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) |
| **一句话结论（TL;DR）** | 全课程最高阶软件工厂架构白板解答（同时引入**多轮 DAG 循环 + 并行多 Runner 扇出汇聚**）：用「远端分支 + Spec 评论指针」解决无状态探索笔记共享，用确定性编排器计算 Frontier，并对比推演了 **v1（单 Runner 内用 Subagent 跑整层 Frontier）** 与 **v2（每张 Frontier 票独享 1 台并行 Runner → 屏障汇聚 → 专用 Merger Runner，Matt 首选方案）**；**推荐跳看 `02:11–05:17`** 感受从 v1 逼出 v2 的算力与编排权衡。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 这是全课程最后一道、也是架构复杂度最高的一场 **6 分 38 秒白板解答**——首次在一个工厂任务里同时把 **多轮外层循环（Loop）**、**并发多 Runner 扇出（Fan-out）**、**同步汇聚屏障（Synchronization Barrier）** 和 **跨一次性沙箱的状态外化** 拧成一套可落地的生产架构。
- 虽然 v1 与 v2 的完整架构图、每条连线文案和核心取舍已在下方通过 Mermaid 与对比表无损还原，但对于准备自建多 Agent 流水线的工程师，**强烈建议花 3 分钟定向跳看 `02:11–05:17`**：你会直观看到 Matt 在画出初版 `v1`（单 Runner 开 Subagent 扛整层 Frontier，只为省掉跨机器合并）后，如何立刻从真实基础设施物理约束——**“绝大多数 Runner 沙箱只配了跑 1 份应用 + 1 套测试套件的算力，扛不住同时跑 5 份”**——出发，推翻舒适区并演化出更稳健的 **`Implement Spec v2`**。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:25` | 入口触发（`agent:implement`）与条件分支 `/to-tickets` 补票回环 | 可跳过：逻辑直观，下文已完整还原 |
| `01:25–02:11` | Exploration Runner 产出共享：**存远端分支（不开 Draft PR）+ Spec 工单评论挂指针** | 按需看（46s）：非常巧妙的无状态 Runner 状态外化手法 |
| `02:11–04:08` | **确定性 Frontier 计算 + `v1`（单 Runner 扛整层 Frontier）推演与 5 副本算力瓶颈抓包** | **推荐跳看（1m57s）**：看清本地 Subagent 思维照搬到云沙箱为何会碰壁 |
| `04:08–05:17` | **`Implement Spec v2`（每票独立并行 Runner + `Once all complete...` 汇聚 + 专用 Merger Runner）** | **推荐跳看（1m09s）**：全课程最完整的多机并发扇出/汇聚范式 |
| `05:17–06:38` | 总结状态纪律、`/to-tickets` 便利按钮的复利价值与终局交付形态 | 可跳过：核心原则已收入精华总结与 Takeaways |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 6 分半白板解答的全部核心信息量。

- **背景与要解决的问题**：接续 `101` 的压轴挑战，把本地自然语言技能 `/implement-spec` 翻译成一套能在一次性无状态云沙箱里无人值守跑通整份大 Spec（含未拆票 Spec）的确定性软件工厂架构。
- **核心架构设计与 4 条硬核判断法则**：
  1. **入口缺票自动补齐（可选便利层）**：监听 Ticket Tracker 中 Spec 被贴上 `agent:implement` 标签；若 `Orchestrator` 检测到该 Spec 尚无关联子工单，先派发 1 个 Runner 跑 `/to-tickets` 写回 Ticket Tracker 再汇合主干（尤其解放上游 `/improve-codebase-architecture` 等自动吐 Spec 流程的“拉到本地拆票”苦差事）。
  2. **跨一次性 Runner 共享探索笔记的标准解法**：绝不要为了存几份 Markdown 探索笔记去开一个之后又要关掉的假 Draft PR；正确做法是让 Exploration Runner **把 Markdown 文件直接推到一个临时远端分支**（Spec 结案很久后再异步清理），并在 **Spec 工单下发一条评论附上指向这些文件的指针**。下游所有实现 Runner 启动时统一接收三件套：**完整 Spec + 自己负责的 Ticket + 评论里挂着的探索笔记指针**。
  3. **Frontier 计算必须是 100% 确定性代码，不需要 AI**：工单系统里已经写明了阻塞边（Blocking Relationships），找出当前所有前置阻塞已清空的未完成工单（Frontier）纯粹是图遍历，直接写在 `Orchestrator` 代码里，零 Token 消耗、零幻觉。
  4. **核心架构分水岭：`v1`（每 Frontier 1 台 Runner） vs `v2`（每 Ticket 1 台并行 Runner，Matt 首选）**：
     - **`v1`（单 Runner + 内部 Subagents）**：编排器只算 Frontier，把整层 3–5 张票丢给 **1 台 Runner** 在内部开 Subagent 并发做完并顺手就地合并；优点是本地分支合并极其丝滑，**致命硬伤是单台沙箱必须强到能同时跑起 5 份应用实例和 5 套测试套件**——绝大多数真实 Runner 规格只够跑 1 份。
     - **`v2`（每票独立 Runner + 汇聚屏障 + 专用 Merger Runner）**：编排器为当前 Frontier 的每张票各拉起 **1 台独立沙箱 Runner**，每台只跑 1 份应用与测试，做完后**必须将代码推送到远端独立分支**；编排器在同步屏障（`Once all complete...`）等本轮全部结束后，派发 **1 台专用 Merger Runner** 拉回所有分支合并推上集成分支、关掉本轮工单，若未全部完成则循环推进下一层 Frontier，全部完成后进入 `Run agent review`。编排略复杂一点，但单机算力压力骤降，**是 Matt 实战明确倾向的方案**。
- **白板演进链路回放**：`贴标触发 + 条件补跑 /to-tickets` → `探索笔记推远端分支 + Spec 评论挂指针` → `确定性算 Frontier` → `先画 v1 单 Runner 扛整层，揪出 5 份并发测试撑爆单沙箱痛点` → `迭代出 v2 每票独享 Runner 扇出 + 远端分支持久化 + 汇聚屏障 + 专用 Merger 闭环循环`。
- **最容易漏掉的隐形细节**：在 Disposable Runner 架构里，**所有不能丢的东西必须显式指定托管地**——票据代码落远端 Git 分支、非代码探索笔记落专用远端 Git 分支并靠 Ticket 评论做索引、轮次进度落 Ticket Tracker（关单）与 Orchestrator 状态机；没有任何信息可以侥幸停留在容器本地磁盘。

---

## 🧠 核心脉络与深度拆解

### 1. 公共前缀：触发入口与条件 `/to-tickets` 分支（`00:00–01:25`）

两套方案共享完全一致的前置准备流：
1. **触发源**：Spec 和普通工作一样托管在 `Ticket Tracker` 中；当人类（或上游任务）给 Spec 贴上 `agent:implement` 标签（或 Assign 给 Agent）时，唤醒 `Orchestrator`。
2. **条件拆票分流**：
   - **路径 A（`If it has no tickets...`）**：`Orchestrator` 派发 `[Runner]` 运行 `/to-tickets`，将拆分好的带阻塞边工单图写入 `Ticket Tracker`，随后自动合流回主路径；
   - **路径 B（`If it has tickets...`）**：直接放行进入探索阶段。
3. **何时该手动先审票？**：Matt 补充了务实取舍——对于极其吃资源的大型核心 Spec，提前手动跑一次 `/to-tickets` 并审一遍工单数量（防止拆太碎或拆太粗）仍然很有价值；但对于常规功能或由定时 `/improve-codebase-architecture` 产出的一堆 Spec，省掉“本地 clone → 跑 `/to-tickets` → 推回”这一步的摩擦，是能让工厂真正转起来的 **高复利体验按钮（Quality-of-Life Button）**。

### 2. 无状态探索笔记的外化模式（`01:25–02:11`）

`SKILL.md` Step 2 原本要求把 Exploration Subagent 写的 Markdown 调研笔记放在“本机仓库外的共享目录”。到了无状态云 Runner 架构里，本机共享目录不复存在，Matt 给出了极为干净的双落点方案：
- **存储层（`[Git Host]`）**：Exploration Runner 将产出的 Markdown 探索文件直接提交并推送到一个**专用远端分支（Remote Branch）**，刻意**不为其开启 Draft PR**（避免只是为了寄放几份临时笔记而污染 PR 列表、事后还要手动关闭），等整份 Spec 完工很久后再做后台分支清理；
- **指针层（`[Ticket Tracker]`）**：Exploration Runner 在原 Spec 工单下留一条评论，写明该远端分支及各探索笔记的文件路径。
- **下游输入契约**：后续每一个实现 Runner 启动时，都不再重复大海捞针读全仓，而是精准拿到三份上下文指针：
  1. 完整 **Spec**；
  2. 当前负责的 **Ticket**；
  3. 挂在 Spec 评论里的 **探索笔记远端路径**。

### 3. 架构分水岭：`v1`（单 Runner 扛整层 Frontier）的诱惑与崩塌（`02:11–04:08`）

算完探索后，Matt 首先强调一条铁律：**不要用 AI Agent 去算 Frontier！** 因为每张工单在 Ticket Tracker 里已经带有结构化的阻塞关系（Blocking Relationships），`Orchestrator` 用几行确定性代码就能精确求出当前所有未阻塞的 Frontier 工单。

紧接着，Matt 面临关键抉择：拿到这一层 Frontier（假设有 5 张可并发工单）后，算力怎么排布？他先试探性地画出了 **`Implement Spec`（v1）**：
- `Orchestrator` 计算出当前 Frontier 集合后，只派发 **1 台 Runner**；
- 这 1 台 Runner 在自己沙箱内部像本地 `/implement-spec` 一样拉起 5 个 Subagent 并行开发，随后再由 Merger 就在同一台机器上把 5 个本地分支合在一起；
- 合并完成后扇出 4 个动作：关闭这批工单（`[Ticket Tracker]`）、把合并代码推送到集成分支（`[Git Host]`）、若 Spec 尚有未完成工单则循环回 `Fetch the frontier of tickets`，若全部完成则进入 `Run agent review`。

```mermaid
flowchart TD
    T0["[Ticket Tracker]\nSpec labelled agent:implement"]
    O_NO["[Orchestrator]\nIf it has no tickets..."]
    R_TK["[Runner]\nRun /to-tickets on the spec"]
    T_ADD["[Ticket Tracker]\nAdds tickets to the spec"]
    O_YES["[Orchestrator]\nIf it has tickets..."]

    R_EXP["[Runner]\nRun the exploration step"]
    G_EXP["[Git Host]\nSave markdown files in a remote branch"]
    T_EXP["[Ticket Tracker]\nAdds exploration comment to the spec ticket"]

    O_FR["[Orchestrator]\nFetch the frontier of tickets (确定性计算)"]
    R_BLD["[Runner] ⚠️ 单沙箱同时跑 N 份应用与测试\nBuild the frontier in subagents"]
    R_MRG["[Runner]\nMerge all the tickets together"]

    T_CLS["[Ticket Tracker]\nClose the tickets"]
    G_SAV["[Git Host]\nSave merged code to the branch"]
    O_LOOP["[Orchestrator]\nIf not complete..."]
    O_DONE["[Orchestrator]\nIf complete..."]
    R_REV["[Runner]\nRun agent review"]

    T0 --> O_NO --> R_TK --> T_ADD --> O_YES
    T0 --> O_YES
    O_YES --> R_EXP
    R_EXP --> G_EXP
    R_EXP --> T_EXP
    R_EXP --> O_FR --> R_BLD --> R_MRG
    R_MRG --> T_CLS
    R_MRG --> G_SAV
    R_MRG --> O_LOOP --> O_FR
    R_MRG --> O_DONE --> R_REV
```

**Matt 现场揪出的致命瓶颈（`03:49–04:08`）**：
> `v1` 在本地合并代码固然省心，但它暗含一个苛刻前提——**你的单台 Runner 沙箱必须足够强悍，能同时跑起 5 份完整的应用进程和 5 套完整测试套件**（且不能发生端口/内存/数据库锁冲突）。现实中绝大多数团队配置的云端 Runner，规格只够干净利落地跑 **1 份应用实例**。

### 4. 生产首选：`Implement Spec v2`（每票独立 Runner + 汇聚屏障 + 专用合并器）（`04:08–06:38`）

为了解除单机算力紧箍咒，Matt 推出了 **`Implement Spec v2`**，把并行粒度彻底提升到 **基础设施 Runner 级别**：

```mermaid
flowchart TD
    PRE["公共前缀: Spec 贴标 -> (按需 /to-tickets) -> Exploration Runner\n(笔记推远端分支 + Spec 评论挂指针)"]

    O_FAN["[Orchestrator]\nFor each frontier ticket, trigger a runner"]
    R_1["[Runner 1]\nBuild ticket A (独立沙箱)"]
    R_2["[Runner 2]\nBuild ticket B (独立沙箱)"]
    R_N["[Runner N]\nBuild ticket N (独立沙箱)"]
    G_BR["[Git Host]\nSave code to a branch (各票独立远端分支)"]

    O_BAR["[Orchestrator]\nOnce all complete... (同步汇聚屏障)"]
    R_MRG["[Runner]\nMerge all the branches together (专用合并 Runner)"]

    T_CLS["[Ticket Tracker]\nClose the tickets"]
    G_INT["[Git Host]\nSave merged code to the branch (集成分支)"]
    O_LOOP["[Orchestrator]\nIf not complete..."]
    O_DONE["[Orchestrator]\nIf complete..."]
    R_REV["[Runner]\nRun agent review"]

    PRE --> O_FAN
    O_FAN --> R_1 --> G_BR
    O_FAN --> R_2 --> G_BR
    O_FAN --> R_N --> G_BR
    G_BR --> O_BAR --> R_MRG
    R_MRG --> T_CLS
    R_MRG --> G_INT
    R_MRG --> O_LOOP --> O_FAN
    R_MRG --> O_DONE --> R_REV
```

**`v2` 的四个关键机制**：
1. **1 票 = 1 台独立隔离沙箱**：每台 Runner 只需承载 1 份应用与 1 套测试，彻底告别多 Subagent 抢端口、抢 SQLite/内存、把单机打爆的问题，横向扩展能力只受云平台配额约束。
2. **显式远端分支持久化**：因为各 Runner 互相看不见对方磁盘且跑完即销毁，每台实现 Runner 结束前**必须将改动 Push 到 Git Host 的独立票据分支**。
3. **编排器汇聚屏障（`Once all complete...`）**：`Orchestrator` 跟踪本批所有并行 Runner 的完成事件（例如 `089` 中讲过的 Inngest / Durable Execution 等待原语）；等这一批全部落地后，再单开 **1 台专用 Merger Runner** 一次性拉下所有票据分支合并到集成分支并解决潜在冲突。
4. **外层循环直至清空任务图**：合并 Runner 推完集成分支并关掉这批已完成的工单后，`Orchestrator` 立即检查剩余未关票；若还有剩，就用最新状态重新计算下一层 Frontier 并再次扇出并行 Runners；直到全部票清空，才触发终局 `Run agent review`，最终交付一份**经过自动评审、随时可审可合的完整 PR**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中双方案核心权衡对照（`v1` vs `v2`）

| 维度 | `Implement Spec` (v1：单 Runner 扛整层 Frontier) | `Implement Spec v2` (每票独立并行 Runner · Matt 首选) |
| :--- | :--- | :--- |
| **并发载体** | 1 台云端 Runner 内部开多个 Subagents / Worktrees | `Orchestrator` 直接扇出 `N` 台独立云端 Runners |
| **单机算力要求** | **极高**：须同时扛住 `N` 份应用进程 + `N` 套测试套件并发 | **极低（标准配额）**：每台沙箱只跑 1 份应用与 1 套测试 |
| **代码合并方式** | 同机本地分支直接合并，网络与编排开销最小 | 各票先 Push 到独立远端分支，由专用 **Merger Runner** 统一拉取合并 |
| **编排器复杂度** | 低（单步触发、无扇出汇聚状态跟踪） | 中（需跟踪并行任务集合 + `Once all complete...` 屏障 + 失败兜底） |
| **单票上下文纯度** | 较好（子 Agent 隔离），但主控仍在同一容器内 | **最高**：每票彻底独占进程、文件系统、端口与 Fresh 上下文 |
| **适用场景** | 纯库/轻量单测项目，或单台超大规格高配 Runner | **绝大多数真实全栈/数据库/浏览器验证项目（生产推荐）** |

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库的 `skills/engineering/implement-spec/SKILL.md`、`docs/engineering/implement-spec.md` 与 `skills/in-progress/software-factory/EXAMPLE-TASKS.md`：

1. **三层递进演进脉络极其清晰**：
   - **本地交互层（`implement-spec/SKILL.md`）**：由 1 个主会话 Agent 在本机靠 `git worktree` 后台调度 Subagents；零云端基建，适合人在旁盯盘纠偏；
   - **官方工厂文档简版（`software-factory/EXAMPLE-TASKS.md` → `## Specs are too big for one run`）**：仅描述了**串行循环版**（`Decompose task` 拆出带依赖票 → `Implementer run` 每次挑 **下一张** 依赖已全部关闭的票实现并递归触发自己，直到没有剩余工单）；
   - **本课进阶生产版（`102` 的 `Implement Spec v2`）**：把串行自递归升级为 **DAG Frontier 并发扇出 + 远端探索分支外化 + 同步屏障 + 专用 Merger Runner + 终局 Agent Review**，真正把吞吐量拉满。
2. **用 `software-factory/SKILL.md` 的「任务五问（Question every task）」反向验算 `v2`**：
   - *Q1 什么触发它？* → Spec 在 Ticket Tracker 被贴上 `agent:implement`；
   - *Q2 读写哪些服务？* → 读/写 `Ticket Tracker`（拆票、挂探索评论、读阻塞边、关票）与 `Git Host`（探索分支、单票分支、集成分支、最终 PR）；
   - *Q3 下一步触发什么？* → 未完则回环触发下一轮 Frontier 并行 Runners；全完则触发 `Run agent review`；
   - *Q4 人类在哪里重新介入？* → 仅在起点（确认 Spec / 贴标，可选预审工单）与终点（审阅经过 Automated Checks + Automated Review 的最终 PR）；
   - *Q5 什么防止两个 Run 重复做同一件事？* → **（视频未明画、落地必补！）** `Orchestrator` 需以 `spec_id` 做幂等互斥锁（防止重复贴标触发两套并发工厂跑同一份 Spec），且 `Close the tickets` 须在触发下一轮 Frontier **之前**原子完成。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Frontier Fan-Out & Synchronization Barrier（前沿扇出与汇聚屏障）** | `Implement Spec v2` 的并行调度拓扑：编排器基于工单阻塞边确定性计算出当前可执行的 Frontier，为每张票并行派发 1 个独立 Runner（各自推送远端分支），在 `Once all complete...` 汇聚屏障等待全部完成后，再由专用 Merger Runner 统一合并并推进下一轮 Frontier。 | 无屏障乱序直推集成分支 |
| **Per-Ticket Runner vs Per-Frontier Runner（每票独立执行器 vs 单执行器承载整层前沿）** | 工厂级并行实现的算力粒度权衡：前者每张 Frontier 票独享 1 台沙箱（规避单机同时跑多份应用与测试的算力/端口瓶颈，换取少量远端分支合并与编排开销，为生产首选）；后者将整层 Frontier 塞进同一 Runner 靠 Subagent 并发。 | 照搬本地多开 Worktree 模型到低配云容器 |
| **Remote Branch State Externalization（远端分支状态外化）** | 面向一次性可丢弃 Runner 的非代码/中间态持久化方案：将探索阶段生成的 Markdown 调研笔记（及各票未合代码）推送到远端 Git 分支而非草稿 PR，再通过在 Spec 工单留言记录分支路径指针供下游所有 Runner 共享，待结案后延后清理。 | 开临时 Draft PR 存调研笔记, 依赖沙箱本地磁盘目录 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **不要让 LLM 做确定性编排**：DAG 阻塞边求 Frontier、并行任务状态跟踪、同步屏障与循环判断全部交给 Orchestrator 代码（如 Inngest / Temporal / Durable Workflow）；把宝贵的模型上下文 100% 留给探索、TDD 编码、冲突解决与代码审查。
2. **用“每票 1 台标准 Runner”换取架构可扩展性**：别试图为了省去一次远程 `git push` 和一次 Merger Runner 而去维护一台能同时跑 5 份全栈应用的怪兽沙箱——单机标准配额 + 横向扇出永远更便宜、更隔离、更少环境玄学。
3. **一次性 Runner 的状态铁律**：把“探索笔记 → 远端分支 + Spec 评论指针”、“单票产出 → 远端分支”、“进度真相 → Ticket Tracker 关单 + Orchestrator 持久化状态”焊死在架构里，哪怕任意一台容器随时被销毁也不会丢失进度。
4. **工程复利藏在顺手的小按钮里**：像“没有工单就自动跑 `/to-tickets`”这样的条件捷径看似只是可选小功能，却决定了你愿不愿意高频把 Spec 扔进夜班工厂。

### 生产落地检查清单（在 `v2` 白板基础上必补的 5 项实战细节）
- [ ] **给 Spec 级编排加互斥锁（Concurrency Key = `spec_id`）**：防止反复贴标或 Webhook 重试同时拉起两套 `Implement Spec` 流水线互相覆盖集成分支。
- [ ] **解决“单票失败卡死整层屏障”的策略**：在 `Once all complete...` 屏障处设计明确策略——例如单票超重试上限后不丢弃其他 4 张已成功票据，而是将其标记为 `needs-a-human` 暂停下游依赖分支，或先合并成功分支后向人类发出带失败日志链接的升级提醒。
- [ ] **避免“慢票拖慢整层（Straggler Problem）”的可选进阶**：`v2` 的分层屏障（Wave Barrier）最简单易实现；如果团队 Spec 经常出现 1 张 40 分钟大票和 4 张 5 分钟小票同层，后续可升级为**事件驱动动态队列**——任意 1 票完成后立即进入串行 Merger 队列合入集成分支，并即刻重算 Frontier 派发新解锁的票（减少等待气泡）。
- [ ] **把“关票时机”与最终 PR 解耦**：注意 `docs/engineering/implement-spec.md` 提醒的 GitHub 坑——如果你们用“PR 合并才关子 Issue”的规范，中途 `Close the tickets` 会与团队习惯冲突，可改为打 `agent:merged-to-integration` 标签并在 Orchestrator 内自行维护已合并集合，最终 PR 合并时再真正 Close。
- [ ] **配置远端探索分支与临时票据分支的 TTL 自动垃圾回收**：为 `explore/spec-*` 和 `ticket/*` 分支加定时清理任务（例如 Spec PR 合并 7 天后自动删除），保持远端分支列表洁净。

---

## 🔍 批判性思考 & 时效性提醒

- **关于 `v2` 汇聚屏障的两个深层工程权衡**：
  1. **Wave Barrier（分层同步屏障） vs 连续流式调度（Continuous DAG Scheduling）**：Matt 在白板上画的 `Once all complete...` 属于经典的 **Bulk Synchronous Parallel（分层同步）** 模型——最大优点是**合并确定性高、只跑一次 Merger、编排状态机极简单**，绝大多数团队第一版绝对应该这样实现；缺点是如果同层 5 张票里 4 张 5 分钟就写完、第 5 张写了 35 分钟，解锁下游的时机要白等 30 分钟。建议先跑通 Wave Barrier，等真实观测到长尾等待成为瓶颈再考虑升级为流式合并队列。
  2. **合并冲突的“无测试上下文”风险**：`v2` 把所有票据分支的合并交给 1 台专用 **Merger Runner**。当两张并发票修改了同一共享文件（例如路由表、共享类型、i18n 字典）产生语义或语法冲突时，Merger Runner **必须在合并后重新运行全套确定性 Automated Checks（`tsc` + `lint` + 完整单测）** 才允许 Push 到集成分支与关闭这批工单——绝不能只解完 Git 冲突标记就直接推送！
- **单票分支基线漂移（Integration Branch Drift）**：在 `v2` 里，同一层 Frontier 的 N 台 Runner 启动时基于同一份集成分支快照，这与本地 `SKILL.md` Step 4 里“每票报完前先把最新集成分支合进自己分支以实现 fast-forward”略有不同——正因如此，**`v2` 的专用 Merger Runner 是不可省略的智能冲突裁决者**（需要是跑着 Agent 的 Runner，而不是纯 `git merge` 脚本）。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/implement-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md)
- [mattpocock/skills — `docs/engineering/implement-spec.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/implement-spec.md)
- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- 上一课：[101 - Implement Spec（工厂级 Implement Spec 设计）](./101-implement-spec-工厂级Implement-Spec设计.md)
- 下一课：[103 - Wrapping Up（全课程总结与结业寄语）](./103-wrapping-up-全课程总结与结业寄语.md)
