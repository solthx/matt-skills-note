# 083 - Explore Before You Commit（提交前先做自动探索）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `083 Explore Before You Commit.mp4` |
| **视频时长** | `05:02` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `agent:explore`, `.github/workflows/agent-explore.yml`, DevUI `Send feedback`, `/triage`（对照） |
| **前置 / 关联课次** | 上一课：[082 Retro A Run Solution（自主工厂运行复盘实战解答）](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md) ｜ 下一课：[084 Explore Before You Commit Solution（自动探索阶段实战解答）](./084-explore-before-you-commit-solution-自动探索阶段实战解答.md) |
| **一句话结论（TL;DR）** | 为自主软件工厂补齐最前端的 **Explore 入口体检关**：来自 Public Issues、Bug Reports（Sentry/Bugsnag）和 Cron Jobs 的原始输入往往模糊甚至重复，绝不能直接丢进 `Implement`；通过一次批量贴标 `agent:explore` 触发单次只读探索运行，完成核验真伪、定位源码行号、截屏取证、暴露待拍板问题与跨单去重——完整代码拆解与运行实录全在 `084`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长 `05:02`，属于典型的 **概念架构铺垫 + 练习布置短片**：用 Excalidraw 图解讲清为什么不能把外部原始工单直接塞给 `Implement`，点明三类异步输入源（Public Issues / Bug Reports / Cron Jobs）如何汇入 `Explore` 入口，同步拉取 `082` 复盘合并后的 `main` 分支，最后在本地 Cadence 用 `Send feedback` 故意提了 9 条含重复单的“烂工单”并一键批量贴上 `agent:explore`。
- 全片**尚未展开 `agent-explore.yml` 与 `explore/prompt.md` 内部代码，也没有展示探索结果**。本课全部架构图、9 条测试工单原文与批量触发机制均已在下文无损还原；建议花 90 秒读完笔记直接跳过视频，直奔干货密集的 [084 Explore Before You Commit Solution](./084-explore-before-you-commit-solution-自动探索阶段实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–02:05` | 从 3 阶段循环升级到 5 阶段流水线（`Explore → Approve → Implement → Review → Merge`）与 `Explore` 四大职责 | 纯概念图解，下文已完整还原 |
| `02:05–02:50` | 三类外部/定时输入源（Public Issues / Bug Reports / Cron Jobs）汇入 `Explore` 体检关 | 一张架构图即可秒懂，无需看视频 |
| `02:50–03:12` | 合并 PR `#3` 与 `git pull` 同步 `082` 复盘后的 `main`（含 `agent-explore.yml` 等 18 个文件） | 常规 Git 同步操作，看笔记即可 |
| `03:12–05:02` | 通过 DevUI `Send feedback` 制造 9 条脏工单（含 `#12`/`#13` 刻意重复）并批量贴标 `agent:explore` | 9 条工单列表与单批触发原理解析已完整收录，直接去 `084` 看真实结果 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60–90 秒读完这一节，即可拿走这 5 分钟短片的全部心智模型与实验前置设置。

- **背景与要解决的问题**：前几课跑通了 `Implement → Review → Merge` 闭环，但如果把用户随手填的情绪化吐槽（例如 Issue `#1` `"Lesson notes look like garbage."`）直接贴 `agent:implement`，既容易把伪 Bug/过时缓存问题做成代码，又无法发现重复工单或缺失的产品决策。
- **核心观点与判断法则**：
  1. **外部输入严禁直通 `Implement`，必须先过只读的 `Explore` 体检关**：5 阶段流水线正式补齐前端两站——**`Explore → Approve → Implement → Review → Merge`**。
  2. **动工前必须先回答的三个问题**：
     - **核验真伪（Verify claims）**：排除用户停在旧缓存版本、看错页面或误触测试原型等误报；
     - **检测重复（Check for duplicates）**：查清是否已有工单指向同一 Bug 或同一底层根因；
     - **暴露待拍板决策（Surface decisions to grill on）**：把模糊需求拆出未决产品/设计问题，避免 Agent 猜着写完再返工。
  3. **`Explore` 的四项标准产出（全过程只读）**：① 对照源码核验每条诉求；② 给出精确文件路径与行号指针；③ 截取当前 UI 状态的浏览器证据图；④ 列出需人类在 `Approve` 阶段拍板的开放问题。
  4. **三类异步源统一收口至 `Explore`**：不只是用户工单，**Public Issues（用户反馈）**、**Bug Reports（Sentry / Bugsnag 报错与慢查询）**、**Cron Jobs（定时代码巡检/清理任务）** 全部应先进入 `Explore` 做前置 **Sanity Check**，再决定是否推进实施。
  5. **为什么必须“批量贴标”而非逐单触发**：一次性全选 9 张 Issue（`#5`–`#13`）贴上 `agent:explore`，只会触发 **1 次打包工作流运行**（而非 9 次各自孤立的 Run），这样探索 Agent 才能通读整批工单、揪出跨单重复（如 `#12` 与 `#13`）与共享受影响组件。
- **最容易漏掉的隐形细节**：刻意设计测试集时，不能只提“清晰的好需求”——Matt 专门构造了**态度粗鲁、语焉不详、极度主观（如 `"Editing a course looks ugly"`、单词标题 `"Filtering"` / `"Confetti"`）且夹带一对同义不同词重复单（`#12` vs `#13`）**的 9 条真实感脏工单，这才是检验 `Explore` 分诊能力的正确压力测试集。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么 `Implement` 不该是原始工单的第一站（`00:00–02:05`）

回顾前几课（`077`–`082`），我们跑通的是后半段三连环：`Implement → Review → Merge`。Matt 回到 Issue `#1`（`"Lesson notes look like garbage."`，来源路由 `/courses/introduction-to-typescript/lessons/18`）点出致命隐患：这类从公网或应用内反馈入口涌进来的工单，**天然是极其糟糕的编程 Prompt**。

在让 Implementer 动第一行代码之前，完整软件工厂需要在前端架起 **`Explore`（只读探索）→ `Approve`（人工拍板放行）** 两道前置关口：

```mermaid
flowchart LR
    S1["Public Issues\n(用户反馈/吐槽)"] --> E
    S2["Bug Reports\n(Sentry / Bugsnag / 慢查询)"] --> E
    S3["Cron Jobs\n(定时巡检/维护任务)"] --> E

    E["1. Explore (AFK 只读)\n核验真伪 · 源码行号\nUI 截屏 · 跨单去重 · 列问题"] --> A["2. Approve (HITL 拍板)\n读评论 · 补决策 · 决定放行"]
    A --> I["3. Implement (AFK)\n写代码 + 测试 + Draft PR"]
    I --> R["4. Review (AFK)\n双轴冷审查 + 自动修复"]
    R --> M["5. Merge (HITL/AFK)\n合入主干"]
```

**`Explore` 阶段的本质**：把**情绪化、模糊、高噪音的原始反馈**，低成本压缩为**可复现、带精准代码坐标与截图证据、且把所有未决问题摊在台面上的结构化简报**，让人类在 `Approve` 阶段花几十秒就能做出高质量决策。

### 2. `Explore` 作为所有异步输入源的统一 Sanity Check（`02:05–02:50`）

Matt 刻意把视野从“用户提 Issue”拉大到整个运行环境中的**全部异步工作源**：

| 输入源类型 | 典型例子 | 为什么必须先过 `Explore`？ |
| :--- | :--- | :--- |
| **Public Issues** | 应用内反馈按钮、开源仓库 Issue 列表 | 情绪化描述、信息残缺、用户停在旧缓存、大量重复提问 |
| **Bug Reports** | Sentry / Bugsnag 线上异常告警、数据库慢查询 | 瞬态网络抖动、第三方偶发故障、同一根因炸出数十条报警 |
| **Cron Jobs** | 每隔 N 小时/天自动巡检代码债务、过期依赖、坏链接的定时任务 | 防止定时脚本无脑批量制造低价值或破坏性 PR（防沦为 Slop Cannon） |

核心架构收口：**不管任务来自人、监控系统还是定时器，只要不是经过人类精雕细琢的 Spec/Ticket，一律先过 `Explore` 体检关。**

### 3. 同步 `082` 复盘成果与制造 9 条高仿真“脏工单”（`02:50–05:02`）

1. **仓库基线同步（`02:50–03:12`）**：合并 PR `#3` 并在本地执行 `git checkout main && git pull`（Fast-forward 更新 18 个文件，`+468 -36`），拉齐 `082` 复盘合入的整套工厂升级（包括 `.github/workflows/agent-explore.yml`、新自定义 `oxlint` 规则、`lint:modules`、`.dependency-cruiser.cjs` 与 `docs/agents/agent-browser.md` 提速改造）。
2. **构造压力测试集（`03:12–04:22`）**：在本地 `http://localhost:5175/`（`DEVUI · 44 USERS`，当前身份 `Emma Wilson · Student`）点击 `Send feedback`（弹窗提示 *"Files a GitHub issue on your repo, as you."*），模仿真实非技术用户连发 **9 条工单（`#5`–`#13`）**：
   - 刻意涵盖四类棘手形态：**真实 UI Bug**（`#5`、`#7`、`#11`）、**极度主观模糊的设计吐槽**（`#6`）、**只有一个词的超懒需求**（`#8`、`#10`）、以及**换种说法重复报的同一问题**（`#12` vs `#13`）。
3. **一次性批量贴标（`04:22–05:02`）**：在 GitHub Issues 列表全选 `9 of 9 selected`，批量施加紫色标签 **`agent:explore`**（描述：*The factory explores this ticket*）。
   - **关键设计**：批量贴标不会并发轰炸出 9 个互相盲区的工作流，而是经由并发控制收敛为**单次 Batch Run**，让探索 Agent 一次读全 9 条工单——这是跨单去重与识别共享受影响模块的前提。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 本课构造的 9 条真实感脏工单清单（`#5`–`#13`）

| Issue | 标题 | 构造意图 / 测试维度 |
| :--- | :--- | :--- |
| **`#5`** | `My name isn't Emma...`（正文：*Sent from `/courses`. In the bottom left, I can only see my first name.*） | 具体但表述模糊的侧边栏截断 Bug（与 `#11` 共用同一组件） |
| **`#6`** | `Editing a course looks ugly` | 高度主观的美学抱怨，考验 Agent 能否客观核验深浅色主题并截图交人评判 |
| **`#7`** | `When I save the sales copy in dark mode, a light mode toast comes up` | 需登录讲师态 + 切深色模式 + 触发保存动作才能复现的交互 Bug |
| **`#8`** | `Filtering` | 极端信息缺失的单词工单，考验暴露待决问题能力 |
| **`#9`** | `Can't see what my courses are` | 模糊导航/状态困惑 |
| **`#10`** | `Confetti` | 单词功能许愿，需定位欢迎页入口路径、依赖选型与无障碍偏好等开放决策 |
| **`#11`** | `My recent courses on the left-hand sidebar are truncated` | 侧边栏截断，与 `#5` 同属侧边栏区域（检验“关联但不重复”判断） |
| **`#12`** | `My computer is in light mode, but the app is in dark mode` | 系统主题与本地存储冲突（较老的原始单，应存活） |
| **`#13`** | `App is in dark mode, my computer is in light mode` | **刻意制造的换序重复单**（应识别为 `#12` 的重复项并自动关闭） |

### 2. 当前工厂标签状态机速查（`04:57` GitHub Label 菜单）

| 标签 | 颜色 | 语义职责 |
| :--- | :--- | :--- |
| `agent:explore` | 紫色 | 触发只读自动探索批次（本课新增入口） |
| `agent:implement` | 蓝色 | 派发给单票自动实现工作流 |
| `agent:implement-spec` | 深紫 | 将整份 Spec 送入队列化实现工作流 |
| `agent:in-progress` | 黄色 | 工厂 Agent 正在处理中（互斥锁/状态指示） |
| `agent:blocked` | 红色 | 运行失败需人工介入（评论附重试方法） |
| `accessibility` | 粉色 | 常规无障碍分类标签（非工厂触发器） |

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库中的 [`skills/engineering/triage/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/triage/SKILL.md) 与 [`docs/engineering/triage.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/triage/triage.md)：
- **一致的核心分流哲学**：官方 `docs/engineering/triage.md` 明确划分了两条进单通道——自己发起的需求走 `grill → to-spec → to-tickets`，**他人/外部传入的原始报告（"issues you didn't create"）一律先走分诊核验通道**，且严禁跳过 **Verify the claim（核验诉求真伪）** 直接开干。本课的 `Sources → Explore` 正是这条哲学在远程 AFK 工厂中的落地形态。
- **形态演进与差异**：官方 `/triage` 是本地交互式 **HITL** 技能（逐条推荐分类/状态、支持外部 PR、并维护 `.out-of-scope/` 否决知识库）；而本课引入的 `agent:explore` 是远程 **AFK 批量探索工作流**，把高耗时的查代码、复现、截屏、去重全前置到无人值守的只读批处理中，人类只需集中精力做最后的 `Approve` 拍板。两者的详细代码级对照将在 [084](./084-explore-before-you-commit-solution-自动探索阶段实战解答.md) 深入展开。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Batch Explore / Front-Door Sanity Check（批量自动探索 / 入口体检关）** | 将所有外部异步输入源（Public Issues、Bug Reports、Cron Jobs）在进入 `Implement` 前统一接入廉价、只读、批量处理的 `Explore` 阶段，先核验真伪、定位源码、截屏取证并跨单去重，再决定是否放行实施。 | 直接把原始用户工单丢给 Implementer、逐单孤立探索（无法去重） |
| **Async Input Sources（异步输入源）** | 除工程师主动规划外，从运行环境持续流入工厂的三类非结构化工作源：Public Issues、Bug Reports（Sentry/Bugsnag/慢查询）与 Cron Jobs。 | 仅限 GitHub Issues |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **外部工单是天然的低质 Prompt，不能直连 `Implement`**：没有 `Explore` 把关，软件工厂只会把过时缓存误报、重复单和猜错的产品需求高速变成垃圾 PR。
2. **所有异步源共享同一扇“体检前门”**：无论是用户反馈表单、Sentry 告警还是定时巡检脚本，架构上全部接入 `Explore`，即可复用同一套去重、核验与证据采集管道。
3. **批量探索的价值远大于单票探索**：把一批待分诊工单一起喂给单次只读运行，才能在源头识别“换种说法的重复 Bug”和“改同一组件的合并机会”。

### 可直接复用的操作清单
- [ ] 检查你现有（或拟建）的自动化工单流水线：外部报错/用户工单是否直接触发了代码生成？若是，立即在前置加一道只读 `Explore` 体检关。
- [ ] 测试自己的分诊/探索工作流时，不要只拿干净的工程 Ticket 测试——刻意构造包含**模糊吐槽、单词许愿、主观美学批评与换序重复单**的 5–10 条脏数据批处理跑一次。
- [ ] 在 Issue Tracker 中为探索流转配齐清晰状态标签（`agent:explore` → `agent:in-progress` → 人工 `Approve` / `agent:implement`）。

---

## 🔍 批判性思考 & 时效性提醒

- **什么时候该跳过 `Explore`？**
  和官方 `triage.md` 的原则完全一致：**不要对你自己用 `/grill-with-docs` → `/to-spec` → `/to-tickets` 产出的高保真工单再跑一遍 `Explore`**！那些工单已经过充分对齐且自带验收标准，再进 `Explore` 纯属浪费 Token 和时间。`Explore` 只服务于“质量不受控的外部/自动输入源”。
- **批量并发上限的现实考量**：
  本课一次性批处理 9 条 Issue 非常丝滑，但如果是积压了 200 条历史 Issue 的老开源仓库，绝不能一键全选 200 条塞进单次 Batch Run（极易触发上下文爆炸与单次运行超时），实战中应按每批 5–15 条分批或按时间窗口（如每日 Cron 拉取新进单）做滚动批量探索。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/triage/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/triage/SKILL.md)
- [mattpocock/skills — `docs/engineering/triage.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/triage.md)
- 上一课：[082 - Retro A Run Solution（自主工厂运行复盘实战解答）](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md)
- 下一课：[084 - Explore Before You Commit Solution（自动探索阶段实战解答）](./084-explore-before-you-commit-solution-自动探索阶段实战解答.md)
- 相关回顾：[073 - Our Factory's Goal（软件工厂的目标与信任阶梯）](./073-our-factorys-goal-软件工厂的目标与信任阶梯.md)
