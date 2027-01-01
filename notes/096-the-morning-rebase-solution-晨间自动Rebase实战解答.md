# 096 - The Morning Rebase Solution（晨间自动 Rebase 实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `096 The Morning Rebase Solution.mp4` |
| **视频时长** | `05:44` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/software-factory`（`GIT-HOSTS.md`）、`git rebase`、`git push --force-with-lease`、`blocked` PR Label |
| **前置 / 关联课次** | 上一课：[095 The Morning Rebase](./095-the-morning-rebase-晨间自动Rebase任务.md) ｜ 下一课：[097 The Slow-Query Monitor](./097-the-slow-query-monitor-慢查询监控工厂任务.md) |
| **一句话结论（TL;DR）** | 5 分 44 秒完整落地 `Auto-Rebase` 工厂架构：支持**午夜定时 + PR 打标按需双触发**，Orchestrator 过滤未阻塞的过期 PR 并按 **1 Runner / PR** 并行扇出；Runner 内先走**零 Token 确定性脚本 Rebase**，仅在真实冲突时唤起 Agent，成功统一用 **`git push --force-with-lease`** 安全回推；遇不可解冲突或 **Superseded PR** 时**同步更新 Git Host（贴 `blocked`）与 Ticket Tracker（建单找人）**，并用 `unblocked PR` 过滤彻底斩断午夜重试死循环。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节 **5 分 44 秒的纯 Excalidraw 白板架构走读**，不包含终端实跑或代码演示，但把自定义软件工厂任务中最容易翻车的 6 个分布式工程细节（双入口触发、编排器预过滤、确定性快路径、安全强制推送、异常双系统同步与防死循环闭环）串成了一张极干净的参考架构图。
- 对日常高频使用 Coding Agent 的工程师而言，下文 Mermaid 全景图与 6 条架构拆解已 100% 无损涵盖原片全部内容（包括 Matt 专门点出的 `--force-with-lease` 与 **Linear + GitLab 跨系统状态漂移陷阱**），花 90 秒读完笔记即可直接落地，并顺滑进入下一课 [097 The Slow-Query Monitor](./097-the-slow-query-monitor-慢查询监控工厂任务.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:51` | 午夜触发、拉取落后于基线的 PR 及 Orchestrator 按 1 Runner/PR 扇出 | 可跳过：直接看下文 Mermaid 顶层入口 |
| `00:51–01:47` | **零 Token 确定性脚本 Rebase 前置** → 冲突时再唤起 Agent → **`--force-with-lease`** | 按需速看 1 分钟：体会最经典的确定性前置降本与安全强推防覆盖设计 |
| `01:47–03:18` | 补加白天 PR 打标即时触发 + **不可解/被替代 PR 错误分支**（双边 `blocked` + 建单 + `unblocked` 闭环） | 按需速看 1.5 分钟：看懂如何用单边过滤把异常处理闭合成无死循环系统 |
| `03:18–05:44` | 加速/减速旋钮、为什么脚本也值得 1 Runner/PR、以及 6 条工厂架构总复盘（含 Linear + GitLab 状态同步警告） | 可跳过：完整 6 条法则与分析已无损提炼于下文 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：接续 [095 The Morning Rebase](./095-the-morning-rebase-晨间自动Rebase任务.md)，需要把“每天自动将过期 Open PR 对齐目标分支”落成一张**省 Token、防覆盖提交、防重试死循环、且支持百级 PR 并发**的完整工厂白板架构。
- **核心观点与判断法则**：
  1. **双触发器接入统一执行单元**：既支持 `[Orchestrator] Once per day, at midnight`（趁同区开发者休息、CI 空闲时批量清理），也支持 `[Orchestrator] Label added to a PR` 直接进入 `[Runner] One runner per PR`——白天合并完一条 PR 导致旁边 PR 立刻冲突时，贴个标签就能原地触发单条 Rebase，不用干等到半夜。
  2. **Orchestrator 预过滤 + 1 Runner / PR 扇出**：先从 Git Host 拉取落后于目标分支/存在冲突标记的 PR，且只针对 **unblocked PR** 为每条 PR 单独派发 1 个 Runner。即使只是跑确定性脚本，也依然需要拉代码检出验证；由于一次性 Runner 足够廉价，**1 Runner / PR**（Matt 笑称 *"the lazy man's thing"*）能换来最整洁、隔离度最高的架构。
  3. **确定性优先（零 Token 快路径）**：*"If you have the option for determinism, you should take it, or at least give it a go."* Runner 内部永远先执行 `[Runner] Attempt to rebase via a script`（零 Agent、零 Token）——很多时候 GitHub 只是同步状态落后，脚本秒过；**仅当脚本报冲突时**，才 `spin up an agent to fix the conflicts`。
  4. **强推安全铁律：`git push --force-with-lease`**：Rebase 必然改写提交历史，因此推送回 Git Host 时**永远禁用裸 `--force`，必须使用 `--force-with-lease`**——确保仅在 Runner 拉取代码后没有人类或其他 Agent 推送新提交的前提下才允许覆盖远端分支。
  5. **显式异常升级 + `blocked` 闭环防无限重试**：当 Agent 判定冲突难以安全解决、或发现该 PR 已被 `main` 上的其他改动 **Superseded（替代）** 时，绝不硬推，而是同步执行两项动作：
     - 在 **`[Ticket Tracker]`** 建单交由人类介入；
     - 在 **`[Git Host]`** 给该 PR 打上 **`blocked`** 标签（提供醒目视觉标识）。
     - 同时把顶层编排条件更新为 **`Orchestrator schedules one runner per unblocked PR`**，彻底阻断次日午夜反复重试并刷爆重复工单。
  6. **跨系统状态同步一致（Cross-System State Parity）**：即便你目前全栈在 GitHub 上（同时充当 Git Host 与 Ticket Tracker），只要团队用的是 **Linear + GitLab** 或 **Linear + GitHub** 这类分离组合，自动化若只更新一端（只贴 PR 标签不建单，或反之），两端状态很快就会严重漂移。
- **端到端完整链路回放**：`午夜定时 + 拉取过期 PR` → `Orchestrator 过滤 unblocked PR 并按 1 Runner/PR 扇出`（或白天 `Label added to a PR` 直达单 PR Runner）→ `确定性脚本尝试 Rebase` → **成功**：`--force-with-lease` 推回；**冲突**：`启动 Agent 解冲突` → 若成功同样 `--force-with-lease` 推回；若不可解或已被替代 → `Ticket Tracker 建单` + `Git Host 贴 blocked 标签`（反馈回 Orchestrator 下次跳过）。
- **最容易漏掉的隐形细节**：Matt 提到减速刹车（Decelerators）除了调低频率（隔天/每周）或要求“至少存在 `N` 条过期 PR 才触发”外，**“在 Orchestrator 阶段就只拉取落后于基线的相关 PR”本身就是一道天然的零成本刹车**——平时没有过期 PR 时连一个 Runner 都不用启动。

---

## 🧠 核心脉络与深度拆解

### 1. 双入口调度与 Orchestrator 预过滤（`00:00–00:51`, `01:47–02:23`）

```text
入口 A（批量定时）: [Git Host] Fetch out-of-date PRs + [Orchestrator] Once per day, at midnight
                   ──► [Orchestrator] Filter unblocked PRs & schedule 1 runner per PR
入口 B（白天按需）: [Orchestrator] Label added to a PR
                   ──► 直达 [Runner] One runner per PR
```

- **为何午夜只是默认，而非死教条？** 当全队位于同一时区时，午夜 CI 负载低、撞车概率小；但只要下游守住了 `--force-with-lease` 安全门禁，白天按需贴标触发同样安全。
- **1-to-N 扇出的取舍（`03:40–04:06`）**：有人会问“无冲突的确定性脚本是不是可以合在一个 Runner 里批量循环跑？”Matt 给出了很务实的架构师判断——每条 PR 都需要独立检出仓库分支并跑 `git rebase` 验证，而现代一次性 Runner 极便宜；硬把脚本批处理和 Agent 冲突处理拆成两套调度拓扑反而增加编排复杂度，不如统一 **1 Runner / PR**，既消灭单点超时，又保证故障零串联。

### 2. Runner 内部双轨路由：确定性快路径 + Agent 兜底（`00:51–01:47`）

这是整张图最具性价比的设计分层：
1. **快路径（Zero-Token Path）**：直接运行确定性脚本（如 `git fetch origin && git rebase origin/<base>`）。实际仓库里大量标黄“Out of date”的 PR 压根没有实质性文本冲突，脚本几秒钟跑通后直接 `git push --force-with-lease` 完事，**Token 消耗为 0**。
2. **慢路径（Agent Conflict-Resolution Path）**：仅当确定性脚本返回非零退出码（冲突中断）时，Runner 才拉起 Coding Agent，结合 PR 意图与 `main` 最新提交上下文解决冲突并完成 `git rebase --continue`，最后汇合到同一出口执行 `git push --force-with-lease`。

> **为什么死守 `--force-with-lease`？**
> 设想一种竞态条件：`00:00:01` Runner 拉下了分支提交 `A` 开始解冲突；`00:01:20` 一位熬夜的同事刚好往同一分支推了新提交 `B`；`00:02:00` Runner 解完冲突准备强推。若用 `git push --force`，同事的提交 `B` 会被静默抹掉；而 `git push --force-with-lease` 会校验远端引用是否仍是拉取时的 `A`，一旦发现变成 `B` 立刻拒绝推送，从底层杜绝工厂覆盖人类代码的灾难。

### 3. 异常升级分支与 `blocked` 状态闭环（`02:23–03:18`）

面对两类 Agent 不应硬解的棘手场景：
- **复杂/高歧义冲突**：涉及核心业务契约或架构重构，Agent 无法有把握判断该保留哪边；
- **Superseded PR（画布拼作 `superceded`）**：该 PR 想做的改动已经被 `main` 上其他 PR 提前完成或废弃。

Agent 立即放弃强推，触发**双边同步升级**：
1. **`[Ticket Tracker]`** `Add an issue to the ticket tracker to resolve it` —— 正式把异常挂进人类工作队列，避免石沉大海；
2. **`[Git Host]`** `Label the PR as blocked` —— 让浏览 PR 列表的工程师一眼分辨“活跃待合”与“已阻断待处理”；
3. **反馈闭环**：顶层编排条件升级为 `Orchestrator schedules one runner per unblocked PR`。人类解开问题后移除 `blocked` 标签（或直接关闭废弃 PR），系统才恢复对该 PR 的关注。

### 4. 片尾沉淀的 6 条通用软件工厂设计法则（`04:06–05:44`）

1. **多触发器复用同一 Task**：Cron 定时巡检与事件驱动（PR 贴标）共用同一条 Runner 管道。
2. **Orchestrator 负责过滤降噪**：在起 Runner 前先筛掉已最新与已 `blocked` 的 PR，节省大量无效冷启动。
3. **Run 内的多路复杂分支**：单个 Runner 可干净容纳“确定性成功 / Agent 修复 / 异常升级”三态路由。
4. **Determinism Before Agents**：凡有确定性方案必先试跑确定性路径，把 LLM 当作精准的异常处理器而非全盘替代品。
5. **在人类介入前先显式收敛错误态**：绝不静默吞错、绝不强推烂代码，清晰报告“为什么卡住”或“为何已被替代”。
6. **Git Host ↔ Ticket Tracker 状态强同步**：尤其对 **Linear + GitLab**、**Jira + Bitbucket** 这类跨厂商组合，凡是改变工作流阻断状态的动作，必须成对更新两侧系统。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 完整 `Auto-Rebase` 架构图还原（`03:13–04:06`）

```mermaid
flowchart TD
    G0["[Git Host]\nFetch PR's out of date with their bases"]
    T1["[Orchestrator]\nOnce per day, at midnight"]
    O1["[Orchestrator]\nSchedule one runner per unblocked PR"]
    T2["[Orchestrator]\nLabel added to a PR (on-demand)"]

    R0["[Runner]\nOne runner per PR"]
    R1["[Runner]\nAttempt to rebase via a deterministic script\n(0 tokens)"]
    R2A["[Runner]\nIf it works..."]
    R2B["[Runner]\nIf it conflicts,\nspin up an agent to fix the conflicts"]
    G1["[Git Host]\nForce-push back to git host\n(git push --force-with-lease)"]

    R3["[Runner]\nIf conflicts can't be easily resolved,\nor the PR is superseded..."]
    TT["[Ticket Tracker]\nAdd an issue to resolve it"]
    G2["[Git Host]\nLabel the PR as blocked"]

    G0 --> O1
    T1 --> O1
    O1 --> R0
    T2 --> R0
    R0 --> R1
    R1 -- "clean rebase" --> R2A --> G1
    R1 -- "merge conflict" --> R2B
    R2B -- "resolved cleanly" --> G1
    R2B -- "unresolvable / superseded" --> R3
    R3 --> TT
    R3 --> G2
    G2 -. "filtered out on next midnight run" .-> O1
```

### 2. 确定性前置 + 安全强推脚本骨架（生产落地参考）

```bash
#!/usr/bin/env bash
set -euo pipefail

BASE_REF="origin/${PR_BASE_BRANCH}"
HEAD_BRANCH="${PR_HEAD_BRANCH}"

git fetch origin "${PR_BASE_BRANCH}" "${HEAD_BRANCH}"
git checkout -B "${HEAD_BRANCH}" "origin/${HEAD_BRANCH}"

# 1. Zero-token deterministic fast path
if git rebase "${BASE_REF}"; then
  echo "Clean deterministic rebase succeeded."
  git push --force-with-lease --force-if-includes origin "${HEAD_BRANCH}"
  exit 0
fi

# 2. Abort dirty state or hand off conflict state to the Coding Agent
echo "Conflict detected; escalating to Coding Agent..."
# -> Invoke Sandcastle / Coding Agent to inspect base commits (check superseded)
#    resolve conflicts, run automated checks (typecheck + tests), and push or escalate.
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/in-progress/software-factory/GIT-HOSTS.md` 与 `SKILL.md`：
- **`Auto-Rebase` 尚未收入 `EXAMPLE-TASKS.md`**：正如 [095](./095-the-morning-rebase-晨间自动Rebase任务.md) 所述，官方示例集目前包含 9 种核心任务，暂未加入 `Auto-Rebase`，本课架构是对官方文档的直接补充。
- **与 `GIT-HOSTS.md` 两条 `Durable gotchas` 高度互补（落地必防坑！）**：
  1. **`GITHUB_TOKEN` 阻断链式触发**：`GIT-HOSTS.md` 明确警告，如果 Runner 用默认 `GITHUB_TOKEN` 执行 `git push --force-with-lease`，GitHub 会刻意**不触发该 PR 的下游 CI 检查与 Automated Review**，导致你早上醒来看到一个“刚 Rebase 完但 CI 压根没重跑”的假绿 PR！因此必须按 `GIT-HOSTS.md` 建议，从第一天就用 **GitHub App Installation Token**（或 `FACTORY_PAT`）执行推送。
  2. **跨产品双事件流（Suite Trackers）**：`GIT-HOSTS.md` 同样指出，使用分离式工具栈（如 Linear + GitHub、Jira + Bitbucket、Linear + GitLab）时，Orchestrator 必须自行关联两路事件流与状态——与 Matt 在 `04:55–05:26` 的状态同步警告完全一致。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **`--force-with-lease` Safety Gate（租约式安全强推）** | Rebase 重写分支历史后的强制安全推送机制：仅当远端分支引用未被他人自拉取后更新时才允许覆盖，杜绝自动化工厂抹掉人类刚提交的代码。 | `git push --force`（裸强推） |
| **Superseded PR Detection（已替代 PR 识别）** | 自动 Rebase 错误分支中的关键语义判定：识别 PR 目标改动是否已被 `main` 上其他提交覆盖废弃，转而同步打 `blocked` 并建单找人，而非盲目硬解冲突。 | 机械清除冲突标记强行覆盖主干 |
| **Cross-System State Parity（跨系统状态同步一致）** | 在 Git Host 与 Ticket Tracker 分属不同产品（如 GitLab + Linear）时，异常升级动作必须双边同步落盘（PR 贴 `blocked` 且 Tracker 建单），并由 Orchestrator 按未阻塞态过滤防漂移与死循环。 | 只改一端状态导致双系统脱节 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **确定性脚本是工厂里最廉价、最可靠的“第一道分流阀”**：先跑脚本、失败再叫 LLM，这一模式不仅适用于 `Auto-Rebase`，同样适用于依赖升级、格式化修复、单测回归等绝大多数维护型工厂任务。
2. **`blocked` 标签必须双向生效**：对人类是可视化警示牌，对 Orchestrator 是硬过滤条件；缺了反馈过滤边，异常升级就会在第二天午夜演变成“重复建单风暴”。
3. **跨系统状态一致性要写进架构图，而不是靠人肉兜底**：只要你的 Ticket Tracker 和 Git Host 不是同一个产品，每次设计错误出口时都要问一句——“两边状态都同步写了吗？”

### 可直接复用的操作清单
- [ ] 在 Git Host 定义 `auto-rebase`（按需触发标签）与 `blocked`（阻断跳过标签）。
- [ ] 在 Orchestrator 配置双入口：午夜定时扫描（仅筛选 `open` + `out-of-date/conflicting` + 无 `blocked` 标签的 PR）+ PR 贴 `auto-rebase` 标签即时触发；按 **1 Runner / PR** 扇出。
- [ ] 在 Runner 脚本最前面执行纯确定性 `git rebase`；0 冲突则直接 `git push --force-with-lease --force-if-includes` 并退出（消耗 `0` Token）。
- [ ] 仅在 Rebase 冲突时唤起 Coding Agent，并在 Prompt 中**强制要求两件事**：
  1. 先比对目标分支近期提交，判断本 PR 是否已被 **Superseded**；
  2. 解完冲突后，**必须跑通仓库确定性检查（类型检查 + 测试）**才允许强推，否则走升级分支。
- [ ] 配置异常升级动作原子性落盘：同时在 Git Host 给 PR 贴 `blocked`（并留评论说明卡点/替代提交哈希）+ 在 Ticket Tracker 建单指派相关人。
- [ ] 使用 **GitHub App Token**（而非默认 `GITHUB_TOKEN`）执行回推，确保 Rebase 后的新提交能正常触发 CI 复验。

---

## 🔍 批判性思考 & 时效性提醒

- **视频里漏画了一道至关重要的安全防线：解冲突后必须跑 Automated Checks！**
  - 视频流程图里，Agent 解完冲突直接连向了 `Force-push back to the git host`。但在真实生产中，**“没有 Git 冲突标记”绝不等于“语义与类型正确”**——比如 `main` 刚重命名了一个函数参数或补了一条鉴权校验，Agent 极易在解冲突时把 `main` 的新改动误删或引发类型报错。强烈建议在 Agent 解完冲突与 `--force-with-lease` 之间插入强制门禁：**`typecheck + unit tests`**，任何失败均转入 `blocked` 升级路径，绝不往分支推红灯代码。
- **自动 Rebase 对“人类正在本地编辑的活跃 PR”的体验摩擦**：
  - 即使加了 `--force-with-lease` 不会丢代码，如果某位工程师下班前本地还有未推送的提交，次日早上发现远端分支被午夜 Rebase 改写了全部 commit SHA，本地 `git push` 会直接被拒，还需要手动 `git pull --rebase` 处理。实战缓解策略很实用：
    1. 仅对超过 `24h` 无新提交（非活跃编辑中）的 PR、或明确带有 `agent` / `auto-rebase` 标签的 PR 启用午夜自动 Rebase；
    2. 跳过处于 `Draft` 且由人类主导开发中的 PR，避免打断人类工作流。
- **Stacked PRs（堆叠 PR）与审批重置（Dismiss Stale Reviews）的隐蔽坑**：
  - 许多 GitHub 仓库开启了 **Dismiss stale pull request approvals when new commits are pushed**——午夜自动 Rebase 推送新 SHA 会把同事白天刚点好的 Approve 全部清零，第二天又要重找人审批！此外，对于基于另一条功能分支切出的 **Stacked PR**，自动 Rebase 时必须严格对齐 PR 自身的 `baseRefName`（而非写死 `main`），并且注意父分支重排引发的级联重写。
- **延伸生态对照**：如果只需要“无冲突自动更新分支”而不需要 AI 语义解冲突，GitHub 原生 `Update branch`、Renovate/Dependabot 自动 Rebase 或 Graphite 已能零维护覆盖；`Auto-Rebase` 工厂任务真正的杀手锏在于把**确定性快路径 + AI 语义解冲突 + Superseded 侦测**无缝合一。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- [mattpocock/skills — `skills/in-progress/software-factory/GIT-HOSTS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/GIT-HOSTS.md)
- 上一课：[095 - The Morning Rebase（晨间自动 Rebase 任务）](./095-the-morning-rebase-晨间自动Rebase任务.md)
- 下一课：[097 - The Slow-Query Monitor（慢查询监控工厂任务）](./097-the-slow-query-monitor-慢查询监控工厂任务.md)
