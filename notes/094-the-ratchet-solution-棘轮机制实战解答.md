# 094 - The Ratchet Solution（棘轮机制实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `094 The Ratchet Solution.mp4` |
| **视频时长** | `04:06` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/software-factory`（`EXAMPLE-TASKS.md`）、`npm run lint:all`、`npm run lint:strict`、`ratchet` PR Label |
| **前置 / 关联课次** | 上一课：[093 The Ratchet](./093-the-ratchet-棘轮机制消除历史技术债.md) ｜ 下一课：[095 The Morning Rebase](./095-the-morning-rebase-晨间自动Rebase任务.md) ｜ 骨架来源：[092 Improve Codebase Architecture Solution](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) |
| **一句话结论（TL;DR）** | 4 分钟完整落地 `Lint Rule Ratchet` 工厂架构：用一个 `ratchet` PR 标签同时解决 **WIP 熔断（`>5` 停机）与去重**，引入比调高 Cron 更聪明的 **PR Merge 触发自适应油门**，并通过 **`lint:all` / `lint:strict` 双桶脚本 + 违规归零时自动开“规则毕业 PR”的条件分支**，让代码库在人类把关下自我收紧直至淘汰 `lint:all`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节 **4 分 06 秒的纯 Excalidraw 白板架构走读**，没有 IDE 代码实跑、没有终端报错也没有人机对话拉扯；但架构抽象的含金量极高，一次性交代了软件工厂编排中三个通用度极高的核心范式：
  1. **单一标签一石二鸟**：`ratchet` PR Label 同时充当在途积压刹车（`Stop if >5 existing PRs`）与防重做上下文。
  2. **拉动式自适应油门**：把人类 `Merges the PR` 接回 Orchestrator（`On merge, spawn another runner`），让工厂产速实时贴合开发者当天的审查意愿，远胜盲目拉高 Cron 频次。
  3. **Agent 条件分支 + 规则毕业 PR**：当某条规则在 `lint:all` 中违规清零时，Runner 自动切换路径开出毕业 PR 将其晋升至 `lint:strict`，实现“代码库自我收紧”。
- 下文的 Mermaid 完整架构图与对比表已 100% 无损覆盖原片全部节点演化与取舍逻辑；高频使用 Coding Agent 的工程师看笔记 90 秒即可完全吃透，除非想直观感受 Matt 在画布上动态删改节点，否则无需观看原片。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:44` | 复用 `092` 骨架搭出基础 `Lint Rule Ratchet` 流（`ratchet` 标签 + `>5` PR 熔断） | 可跳过：完整拓扑见下文 Mermaid 图 |
| `00:44–01:45` | 3 个静态加速旋钮 vs. **`On merge, spawn another runner` 自适应闭环** | 按需速看 1 分钟：体会为什么事件驱动的“拉式节拍”优于 Cron “推式猛踩油门” |
| `01:45–03:02` | **`npm run lint:all` vs. `npm run lint:strict`** 双桶划分与条件毕业分支 | 按需速看 1 分钟：看懂“自动开规则毕业 PR”的闭环如何设计 |
| `03:02–04:06` | 总结编排器事件监听、Agent 条件路由与叠加 Auto-Review 的协同效应 | 可跳过：三大要点与 Discord 尾声已浓缩在下文 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：接续 [093 The Ratchet](./093-the-ratchet-棘轮机制消除历史技术债.md) 的布题，需要为 `Lint Rule Ratchet` 画出兼顾**可调加速、跨 Run 去重、未审 PR 积压熔断、且最终能真正收紧 CI 门禁**的完整工厂流程图。
- **核心观点与判断法则**：
  1. **`ratchet` 标签一举两得（WIP 熔断 + 去重）**：每次 Run 启动时先从 Git Host 拉取所有带 `ratchet` 标签的在途 PR——若数量 **`>5`** 立刻停机等待人类消化积压；若 `<=5`，这些 PR 列表直接作为上下文喂给 Runner，确保它绝不会重复修复同一处违规。
  2. **静态加速旋钮（Push 推模式，容易踩过头）**：可调三项数值——调度频次（每日 `1` 次 → `4` 次）、在途 PR 上限（`>5` → `>10`）、单次修复批量（每次修 `1` 处 → 借助 Subagents 一次修 `5` 处，但仍**拆成 `5` 条独立小 PR** 方便人类逐一评审）。
  3. **自适应加速闭环（Pull 拉模式，更优解）**：把底部节点从 `Reviews the PR` 精确化为 `Merges the PR`，拉一条反馈边到 Orchestrator：**`On merge, spawn another runner`**（同样汇入 `Stop if >5 existing PRs` 门禁）。开发者当天手感好、连合几条 PR，工厂立刻自动补货；开发者忙着赶需求没空看，工厂自然安静待命。
  4. **双桶 Lint 脚本 + 自动“毕业 PR”分支**：
     - **`npm run lint:all`**：全量 Lint 规则（含存量代码尚在报错的新规则）；
     - **`npm run lint:strict`**：严格门禁规则（CI/提交必须 100% 绿灯）。
     - Runner 跑完 `lint:all` 后走**条件分支**：**仍有失败** → 修 1 处并开带 `ratchet` 标签的修复 PR；**某条规则失败数为 0** → 触发 `If none fail, graduate to lint:strict`，开出一条**规则毕业 PR** 把该规则移入 `lint:strict`。当所有规则全部毕业后，`lint:all` 与 `lint:strict` 完全等价，即可直接删除 `lint:all`。
  5. **三大泛化软件工厂法则**：Orchestrator 既能跑定时循环又能监听 Git Host / Ticket Tracker 的任意事件（如 PR Merge）；Runner 内的 Agent 足以胜任提示词驱动的条件分支；在人类合并前叠加上 **Automated Review**（[080](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md)），就能形成近乎零摩擦的自收紧代码库。
- **核心架构链路回放**：`[Orchestrator] 每日定时（或 PR Merge 事件）触发` + `[Git Host] 拉取既有 ratchet PR` → `[Runner] 若 >5 条则立即终止` → `[Runner] 跑 lint:all 扫描失败项` → **分叉 A（有失败）**：`修 1 处 → 开 ratchet PR`；**分叉 B（某规则零失败）**：`开 PR 将该规则晋升至 lint:strict` → `[Human]（经自动审查后）合并 PR`。
- **最容易漏掉的隐形细节**：即使某条规则已经 0 违规了，Matt 依然让 Runner **通过 PR 毕业（`Make a PR with the graduation`）** 而不是静默修改配置——**开启一条新 CI 阻断门禁属于影响全队开发流的变更，最终开关权必须留在人类手里**。

---

## 🧠 核心脉络与深度拆解

### 1. 基础骨架：把 `092` 的工单保护伞平移到 PR 层（`00:00–00:44`）

Matt 首先把上一课 [092 Improve Codebase Architecture Solution](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) 的防护模式原样移植到 `Git Host` 侧——唯一的变化是：架构重构需要人类先在 Ticket Tracker 挑方案，而 Lint 违规修复属于明确无争议的机械/局部改进，因此跳过 Ticket 阶段，直接以 **带 `ratchet` 标签的 PR** 作为状态载体：
1. `[Orchestrator]` `Once a day, spawn a runner`
2. `[Git Host]` `Fetch existing ratchet PR's`（注入给 Runner）
3. `[Runner]` `Stop if >5 existing PRs`（防积压刹车 + 去重视野）
4. `[Runner]` `Run lint rules and find failures`
5. `[Runner]` `Fix one failure`
6. `[Git Host]` `Make a PR with the failure, with the ratchet label`
7. `[Human]` `Reviews the PR`

**精妙之处**：`Runner` 本身是完全无状态的一次性沙箱（见 [087](./087-what-infrastructure-do-i-need-软件工厂基础设施五要素.md)），它之所以既不发疯开 50 条 PR、又不撞车重复修同一处，全靠把状态外化到了 Git Host 的 `ratchet` 标签集合里。

### 2. 静态油门 vs. Merge 触发式自适应油门（`00:44–01:45`）

面对“如何加快或放慢棘轮推进”的问题，Matt 展示了两种截然不同层级的加速器设计：

| 加速模式 | 具体调参 / 机制 | 优势 | 局限与风险 |
| :--- | :--- | :--- | :--- |
| **静态油门（Cron 推模式）** | 1. 频次：`1次/天` → `4次/天`<br>2. PR 积压上限：`>5` → `>10`<br>3. 单次批量：用 Subagent 一次修 `5` 处并开 **`5` 条独立 PR** | 容易配置、参数直观；批量拆分独立 PR 避免巨无霸 Diff | 盲目推送：脱离人类当天的真实节奏，团队忙发版时很快撞满上限白跑空检 |
| **自适应油门（Merge 拉模式）** | `[Human] Merges the PR` → `[Orchestrator] On merge, spawn another runner` → 汇入 `Stop if >5 existing PRs` | **按人类吞吐量实时自适应**：你连续合 10 条它就立刻续 10 条；你一周不看它就零噪音静默 | 仍必须保留 `>5` 上限与合理的冷却/并发控制，防止合并风暴同时拉起过多 Runner |

> **实操小贴士**：Matt 在 `01:41–01:45` 把 `On merge, spawn another runner` 从画布上暂时删掉，**并非否定它，只是为了腾出白板空间清晰讲解双桶毕业分支**。在真实生产工厂中，强烈建议同时保留“低频每日 Cron 兜底 + PR Merge 事件按需续产”双触发器。

### 3. 核心闭环：`lint:all` / `lint:strict` 双桶与自动“毕业 PR”（`01:45–03:02`）

如果工厂只会天天修违规，却永远不把这条规则升级为硬门禁，那么棘轮就少了最关键的“止逆卡齿”。Matt 引入了极简的**双脚本分桶法**：
- **`npm run lint:all`**：包含仓库希望最终全面启用的**所有** Lint 规则（其中部分规则在历史代码里仍有失败项，因此暂不阻塞日常 CI）。
- **`npm run lint:strict`**：仅包含当前已全仓清零、**强制要求全绿**的严格规则集（接入 CI 与提交门禁）。

由此，Runner 在执行完 `Run lint rules and find failures` 后，利用 LLM Agent 天然擅长做**高层语义条件分支**的能力，一分为二：
- **分支 1（仍有违规）**：挑选 1 处未在既有 `ratchet` PR 中的违规 → 修复 → 开带 `ratchet` 标签的修复 PR。
- **分支 2（某条规则违规数归零）**：执行 `If none fail, graduate to lint:strict` → 修改配置文件将该规则从 `lint:all` 专属区晋升至 `lint:strict` → 开出 **`Make a PR with the graduation`**，交由人类审批合并。
- **终态清理**：当所有历史待迁移规则逐一毕业进入 `lint:strict` 后，`lint:all` 与 `lint:strict` 彻底重合，直接删除 `lint:all` 脚本，整轮技术债清缴战役完美收官。

### 4. 三条通用工厂架构洞察与 Auto-Review 协同（`03:02–04:06`）

Matt 在片尾把这张看似简单的棘轮图抽象成了 3 条可复用到任何软件工厂任务的通用原理：
1. **Orchestrator 的双重身份**：既是定时调度器（Periodic Loop），又是跨系统事件总线（监听来自 Git Host 与 Ticket Tracker 的任意事件，如 PR Merge、打标、关单）。
2. **用 Agent 的条件逻辑替代僵硬的胶水脚本**：像“检查哪些规则已经清零并改写配置发起毕业 PR”这种分支，不必在 CI YAML 里写满脆弱的正则解析，直接交由 Runner 里的 Agent 按条件提示词分支执行即可。
3. **叠加 Automated Review 释放复利**：若在 `[Git Host] Make a PR` 与 `[Human] Merges the PR` 之间插入标准 **Automated Review**（如 [080](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md) 建成的冷启动审查），绝大多数小体量 Ratchet PR 在进入人类视野前就已过完自动审查与自动修正，人类几乎只需扫一眼 Diff 点下 Merge，即可驱动下一轮自动收紧。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 完整架构图还原（含可选 Merge 自适应闭环）

```mermaid
flowchart TD
    T1["[Orchestrator]\nOnce a day, spawn a runner"]
    G1["[Git Host]\nFetch existing ratchet PR's"]
    R1["[Runner]\nStop if >5 existing PRs"]
    R2["[Runner]\nRun lint rules (lint:all) and find failures"]

    R3A["[Runner]\nFix one failure\n(avoiding existing ratchet PRs)"]
    G2A["[Git Host]\nMake a PR with the failure,\nwith the ratchet label"]

    R3B["[Runner]\nIf none fail,\ngraduate rule to lint:strict"]
    G2B["[Git Host]\nMake a PR with the graduation"]

    AR["(Optional) Automated Review\nCold diff & standards check"]
    H1["[Human]\nMerges the PR"]
    T2["[Orchestrator] (Optional Adaptive Loop)\nOn merge, spawn another runner"]

    T1 --> R1
    G1 --> R1
    R1 -- "<= 5 existing PRs" --> R2
    R2 -- "failures > 0" --> R3A --> G2A --> AR
    R2 -- "0 failures on a rule" --> R3B --> G2B --> AR
    AR --> H1
    H1 -. "Merge 触发按需续产" .-> T2
    T2 -.-> R1
```

### 2. 双桶脚本配置示意（落地参考）

```json
{
  "scripts": {
    "lint:strict": "oxlint -c .oxlintrc.strict.json && node scripts/check-file-tokens.js ...",
    "lint:all": "npm run lint:strict && oxlint -c .oxlintrc.ratchet.json"
  }
}
```
> 当 `.oxlintrc.ratchet.json` 中某条规则运行结果为 `0 errors` 时，Runner 直接将该规则移入 `.oxlintrc.strict.json` 并发起毕业 PR；所有规则清空后移除 `.oxlintrc.ratchet.json` 与 `lint:all`。

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 的 `skills/in-progress/software-factory/EXAMPLE-TASKS.md`（`## Migrating to a stricter automated check`）：

| 对比维度 | 视频 `094` 方案（`lint:all` / `lint:strict` 规则分桶） | 官方 `EXAMPLE-TASKS.md` 方案（文件级 `Exception List`） |
| :--- | :--- | :--- |
| **迁移粒度** | **规则级**：整条规则先待在 `lint:all`，全仓清零后一次毕业进 `lint:strict` | **文件级**：规则立即对所有通过文件生效，仅未通过文件挂在 `exception list` 上 |
| **增量防回流能力** | 若未另配 `lint-staged`，迁移期间新写代码仍可能引入该规则的新违规 | **严格单向防回流**：任何不在例外清单上的新/旧文件立刻受严格规则约束 |
| **毕业/收尾机制** | 规则违规清零时，Runner 走条件分支单独开一条 **Graduation PR** 升级脚本 | 每次 PR 从例外清单删 1 个文件并修通；清单为空时自动收尾，无需单独配置迁徙 |
| **下游联动** | 尾声口头推荐叠加 `auto-review` | 显式定义 `Triggers: an automated review run` |

**工程选型建议**：
- 像 `scripts/check-file-tokens.js` 或 ESLint/Oxlint 单规则迁移这种**按文件可枚举**的检查，**官方 `Exception List` 方案（或 ESLint Bulk Suppressions）比单纯 `lint:all` 更防回流**；
- 若遇到无法按单个文件豁免的**全仓级编译选项**（如某些全局 TypeScript 配置、跨包依赖策略），则采用视频 `094` 的 **双桶脚本 + 规则毕业 PR** 模式最为顺手，二者也可组合使用（存量靠 Exception List 锁死水位，彻底清零后用 Graduation PR 删除例外机制本身）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Merge-Triggered Adaptive Accelerator（合并触发式自适应油门）** | 将人类的 `[Human] Merges the PR` 事件反哺回 Orchestrator（`On merge, spawn another runner`）的拉动式节流机制，使工厂产速自动贴合开发者当天真实审查带宽。 | 盲目调高 Cron 频次（推式泛洪） |
| **Two-Bucket Lint Graduation（双桶规则毕业机制）** | 将检查拆分为允许存量报错的 `lint:all` 与强制全绿的 `lint:strict`；某规则在 `lint:all` 中违规清零后，Runner 自动开出 Graduation PR 将其晋升至严格集，全部毕业后删除 `lint:all`。 | 静默改写 CI 配置, 未清零前强开阻断 |
| **WIP PR Cap（在途 PR 积压上限）** | 如 `Stop if >5 existing PRs` 的背压刹车规则：一旦带特定标签的未合并 PR 超阈值，新 Run 立即空转退出，防止人类断审时工厂持续堆积过时 PR。 | 无上限按时钟堆叠 PR |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **用“拉式事件”替代“推式加频”来加速工厂**：当你想加速清理技术债时，与其把 Cron 从每天 1 次改成每小时 1 次把团队淹死，不如挂上 **`PR Merged (label == ratchet)` → 立即触发下一次 Run**，让人类每一次点击 Merge 成为下一轮生产的授权信号。
2. **一标多用是无状态工厂的精髓**：给自动化 PR 贴专用标签（如 `ratchet`），同时解决了**背压熔断（统计总数）**、**跨 Run 去重（读取列表与标题/改动文件）**以及**事件路由过滤（只对带 `ratchet` 标签的 Merge 触发续跑）**三大问题。
3. **规则升级本身也要走 PR**：无论自动化多成熟，收紧全仓 CI 门禁属于影响全体成员的契约变更，必须通过显式的 Graduation PR 经人类确认合入。

### 可直接复用的操作清单
- [ ] 在仓库中建立双桶脚本（`lint:strict` + `lint:all`）或为目标规则生成显式文件级 `exception-list.json`（推荐后者配合全仓门禁防回流）。
- [ ] 在 Git Host 创建专用 `ratchet` 标签，并在 Orchestrator 配置双触发器：
  - 定时兜底：每日 1 次 Cron；
  - 自适应续产：`pull_request.closed` 且 `merged == true` 且包含 `ratchet` 标签时触发（需确保使用 GitHub App Token 而非被屏蔽链式触发的 `GITHUB_TOKEN`）。
- [ ] 在 Runner 入口写死前置硬门禁：拉取当前 Open 的 `ratchet` PR，若数量 `> 5` 直接 `exit 0` 跳过；否则将已有 PR 标题与涉及文件路径注入 Agent Prompt 防重做。
- [ ] 在 Agent Prompt 中显式加入条件毕业指令：若目标规则已 `0` 违规，则修改脚本/配置将其毕业进 `lint:strict` 并开 Graduation PR。
- [ ] 在开 PR 后接入冷启动 **Automated Review**，把人类动作压缩到极致清爽的审 Diff + 点 Merge。

---

## 🔍 批判性思考 & 时效性提醒

- **防重做（Deduplication）的实战细节不能只靠看 PR 标题**：
  - 视频里把既有 `ratchet` PR 传给 Runner，如果只传 PR 标题，Agent 有时仍可能挑中同一个大文件里相邻的另一处违规，导致两条 PR 必然产生合并冲突。更稳妥的工程实现是：传给 Runner 的摘要必须包含每个在途 `ratchet` PR 的 **`changed files` 列表**，并要求 Runner **优先挑选完全不重叠的文件**。
- **批量模式（单 Run 用 Subagent 修 5 处）的隐藏风险**：
  - Matt 在 `00:56` 提到可以把单次修复量调成 5 处并开 5 条独立 PR。注意：如果 5 个 Subagent 跑在同一个工作区里，必须使用 **独立 Git Worktree** 隔离分支，否则会互相污染暂存区；同时如 [092](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) 警示，大批量重构在单 Runner 里更容易逼近上下文与超时上限——多数团队用“单次修 1 处 + Merge 触发续产”就已经足够快且稳定性高得多。
- **`On merge` 触发器注意区分标签过滤**：
  - 图中 `On merge, spawn another runner` 必须过滤**仅当被合并的 PR 带有 `ratchet` 标签**时才触发！如果不加标签过滤，团队每天合并 30 条普通业务 PR 就会狂刷 30 次 Ratchet Run，瞬间打爆 API 配额与 Runner 并发。
- **单向防回流补丁**：
  - 若严格按视频 `lint:all` / `lint:strict` 实现，务必确保规则在 `lint:all` 阶段同时挂在本地 `pre-commit`（`lint-staged`）或 PR Diff 级检查上，否则“旧债一边修、新债一边长”，棘轮就会空转。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- 上一课：[093 - The Ratchet（棘轮机制消除历史技术债）](./093-the-ratchet-棘轮机制消除历史技术债.md)
- 下一课：[095 - The Morning Rebase（晨间自动 Rebase 任务）](./095-the-morning-rebase-晨间自动Rebase任务.md)
- 前置模板：[092 - Improve Codebase Architecture Solution（定时自动改进代码架构实战解答）](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md)
