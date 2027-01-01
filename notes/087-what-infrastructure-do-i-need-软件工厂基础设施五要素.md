# 087 - What Infrastructure Do I Need（软件工厂基础设施五要素）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `087 What Infrastructure Do I Need.mp4` |
| **视频时长** | `08:42` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/software-factory`（将在 `088` 引入）、GitHub Actions、`gh` CLI、MCP Server、Daytona、Sandcastle、Langfuse |
| **前置 / 关联课次** | 上一课：[086 Chaining the Whole Factory Solution](./086-chaining-the-whole-factory-solution-串联整条软件工厂实战解答.md) ｜ 下一课：[088 Choosing Your Infrastructure](./088-choosing-your-infrastructure-工厂基础设施选型练习.md) ｜ [089 Choosing Your Infrastructure Solution](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md) |
| **一句话结论（TL;DR）** | Part 2（生产级自建工厂）开篇总览：把 Part 1 打包在 GitHub 上的教学流水线拆解为 **5 个可独立替换的基础设施槽位**（Ticket Tracker / Git Host / Runner / Orchestrator / Observability Platform），明确选型优先级（前两项沿用现状，**Runner 与 Orchestrator 是 `P1`**，**Observability 是 `P2`**），并公开 Matt 自己的生产技术栈（`Linear + GitHub + Daytona + Custom Server (Sandcastle) + Langfuse`）与自建编排器的真实维护代价。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节 **8 分 42 秒的纯架构拆解讲座**，全程围绕一张 5 槽位 Excalidraw 架构图与若干浏览器截图讲解，**不包含 Live Coding、终端排错或复杂人机拉扯**。
- 对日常高频使用 Coding Agent 的工程师来说，本课的核心价值是建立一套**解耦的工厂基础设施心智模型**：不再把“软件工厂”和“GitHub Actions”画等号，而是看清每个槽位各自的职责、状态边界（**Runner 必须完全无状态且可随时销毁**）、选型优先级（`P1` vs `P2`），以及自建 Orchestrator 的隐性维护成本。
- 下文已 100% 完整还原视频里的五要素定义、各槽位候选生态对比表、优先级矩阵与 Matt 生产架构运行链路；看完本文档即可直接进入 [088](./088-choosing-your-infrastructure-工厂基础设施选型练习.md) 与高能实战课 [089](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:20` | 为什么要脱离 GitHub Actions + 五大基础设施总览图 | 可跳过：核心动机是“私有仓库跑 Actions 要付分钟费”，五槽位定义见下文表格 |
| `01:21–06:14` | 逐一拆解 5 个槽位（Ticket Tracker → Observability）及替代产品 | 可跳过：典型枚举式概念拆解，下文矩阵已完整覆盖并对照最新官方调研文档 |
| `06:15–07:11` | `P1` / `P2` 决策优先级矩阵与棕地（Brownfield）现实 | 可跳过：核心结论即“别急着换工单和代码托管，集中火力选 Runner 和 Orchestrator” |
| `07:11–08:42` | Matt 的真实生产栈（Linear + GitHub + Daytona + Sandcastle + Langfuse）及吐槽 | 按需速看 90 秒：可听 Matt 亲口点评 Daytona 定价怪异与自建编排器 *"still a little bit buggy"* 的真实体感 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60–90 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：Part 1（截至 `086`）为了零门槛教学把整套软件工厂塞进了公开仓库的 GitHub Issues + GitHub Actions 里；但绝大多数企业生产代码都是**私有仓库**，持续跑 GitHub Actions 会产生高昂账单，且企业往往已有固定的 Jira/Linear 或自建内网代码库。Part 2 的目标是把这套工厂拆开，装配到你自己的真实基础设施上。
- **核心观点与判断法则**：
  1. **软件工厂的 5 个可插拔基础设施槽位**：
     - **Ticket Tracker（工单追踪器）**：人类与 Agent 沟通、派活与记录任务状态的界面（GitHub Issues / Linear / Jira / Trello / Asana；通过 `gh` CLI 或 MCP Server 对接）。
     - **Git Host（代码托管平台）**：分支、PR、代码审查与合并所在地（GitHub / GitLab / Bitbucket；内网不出网场景用自托管 Forgejo / Gitea）。
     - **Runner（执行器，[P1]）**：执行单次 Agent **Run** 的沙箱化、一次性算力环境（GitHub Actions / E2B / Daytona / 自建 VPS 容器）。**铁律：Runner 必须极度可丢弃（Disposable），零持久化状态留在机器上**，所有产物回写到 Git Host（Commit/PR）或 Ticket Tracker（评论/标签）。
     - **Orchestrator（编排器，[P1]）**：追踪并发中的 Runner、监听事件触发（如 `agent:explore`/`agent:implement` 标签）或定时循环（Cron/Loop），并负责错误处理（GitHub Actions / GitLab CI / 自建 Server+DB / OpenAI **Symphony** 规范 / 托管平台如 Claude Code on the web）。
     - **Observability Platform（可观测平台，[P2]）**：弥补 CI 单次日志的盲区，提供跨 Run 的全局指标（单任务成本、整体成功率、A/B 策略对比；可选 Langfuse / LangSmith / 模型商原生工具 / 集成进自建编排器）。
  2. **现实世界选型优先级（从既成事实到新增基建）**：
     - **既成事实（不轻动）**：Ticket Tracker 与 Git Host（团队迁移成本极高，顺着现有工具接入）。
     - **`P1` 核心新决策**：**Runner** 与 **Orchestrator**——这是最常需要新采购或以新范式改造既有云资源的环节。
     - **`P2` 延后引入**：**Observability Platform**——在工厂稳定产出价值与任务量之前完全可以暂缓。
  3. **Matt 的生产参考栈与 Build vs. Buy 现实教训**：
     - `Linear`（UI 顺手）+ `GitHub`（不动）+ `Daytona`（启动极快、环境可定制、沙箱安全强，但定价结构有点怪）+ `Custom Server`（基于 Sandcastle 向 Daytona 派活）+ `Langfuse`（全链路遥测）。
     - **血泪提醒**：自建编排器听起来简单，但要跑得稳需要持续投入工程维护；Matt 坦承自己的 Sandcastle 自建服务器至今仍 *"a little bit buggy"*，这也是 Part 1 没要求学员直接自建编排器的原因。
- **Matt 生产工厂端到端运行流**：`Linear 出现工单` → `Custom Server（Orchestrator）监听并向 Daytona 派发任务` → `Daytona（Runner）拉码干活后向 GitHub 提 PR / 向 Linear 写评论` → `全程遥测流入 Langfuse（Observability）`。
- **最容易漏掉的隐形细节 / 金句**：
  - GitHub Actions 在可观测性上的真实定位只是 **`GitHub Actions - ish`**——能看单次 Run 的控制台日志，但**无法回答跨 Run 的工程决策问题**（“方案 A 还是方案 B 成功率更高？每张 Ticket 平均烧了多少钱？”）。
  - **OpenAI Symphony** 被 Matt 特别点名为 *"particularly good"* 的开源编排器设计规范，值得想自研 Orchestrator 的团队参考。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么 Part 2 要把 GitHub 拆开？（`00:00–01:20`）

Part 1 借助公开仓库的免费 GitHub Actions 让你亲眼跑通了 `explore → implement → review → retro` 闭环，但真实工作环境会立刻撞上三个现实约束：
1. **成本约束**：企业代码几乎全是私有仓库（Private Repos），而 GitHub Actions 在私有仓库按分钟计费，高频跑 10–60 分钟的 Agent 任务成本会迅速失控。
2. **存量工具惯性**：公司早就定了 Jira + Bitbucket 或 Linear + GitHub，不可能为了跑一个 AI 工厂去全公司迁移工单和代码库。
3. **合规与网络隔离**：大量受监管行业要求源码**绝不能离开企业内网**，必须落到自托管设施上。

因此，Part 2 的三步路线图非常清晰：
1. **拆解槽位**（本课 `087`）：看清 GitHub 替我们悄悄打包了哪 5 块基础设施；
2. **映射现状**（[088](./088-choosing-your-infrastructure-工厂基础设施选型练习.md) & [089](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md)）：结合团队现有设施选定 5 个槽位的落地产品并产出 Spec；
3. **白板设计任务**（[090](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) 起）：在确定的基础设施上设计并串联各类自主工厂任务。

### 2. 五大基础设施槽位深度拆解（`01:21–06:14`）

| 槽位 | 决策优先级 | 核心职责 | Part 1 教学默认 | 课中点名的替代方案 | 关键选型考量 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Ticket Tracker** | 既成事实（沿用） | 人机交互界面、任务队列、分派、状态与评论通信 | GitHub Issues | **Linear**、**Jira**、**Trello**、**Asana** | 必须提供可编程读写接口（GitHub 用 `gh` CLI；Linear/Jira 用 **MCP Server**）与清晰的路由标记（标签/状态） |
| **2. Git Host** | 既成事实（沿用） | 托管源码、分支、PR、代码审查与合并门禁 | GitHub | **GitLab**、**Bitbucket**、**Forgejo**、**Gitea** | Atlassian 体系常将 Bitbucket 与 Jira 配对；**代码不出内网**时选开源自托管的 Forgejo 或 Gitea |
| **3. Runner** | **`[P1]` 核心新决策** | 执行单次 Agent **Run** 的隔离、一次性算力沙箱 | GitHub Actions（如 `5m 51s` 的 PR Review Job） | **Your Own VPS**（每 Run 起新容器）、**E2B**、**Daytona** | **极度可丢弃（Disposable）**：机器上零持久状态，所有产出只落盘到 Git Host 或 Ticket Tracker |
| **4. Orchestrator** | **`[P1]` 核心新决策** | 追踪并发 Runner、事件触发（标签/Webhook）、定时循环（Cron/Loop）与错误兜底 | GitHub Actions（标签触发 Workflow） | **GitLab CI**、**Your Own Orchestrator**（Server + DB）、**Symphony**（OpenAI 规范）、**Hosted Agent Platform**（如 Claude Code on the web） | 决定工厂的可靠性上限：防漏触发、防重入、处理卡死、控制并发与循环上限 |
| **5. Observability Platform** | **`[P2]` 延后引入** | 全局跨 Run 指标：成本核算、成功率统计、不同策略/Prompt A/B 对比 | `GitHub Actions - ish`（仅有单次 Run 日志） | **Langfuse**、**LangSmith**、模型商原生工具、或内建进自建编排器 | 工厂跑出一定体量后再接入也不迟，但长期调优与成本核算离不开它 |

#### 关于 Runner 的核心不变量（`03:04–04:16`）
Matt 展示了一条真实的 Part 1 PR Review 运行记录（`Agent — Review A Pull Request / Landing Page #6`，耗时 `5m 51s`），包含 `Transition labels → Checkout PR → Collect three primary sources → Setup Node 22 → Install dependencies → Install Claude Code → Cache agent-browser's Chrome` 等步骤。他借此强调了一条贯穿整套软件工厂设计的架构铁律：
> **Runner 必须尽可能“一次性/可抛弃”（as disposable as possible）。** 即使底层宿主机（如自建 VPS）是长期存活的，单次 Run 所处的容器或沙箱也绝不能承载跨 Run 的业务状态。一切状态必须外化到 **Git Host**（代码、分支、PR）与 **Ticket Tracker**（评论、标签、状态）中。

### 3. `P1` vs. `P2` 优先级矩阵与棕地（Brownfield）策略（`06:15–07:11`）

```mermaid
flowchart LR
    subgraph Fixed["既成事实：顺应团队现状（极少迁移）"]
        TT["1. Ticket Tracker\n(Linear / Jira / GitHub Issues)"]
        GH["2. Git Host\n(GitHub / GitLab / Forgejo)"]
    end
    subgraph P1["[P1] 核心新增基础设施决策"]
        OR["4. Orchestrator\n(事件触发 / 并发 / 循环 / 容错)"]
        RN["3. Runner\n(隔离算力 / 极度可丢弃)"]
    end
    subgraph P2["[P2] 规模化后再补齐"]
        OB["5. Observability Platform\n(全局成本 / 成功率 / Trace)"]
    end

    TT -- "事件 / 标签 / 评论触发" --> OR
    OR -- "调度与超时回收" --> RN
    RN -- "推送分支 / 开 PR" --> GH
    RN -- "回写评论 / 更新状态" --> TT
    RN -. "遥测 Trace 与成本指标" .-> OB
```

- **别在错的地方花精力**：很多团队一谈“建 AI 工厂”就纠结要不要把 Jira 换成 Linear、把 Bitbucket 换成 GitHub，结果项目在立项阶段就死在组织阻力上。Matt 明确将这五项按**决策投入顺序**排序：前两项当作固定约束（Work with what you have），把 80% 的架构精力聚焦在 **`P1` 的 Runner + Orchestrator**，把 **Observability (`P2`)** 留作第二阶段增强项。

### 4. Matt 生产架构实景与 Build vs. Buy 警示（`07:11–08:42`）

```mermaid
flowchart LR
    L["Ticket Tracker\nLinear"] -- "监听工单事件" --> CS["Orchestrator [P1]\nCustom Server (Sandcastle)"]
    CS -- "派发隔离沙箱任务" --> DT["Runner [P1]\nDaytona"]
    DT -- "创建 PR / 推送分支" --> GH["Git Host\nGitHub"]
    DT -- "回写评论 / 更新进展" --> L
    DT -. "流式上报运行遥测" .-> LF["Observability [P2]\nLangfuse"]
    CS -. "编排事件与状态" .-> LF
```

Matt 毫不避讳地分享了自己真实生产环境的选型与踩坑感受：
- **Linear + GitHub**：Linear 在整理和微调任务时的交互体验极佳；代码短期内不会离开 GitHub。
- **Daytona**：启动速度极快（*"starts up extremely fast"*）、运行环境可深度定制、沙箱隔离安全性好；缺点是**定价结构有点怪异**（*"their pricing structure is a little bit weird"*）。
- **Custom Server（底层基于 Sandcastle）**：本质上是一个监听 Linear 并把作业分发给 Daytona 的轻量调度服务。但 Matt 给出一个非常诚实的 **Build vs. Buy 警告**：
  - 亲手维护一个高可用的自定义 Orchestrator 服务器其实**很耗精力**，他自己的 Sandcastle 调度服务目前仍然 *"a little bit buggy"*（这也直接为 [089](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md) 里他最终弃用纯自建调度、改选耐用工作流引擎 **Inngest** 埋下了伏笔）。
- **Langfuse**：承接所有运行遥测数据，用于全局成本与成功率度量。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实架构对照：Part 1 教学栈 vs. Matt 生产参考栈

| 基础设施槽位 | 优先级 | Part 1 教学默认（All on GitHub） | Matt 生产参考栈（课中实景） | 核心差异 |
| :--- | :--- | :--- | :--- | :--- |
| **Ticket Tracker** | 固定 | GitHub Issues（`gh` CLI + Labels） | **Linear** | 更适合产品/研发团队做 Triage 与任务整理 |
| **Git Host** | 固定 | GitHub | **GitHub** | 保持不变 |
| **Runner** | `P1` | GitHub Actions（公仓免费，私仓按分钟付费） | **Daytona** | 极速启动、可定制镜像与更强沙箱边界，避开私有仓 Actions 分钟计费 |
| **Orchestrator** | `P1` | GitHub Actions（事件/标签/Cron 触发） | **Custom Server (Sandcastle)** | 脱离 GitHub 生态绑定，但引入了自建调度服务器的运维与 Bug 成本 |
| **Observability Platform** | `P2` | GitHub Actions（`-ish`：仅单 Run 日志） | **Langfuse** | 获得跨 Run 的 Token 成本、工具调用 Trace 与成功率全局视野 |

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库最新的 `skills/in-progress/software-factory/SKILL.md` 及配套 4 份选型指南（`GIT-HOSTS.md`、`TICKET-TRACKERS.md`、`RUNNERS.md`、`OBSERVABILITY-PLATFORMS.md`，截至 `2026-10` 调研快照）：
- **高度一致的骨架**：核心 5 槽位划分、Runner 极度可抛弃原则（*"Nothing on it survives the run, even when the machine itself is long-lived"*）以及 *"Buy the services and build the tasks"* 的核心哲学完全一致。
- **官方最新源码补充/演进的关键细节**：
  1. **新增第 6 个服务槽位：`Ticket source（工单来源）`**——官方 `SKILL.md` 将工厂外部往 Ticket Tracker 提单的入口（如应用内 Feedback 按钮、慢查询/错误率监控告警、用户收件箱）独立成槽位，专门用于约束“如何防止外部来源重复建单”。
  2. **Runner 枚举扩展为 5 大类别**：视频 `087` 中仅提及 GitHub Actions、E2B、Daytona 和自建 VPS（**未提及 Modal、Vercel Sandbox、Fly Machines 或 Sprite**）；而在最新 `RUNNERS.md` 中，已系统归类为 5 类——`CI runner`、`MicroVM API`（增补 `Modal Sandboxes`、`Vercel Sandbox`，特别点出 Vercel 仅按 Active CPU 计费、等模型响应几乎免费）、`Bundled agent platform`（`Claude Code cloud`、`Claude Managed Agents`、`Codex cloud`、`Copilot coding agent`）、`Bring-your-own worker`（`Claude Code self-hosted environments`、`Cursor self-hosted pool`）与 `Own VPS or containers`（`Fly Machines`、`Hetzner Cloud + Docker`、`Kubernetes Jobs`）。
  3. **多级混合 Runner 策略**：最新 `RUNNERS.md` 明确指出 *"Runner choice is per run"*——例如用便宜的 CI Runner 跑 `review`，用 MicroVM 跑 `implement`，不必全工厂锁死同一算力。
  4. **可观测性接线标准明确化**：最新 `OBSERVABILITY-PLATFORMS.md` 汇总了 5 种接线钩子（`Harness OTel`、`Platform push`、`SDK wrapper`、`Hook plugin`、`Gateway`），并特别警告了 **Daytona 仅保留 3 天沙箱日志**、**GitHub 默认 `GITHUB_TOKEN` 不会触发下游 Workflow 链路**等长期暗坑。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Ticket Tracker（工单追踪器）** | 软件工厂的人机交互界面与任务状态库，人类在此提单、评论、贴标以派发或纠正 Agent 工作（如 GitHub Issues、Linear、Jira）。 | `issue tracker`, `ticket manager`, `project board` |
| **Git Host（代码托管平台）** | 存放源码、分支、PR、审查与合并门禁的基础设施槽位（如 GitHub、GitLab、Bitbucket、Forgejo、Gitea）。 | `code host`, `forge`, `repo` |
| **Runner（执行器）** | 执行单次 Agent **Run** 的隔离、一次性算力环境；严禁在机器上保留跨 Run 业务状态，所有结果须回写至 Git Host 或 Ticket Tracker。 | `server`, `host`, `box`, `compute`, `sandbox` |
| **Orchestrator（编排器）** | 工厂控制中枢，负责监听外部事件或定时循环、调度并发 Runner、跟踪运行状态（排队/运行/完成）并处理异常超时。 | `dispatcher`, `scheduler`, `control plane` |
| **Observability Platform（可观测平台）** | 汇集各 Runner 的日志、Trace 与成本数据的全局监控层，用于统计跨 Run 成功率与 Token 消耗（选型优先级 `P2`，初期可刻意留空）。 | `observability`, `logs`, `monitoring`, `dashboard` |
| **Disposable Runner（可丢弃执行器原则）** | 无论底层是云端 MicroVM 还是自有 VPS 容器，每次 Run 都从干净环境启动并在结束后销毁，绝不把机器本身当作状态存储的架构铁律。 | 有状态长驻 Agent 服务器 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **软件工厂 ≠ GitHub Actions**：GitHub 只是一张把 5 个槽位打包在一起的“教学新手卡”；进入私有仓库生产环境后，必须把这 5 个槽位解耦开来看，按需插拔。
2. **先守住存量，再打 `P1`，最后补 `P2`**：不要试图说服公司换掉 Jira/GitLab；顺着现有 Ticket Tracker 和 Git Host 接入，把架构设计力气全部押在 **`Runner` + `Orchestrator`** 上，可观测平台等工厂真正转起来再补。
3. **无状态 Runner 是隔离与可靠性的基石**：把全部记忆外化到 Git（分支/PR）和 Ticket（评论/状态），才能放心地随时杀掉卡死的沙箱、并行跑 10 个任务而不互相污染。
4. **“买服务、造任务”（Buy the services, build the tasks）**：正如 Matt 自建 Sandcastle 调度服务器的教训所示，基础设施编排很枯燥却极易出隐蔽 Bug，真正的业务壁垒在于你为团队定制的 Factory Tasks，而非自己手搓一个半成品任务队列。

### 可直接复用的操作清单
- [ ] **盘点团队现状（锁定固定槽位）**：写下当前公司正在使用的 Ticket Tracker（及其 CLI/MCP/Webhook 能力）和 Git Host（以及源码是否允许出内网）。
- [ ] **评估 `P1` 算力与编排组合**：根据私有仓库数量、合规边界与并发频率，在「继续用 CI Runner」「MicroVM API（Daytona/E2B/Vercel/Modal）+ 独立 Orchestrator」「托管 Agent 平台」「自有 VPS/K8s」之间初筛 2 套方案。
- [ ] **检查安全与成本盲区**：核对目标 Git Host 的 Bot 身份与分支保护规则是否受套餐限制，估算单次 Run 的模型 Token 成本与算力分钟费占比。
- [ ] **刻意决定 `P2` 策略**：若当前日均运行量极低，明确写下“首期 Observability = `deliberate none`（复用 Runner/Orchestrator 自带视图）”，待进入批量自动触发或 `/retro` 刚需阶段再接入 Langfuse/现有 APM。

---

## 🔍 批判性思考 & 时效性提醒

- **算力费用 vs. 模型 Token 费用的真实占比（防止优化错方向）**：
  - 视频开头强调“脱离 GitHub Actions 是因为私有仓库要付 Actions 分钟费”，但在实际生产账单里（正如 Matt 在 [089](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md) 算出的账），一次 10–30 分钟的 Agent 运行在 MicroVM 上的算力成本往往只有几美分（例如 Daytona 约 `` `$0.08/run` ``），而前沿模型 Token 费用常常高出 1–2 个数量级。真正推动团队脱离 GitHub Actions 的，往往不只是分钟费，而是**私有仓库 Actions 触发链限制（`GITHUB_TOKEN` 陷阱）、缺乏外部 Ticket Tracker 原生事件（如 Linear Agent Session）、冷启动慢、以及长任务编排/可观测能力不足**。
- **过度工程化警示（何时不必拆开 GitHub？）**：
  - 如果你的团队规模小、代码本来就在 GitHub、工单也在 GitHub Issues、每天只跑个位数次人工贴标触发的 Run，**留在 All-on-GitHub 反而是维护成本最低的务实选择**——千万不要为了“看起来像大厂架构”在第一天就同时拉起 Linear + Inngest + Fly + Daytona + Langfuse 五套账号与密钥轮换。
- **时效性与生态演进（`2026-10` 至今）**：
  - Runner 与托管 Agent 平台是当前变化最快的赛道：按 Active CPU 计费的沙箱（如 Vercel Sandbox，等待 LLM 流式返回时不烧 CPU 费）、托管工作流（Claude Code cloud / Routines / Managed Agents）以及自托管 Worker（BYO Worker）都在快速迭代。正如官方 `software-factory` 调研文档所强调：**5 个槽位的架构划分与“谁拥有循环/谁拥有机器”的类别特征变化极慢，但具体厂商的价格、超时上限、免费额度和 Beta 状态几乎按月失效，落地前务必现查一手文档**。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- [mattpocock/skills — `skills/in-progress/software-factory/RUNNERS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/RUNNERS.md)
- [mattpocock/skills — `skills/in-progress/software-factory/TICKET-TRACKERS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/TICKET-TRACKERS.md)
- [mattpocock/skills — `skills/in-progress/software-factory/GIT-HOSTS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/GIT-HOSTS.md)
- [mattpocock/skills — `skills/in-progress/software-factory/OBSERVABILITY-PLATFORMS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/OBSERVABILITY-PLATFORMS.md)
- 上一课：[086 - Chaining the Whole Factory Solution（串联整条软件工厂实战解答）](./086-chaining-the-whole-factory-solution-串联整条软件工厂实战解答.md)
- 下一课：[088 - Choosing Your Infrastructure（工厂基础设施选型练习）](./088-choosing-your-infrastructure-工厂基础设施选型练习.md)
