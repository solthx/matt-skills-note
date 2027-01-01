# 021 - Chart The Map（绘制 Wayfinder 地图）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `021 Chart The Map.mp4` |
| **视频时长** | `01:34` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/wayfinder`（内部按需调用 `grilling` + `domain-modeling` + `research`） |
| **前置 / 关联课次** | 上一课：[020 Charting The Way](./020-charting-the-way-用Wayfinder绘制路线图.md) ｜ 下一课：[022 Chart The Map Solution](./022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) |
| **一句话结论（TL;DR）** | 一节 1 分半钟的练习布置短片：以 Cadence 平台的「站内通知系统」为实战标的，给出触发 `/wayfinder` 的直觉信号——**当你面对一团“战争迷雾（Fog of War）”而感到心里发虚时**；首次会话只做「定终点（spec）+ 绘地图」，并观察后台 Research 工单的自动落盘机制。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是典型的 **Exercise Brief（练习布置）** 短片，全长仅 `01:34`，没有进入实际的 Grilling 问答、没有展示生成的 GitHub Issue 地图，也没有人机交互拉扯。
- 视频的核心交付只有三件事：① 交代接下来的跨会话实战需求（在 Cadence 里接入基于第三方服务的站内通知）；② 点出启动 `/wayfinder` 的体感触发器（“战争迷雾 + 心里发虚”）；③ 给出动手启动 `/wayfinder` 的 3 条操作要求（明确终点是 Spec、放心说“我不知道”、留意 Research 工单落地时的自动行为）。
- **直接跳过原视频**，30 秒读完下方精华总结后，直接进入下一课 [022 Chart The Map Solution](./022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) 看完整的 7 分半端到端 Live Demo 即可。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:48` | 展示 Cadence 学生仪表盘，引出「站内通知」需求与“战争迷雾”触发直觉 | 需求背景与直觉判断已在下方完整提炼 |
| `00:48–01:34` | 在 Claude Code 里敲出 `/wayfinder`，布置首次绘图的 3 个要点与课后观察项 | 无实际交互演示，完整实操见下一课 `022` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——本课本身仅 `01:34`，读完本节即 100% 等价于看完原片。

- **背景与要解决的问题**：在理解了 Wayfinder 的存在意义和数据结构（`020`）后，现在要在 Cadence 课程平台（`cohort-005-project`）里做一个跨越多次会话的大型功能——**真正的站内通知系统（In-app Notifications）**，用于召回学员、在出现评论时提醒讲师、甚至让用户手机响起推送，大概率需要接入第三方通知服务。
- **核心观点与判断法则**：
  1. **启动 `/wayfinder` 的直觉传感器（`00:42`）**：当你面对一个功能，眼前满是未决问题（从现状怎么走到终点、UI 长什么样、通知铃铛放哪、哪些事件触发通知），心里冒出**紧张感 / 面对战争迷雾（Fog of War）的感觉**——这正是掏出 `/wayfinder` 的精确信号。
  2. **首轮 Prompt 必须钉死“终点（Destination）”**：本次地图的终点不是“写完并上线功能”，而是**产出一份 Spec**。
  3. **绘图阶段大胆说 `"I don't know"`**：首次会话的目标不是当场拍板所有技术细节，而是纯粹地 **Chart the Map**——把“终点在哪”和“战争迷雾在哪”画出来。
- **练习执行与观察指令**：在 Claude Code 中输入 `/wayfinder` 描述通知需求并声明终点为 Spec；完成后重点观察两件事——**① 地图里有没有自动冒出 `research` 工单，以及它们落地时 Agent 自动做了什么；② 等一切尘埃落定后，通读整张地图和所有子工单。**
- **最容易漏掉的隐形细节**：Matt 刻意提前提示“注意看 Research 工单落地时会发生什么”——这是在给 `022` 埋伏笔：新版 `/wayfinder` 建完地图后**不会等你手动处理调研工单**，而是会当场并行派发后台 AFK 子 Agent 去扫文档并自动关单。

---

## 🧠 核心脉络与深度拆解

### 1. 用“战争迷雾”识别跨会话规划的边界（`00:00–00:48`）
- **实战场景（Cadence 仪表盘）**：Cadence 当前处于纯学习面板状态（侧边栏含 Browse Courses / Dashboard / Recent Courses，左下角是用于开发态切换角色的 DevUI Switcher，如 `Liam T... / Student`），完全没有通知机制。
- **为什么这个需求不能直接一杆子写代码，甚至不能只跑一次 `/grill-with-docs`？**
  - 表面上叫“加个站内通知”，背后却叠了至少 4 层正交的不确定性：
    1. **架构与选型未知**：要不要接第三方通知服务？选哪家？托管 SaaS 还是自建？
    2. **渠道与平台约束未知**：想让“用户手机震动”，但 Cadence 根本没有原生 App，浏览器 Web Push 在移动端到底能走多远？
    3. **领域与业务范围未知**：全平台 4 种角色（Student / Instructor / Platform Admin / Team Admin），到底哪些事件值得发通知？
    4. **交互与外观未知**：通知铃铛放在哪？通知流长什么样？只靠文字聊根本定不下来，需要原型验证。
- **工程化触发器**：很多工程师卡在“什么时候该用 `/grill-with-docs`，什么时候该用 `/wayfinder`”。Matt 给了一个非常朴素的体感指标——**当你看着需求感到心里发虚、觉得眼前是一片看不穿的 Fog of War 时，别硬冲，直接开 `/wayfinder`。**

### 2. 首次 `/wayfinder` 会话的唯一职责：Chart the Map（`00:48–01:34`）
- **把“终点（Destination）”前置写进初始 Prompt**：
  - 很多新手第一次用 `/wayfinder` 会犯的错，是默认把终点当成“功能上线”，导致 Agent 把地图画成 20 张实现任务卡。
  - Matt 明确要求在起手 Prompt 里直接告诉 Agent：**这张地图的 Destination 是一份 Spec**（后续再交给 `/to-spec` → `/to-tickets` → `/implement`）。
- **降低首次 Grilling 的心理负担**：
  - 首次绘图跑的是**广度优先（Breadth-first）**拷问——目的是扫描边界、划分「已明确 / 待调研 / 迷雾 / 范围外」，而不是一口气把每条分支都钻到底。因此回答 `"I don't know"` 完全合法，反而是帮 Agent 准确标记迷雾和 Research 工单的信号。
- **两个课后观察锚点**：
  1. **观察 Research 工单的自动化链路**：哪些未知项被自动切成了 `wayfinder:research`？它们创建后发生了什么？
  2. **通读生成的 Map 与子工单**：在真正进入第一个决策工单前，先作为人类架构师把整张地图（Destination、Notes、Not yet specified、Out of scope、依赖图）读透。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中练习起手式 vs 推荐练习 Prompt 结构

课中展示的演示环境与启动命令：
```text
# 运行环境：Claude Code v2.1.292 (Opus 5.5 · Claude Max, auto mode on)
# 工作目录：~/repos/ai/cohort-005-project
/wayfinder
```

按照本课要求组织首次绘图 Prompt 时，建议显式包含三要素（**模糊目标 + 已知约束/方向 + 地图终点**）：
```text
/wayfinder 我想在 Cadence 里做一个站内通知系统（让学员保持回访、在有评论时提醒讲师），希望接入一个真实的第三方通知服务。目前还不确定具体发哪些通知、也不确定 UI 长什么样。这张地图的终点（Destination）是一份可以进入开发的 Spec。
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `skills/engineering/wayfinder/SKILL.md` 与 `docs/engineering/wayfinder.md`：

1. **“何时掏出 `/wayfinder`”的官方分水岭更量化了**：
   - 课中 Matt 用体感（“心里发虚 / 战争迷雾”）来启发直觉；最新 `docs/engineering/wayfinder.md` 给出了极清晰的工程判据——**看“会话数（Session count）”，而非项目大小**：
     - 一次会话能聊透的清晰需求 → `/grill-me` 或 `/grill-with-docs`；
     - **单个会话装不下、通往终点的路径还在迷雾里**（无论绿地项目还是遗留代码库）→ `/wayfinder`；
     - 已经把决策聊透了 → 直接跳 `/to-spec`，不用画地图。
2. **明确内置了“无迷雾即熔断”机制**：
   - 最新 `wayfinder/SKILL.md` 的 *Chart the map* 第 2 步明确规定：**如果开场广度优先 Grilling 后发现根本没有迷雾（整个任务一次会话就能搞定），Agent 必须主动停下来告诉用户“不需要画地图”，而不是硬造一堆工单走形式。**
3. **Research 子 Agent 自动触发已写入正式规范**：
   - 本课结尾 Matt 卖的关子（“留意 Research 工单落地时会发生什么”），对应最新 `SKILL.md` *Chart the map* 第 5 步：绘图会话建完所有工单并连完依赖边后，会**立刻为每个 `research` 工单起一个全新上下文的后台 `/research` 子 Agent 并行执行**，成果推送到永不合并的 `research/<name>` 临时分支。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Chart the Map（绘制地图）** | `/wayfinder` 的首轮会话模式：通过广度优先拷问钉死终点、划出范围外项、创建当前能写清的决策工单、把模糊区域记入迷雾，并自动触发并行调研，**本会话不手解任何决策工单**。 | `Task Breakdown`, `Sprint Planning` |
| **Destination（地图终点）** | 整张 Wayfinder 地图（而非单次会话）要抵达的交付形态（常见为 Spec、架构决策锁死、PoC 或原地迁移），它在建第一张工单前就必须敲定，用于锁死范围边界。 | `Session Goal`, `Final Feature` |
| **Fog of War（战争迷雾）** | 位于已明确前沿之外、你知道终将面对但此刻还无法精准表述成工单的范围内不确定区域，记录在地图的 `Not yet specified` 章节中。 | `Backlog`, `Out of scope` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **“心里发虚”不是拖延借口，而是切换工具的精确信号**：对高频用 Coding Agent 的工程师来说，最大的 token 浪费就是在路径未明时直接让 Agent 边想边写代码；一旦感到面前是 Fog of War，立刻换轨 `/wayfinder`。
2. **Destination 决定整张地图的颗粒度**：把终点设成“一份 Spec”而非“上线功能”，能从源头防止 Agent 混入大量实现类任务卡。
3. **绘图阶段允许并鼓励说 `"I don't know"`**：暴露未知不是丢脸，而是让 Wayfinder 精准切出 `research` 工单与 `Not yet specified` 迷雾区的唯一方式。

### 启动首次 `/wayfinder` 绘图的自检清单
- [ ] **确认需要多会话规划**：先自问“这个问题能在一个 `/grill-with-docs` 会话里聊清吗？”如果能，别杀鸡用牛刀。
- [ ] **显式命名 Destination**：在首条 Prompt 或 Q1 里明确声明终点（例如“一份可评审的 Spec”）。
- [ ] **拒绝过早钻牛角尖**：第一轮聊天只扫广度（范围、约束、主要未知块），具体细节留给后续单张 `grilling` 工单。
- [ ] **检查自动化产物**：绘图结束后，核对后台是否有 `research` 子 Agent 正在跑、依赖阻塞边（blocking）是否合理、地图 `Notes` 里有没有被 Agent 偷偷塞入越权规则。

---

## 🔍 批判性思考 & 时效性提醒

- **警惕把 `/wayfinder` 用成“瀑布式规划神器”**：
  官方 `docs/engineering/wayfinder.md` 里记录了一个真实的社区惨案——有开发者一次画了 27 张工单，做到第 13 张时后面全作废了。本课把目标严格收口到“Cadence 站内通知的 Spec”（一个边界清晰的 Epic），而非“从零规划整个 SaaS 产品”，这正是规避瀑布陷阱的前提。
- **单人小需求切忌形式主义**：
  如果你的需求已经清楚到“用 Resend 发一封退款成功邮件”，直接 `/grill-with-docs` 甚至直接写代码都比开一张 GitHub Map Issue + 一堆子 Issue 高效得多。`/wayfinder` 是整套技能里最重的入口，只在**真正存在多维度未知（选型 + 渠道 + 业务清单 + UI 原型）**时才物有所值。
- **关于工具前置依赖**：
  Wayfinder 的“可视化前沿（Frontier）”强依赖 GitHub Issues 这类支持原生 Sub-issues 和 Blocking 关系的 Tracker（需先通过 `/setup-matt-pocock-skills` 配好 Tracker 操作指引）。若你的仓库在公共开源社区不方便污染 Issue 区，官方也支持回退到本地 Markdown 模式，只是会失去原生依赖图视图。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wayfinder/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[020 - Charting The Way（用 Wayfinder 绘制路线图）](./020-charting-the-way-用Wayfinder绘制路线图.md)
- 下一课：[022 - Chart The Map Solution（绘制 Wayfinder 地图实战解答）](./022-chart-the-map-solution-绘制Wayfinder地图实战解答.md)
