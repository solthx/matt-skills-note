# 089 - Choosing Your Infrastructure Solution（工厂基础设施选型实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `089 Choosing Your Infrastructure Solution.mp4` |
| **视频时长** | `13:21` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/grill-me`、`/software-factory`、`/spec`（`/to-spec`）、Inngest、Fly.io、Daytona、Linear Agent App、Langfuse Cloud（OTel） |
| **前置 / 关联课次** | 上一课：[088 Choosing Your Infrastructure](./088-choosing-your-infrastructure-工厂基础设施选型练习.md) ｜ 下一课：[090 Whiteboard Your Own Tasks](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) |
| **一句话结论（TL;DR）** | 含金量爆棚的 13 分钟生产级架构选型 Live Demo：通过 19 轮 `/grill-me` + `/software-factory` 深度拉扯、实时联网核价与 **3 次关键人类否决 AI 建议**（弃用 Worker 阻塞跑沙箱改为事件回调以防部署杀任务、坚持 Daytona 消化信用额度、独立建 `cohort-005-factory` 仓库支持多仓库接入），最终沉淀为可直接施工的 GitHub Spec `#16`（`Linear + GitHub App + Inngest + Fly.io 无库 Worker + Daytona 一次性沙箱 + Langfuse Cloud OTel`）。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- 这是 Part 2 迄今为止**工程含金量最高、最值得完整观看（或精准跳看核心 9 分钟）的实战课**。它远不止是一次工具选型演示，而是一堂教科书级的**“资深架构师如何与 Coding Agent 做分布式系统权衡”**的现场实录：
  1. **现场示范“共享词汇强纠偏”**：开场第 54 秒 Claude 没加载 `/software-factory` 便用起了 `"control plane"` 等非标词，Matt 立刻发 `/software-factory use the language here` 强行拉齐术语。
  2. **AI 拆出编排器 5 大生死难题，帮人看清 Build vs. Buy 的真实分水岭**：即使每天只跑寥寥几次 Run，编排器也必须扛住**丢触发、重复触发、卡死超时、并发/循环上限、运行可见性**；是否选耐用工作流引擎（Inngest）本质上是“花钱买厂商兜底这五件事” vs “自己写定时对账扫描（Reconciliation Sweep）+ 僵尸收割器（Reaper）”。
  3. **3 次精彩的人类否决 AI 推荐（Override）**：
     - **Q3（部署安全）**：AI 推荐最小改动的“Worker 挂着 Sandcastle 等 60 分钟”；Matt 敏锐意识到**软件工厂本身部署极其频繁**，硬否决并改选 `noSandbox()` 全脚本跑在一次性 Runner 上 + Inngest `step.waitForEvent`，做到**随时发版绝不杀在途 Run**！
     - **Q5（商业务实）**：AI 推荐 Fly Machines 省账单种类；Matt 务实选 Daytona，因为手里有现成信用额度。
     - **Q17（多仓扩展性）**：AI 推荐放进当前业务仓 `factory/`；Matt 否决并单建私有仓 `cohort-005-factory`，因为公司级工厂应该能同时拉取多个业务仓库，而不是绑死 Monorepo 假设。
  4. **暴露一个极易踩中的“可观测性 × 复盘”死角**：一次性 Daytona 沙箱跑完立即销毁，导致表面上的“3 天沙箱日志”**根本留不住 Agent Transcript**，直接废掉 `/retro`！于是用 **Claude Code 原生 `OTEL_*` 零改代码直连 Langfuse Cloud** 漂亮破局。
  5. **安全边界做到生产级极细粒度**：1 小时有效期的 GitHub App Installation Token + `agent/*` 分支 Ruleset、仅限 `runner/*` 前缀的 Inngest Event Key + 一次性 Completion Token，确保即使沙箱内的 Agent 被 Prompt 注入失控，也绝碰不到 `main` 或伪造其他工厂任务。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:54–01:39` | Claude 漏载 `/software-factory` 用错词 → Matt 强行校准词汇 | 直观体会 `disable-model-invocation: true` 的实操陷阱与秒级拉齐手段 |
| `02:26–04:39` | 编排器 5 大生死难题拆解 + Inngest vs. 自建 Postgres 权衡 + 警惕 Trigger.dev 滑向全包锁定 | **全片架构密度最高段之一**：透彻讲清“为什么低 QPS 工厂照样需要耐用工作流” |
| `04:53–05:54` | 厘清“Inngest 不运行你的代码” + Fly.io `connect()` 容器 vs. Vercel 无服务器对比 | 破除对 Inngest 的常见误解，看清为什么 Serverless 缺 `git` 与磁盘会卡脖子 |
| `06:32–08:06` | **Q3 硬核否决 AI 推荐**（部署不杀任务架构）+ Q4 短时 GitHub App Token vs. Tigris Bundle | **必看纠偏**：软件工厂高频发版场景下，阻塞式沙箱编排的致命缺陷与优雅解法 |
| `09:28–10:49` | 可观测性盲区审计（销毁沙箱 = 销毁 `/retro` 证据）+ Langfuse 计费单元估算与 OTel 零侵入接入 | 看懂为何“一次性沙箱 + 无 Observability”会让复盘机制彻底失明 |
| `11:25–13:21` | 切回批量轮次快速拍板 Q12–Q19（含 Q17 独立工厂仓库否决）→ `/spec` 输出 `#16` 完整 Spec | 看 Matt 如何把 13 分钟的密集决策无损收束成 26+ 条 User Stories 的可执行 Spec |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 13 分钟高能实战的全部架构决策与权衡细节。

- **背景与要解决的问题**：接续 `088` 练习，在已锁定 **Linear（Ticket Tracker）** 与 **GitHub（Git Host）** 的前提下，通过 `/grill-me` 实时查价与多轮架构博弈，把 Part 1 的 4 条 GitHub Actions 工作流（`agent:explore`、`agent:implement`、`agent:review` + Cron）完整迁移到一套生产级独立基础设施，并沉淀成可执行 Spec。
- **核心观点与判断法则**：
  1. **编排器 5 大生死要求（即使每天只跑几次）**：防丢触发（停机漏 Webhook）、防重触发（Webhook 重试防幂等）、卡死超时（10–60 分钟 Agent 静默挂掉需外部判死与清理）、单票并发与循环封顶、状态可见性。选 **Inngest（耐用工作流）** 等于把这 5 件事外包给平台，省去自建 Postgres + 对账扫描 + 僵尸收割器的持续运维。
  2. **Inngest 不托管业务代码，必须配一台薄薄的 Function Host**：最终采用 **Fly.io 小型 Node 容器 + `connect()` 模式**（月费仅几美元、自带 `git` 和磁盘、无需暴露公网入站端点、无需自建数据库），由它承载极短的启动/收尾 Step 并唯一保管所有长寿命写凭证（Linear / GitHub / Webhook Secrets）。
  3. **高频发版铁律（Q3 人类否决 AI）**：拒绝让 Worker 挂着长连接等微虚拟机跑完（部署一次就会杀掉所有在途 60 分钟 Run）；改为 **整套脚本在一次性 Daytona 沙箱内用 `noSandbox()` 独立跑完，结束时发 `runner/finished` 事件唤醒 Inngest `step.waitForEvent`**——Worker 随时滚动发版零中断，等待期零算力消耗。
  4. **三道最小权限与防越权锁**：
     - **代码写权限**：Worker 临时签发 **1 小时过期、仅限单仓 `contents:write`** 的 GitHub App Token，配合 GitHub Ruleset 锁死 `main`、只允许该 App 推送 `agent/*` 分支；PR 创建、评论和 Linear 状态更新**全部收回 Worker 在校验报告后统一写入**。
     - **事件防伪造**：发给 Runner 的 Inngest Event Key 严格限定仅能发送 `runner/*` 事件，且每次 Run 带一次性 Completion Token，防止失控 Agent 触发其他工厂流程或伪造完成报告。
     - **超时兜底归编排器**：由 `step.waitForEvent({ timeout })` 掌握最终生杀大权，超时后由后续 Step 调 Daytona API 强制删沙箱（Daytona auto-stop 仅作二道保险）。
  5. **为什么必须接 Langfuse Cloud（Q9）**：Linear 只存摘要、Inngest 免费版日志只留 24 小时、而 Daytona 虽标称留 3 天日志，**一旦沙箱跑完即删，Agent Transcript 也跟着灰飞烟灭，直接废掉 `/retro`**。靠 Claude Code 原生 `OTEL_*` 环境变量直推 Langfuse Cloud（单次 implement 约 200–300 unit，Hobby 免费档 50k units/月够跑约 5–8 次/天），**零业务代码改动**即保住 30 天完整 Trace。
  6. **三项务实工程策略**：Linear 用官方 **Agent App**（委派/`@` 触发、10 秒内须回发 `thought` 确认、30 天 `client_credentials` 自动续期）；模型凭证先用订阅 `CLAUDE_CODE_OAUTH_TOKEN` 跑人工委派，待接入首个全自动触发器时再切带消费上限的 `ANTHROPIC_API_KEY`；**工厂代码独立放进私有仓库 `cohort-005-factory`** 以服务多仓库，且灰度时按单任务逐个迁移（先迁 `review`，稳定一条删一条旧 Actions）。
- **关键实战链路回放**：`/grill-me` 起手（提及 Wayfinder 也适用此场景）→ 补发 `/software-factory` 拉齐词汇 → Q1 选定 Inngest（实时核对 Inngest/Trigger.dev 价格）→ Q2 选定 Fly.io `connect()` 容器 → Q3 否决 AI 选 `noSandbox()` + `waitForEvent` 解耦发版 → Q4 选 1 小时 GitHub App Token + `agent/*` Ruleset → Q5 否决 Fly Machines 选 Daytona → Q6–Q8 锁死编排器超时清理与 Linear Agent App → Q9 借 OTel 零改代码接 Langfuse Cloud → Q10–Q11 定反馈按钮入 Linear Triage 与分阶段 Claude Key → 切回 `"Ask in rounds again"` 快推 Q12–Q19（否决单仓内嵌，单建 `cohort-005-factory`）→ `/spec` 直接落盘 GitHub Issue `#16`。
- **最容易漏掉的隐形细节 / 金句**：
  - Claude 在 Q1 中顺口爆出一句极精准的选型警告：**"Watch for Trigger.dev, which turns into C [All-in-one lock-in] if you let it run the agent."**——一旦让工作流平台顺手充当 Agent 算力宿主，就会同时破坏“只读沙箱 vs 持密写入者”的安全隔离边界。
  - **动态切换提问节奏**：高分叉主干（Q1–Q11）用 `Ask one question at a time.` 稳扎稳打；收尾配置细节（Q12–Q19）立刻发 `"Ask in rounds again"` 合并批处理，13 分钟高效拿下 19 个架构决策。

---

## 🧠 核心脉络与深度拆解

### 1. 起手校准：Wayfinder 视角与强制拉齐受控词汇（`00:00–01:39`）

- Matt 沿用 `088` 的单问 Prompt 启动 `/grill-me`，同时顺口点明一个方法论交叉点：**这种充满未知厂商对比与实时调研的开放式基础设施探索，同样是 `/wayfinder`（Research + Prototyping）的典型适用场景**，这里为了紧凑演示选用单会话 `/grill-me`。
- **首轮即踩坑（`00:54–01:23`）**：`Skill(grilling)` 自动扫描了 `.github/workflows/`（4 个工作流：探索、实现、审查与定时任务），随后抛出的 Q1 问道 *"What runs the control plane?"*——因为 `software-factory` 配置了 `disable-model-invocation: true`，Claude 压根没读它的术语表，随口用出了 `_Avoid_` 里的禁词 `"control plane"`。
- Matt 毫不拖泥带水，直接下令：`/software-factory use the language here`。下一秒 Claude 立刻切换为标准口径：*"Q1 – What fills the orchestrator slot?"*。

### 2. Q1–Q2：编排器（Orchestrator）生死五问与薄 Worker 落位（`01:23–05:59`）

#### Q1：三种 Orchestrator 路线对比（`01:23–04:39`）
Claude 拆出编排器即使在**极低流量（每天仅几次 Run）**下也必须答对的 5 道生死题：
1. **Lost triggers（漏触发）**：服务重启或宕机时恰好来了 Webhook，直接静默丢任务；
2. **Duplicate triggers（重触发）**：Linear/GitHub 网络抖动重发 Webhook，一张票同时起两个 Agent 开出两个冲突 PR，必须幂等去重；
3. **Hung runs（僵尸卡死）**：Agent 一跑就是 10–60 分钟，若 Runner 挂掉或死循环，编排器必须察觉、超时并决定重试或清理；
4. **Concurrency & loop caps（并发与循环封顶）**：同一张票同时只能跑一个 Run，且级联循环必须有硬上限，严防无限套娃烧光账单；
5. **Seeing state（状态可查）**：随时看清“谁在排队、谁在跑、为什么 `#42` 停住了”。

由此形成三条路线的本质分叉：
- **A. 耐用工作流产品（`Inngest`、`Trigger.dev`、`Temporal`、`Restate`）**：原生打包全部 5 项能力（Webhook 接入、幂等键、步骤超时、并发控制、可视化 UI），Runner 仍保持独立槽位。*(Claude 推荐 & Matt 选中 Inngest)*
- **B. 自建服务器 + Postgres（`pg-boss` / `graphile-worker`）**：少一个外部供应商、最省钱、代码全透明；但你必须自己兜底在线率（加定时对账巡检 Linear/GitHub 补漏 Webhook）、自己写心跳/超时僵尸收割器（Reaper）、自建或 SQL 查状态，还得保证**中途发版不让等待中的 Run 变成孤儿**。
- **C. 编排器 + 执行器全包二合一**：把 Agent 执行代码和 `FACTORY_PAT` 写凭证揉进同一厂商产品，既制造双槽位锁定，又击穿读写分离安全边界（Claude 特别点名警告：**如果让 Trigger.dev 直接跑 Agent，它就会滑向 C 类锁定**）。

#### 实时联网核价与关键认知纠偏（`04:39–05:54`）
- **Inngest 实时定价**：Free 档 `` `$0` ``（`50k` executions/月后暂停、5 并发步、最长单 Run 30 天、**日志留存仅 24 小时**、`500k` events/月、5 席位）；Pro 档 `` `$99/mo` `` 起（`1M` executions、100 并发步、7 天日志）；Business 档 `` `$499/mo` `` 起。对比 Trigger.dev：Free（`` `$5` `` 额度）、Hobby `` `$10` ``、Pro `` `$50/mo` `` + vCPU 约 `` `$0.12/hr` `` + `` `$0.25/10k` `` runs。
- **破除误解：Inngest 不运行你的代码！** Inngest 只是编排大脑和状态机记忆，你的短步骤函数（发起 Runner、`step.waitForEvent("runner/finished", { timeout: "1h" })` 等待期间零算力成本、以及收尾回写 Linear/GitHub）需要跑在一个**薄薄的 Function Host** 上——它同时充当写凭证保险箱，且**不再需要自建任何数据库**。
- **Q2 选型（Function Host）**：Matt 选 **Fly.io（或 Railway）小型 Node 容器 + `connect()` 模式**（月费仅几美元、具备真实 `git` 二进制与本地磁盘、主动外连 Inngest 无需暴露公网端口），淘汰 Vercel / Cloudflare Workers 无服务器 `serve()` 模式（受限于请求超时且缺少 `git`/真实文件系统）。

### 3. Q3–Q5：算力执行模型、Git 回推安全与 Runner 厂商（`06:00–08:42`）

在拉取 Vercel Sandbox、Daytona 与 Fly.io 最新定价并确认 Sandcastle `0.12` 已支持 Vercel/Daytona（且算出算力仅需几美分、远低于模型 Token 费）后，进入全片最硬核的三连决策：

- **Q3 — Run 如何上 Runner？（Matt 首次强力否决 AI 推荐！`06:32–07:49`）**
  - *AI 推荐 A*：Sandcastle 跑在 Fly Worker 上、Agent 跑在 MicroVM 内。改动最小，但致命硬伤是 **Inngest Step 必须挂着打开 10–60 分钟——只要你在期间部署了一次 Worker，在途 Step 就会被强杀并从头重试**。
  - *Matt 否决并选中 B*：**整套脚本直接跑在一次性 Runner 上（`noSandbox()`）**，跑完后由 Runner 发送 Inngest `runner/finished` 事件，Worker 只用 `step.waitForEvent` 挂起。虽然需要构建自定义 Runner 镜像并设计回传机制，但换来了核心生产力红利——**软件工厂天天都要迭代发版，发版绝不能杀死正在干活的 Agent！**
- **Q4 — 代码 Commit 如何安全回到 GitHub？（`07:49–08:06`）**
  - *AI 推荐 B*：Runner 把 `git bundle` 通过预签名 URL 传到 Fly Tigris（S3 兼容存储），再由 Worker 校验后代为 Push（Runner 零 GitHub 凭据）。
  - *Matt 务实选中 A*：**Runner 自行 Push 分支，但严格双锁限权**——Worker 仅临时签发 **1 小时过期、单仓 `contents:write`** 的 GitHub App Installation Token，同时在 GitHub 配置 **Ruleset 锁死 `main` 并限制该 App 只能推送 `agent/*` 分支**。安全边界依然极硬，架构却省掉一整套对象存储与 Bundle 中转链路。
- **Q5 — 选哪家 Runner 厂商？（Matt 第二次务实否决 AI 推荐！`08:06–08:42`）**
  - *AI 推荐 A*：Fly Machines（与 Worker 同账单、复用 Dockerfile）。
  - *Matt 选中 C（**Daytona**）*：单次约 `` `$0.08/run` `` 且自带 `` `$200` `` 免费额度，加上 Matt 自己还剩信用额度，顺手让 Claude 去翻 Daytona 深层文档（`sandbox-management/`、`limits/`）补查定价页没写明的最大时长与并发限制。

### 4. Q6–Q9：超时死神、Linear 原生 Agent 身份与 OTel 可观测破局（`08:42–10:49`）

- **Q6 — 谁来处决永不汇报的僵尸 Run？（`08:42–08:54`）**：**Orchestrator 握住生杀大权**——`step.waitForEvent("runner/finished", { timeout })`（如实现任务 45 分钟），超时后立刻走下一步调 Daytona API 强制销毁沙箱，Daytona 自带的 auto-stop 仅作第二道兜底（因 auto-stop 基于“无活动检测”，对安静思考的健康 Agent 或不停刷废日志的死循环 Agent 均不可靠）。密钥在创建沙箱时通过 `envVars` 注入，不使用 Daytona Secrets 持久化库。
- **Q7/Q8 — Linear 集成形态（`09:09–09:28`）**：选 **Linear Agent App**，取代粗糙的 GitHub 标签机制：人类只需在 Linear 里把工单委派（Delegate）或 `@` 提及工厂，就会开启一条原生 Agent Session；需遵守 **10 秒内回发 `thought` 确认**的契约，鉴权使用 `client_credentials`（30 天令牌，遇 `401` 自动刷新），彻底省掉付费 Bot 席位与个人 API Key 的身份混淆。
- **Q9 — 可观测性盲区审计与零代码破局（`09:28–10:49`）**：
  - Claude 列出没有可观测平台时的残酷现实：Linear 只留摘要；Inngest 免费版只留 24 小时步骤记录；Daytona 虽然写着留 3 天日志，**但一次性沙箱一结束就被立即删除，导致完整 Agent Transcript 随风消散，`/retro` 彻底无米下锅**！
  - 实时核查 Langfuse 定价（1 unit = 1 span/trace/score，单次 implement 约 200–300 units）：Hobby 免费档 `50k` units/月（够支撑约 5–8 次/天，留存 30 天）、Core 档 `` `$29/mo` ``（`100k` units，90 天留存）、自托管需自己维护 Postgres + ClickHouse。
  - Matt 果断贯彻 Buy > Build 选中 **Langfuse Cloud**，而且走最优雅的 **Harness OTel** 通道——仅注入 Claude Code 原生 `OTEL_*` 环境变量即可自动导出全套 Trace，**业务脚本一行不改**。

### 5. Q10–Q19 加速收尾与 Spec `#16` 落盘（`10:49–13:21`）

- **Q10（Dev 反馈按钮，即 Ticket Source）**：本地 `.env` 用个人 Linear API Key 调 `issueCreate` 投递进团队 **Triage** 收件箱且**不自动委派**——确保人类先分诊，不让噪音直接点燃自动工厂。
- **Q11（Runner 模型凭证的分阶段演化）**：选折中策略 C——初期人工委派阶段先用订阅令牌 `CLAUDE_CODE_OAUTH_TOKEN` 省钱试水；一旦接入首个无人值守自动触发器，立刻切换为独立 Workspace 下带消费硬上限的 `ANTHROPIC_API_KEY`。随后 Matt 敏锐切换节奏：**`"Ask in rounds again"`**，批量收尾 Q12–Q19：
  - **Q12**：单一 **"Factory" GitHub App**（`contents:write`、`pull_requests:write`、`checks:read`、`metadata:read`）全面替代 `FACTORY_PAT` 与仓库级手动 Webhook；PR/Review Webhook 直达 Inngest 托管入口。
  - **Q13–Q16**：**Fly Secrets** 作为长寿命密钥单一真相源（Runner 只拿到本次运行 Token 与 Langfuse 写 Key）；强制校验 Webhook 签名；延续 Draft PR 契约并启用 Linear 原生 GitHub 集成自动关联 PR。
  - **Q17（第三次关键否决 AI！`11:36–12:01`）**：面对“工厂代码放哪”，Claude 建议先塞进当前业务仓库的 `factory/` 子目录；Matt 果断推翻，坚持**新建独立私有仓库 `cohort-005-factory`**——**软件工厂是公司级基础设施，应当能同时拉取并服务多个业务仓库，而不是提前绑死在 Monorepo 假设上**。
  - **Q18–Q19（测试与零停机迁移）**：建独立测试用 Linear Team + Inngest 本地开发服务器联调；**每次只迁移一个 Task（从风险最低的 `review` 开始）**，新栈跑稳一条再删掉对应的 GitHub Actions 工作流文件。
- **最终收束（`12:17–13:21`）**：调用 `/spec` 将 19 轮决策无损合成为 GitHub Issue **`mattpocock/cohort-005-project-fork-2#16`**，附带完整 6 槽位架构表、安全不变量与 26+ 条编号 User Stories。

```mermaid
flowchart TB
    FB["Ticket Source\nDev Feedback Button"] -- "个人 Key 写入 Triage（不自动委派）" --> LIN["Ticket Tracker\nLinear (Agent App)"]
    LIN -- "委派 / @提及 Webhook\n(10s 内回发 thought)" --> INN["Orchestrator\nInngest（状态 / 幂等 / 超时）"]
    GH["Git Host\nGitHub (Factory App + agent/* Ruleset)"] -- "PR / Review Webhook" --> INN
    INN -- "connect() 触发短步骤" --> FLY["Function Host\nFly.io Node Worker（无数据库 / 持有全部长效密钥）"]
    FLY -- "注入 1h Token + runner/* Key + 一次性校验码\n启动一次性沙箱" --> DAY["Runner\nDaytona 沙箱（noSandbox() 全脚本独立执行）"]
    DAY -- "仅推 agent/* 分支" --> GH
    DAY -- "完成上报 runner/finished\n唤醒 waitForEvent" --> INN
    FLY -- "校验报告后唯一执行：\n开 Draft PR / 写评论 / 更新 Linear Session" --> GH
    FLY --> LIN
    DAY -. "Claude Code 原生 OTEL_*（零代码改动）" .-> LF["Observability\nLangfuse Cloud（30 天 Trace 支撑 /retro）"]
```

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实产出：Spec `#16` 最终 6 槽位生产架构表（`12:30` 完整还原）

> Issue 标题：*`Spec: Move the software factory off GitHub Actions onto Linear, Inngest, Daytona and Langfuse`*（`mattpocock/cohort-005-project-fork-2#16`）

| Service | Product |
| :--- | :--- |
| **Ticket tracker** | Linear, with the factory installed as a Linear agent app |
| **Ticket source** | The dev feedback button, filing into Linear Triage |
| **Git host** | GitHub, with one "Factory" GitHub App |
| **Orchestrator** | Inngest, plus a `connect()` worker on Fly.io, with no database |
| **Runner** | A fresh ephemeral Daytona sandbox per run, built from the factory's own snapshot |
| **Observability platform** | Langfuse Cloud, fed by Claude Code's own telemetry export |

#### Spec `#16` 锁定的四大硬核安全与可靠性不变量
1. **唯一写入权威（Single Writer Worker）**：只有 Fly.io Worker 在校验完 Run 上报的结果报告后，才负责创建 PR、发评论和更新 Linear Agent Session；Runner 绝不直接触碰 Linear 或 PR 评论。
2. **分支级最小写权限**：Runner 仅持有 1 小时短效 GitHub App Token，且 GitHub Ruleset 从平台层锁死 `main`、限定该 App 只能推送到自己的 `agent/*` 分支。
3. **事件防越权与防伪造**：注入 Runner 的 Inngest Event Key 权限严格收窄至 `runner/*` 前缀，并附带本次 Run 专属的 **One-time completion token**，堵死失控 Agent 触发任意工厂流程或伪造成功报告的攻击面。
4. **编排器主导的死线清理**：由 Inngest `waitForEvent` 按 Task 维度强制执行超时死线，超时即自动销毁挂起的 Daytona 沙箱。

### 课中 4 句高价值 Steering Prompts

```text
# 1. 当 Agent 漏载受控词汇时秒级拉齐（01:05）
/software-factory use the language here

# 2. 面对关键架构取舍时让 Agent 深入展开利弊而非盲选（01:40）
Give me the pros and cons of A vs B.

# 3. 敲定主干决策后切回批量提问，大幅提升收尾效率（11:20）
Let's go with C. Ask in rounds again.

# 4. 全部决策落定后，直接将整场架构对齐合成正式 Spec Issue（12:17）
/spec
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `skills/in-progress/software-factory/` 全部文档与 `skills/engineering/to-spec/SKILL.md`：
- **术语与 6 槽位完整闭环**：最终 Spec `#16` 的 6 行表格与官方 `software-factory/SKILL.md` 的 6 个 Service 槽位（含 `Ticket source`）实现 1:1 完美对齐。
- **官方 `Durable gotchas` 全部精准命中**：
  - `GIT-HOSTS.md` 警示的 `GITHUB_TOKEN` 断链陷阱 & 5,000 req/hr 限额差异 → 本课直接用单一 `"Factory" GitHub App` 从 Day 1 根治；
  - `TICKET-TRACKERS.md` 警示的 Agent Webhook 必须极速确认 → 本课明确纳入 Linear Agent App 10 秒内发 `thought` 契约；
  - `OBSERVABILITY-PLATFORMS.md` 警示的 Daytona 3 天日志留存不足 & Harness OTel 零侵入接线 → 本课完美落地为 `OTEL_*` 直连 Langfuse Cloud；
  - 唯一需要对照复核的 `GIT-HOSTS.md` 暗坑：**GitHub 私有仓库的 Ruleset（本课 Q4 用于保护 `main` 与限制 `agent/*`）在 `2026-10` 时要求 GitHub Pro / Team / Enterprise 付费套餐**，免费私有仓库无法直接开启 Ruleset！
- **Spec 命令名演进**：视频中 Matt 输入的是 `/spec`（本地/别名触发），对应 `mattpocock/skills` 官方仓库当前正式名称为 **`/to-spec`**（`skills/engineering/to-spec/SKILL.md`），核心约定一致——**不追问、直接综合现有对话、产出长编号 User Stories 与无文件路径的实施决策并发布为 Issue**。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Durable Workflow Engine（耐用工作流引擎）** | 专职充当 Orchestrator 的持久化状态机平台（如 Inngest、Temporal、Restate），原生接管 Webhook 幂等、长时等待（`waitForEvent` 零算力挂起）、步骤重试与并发控制。 | 简单 Cron 脚本, 内存任务队列 |
| **Deploy-Safe Asynchronous Runner（发版无损异步执行模型）** | 将整套任务脚本下放到一次性 Runner 独立执行（`noSandbox()`），执行结束发事件唤醒编排器 `waitForEvent`；使薄 Worker 随时高频发版也不会杀掉在途的 10–60 分钟 Agent Run。 | 同步阻塞式 Worker 托管长连接 |
| **One-Time Completion Token（一次性完成校验令牌）** | 由编排器为单次 Run 动态签发并校验的随机令牌（配合前缀受限的 `runner/*` 事件密钥），防止沙箱内被劫持的 Agent 伪造其他 Run 的完成结果或恶意触发无关任务。 | 全局共享静态 Webhook 密钥 |
| **Linear Agent App（Linear 原生 Agent 应用）** | 将软件工厂注册为 Linear 一等公民应用身份：支持通过工单委派/`@`提及直接拉起 Agent Session、须在 10 秒内回发 `thought` 确认，并用 30 天 `client_credentials` 自动续期，免占付费人工席位。 | 个人 API Key + 标签模拟, 购买付费 Bot 席位 |
| **Harness OTel（执行框架原生遥测导出）** | 直接启用 Coding Agent Harness 内置的 OpenTelemetry 导出能力（如 Claude Code 的 `CLAUDE_CODE_ENABLE_TELEMETRY=1` + `OTEL_*` 环境变量），零改动业务脚本即可把每次模型与工具调用 Span 推送到 Langfuse 或现有 APM。 | 手写日志正则解析器, 仅记录网关层 HTTP 请求 |
| **Ticket Source（工单来源）** | 位于软件工厂外部、负责往 Ticket Tracker 投递原始工单的系统（如应用内 Dev Feedback 按钮、错误/慢查询监控）；核心设计约束是“防重复建单”与“入 Triage 待人类分诊”。 | `data source`, `trigger source`, `intake` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **高发版频率系统的头号架构原则：把“短生命周期控制面”与“长生命周期算力面”彻底异步解耦**：AI 工厂代码本身每天都在靠 `/retro` 迭代，如果你的 Worker 挂着 45 分钟连接等沙箱，每次改一行提示词上线都在亲手屠杀正在跑的任务。`waitForEvent` + 异步事件回调才是正解。
2. **不要盲目全盘接受 AI 的“最小改动推荐”**：本课的 3 次人类否决（Q3 选部署安全而非改动最小、Q5 结合真实商业信用额度、Q17 独立建多仓工厂而非图省事放进 `factory/`）恰恰体现了资深工程师不可替代的战略品味——AI 天然偏向局部最优与最小 diff，人类必须守住系统长期演化与真实业务约束。
3. **安全隔离要按“假设沙箱里的 Agent 已被 Prompt 注入”来设计**：短效 1h Token + 平台级分支 Ruleset + 单一写入者 Worker + 前缀限权事件 Key + 一次性 Completion Token，五重防线把“失控 Agent 的爆炸半径”死死锁在一条孤立的 `agent/*` 分支内。
4. **一次性沙箱天然与 `/retro` 存在张力，靠 Harness OTel 破局**：沙箱用完即毁是安全与洁净的必然选择，但必须通过原生 OTel 在销毁前把完整轨迹实时流式送往外部可观测平台，否则你就彻底失去了靠复盘进化的眼睛。

### 可直接复用的操作清单
- [ ] **编排器选型自检 5 问**：无论自建还是采购，逐条落实你的 Orchestrator 如何解决：`1) 停机漏 Webhook`、`2) 重发去重`、`3) 60 分钟卡死超时与强删沙箱`、`4) 单票互斥并发与循环次数封顶`、`5) 故障状态可视化`。
- [ ] **验证安全边界四件套**：
  - [ ] 改用单一 GitHub App（或等效细粒度机器人身份），彻底淘汰高权限个人 PAT；
  - [ ] 确认目标 Git 套餐支持分支 Ruleset，物理锁死 `main` 且限定 Bot 仅能推送 `agent/*`；
  - [ ] 将写 PR、写评论、改工单状态全部收口到 Worker（在校验结构化报告之后执行）；
  - [ ] 为跨服务的完成回调加上前缀权限限制与单次随机 Completion Token。
- [ ] **打通 OTel 遥测保住 `/retro`**：在 Runner 启动环境变量中注入 `CLAUDE_CODE_ENABLE_TELEMETRY=1` 与 `OTEL_*` 指向 Langfuse / 现有 APM，确认工具调用 Span 与 Token 成本完整落库后再开启自动删沙箱。
- [ ] **制定灰度迁移顺序**：独立建工厂仓库 → 配一套测试用 Ticket 空间 + 本地编排器 Dev Server → 从最低风险的 **`review` 任务**率先迁移验证 → 跑稳一条删一条旧 CI Workflow。

---

## 🔍 批判性思考 & 时效性提醒

- **Q4 权衡的暗坑：GitHub 私有仓库 Ruleset 的套餐门槛**：
  - Matt 在 Q4 否决了“零凭据 Tigris Bundle 中转”，选择相信“1 小时 App Token + GitHub Ruleset 锁死 `agent/*`”。这是一次很漂亮的务实简化，但落地前必须核查官方文档提醒的硬前提：**GitHub 私有仓库的 Ruleset 功能要求 Pro / Team / Enterprise 付费套餐**。如果你的私有仓处于免费档，切忌盲抄方案 A，应补齐套餐或退回方案 B（Worker 校验 Bundle 后代推）以守住 `main` 分支安全。
- **过度工程化警示：5 套外部 SaaS 的协调复杂度**：
  - 本课产出的是一套非常优雅的多仓库生产级参考架构（`Linear + GitHub App + Inngest + Fly.io + Daytona + Langfuse`），但也意味着你要同时管理 **6 家云服务的账号、账单、Webhook 路由与服务商故障域**。对于 1–3 人独立团队或尚在验证工厂 ROI 的早期阶段，请务必回看 `087` 的务实建议：先跑稳 All-on-GitHub 或最多引入其中 1–2 个高收益组件，待工厂真实吞吐量和私有仓痛点跑出来后再按本课蓝图平滑升级。
- **时效性与生态演进**：
  - 课中 Claude 抓取的所有定价与限额（Inngest Free `50k` executions / 24h 日志、Trigger.dev Pro `` `$50/mo` ``、Daytona 约 `` `$0.08/run` `` 与 `` `$200` `` 额度、Langfuse Hobby `50k` units / Core `` `$29/mo` ``、Linear Agent App 预览版状态）均属于强时效数据；同样，Claude Code 的 `OTEL_*` 配置项与 OpenTelemetry GenAI Span 命名规范仍在演进中。直接复制本课架构落地时，务必先用 Agent 现查各厂商最新的 Pricing & Limits 页面。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- [mattpocock/skills — `skills/in-progress/software-factory/OBSERVABILITY-PLATFORMS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/OBSERVABILITY-PLATFORMS.md)
- [mattpocock/skills — `skills/engineering/to-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md)
- 关联前课：[075 - Setting Up Secrets and Permissions（配置密钥与最小权限）](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) ｜ [082 - Retro A Run Solution（自主工厂运行复盘实战解答）](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md)
- 上一课：[088 - Choosing Your Infrastructure（工厂基础设施选型练习）](./088-choosing-your-infrastructure-工厂基础设施选型练习.md)
- 下一课：[090 - Whiteboard Your Own Tasks（白板设计自定义工厂任务）](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md)
