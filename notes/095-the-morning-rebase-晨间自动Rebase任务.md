# 095 - The Morning Rebase（晨间自动 Rebase 任务）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `095 The Morning Rebase.mp4` |
| **视频时长** | `01:24` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/software-factory`、`git rebase`、Excalidraw / TLDraw |
| **前置 / 关联课次** | 上一课：[094 The Ratchet Solution](./094-the-ratchet-solution-棘轮机制实战解答.md) ｜ 下一课：[096 The Morning Rebase Solution](./096-the-morning-rebase-solution-晨间自动Rebase实战解答.md) ｜ 原则呼应：[059 精简编码规范文档](./059-pruning-coding-standards-精简编码规范文档.md) |
| **一句话结论（TL;DR）** | 1 分 24 秒的白板设计布题短片：针对长期挂起、被主干频繁甩开的陈旧 PR 痛点，布置 **`Auto-Rebase`**（每晚午夜自动将所有 Open PR 变基到最新目标分支）工厂任务，并抛出 3 道直击真实分布式架构的设计考题——**先跑确定性脚本再唤起 Agent、处理不可解冲突与已被主干替代（Superseded）的 PR、以及面对 100 条 PR 时的 Runner 扇出粒度**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节 **1 分 24 秒的纯练习布题短片**，画面全程停留在只有标题和 5 角色图例的 Excalidraw 白板上，没有代码演示、也没有架构图成品。
- 尽管短小，Matt 提炼出的 **3 条系统设计约束** 非常一针见血——尤其是把 [059](./059-pruning-coding-standards-精简编码规范文档.md) 的**确定性优先法则（Determinism over Non-determinism）** 从“代码规范分诊”上升到了“软件工厂调度架构”，同时点出了日常极易被忽略的 **Superseded PR（已被主干替代的废弃 PR）** 边界场景。
- 读完本笔记即可直接动手起草架构图，或直接阅读 [096 The Morning Rebase Solution](./096-the-morning-rebase-solution-晨间自动Rebase实战解答.md) 查看参考解法。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:37` | 陈旧 PR 合并冲突痛点 + 提出午夜 `Auto-Rebase` 工厂任务 | 可跳过：背景与任务定义两句话即可吸收 |
| `00:37–01:24` | 3 项核心设计考题（确定性前置、冲突/被替代失败路径、100 PR 并发粒度） | 可跳过：下文已完整展开并给出自检维度 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 45 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：在高频演进的代码库（尤其接入了自动化软件工厂之后）里，一条打开了一两周的 PR 往往被底层的 `main` 分支甩开很远，开发者甚至连“把这条 PR 调到可合并状态到底要花多少精力”都心里没底，导致 PR 越晾越干（left out to dry）。
- **核心任务定义（`Auto-Rebase` / "The Morning Rebase"）**：
  - 白板命题：`Once a day, get all open PR's rebased against their branches.`
  - 预期体验：每天定时（例如**午夜**）自动把所有未合并的 Open PR 对齐到各自的目标分支，次日清晨开发者打开电脑时，手头的 PR 全部处于无冲突的可合并状态。
- **画图时必须正面解决的 3 项架构考题**：
  1. **Determinism Before Agents（确定性前置，拒绝无脑灌 Agent）**：不要傻傻地对每条 Open PR 都起一个 LLM Agent——大量 PR 其实根本没有真实冲突，**先跑一次纯确定性的 `git rebase` 脚本**，省 Token 又省时，只有真正撞上冲突才需要 Agent 登场。
  2. **Non-Happy Failure Modes（非正常失败路径建模）**：不能只画一帆风顺的解冲突，必须处理两类硬故障：
     - Rebase 过程中出现冲突；
     - 某条 PR 已经**彻底过时（totally out of date）**，或者其改动已经被 `main` 上的其他提交**替代（superseded）**——此时强行解冲突毫无意义。
  3. **Runner Scaling / Granularity（并发与 Runner 粒度）**：假设某天晚上同时有 **100 条 PR** 需要 Rebase，难不成全塞进同一个 Runner 里串行硬跑？（Matt 直言：*"I don't think so."*）——倒逼你设计 1-to-N 的并行隔离扇出。
- **最容易漏掉的隐形细节**：Matt 刻意把 **Superseded（被替代）** 与普通 **Merge Conflict（合并冲突）** 并列区分——很多工程师设计自动解冲突 Agent 时，只想着怎么把 `<<<<<<<` 标记清干净，却忘了“原需求已经被别人换种写法合进 `main` 了”这种场景下，AI 越努力“解冲突”越会把最新代码改坏。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么在软件工厂时代，“晨间 Rebase”成了刚需？（`00:00–00:37`）

在传统研发节奏下，PR 冲突已经够烦人；而在接入了 Implementer、Ratchet 等多条自主工厂任务后，主干合并吞吐量大幅上升，分支漂移（Branch Drift）速度会成倍放大：
- 人类开发者写了一半、等待设计评审的 PR，只要晾上几天就会标红冲突；
- 哪怕工厂自己生成的 Ratchet PR 或架构重构 PR，只要队列里有几条先后合并，后面排队的 PR 也会连锁变脏。
- 把这项繁琐且高度重复的同步维护外包给**午夜定时工厂任务**，能显著降低团队每天早上的心智启动摩擦力。

### 2. 三道架构设计考题的底层意图拆解（`00:37–01:24`）

| 架构考题 | 背后考验的软件工厂原则 | 反模式（错误画法） | 正确思考方向（预告 `096`） |
| :--- | :--- | :--- | :--- |
| **1. Determinism Before Agents** | 把确定性工作留给脚本，把概率性算力留给真正的语义难题 | 每个 PR 启动即拉起 Claude Code 执行 `git rebase` | Runner 先跑确定性 Shell 脚本 `git rebase`，0 冲突直接推送结束，**零 Token 消耗** |
| **2. Non-Happy Failure Modes** | 永远为自主任务画清错误升级出口，防死循环与静默破坏 | 冲突解不开就反复重试，或让 Agent 硬塞代码强推覆盖 | 识别不可解冲突与 **Superseded PR**，打阻断标签并升级给人类裁决 |
| **3. 100 PRs Scaling** | 隔离爆炸半径、避免单点超时与跨 PR 上下文串味 | 单 Runner `for pr in 100_prs` 串行循环 | Orchestrator 过滤出需处理的 PR 后，按 **1 Runner / PR** 扇出并行执行 |

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中 Excalidraw 白板布题原貌（`00:00–01:06`）

```text
左侧标准 5 角色图例：
  [Purple] Human
  [Green]  Ticket Tracker
  [Yellow] Runner
  [Orange] Git Host
  [Blue]   Orchestrator

右侧任务标题与命题：
  Auto-Rebase
  Once a day, get all open PR's rebased against their branches.
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/in-progress/software-factory/SKILL.md` 与 `EXAMPLE-TASKS.md`：
- **课程独占拓展任务**：截至当前版本，官方 `EXAMPLE-TASKS.md` 收录了 9 类 Task（`Explore`、`Implementer`、`Automated review`、`Rework`、`Decompose`、`Ratchet`、`Fix`、`Architecture`、`Retro`）和 2 类 Ticket Source，**尚未收录 `Auto-Rebase` 任务**——因此 `095`–`096` 是视频课程独有的增量架构案例。
- **与 `SKILL.md` 方法论完全咬合**：本课提出的三条约束，本质上是把 `SKILL.md` 的核心设计原则落地到具体新任务中——尤其是 `Question every task` 中的第 2 题（读写哪些服务）、第 4 题（人类在何处重入）和第 5 题（如何防止同一批 PR 被反复无效重跑），同时也呼应了 [059](./059-pruning-coding-standards-精简编码规范文档.md) 的 **Determinism over Non-determinism** 铁律。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Determinism-First Escalation（确定性前置分层架构）** | 工厂 Runner 的零 Token 降本范式：在拉起 Coding Agent 前，先用纯确定性脚本尝试执行标准操作（如 `git rebase`），成功即零模型消耗结束，仅在确定性步骤失败时升级唤起 LLM。 | 无差别对每条任务直接启动 Agent |
| **Superseded PR（已被替代的 PR）** | 其原本要解决的问题或实现的功能已由 `main` 分支上其他合并提交以相同或不同方式覆盖的陈旧 PR；此类 PR 无法通过“解合并冲突”有意义地挽救，必须识别并升级给人类关闭或重构。 | 普通 `Merge Conflict`（二者处理策略截然不同） |
| **1-to-N Runner Fan-Out（1 对 N 执行器并行扇出）** | Orchestrator 面对批量待处理对象（如 100 条 Open PR）时，不为全部对象复用同一 Runner 串行循环，而是按“1 条 PR = 1 个独立一次性 Runner”扇出并发，隔离超时与故障半径。 | 单 Runner 巨型循环批处理 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **不要拿大炮打蚊子：确定性永远排在 Agent 前面**：只要某个步骤存在低成本的确定性快路径（如无冲突 `git rebase`、自动格式化、静态检查），就必须把它放在 Runner 最前面挡掉 70%–80% 的简单情况，把昂贵的 LLM 推理留给真正需要语义理解的硬冲突。
2. **自主系统设计的分水岭在“非正常路径”**：快乐路径（Happy Path）谁都能 30 秒画出来；真正区分玩具脚本与生产级软件工厂的，是能否在白板上先想清“解不开怎么办”“已经被 `main` 替代了怎么办”“同时来 100 条怎么办”。

### 动手画图自检清单（建议先画再看 `096`）
- [ ] 在白板上画出触发器：除了每晚午夜 Cron，如果白天刚合完一条 PR 就把另一条搞冲突了，有没有按需手动触发入口？
- [ ] 明确在 Runner 内部把“脚本尝试 Rebase”与“唤起 Agent 解冲突”拆成两个清晰节点，标注各自走向。
- [ ] 思考 Rebase 重写提交历史后如何安全推回 Git Host，防止覆盖人类刚推送的新提交。
- [ ] 为“冲突难以解决”与“PR 已被替代”画清人类重入路径，并阻止次日午夜继续死循环重试同一条废 PR。
- [ ] 完成后对照 [096 The Morning Rebase Solution](./096-the-morning-rebase-solution-晨间自动Rebase实战解答.md) 核验完整解法。

---

## 🔍 批判性思考 & 时效性提醒

- **先想清楚团队是否真的需要 Rebase（vs. Merge / Merge Queue）**：
  - `Auto-Rebase` 的前提是团队偏好线性提交历史（Rebase 工作流）。在动工建这套工厂前，值得先评估更轻量的现成替代方案：如果团队允许分支合入 `main`（GitHub 原生 `Update branch` merge commit），则不会改写提交哈希、也无需 force-push；如果只是防止主干变红，**GitHub Merge Queue** 或 **Graphite / Aviator** 也能解决大部分合并排队问题。真正需要 AI 介入的核心价值点，在于**语义级自动解合并冲突**。
- **跨时区团队的“午夜陷阱”**：
  - Matt 提到的“午夜跑 Rebase，早上醒来全清爽”隐含着**全员处于同一时区**的假设。对横跨中美欧的分布式团队而言，永远不存在“全员睡觉的午夜”，因此安全推送机制（[096](./096-the-morning-rebase-solution-晨间自动Rebase实战解答.md) 将展开的 `--force-with-lease`）与防打扰策略（例如只对非 `WIP` / 非活跃推送中的 PR 生效）会成为必选项。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- 上一课：[094 - The Ratchet Solution（棘轮机制实战解答）](./094-the-ratchet-solution-棘轮机制实战解答.md)
- 下一课：[096 - The Morning Rebase Solution（晨间自动 Rebase 实战解答）](./096-the-morning-rebase-solution-晨间自动Rebase实战解答.md)
- 原则前情：[059 - Pruning Coding Standards（精简编码规范文档）](./059-pruning-coding-standards-精简编码规范文档.md)
