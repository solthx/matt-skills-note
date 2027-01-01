# 098 - The Slow-Query Monitor Solution（慢查询监控实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `098 The Slow-Query Monitor Solution.mp4` |
| **视频时长** | `04:32` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/software-factory`（`Ticket source`、`Orchestrator`、`Runner`、`Ticket tracker`、`Git host`） |
| **前置 / 关联课次** | 上一课：[097 The Slow-Query Monitor](./097-the-slow-query-monitor-慢查询监控工厂任务.md) ｜ 下一课：[099 Prototyping](./099-prototyping-工厂自动化原型生成.md) ｜ 关联：[090 Whiteboard Your Own Tasks](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) |
| **一句话结论（TL;DR）** | 一堂极凝练的软件工厂抗压架构演进课：演示如何将脆弱的“告警直推 Runner”历经四步重构，最终收敛为**「定时直拉第三方遥测 API（Pull 取代 Push + Queue）→ 联合存量工单聚类去重与 `mild`/`severe` 严重度分级 → 仅对尚无 PR 的 `SEVERE` 工单派发修复 Runner → 回写更新原工单并开 PR」**的通用线上可观测性自愈范式。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 全片为 **4 分 32 秒的白板架构四步重构推演**（无终端实操或代码编写）。本文已用 Mermaid 图 100% 还原从初版反模式到最终完整拓扑的每一个节点与系统颜色归属，赶时间看笔记即可完整吸收。
- 但如果你偏好“看架构师如何边画边删冗余组件”的直觉冲击，非常推荐花 **1 分 38 秒跳看 `02:05–03:43`**——Matt 干脆利落地删掉刚画好的 Webhook 与队列、直接改成定时 Pull 第三方 API（如 PlanetScale），随后再引入 `mild` vs `severe` 分级闸门的过程，对理解“怎么把工厂架构做薄、同时守住预算”极具启发。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:41` | 逆向从终点画起 + 演示直连 `Receives an alert → Fix Runner` 为何会爆炸 | 可跳过：基础反例，看下文即可 |
| `00:41–02:05` | 初版削峰方案：入队列 + 每日拉取 + 结合存量工单聚类去重 + 调优拉取频率/阈值（`> 40 alerts`） | 可跳过：完整节点与逻辑已收录于下文 |
| `02:05–02:53` | **高能删框**：推翻队列，改为每日直接轮询第三方 DB API（以 PlanetScale 为例），确立 **Pull 优于 Push** | **值得跳看**：直观感受如何消除自建队列与 Webhook 的运维负担 |
| `02:53–03:43` | **高能加闸**：引入严重度判定（`mild` vs `severe`）及随数据增长自动升级机制，仅 `SEVERE` 触发修复 | **值得跳看**：避免低优告警灌爆 PR 列表与工单看板的关键分诊设计 |
| `03:43–04:32` | 复盘 Ticket Tracker 作为无状态工厂的持久化状态库 + 泛化到日志/错误/性能全品类监控 | 可跳过：精炼总结已完整提炼于下文 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 4 分半视频的全部核心信息量。

- **背景与要解决的问题**：接续 [097](./097-the-slow-query-monitor-慢查询监控工厂任务.md)，解决外部慢查询监控流触发频率不可预测、直连 Runner 会瞬间烧干 Token 且导致重复建单/重复开 PR/噪音泛滥的架构难题。
- **核心观点与判断法则**：
  1. **逆向锚定终点，先否定直推**：先画出确定的终点（`Runner 找修复 → Git Host 开 PR + Ticket Tracker 更新工单`），立刻划掉 `[Orchestrator] Receives an alert → Fix Runner` 的天真直连——100 条告警直连会瞬间拉起 100 个失控 Runner。
  2. **Pull 远优于 Push（优先直拉第三方 API，彻底砍掉自建队列）**：Webhook 推送把节奏控制权交给了外部；第一版可先用“入队列 + 每日拉取（或调优为每日 2–3 次 / 队列积压 `> 40` 条触发）”做削峰；但更优雅的终极形态是——若第三方数据库平台（如 **PlanetScale**）本身已持久保存慢查询遥测，**直接删掉 Webhook 和队列**，让 Orchestrator 每天定时调 API 拉取（Pull）即可。
  3. **聚类 + 联合存量工单去重**：多条慢查询告警往往源于同一底层根因；先由一个轻量分组 Runner 同时吃进「新拉取告警 + Ticket Tracker 中所有存量慢查询工单」，按根因聚类，已追踪的忽略，只为新根因建一张工单。
  4. **严重度分诊闸门（`mild` vs `severe`）**：光去重仍可能制造大量低价值修复 PR。分组 Runner 同时扮演类似 `Agent Explore` 的裁决角色，给每张工单标注严重度（`mild` 或 `severe`）；只有标记为 **`SEVERE` 且尚无关联 PR** 的工单，才由 Orchestrator 派发修复 Runner。随着线上数据量膨胀，原先的 `mild` 工单可在后续运行中升级为 `severe` 再触发自动修复。
  5. **用 Ticket Tracker + Labels 充当持久化状态库**：Runner 是用完即焚的无状态沙箱，整个工厂跨次运行的长期记忆（已追踪问题、严重度判定、PR 是否已存在）全部沉淀在 Ticket Tracker 里，而 **Labels（标签）** 是实现精准筛选与状态隔离的核心索引。
- **白板四步演进回放**：`Naive Push（直连，否定）` → `Push + Queue + 每日拉取 + 聚类去重` → `砍掉 Queue 改为每日直拉第三方 API（Pull 模式）` → `叠加 mild/severe 严重度门禁 + 修复完成后“更新原工单”而非重复新建`。
- **最容易漏掉的隐形细节**：
  - 修复 Runner 完成后必须把动作从初版的 `Post a ticket explaining the fix` 改成 **`Update the ticket`**——因为前置的分组 Runner 已经为该根因建好了追踪工单，修复完成后只需把 PR 链接与根因解释**追加更新到原工单**，形成“一问题 → 一工单 → 一 PR”的干净闭环。
  - 这套 `定时 Pull → 关联存量去重聚类 → 严重度分级 → 仅高危无 PR 项派发修复` 的拓扑完全不局限于慢查询，可原封不动复用到**性能监控、应用日志、线上错误流**等一切应用健康遥测源。

---

## 🧠 核心脉络与深度拆解

### 1. 逆向起手与“天真推送”的反例验证（`00:00–00:41`）

Matt 示范了一个非常好用的白板起手习惯——**先画最确定的终点（Backwards Design）**：
- 终点清晰无歧义：`[Runner] Finds a potential fix for the slow query` 完成后同时输出两项结果：
  1. `[Git Host] Creates a pull request for the fix`
  2. `[Ticket Tracker] Post a ticket explaining the fix`（后续在引入前置建单后顺手修正为 `Update the ticket`）。
- 随后他刻意拉出一条从起点直奔终点的线：`[Orchestrator] Receives an alert` → `[Runner] Finds a potential fix for the slow query`，并立即否决：
  - 一旦外部系统以 **Push** 方式在短时间内推送 100 条慢查询告警，工厂就会不受控地加速并瞬间拉起 100 个高成本 Runner，直接酿成算力与 Token 灾难。

### 2. 第一版重构：用队列 + 定时批处理夺回节奏控制权（`00:41–02:05`）

面对无法控制推送速率的外部源，第一反应是在 Orchestrator 层引入**缓冲队列（Queue）**，把 Push 强行转换成内部 Pull：
1. `[Orchestrator] Receives an alert` → `[Orchestrator] Puts the alert in a queue`
2. `[Orchestrator] Once per day, pull the alerts off the queue`（将突发脉冲平滑为可预测的批处理周期）
3. **调优旋钮（`01:46–02:05`）**：周期并非写死一天一次，可根据业务体量调成每天 2 次、3 次，或者叠加**积压阈值触发**（例如队列超过 `40` 条告警即提前拉起一批）。
4. **聚类 + 防重双输入**：将拉取出的告警与 `[Ticket Tracker] Pull existing slow query tickets` 一同送入前置分组 Runner（`[Runner] Find groups of alerts that might be related`）：
   - 合并共享同一底层根因的告警簇（避免 10 条同类 SQL 变 10 张工单）；
   - 比对存量工单，直接忽略已经被追踪的老问题；
   - 为每个新根因分组在 Ticket Tracker 创建一张新工单。
5. **防重复开 PR 派发**：分组 Runner 向编排器汇报后，`[Orchestrator] For each ticket without a PR, trigger a runner` 仅为**还没有关联 PR 的工单**触发修复 Runner，确保昨日已开待审 PR 的问题不会在今日被重复施工。

### 3. 架构瘦身神来之笔：以“直拉 API”干掉 Webhook 与自建队列（`02:05–02:53`）

画完队列版后，Matt 停下来追问“队列存哪？难道要专门给 Orchestrator 配一张存告警的数据库表？”——随即灵光一闪推翻了整个前半段：
- 绝大多数现代第三方数据库与可观测性服务（视频以 **PlanetScale** 为例）**本身就已经持久存储了慢查询日志并提供查询 API**。
- 既然上游自带缓冲存储，工厂根本不需要接收 Webhook，更不需要自己维护队列数据库！
- Matt 直接删掉顶部三个队列节点，替换为唯一一个清爽节点：**`[Orchestrator] Once per day, pull the alerts from the API`**。
- **核心架构心法**：**Pull 系统（拉取式）天然赋予软件工厂绝对的速率控制权（Rate Control）**，既省去 Webhook 鉴权/防重放/入队存储的运维面，又从根源上杜绝外部突发流量打穿工厂。

### 4. 第二道刹车：严重度分诊（`mild` vs `severe`）与状态演化（`02:53–03:43`）

即便做了按天拉取与聚类去重，还有一个现实痛点：系统里往往存在大量偶发或毫秒级超标、业务影响微乎其微的“轻微慢查询”。如果每一组都建单并派 Runner 写修复 PR，Ticket Tracker 和人工审阅队列很快就会被噪音淹没。

Matt 借鉴先前 `Agent Explore` 输出结构化裁决（Verdict）的模式，给分组 Runner 增加了**严重度判定（Severity Check）**：
- 分组 Runner 建单时同时打上严重度标记：**`mild`**（轻微）或 **`severe`**（严重）。
- **门控升级**：Orchestrator 的派发条件从 `For each ticket without a PR` 收紧为 **`For each SEVERE ticket without a PR, trigger a runner`**。
- **动态演化视角**：`mild` 工单并非毫无价值——留在 Ticket Tracker 里就是历史基线。随着业务表数据量在几周后增长，原本 `mild` 的慢查询可能恶化并被后续运行的分组 Runner 升级标记为 **`severe`**，此时自动越过门槛进入修复 PR 管道。

### 5. Ticket Tracker 充当持久化状态库 & 通用遥测自愈范式（`03:43–04:32`）

收尾阶段 Matt 提炼出两条极高复用价值的软件工厂设计共性：
1. **Ticket Tracker = 工厂的免费持久化状态库**：遵循 `software-factory` 的铁律，Runner 执行完即销毁、不保留任何状态；整条慢查询流水线之所以能记住“哪些慢查询追踪过、哪些是 `mild`、哪些已经有 PR”，靠的是把状态全部外化到 Ticket Tracker，并借助 **Labels（标签）** 做高效切片查询（例如 `slow-query` + `severity:severe`）。
2. **一图通吃所有线上健康遥测**：把顶部的慢查询 API 替换成任意应用健康数据源——**APM 性能监控、线上应用日志、生产错误追踪（Sentry/Bugsnag）**——整条 `定时 Pull → 联合存量去重聚类 + 严重度分级 → 高危无 PR 派发修复 → 开 PR 并更新原工单` 架构原封不动成立，让线上运行指标持续自动转化为代码质量提升。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中白板演进对比（初版反模式 vs 最终完整架构）

**❌ 初版反模式（`00:44` 现场否定）：**
```mermaid
flowchart LR
    A["[Orchestrator]\nReceives an alert"] -- "100 alerts = 100 runners!\n失控烧 Token" --> B["[Runner]\nFinds a potential fix for the slow query"]
```

**✅ 最终完整架构图（`03:18–04:21` 100% 原文还原）：**
```mermaid
flowchart TD
    O1["[Orchestrator]\nOnce per day, pull the alerts from the API"]
    T1["[Ticket Tracker]\nPull existing slow query tickets"]
    R1["[Runner]\nFind groups of alerts that might be related"]
    T2["[Ticket Tracker]\nFor each group, create a ticket and mark its severity\n(mild / severe)"]
    O2["[Orchestrator]\nFor each SEVERE ticket without a PR, trigger a runner"]
    R2["[Runner]\nFinds a potential fix for the slow query"]
    G1["[Git Host]\nCreates a pull request for the fix"]
    T3["[Ticket Tracker]\nUpdate the ticket"]

    O1 --> R1
    T1 --> R1
    R1 --> T2
    R1 --> O2
    O2 --> R2
    R2 --> G1
    R2 --> T3
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/in-progress/software-factory/SKILL.md` 与 `EXAMPLE-TASKS.md`（`## Production problems are found late` 节）：

```markdown
## Production problems are found late

A monitor (slow queries, error rates) is a ticket source. It files a ticket per problem, and comments on the open ticket instead when it sees the same problem again. After a fix merges, it reopens the ticket if the problem persists.
```

两者形成非常互补的双向增强：
- **核心架构原则高度一致**：均强调把生产监控定义为 `Ticket source`，围绕“防止同一问题重复建单”与“低频节流起步（`a clock once a day`）”构建防线，并依赖 `Ticket tracker` 维护持久化状态。
- **视频 `098` 比官方文字更深的三处落地细节**：
  1. 明确拆解了 **Pull API 取代 Push Webhook + Queue** 的演进推演（点名 PlanetScale 等自带持久化遥测的平台）；
  2. 引入前置 **Grouping Runner** 处理多条不同表面告警指向同一底层根因的跨告警聚类；
  3. 增加了 **`mild` vs `severe` 严重度分诊门禁**，避免轻微慢查询触发无谓的修复 Runner。
- **官方 `EXAMPLE-TASKS.md` 补充了视频未画出的两处闭环细节（实战强烈建议补上）**：
  1. **复发追加评论（积累升级证据）**：当同一未关闭工单对应的慢查询再次出现时，不是简单丢弃，而是在原工单上**追加评论记录新频次/耗时**——这恰好为 `098` 提到的“`mild` 随数据增长升级为 `severe`”提供了客观依据！
  2. **合并后复发自动重开（Post-Merge Reopen）**：修复 PR 合并上线后，如果下一轮定时 Pull 发现该慢查询**依然存在**（说明索引没命中或诊断跑偏），自动**重新打开（Reopen）原工单**并附上新遥测证据，形成真正的线上验证闭环。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Pull-over-Push Rate Control（拉取优先于推送的速率控制）** | 面对高频或不可预测的外部监控告警，放弃“Webhook 推送即刻触发 Runner”的被动模式，改用定时轮询第三方遥测 API（或先入队再定频批拉），由 Orchestrator 绝对掌控消费节奏。 | `1-to-1 Webhook-to-Runner`, `Unthrottled Push Trigger` |
| **Severity-Gated Triage（严重度分级分诊）** | 在告警去重聚类后、派发高成本修复 Runner 前设置分级裁决（如 `mild` vs `severe`）：轻度问题仅建单留痕等待演化，仅达到 `severe` 且尚无关联 PR 的工单才触发自动修复。 | `Fix Every Alert`, `Binary Alert/Ignore` |
| **Ticket Tracker as Persistent State Store（工单系统充当持久化状态库）** | 鉴于 Runner 执行完即销毁、无本地状态，工厂直接用 Ticket Tracker 的存量工单与 **Labels** 保存跨次运行记忆（已追踪根因、严重度、PR 关联状态），避免另建冗余状态表。 | 依赖 Runner 本地状态, 无必要自建独立状态 DB |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **对外部信号永远优先 Pull 而非 Push**：只要上游监控/数据库/报错平台自己存了历史记录并提供查询 API（PlanetScale、Sentry、Datadog、AWS RDS Performance Insights 等），就**彻底省掉 Webhook 与自建队列**，每天定时拉一次，成本、并发和运维复杂度同时暴降一个数量级。
2. **把“发现聚类建单”与“动手修代码”拆成两段独立 Run**：第一段轻量只读分组 Runner 便宜、能看全局并做严重度过滤；第二段重型修复 Runner 仅服务少数高价值 `SEVERE` 问题，把 Token 花在刀刃上。
3. **工单标签（Labels）就是轻量状态机索引**：利用 `slow-query`、`severity:mild`、`severity:severe` 以及与 PR 的原生双向关联，就能在零额外数据库的前提下撑起去重、升级和防重开 PR 全部状态逻辑。
4. **“建单 → 复发追评 → 升级修复 → 更新原单 → 合后复发重开”才是完整自愈闭环**：把 `098` 的视频设计加上 `EXAMPLE-TASKS.md` 的合并后复查，即可直接用于生产。

### 可直接复用的设计检查清单（落地任意监控自愈流水线）
- [ ] **确认上游是否支持 Pull API**：优先用 `Cron + Pull API`（起步设为 `1x/day`），仅当上游完全不留存历史事件时才退回 `Webhook → 队列 → 定时批拉`。
- [ ] **规定清晰的单类工单标签体系**：至少包含来源标签（如 `telemetry:slow-query`）与分级标签（`severity:mild` / `severity:severe`），确保分组 Runner 拉取存量工单时不会拉爆上下文窗口。
- [ ] **为分组 Runner 写死去重与升级语义**：
  - 全新根因 → 建新工单并打严重度标签；
  - 已存在 Open 工单 → 不建新单，仅追加最新指标并重新评估是否从 `mild` 升至 `severe`；
  - 已关闭工单但修复上线后仍持续触发 → Reopen 并附最新证据。
- [ ] **派发修复前加双重硬护栏**：检查 `label == severity:severe` **且** `linked_pr == none` **且** 设置单日最多派发上限（如 `max 2–3 fix runners/day`），防止数据库突发全局抖动时一天开出 20 个迁移 PR。
- [ ] **强约束数据库迁移 PR 的审查规范**：在 `CODING_STANDARDS.md` 中明确非锁表索引创建规范（如 `CONCURRENTLY`）与回滚说明，确保修复 PR 永远落入 `Draft → Automated Review → Human Review`，绝不自动合并。

---

## 🔍 批判性思考 & 时效性提醒

- **白板图中两个细微的工程边界（落地时建议补强）**：
  1. **缺少单次批处理的“全局熔断上限”**：假设某天一次错误上线导致核心库 CPU 飙满，所有查询同时变慢，当天 API 拉出 50 组 `SEVERE` 慢查询。若 `For each SEVERE ticket without a PR, trigger a runner` 不加并发/配额封顶（例如 `top 3 by total_time_ms per day`），依然会触发一轮小规模 Token 暴走。落地时务必按影响面排序并截断 `Top K`。
  2. **拉取“全部存量慢查询工单”的上下文扩张风险**：如果 `mild` 工单只增不减，半年后积攒了 200 张 `mild` 工单，每次都全量塞进分组 Runner 会迅速逼近上下文瓶颈。实操中应先用**确定性 SQL 指纹归一化**（如 `pg_stat_statements` 的 `queryid` 或参数脱敏后的归一化 SQL Hash）做第一层精确去重，再把无法精确匹配的少量摘要交给 LLM 做语义归类；同时对长期未复发的 `mild` 工单设置自动归档（Auto-stale close）。
- **“修复 Runner 改索引”的本地可验证性瓶颈**：
  - 与常规业务逻辑单测不同，数据库索引优化在内存空表或小种子测试库里跑 `EXPLAIN` 往往还是走全表扫描，Agent 难以单靠单元测试验证性能提升。因此在这类任务里，应重点要求 Automated Checks 校验**迁移语法合法性、幂等性与非锁表合规性**，并在 PR 正文中强制附上“预期命中的查询与复合索引列顺序推理”，交由人类结合真实表体量拍板。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- 上一课：[097 - The Slow-Query Monitor（慢查询监控工厂任务）](./097-the-slow-query-monitor-慢查询监控工厂任务.md)
- 下一课：[099 - Prototyping（工厂自动化原型生成）](./099-prototyping-工厂自动化原型生成.md)
