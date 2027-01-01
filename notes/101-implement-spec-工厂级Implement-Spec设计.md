# 101 - Implement Spec（工厂级 Implement Spec 设计）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `P01 101 Implement Spec.mp4` |
| **视频时长** | `01:59` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/implement-spec`（`.agents/skills/implement-spec/SKILL.md`）、`/to-spec`、`/to-tickets`、`tdd`、`code-review` |
| **前置 / 关联课次** | 上一课：[100 Prototyping Solution](./100-prototyping-solution-工厂自动化原型实战解答.md) ｜ 下一课：[102 Implement Spec Solution](./102-implement-spec-solution-工厂级Implement-Spec实战解答.md) ｜ 关联实战：[034 Spec → Implement Solution](./034-spec-to-implement-solution-从Spec到实现实战解答.md) / [057 implement-spec For Refactors](./057-implement-spec-for-refactors-用implement-spec做架构重构.md) |
| **一句话结论（TL;DR）** | 全课程最具野心的软件工厂白板压轴题（`1m 59s` 布题短片）：要求把自然语言编写的 `/implement-spec` 技能（DAG 前沿并发 + 独立探索笔记 + Worktree TDD + Merger 汇总 + Code Review）转译为**确定性 Orchestrator + 无状态 Runners**，并额外增加“**仅输入 Spec、无预先附带工单**”的自动化扭转，构成工厂“白班规划 / 夜班自动写码”的跳动心脏；完整架构拆解见 `102`，可直接跳过原片。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一段标准的 **1 分 59 秒挑战布题短片**，不包含白板实画、代码推演或人机纠偏。Matt 的全部动作只有三件事：在 TLDraw 上抛出压轴题面（`Implement a spec, with NO attached tickets.`）、逐段划重点读一遍 `.agents/skills/implement-spec/SKILL.md`（我们在 `033`/`034`/`057` 已多次使用过），以及用“白班 Wayfinder / 夜班 Implement Spec”定位它在整座软件工厂里的核心地位。
- 本笔记已完整还原视频展示的 `SKILL.md` 全文、每一处高亮考点，并对照最新官方 `mattpocock/skills` 源码标出了自录制以来的 **4 处关键演进**与 `docs/engineering/implement-spec.md` 总结的真实生产暗坑。**直接读完本篇即可 100% 替代观看原片**，把时间留给 [102 Implement Spec Solution](./102-implement-spec-solution-工厂级Implement-Spec实战解答.md) 的双版本架构推演。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:35` | 压轴题定调：将 `/implement-spec` 文本技能转译为确定性 Orchestrator + Runners | 可跳过：核心命题已完整提炼 |
| `00:35–00:52` | 题目变体要求：`Implement a spec, with NO attached tickets.` | 可跳过：即工厂需先自动生成工单再进入实现 |
| `00:52–01:33` | 划读 `SKILL.md` 核心约束：Task Graph / Frontier / 共享探索笔记 / Merger / Code Review | 可跳过：下方已完整附带课中原文与最新源码 diff |
| `01:33–01:59` | “白班 Wayfinder 规划 / 夜班 Implement Spec 吞吐”工厂角色收束 | 可跳过：核心金句已在无损精华中保留 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走这 2 分钟布题视频的全部核心信息量。

- **背景与要解决的问题**：此前设计的工厂任务（定时架构巡检、Ratchet 迁移、慢查询监控、自动原型）大多是单次或小粒度变更；而真正决定软件工厂吞吐上限的核心任务，是把一份完整的功能或重构 **Spec** 交给无人值守的 **AFK 工厂**，通过长时间并发运行直接交付一整块大体积、可合并的生产代码。
- **核心命题与 5 大设计约束**：
  1. **确定性转译（核心任务）**：不要再让单个主会话 Agent 用自然语言自己调度子 Agent（即本地版 `/implement-spec` 的做法），而是把 `implement-spec/SKILL.md` 中的每一步拆解并翻译成 **确定性的 Orchestrator 逻辑 + 独立的无状态 Runners**。
  2. **仅输入 Spec，无附带工单（体验升级变体）**：原版 Skill 假设用户已依次跑完 `/to-spec` 和 `/to-tickets`；工厂版要求只喂入 `/to-spec` 的产出（*"with NO attached tickets"*），由工厂自己先补全 Ticket Tracker 里的任务图再动手。
  3. **把任务图（Task Graph）的 Frontier 跑出最大并发**：工单不是线性列表，而是带阻塞边的 DAG；任何时刻都存在一批无阻塞的 **Frontier** 工单，工厂需并发构建每张 Frontier 工单（各自隔离分支 + `tdd`），完成后经由 **Merger** 汇入单一 **Integration Branch**，并动态解锁下一批 Frontier。
  4. **前置探索笔记必须跨 Runner 共享**：`SKILL.md` Step 2 的 **Exploration Subagent** 产出的 Markdown 调研笔记，必须存放在**仓库代码树之外、但所有下游子 Agent / Runner 都能读到的位置**，避免下游每个实现者重复探索代码库。
  5. **收尾 Review 可在白板中省略简化**：Step 7 的整分支 `code-review` + 集中修复虽然是最终闭环，但因前序课次（`079–080`、`090`）已反复覆盖，画白板时可用 `...` 或单节点简写。
- **最容易漏掉的隐形定位（金句）**：Matt 把 `Implement Spec` 称为软件工厂的 **“跳动心脏（Beating Heart）”**——它与 `Wayfinder` 组成完整的 **昼夜双班制（Day Shift / Night Shift）**：白天人类与 Agent 一起用 `Wayfinder` 做高杠杆决策与 Spec 编写；夜晚（或离桌后）`Implement Spec` 接棒 AFK 并发堆砌代码。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么不能直接在远程跑原版 `/implement-spec`？（`00:00–00:35`）

在模块 2（`034`）和模块 4（`057`）里，我们已经见识过在本地 Claude Code 中运行 `/implement-spec` 的威力：一个主会话充当编排器，在本地派生多个 git worktree 子 Agent 并行写代码。但在进入 **AFK 软件工厂**后，这个“全靠自然语言 Skill 驱动单会话”的模式会撞上三个根本瓶颈：
1. **用概率性 LLM 做确定性调度**：DAG 拓扑排序、查询未阻塞前沿、等待并发完成、异常重试，这些逻辑完全可以写成确定性代码；让 LLM 耗费上下文和思考预算去做编排既贵又脆（官方 `docs/engineering/implement-spec.md` 也直白指出：*"for work that is truly AFK, a deterministic loop is faster, cheaper, and more reliable, because no agent makes the orchestration decisions"*）。
2. **单机算力与上下文天花板**：单次长运行动辄跨越 1–2 小时与 5–10 张工单，全部塞在单个本地/远程容器会话里既容易触碰超时死线，又会让主编排器随着合并轮次增加滑向上下文退化。
3. **一次性 Runner 的状态消失**：在 `087` 确立的 **Disposable Runner（可丢弃执行器）** 原则下，任何落盘在某台 Runner 本地磁盘的 `worktree` 或“仓库外临时目录的探索笔记”都会随着 Run 结束人间蒸发——你必须重新为**探索笔记、中间代码分支、前沿计算和分支合并**设计跨 Runner 的持久化落点。

因此，本课布置的核心工程挑战就是：**通读 `implement-spec/SKILL.md` 的 9 个步骤，逐一划清「哪些属于确定性 Orchestrator 职责」、「哪些属于一次性 Runner 职责」，以及「状态如何穿过 Git Host 与 Ticket Tracker 传递」。**

### 2. 题面刻意加的一道体验升级题：Spec-Only 输入（`00:35–00:52`）

- TLDraw 题板（`00:00` / `00:46`）给出的标准组件调色板延续了 `090` 的规范：`Human`、`Ticket Tracker`、`Runner`、`Git Host`、`Orchestrator`、`...`。
- 副标题特意加了一道限制：
  > **`Implement Spec` — *Implement a spec, with NO attached tickets.***
- **设计意图**：降低人类启动夜班工厂的摩擦。如果一份 Spec 已经写完（甚至是由定时架构巡检等上游工厂任务自动产出的），人类只想给 Spec 贴个标签就去睡觉，而不想专门拉代码到本地手动跑一遍 `/to-tickets` 再推回去。这要求白板入口必须具备**条件分支检测**（有没有拆好工单？没有就先调度一轮拆票 Run）。

### 3. 解构 `SKILL.md` 里的 4 个架构难点（`00:52–01:33`）

Matt 在 VS Code 中快速划过 `SKILL.md` 的 4 处核心高亮，恰好对应 `102` 白板设计中必须正面回答的 4 道架构考题：

| `SKILL.md` 原文机制 | 本地单会话做法 | 翻译成远程软件工厂时必须解决的问题 |
| :--- | :--- | :--- |
| **Step 2：Exploration Subagent** | 把 Markdown 调研笔记写到本机仓库外的共享目录，供后续子 Agent 读取 | 远程 Runner 用完即毁，不存在共享本机目录——**探索笔记该存哪里、下游怎么拿到指针？** |
| **Task Graph & Frontier** | 主会话 Agent 读完所有工单，靠脑子维护哪些票已解锁 | **如何把前沿计算彻底下沉为确定性 Orchestrator 逻辑**，且避免 GitHub `blocked-by` 直到 PR 合并才清零的陈旧状态坑？ |
| **Step 4–6：并发 Implementer + Merger** | 主会话开后台 Subagent，每个开本地 `git worktree`，完成后开 Merger 合入集成分支 | **整层 Frontier 塞进 1 个大 Runner 跑 Subagent，还是 1 张票配 1 个独立 Runner？** 跨 Runner 代码如何汇总合并？ |
| **Step 7–8：Code Review + 关单** | 全票合入集成分支后跑一次 `code-review` + 单 Implementer 集中修完，再把 Draft PR 标为 Ready | 需对接已有工厂标准 `agent:review` 流水线，注意**绝不能在单票中途过早触发整份 Spec 的 Review** |

### 4. 软件工厂的昼夜双班制模型（`01:33–01:59`）

Matt 在结尾用一句话点亮了整套课程体系前后模块之间的咬合关系：
- **白班（Day Shift · HITL）**：人类工程师与 Coding Agent 协同运行 **Wayfinder**（配合 `Domain Language`、原型验证与 `/to-spec`），把高模糊度的业务战争迷雾压缩成零歧义、带测试 Seam 的 Spec。
- **夜班（Night Shift · AFK）**：`Implement Spec` 工厂任务在后台接管 Spec，自动拆图、探索、按 DAG Frontier 高并发 TDD 实现、合并并跑完自动代码审查——**第二天早上人类醒来时，收件箱里躺着的已经是过完所有确定性刹车与初审的完整 PR**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中展示的 `.agents/skills/implement-spec/SKILL.md` 原文（`00:18–01:43`）

```markdown
---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets
associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell
the user to run `/setup-matt-pocock-skills`.

The goal is the entire spec implemented on a single
**integration branch**, with every ticket resolved the way the
issue tracker closes work.

The tickets are not a list of steps. They are a **task graph**
with blocking relationships between them. This means there is
always a **frontier** of tickets which are ready to be grabbed.

Communication to and from subagents should be sparse.
Communicate primarily through **context pointers**: to the spec,
tickets, research notes, and previous commits. Don't duplicate
information already available via pointers.

**Implementer subagents** should be run in the background where
possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any
exploration required by the tickets - relevant codebase files or
external documentation. Ensure the exploration subagent can save
files - it should save its markdown notes in a directory outside
the repo, accessible by all future subagents. This lets
**implementer subagents** focus on implementation rather than
exploration.

3. Create the integration branch. If the issue tracker closes
work through PRs, or the user asks for one, open a draft PR
after the first merge in step 5 (a branch with no commits ahead
of main can't open one), marked as closing the spec and tickets.

4. Use **implementer subagents** to implement each ticket, each
in its own worktree on its own branch. Each implementer subagent:
  - confirms its worktree is based on the integration branch
    before starting, and resets onto it if not;
  - calls the Skill tool with `tdd` to build the ticket;
  - merges the integration branch tip into its own branch
    before reporting done

5. Once an **implementer subagent** completes, merge its work to
the integration branch with a **merger subagent**.

6. If this changes the **frontier** of available tickets, kick
off more **implementer subagents** to work on the new tickets.
This allows for maximum concurrency.

7. Once all tickets are complete, call the Skill tool with
`code-review` on the integration branch. Fix all issues raised
by the code review in a single **implementer subagent**.

8. If a draft PR exists, mark it ready for review. Otherwise,
resolve each ticket the way the issue tracker closes work, and
report the integration branch.

9. Clean up all **implementer subagent** worktrees.
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `skills/engineering/implement-spec/SKILL.md`、`docs/engineering/implement-spec.md` 与 `skills/in-progress/software-factory/EXAMPLE-TASKS.md`：

1. **核心架构完全一致**：均围绕「单一 `integration branch` + DAG `task graph` 与动态 `frontier` + 稀疏 `context pointers` + 共享探索笔记 + 每票独立 worktree 跑 `tdd` + 终局一次性 `code-review`」构建。
2. **最新 `SKILL.md` 新增了 4 处高价值强化**（视频录制版中尚未出现）：
   - **强制零主线程动手（新增原则段）**：明文增加 *"Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window."* 防止主编排器顺手修 Bug 把自己写进 Dumb Zone；
   - **显式强调 `fresh` 子 Agent**：Step 4（`a fresh implementer subagent`）与 Step 7（`a single fresh implementer subagent`）均补上了 `fresh`，禁止复用沾满历史噪音的旧子 Agent；
   - **PR 收尾报告补全（Step 8）**：不再只是把 Draft PR 标记为 Ready，还明确要求 ***"rewrite its body (keeping the closing references), comment the code review's reports on it and mark it ready for review."***（补齐 PR 综述与审查留痕）；
   - **离线友好契约（`docs/engineering/implement-spec.md`）**：明确只有当 Issue Tracker 依赖 PR 关单或用户主动要求时才开 PR，本地 Markdown Tracker 可纯离线停在 `integration branch`。
3. **官方 `docs/engineering/implement-spec.md` 公开的 4 个高频生产踩坑（设计工厂版时必防）**：
   - **GitHub `blocked-by` 陈旧死锁**：GitHub 只有等 PR 合并关单后才会扣减阻塞计数，若编排器中途直查 GitHub 阻塞状态，后续 Frontier 永远不会解锁——**必须由编排器自行记录已合入集成分支的工单，据此计算 Frontier**；
   - **并行命名/共享文件碰撞**：Worktree 只是把冲突推迟到合并期（例如 Web 与 Mobile 两张并发票往同一配置表分别写了 `blockedSince` 与 `blockedOn`）——需在探索笔记中提前锚定共享符号名，或加一条阻塞边强制串行；
   - **未设上限的 Review-Fix 死循环**：社区有 5 票功能跑了 **4 小时** 无限评审修复循环的实测案例——禁止中途触发全量 Spec 审查，且工厂端必须为 Review → Rework 设硬重试上限；
   - **Worktree 丢弃未跟踪文件导致假绿**：`git worktree` 只含 Git 跟踪文件，依赖 gitignored `.env`、本地 DB 或 Fixture 的测试可能静默跳过却报绿——远程工厂 Runner 的初始化脚本必须显式装配测试夹具与密钥。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)（`Task Graph`、`Frontier`、`Integration Branch`、`Context Pointers`、`Disposable Runner`、`Orchestrator` 等基础词已收录）。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Day Shift / Night Shift Factory Split（白班规划 / 夜班实现分工）** | 软件工厂的昼夜双班异步节律：白班由人类与 Agent 交互执行 `Wayfinder` / `/to-spec` 消除迷雾，夜班由 `AFK` `Implement Spec` 自动消化 Spec 并发交付代码。 | 全程人工盯盘敲代码, 跳过白班规划直接夜班盲跑 |
| **Deterministic Orchestration Translation（确定性编排转译）** | 将原本依赖单个 Agent 靠自然语言提示词统筹子 Agent 的技能（如 `/implement-spec`）拆解并重写为确定性代码 Orchestrator + 独立无状态 Runner 的工程转换过程。 | 在远程服务器里原封不动无限挂载单会话 Agent |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **Prompt 编排适合本地试跑，代码编排才配得上 AFK 工厂**：本地 `/implement-spec` 零基础设施成本、便于随时插手纠偏；一旦走向无人值守长运行，就必须把循环、依赖图计算和并发调度从 LLM 提示词里剥离出来，交给确定性 Orchestrator。
2. **Spec-Only 入口是打通上下游自动化的关键拼图**：支持从“无附带工单的 Spec”直接开跑，才能让定时架构巡检（`092`）或白班 Wayfinder 产出的 Spec 只需贴一个标签就自动流进夜班流水线。
3. **跨一次性 Runner 的最大架构难题永远是“状态放哪”**：只要想明白「探索笔记放哪、各票中间代码放哪、合并结果放哪、前沿完成态放哪」，整张白板图就解开了一大半。

### 动笔白板演练清单（看 `102` 解答前建议花 5 分钟自画）
- [ ] **入口分流**：如何检测目标 Spec 尚无关联工单，调用 `/to-tickets` 补齐后合流回主干？
- [ ] **共享探索态**：一次性 Exploration Runner 产出的 Markdown 笔记，怎么存、怎么用指针传给所有下游实现 Runner？
- [ ] **确定性 Frontier**：谁负责读取阻塞边并选出当前可执行前沿？如果工单要等最终 PR 才关闭，中途怎么知道上一批已完成？
- [ ] **并发粒度二选一**：整层 Frontier 丢进 **1 个大 Runner 开 Subagent**，还是 **每张票起 1 个独立 Runner**？各自对沙箱算力和合并复杂度有什么影响？
- [ ] **循环与退出条件**：每一轮合并完当前 Frontier 后，如何回环拉取下一层 Frontier，以及何时退出循环进入最终 `code-review`？

---

## 🔍 批判性思考 & 时效性提醒

- **关于“跳过人工审查工单直接拆票开写”的边界**：Matt 在本课提出 `with NO attached tickets` 作为体验升级，但他在 `102` 中也诚实补了一句警告——对于**体量极大、极其耗费算力与 Token 的核心 Spec**，在启动夜班工厂前花 2 分钟人工过一眼 `/to-tickets` 拆出的工单粒度和阻塞边（看看有没有拆太碎导致过度合并、或漏画阻塞边导致共享文件撞车）依然极其划算。最佳实践是把自动 `/to-tickets` 做成**缺省兜底分支**：人工拆好了就直接跑，没拆就自动补。
- **与官方 `software-factory/EXAMPLE-TASKS.md` 的能力代差**：官方仓 `EXAMPLE-TASKS.md` 中 `## Specs are too big for one run` 仅勾勒了一个单线程串行版（`Decompose task` → `Implementer run` 每次挑 1 张已解锁票并循环触发自身），而 `101`–`102` 的白板题把难度直接拉到了**DAG Frontier 并行扇出 + 汇聚合并**的生产级高度，含金量远超文档简版。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/implement-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md)
- [mattpocock/skills — `docs/engineering/implement-spec.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/implement-spec.md)
- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- 上一课：[100 - Prototyping Solution（工厂自动化原型实战解答）](./100-prototyping-solution-工厂自动化原型实战解答.md)
- 下一课：[102 - Implement Spec Solution（工厂级 Implement Spec 实战解答）](./102-implement-spec-solution-工厂级Implement-Spec实战解答.md)
