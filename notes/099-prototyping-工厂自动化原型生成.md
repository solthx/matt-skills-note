# 099 - Prototyping（工厂自动化原型生成）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `099 Prototyping.mp4` |
| **视频时长** | `01:52` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/software-factory`、`/prototype`（`skills/engineering/prototype/SKILL.md`） |
| **前置 / 关联课次** | 上一课：[098 The Slow-Query Monitor Solution](./098-the-slow-query-monitor-solution-慢查询监控实战解答.md) ｜ 下一课：[100 Prototyping Solution](./100-prototyping-solution-工厂自动化原型实战解答.md) ｜ 关联：[029 Prototype Ticket](./029-prototype-ticket-原型工单.md)、[090 Whiteboard Your Own Tasks](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) |
| **一句话结论（TL;DR）** | 1 分 52 秒白板布题短片：将软件工厂的应用边界从“修 Bug 与代码维护”正式推向**“新功能研发”**——在原有 `Explore` 二分裁决（`Complex` / `Simple`）下新增第三条分支 **`If a prototype needed...`**，核心挑战在于设计一条**经由 Ticket Tracker 驱动的多轮异步原型迭代闭环**，让非技术人员也能直接在工单系统里反复打磨一次性原型。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一段 **1 分 52 秒的纯白板布题短片**，没有任何代码运行或终端演示。画布仅展示了既有探索流的三分支起点（`Complex` / `Simple` / 新增 `If a prototype needed...`），随后引出“原型首版通常不完美、需要多轮迭代”的设计难题。
- 阅读本文档即可 100% 掌握全部前提与思考题；建议自己花 3–5 分钟把“原型存哪、怎么让非技术人员看到、评论反馈如何触发下一轮更新、谁能触发”四件事画在白板上，然后直接对照 [100 Prototyping Solution](./100-prototyping-solution-工厂自动化原型实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:13` | 视角切换：从修 Bug、慢查询与架构保养，首次跨入**新功能创建（Feature Creation）** | 可跳过：章节定位，一句话即可吸收 |
| `00:13–00:36` | 回顾既有探索分流：`Complex`（留评）vs `Simple`（留评 + 触发 Implement Runner） | 可跳过：已在下文 Mermaid 图完整还原 |
| `00:36–01:04` | 新增第三条探索裁决分支：`If a prototype needed...`（偏视觉/交互类需求尽早出可点击原型） | 可跳过：核心价值与分支起点见下文 |
| `01:04–01:52` | 抛出核心设计挑战：如何围绕 Ticket Tracker 构建人类反馈 → 迭代更新原型的闭环（赋能非技术角色） | 可跳过：完整题干与自检清单已提炼完毕，可直接做题或看 [100](./100-prototyping-solution-工厂自动化原型实战解答.md) |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：前几节的自主工厂任务（晨间 Rebase、架构巡检、慢查询监控）全部围绕 Bug 修复与代码库维护打转；本课开始探索**软件工厂如何赋能新功能研发**。白板副标题：**`Automatically turn exploration into prototypes`**（自动将需求探索转化为原型）。
- **核心观点与判断法则**：
  1. **探索裁决从“二分”升级为“三分”**：原有 `[Runner] Agent explores a feature request` 只有两个出口——`Complex`（回帖说明复杂性等人类介入）与 `Simple`（回帖并让 Orchestrator 拉起 Implement Runner）；现在针对**偏视觉、靠纯文字很难讲清**的新功能需求，新增第三出口 **`If a prototype needed...`**。
  2. **把高保真原型极度前置**：Agent 极其擅长在极早阶段低成本生成交互式原型；相比在 Ticket Tracker 里抛出一大段抽象文字分析，直接递给干系人一个“可点可看”的交互资产，能瞬间推进需求对齐。
  3. **本题真正难点不在“生成首版”，而在“多轮迭代闭环”**：原型几乎不可能一枪命中，必定经历多轮调整。工厂必须把原本只发生在开发者本地 IDE 里的原型微调流程，搬进 **Ticket Tracker**——让 Orchestrator 捕获人类针对原型的评论反馈并驱动下一轮更新。
  4. **解锁非技术干系人直接参与“造规格”**：一旦迭代闭环在工单系统里跑通，产品经理、设计师等非技术人员无需配置本地环境就能直接在工单里打磨一次性原型（Throwaway Prototype），为下游正式研发沉淀极高保真的输入材料。
- **白板起点回放**：`[Runner] Agent explores a feature request` 扇出三条路径：`If complex → Post a comment`、`If simple → Post a comment + Kick off an implement runner`、以及底部留白待续的 **`[Runner] If a prototype needed...`**。
- **最容易漏掉的隐形细节**：结合 [090](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) 的铁律（**`A run never waits for a human`**），原型迭代**绝不能**让同一个 Runner 挂起等待产品经理回复评论，而必须拆成多次无状态接力的 Run——这意味着你必须显式设计：**原型代码存在哪里才能被下一次 Run 接手修改？**

---

## 🧠 核心脉络与深度拆解

### 1. 软件工厂的新疆域：从“维护型任务”到“需求探索型任务”（`00:00–01:04`）

此前我们在本地交互式开发（HITL）阶段（见 [029](./029-prototype-ticket-原型工单.md)、[030](./030-prototype-ticket-solution-原型工单实战解答.md)）已经验证过 `Prototypemaxxing` 的巨大杠杆：当一个 UI 或状态机问题聊起来发涩时，与其写三千字 Spec 猜效果，不如让 Agent 几分钟做出 3 套结构迥异的可交互变体亲眼对比。

本课的问题是：**如何把这套“极早出原型”的能力装进远程自主软件工厂？**

画布上已有的探索起点如下所示：

```mermaid
flowchart TD
    E["[Runner]\nAgent explores a feature request"]
    C["[Ticket Tracker]\nIf complex, post a comment on the ticket"]
    S["[Runner]\nIf simple..."]
    S1["[Ticket Tracker]\nPost a comment on the tracker"]
    S2["[Orchestrator]\nKick off an implement runner"]
    P["[Runner]\nIf a prototype needed..."]
    Q["???\n如何创建、持久化并部署预览？\n人类反馈如何经由 Ticket Tracker 触发迭代？\n如何保证原型绝不被误合入主干？"]

    E --> C
    E --> S
    S --> S1
    S --> S2
    E --> P
    P -. "本课设计挑战" .-> Q
```

### 2. 拆解这道白板题的 4 个隐性难题（`01:04–01:52`）

相比前几课“单向流水线”（如 `Trigger → Fix → PR`），本课首次在白板中引入了**带人类评审参与的多轮迭代环（Iterative Loop）**，在画图前必须想清 4 个关键接口：
1. **交付形态与可访问性（面向非技术人员）**：产品经理和设计师不会去拉 Git 分支跑 `pnpm dev`——原型生成后如何变成他们点开链接就能操作的交互体验？
2. **跨 Run 持久化载体**：Runner 用完即毁，首版原型代码落在哪（分支？Draft PR？），才能让第二轮迭代的 Runner 拿到完整上下文继续修改，同时防止任何人手滑把它合并进 `main`？
3. **重入触发信号（避免噪音循环）**：工单里可能有很多人闲聊讨论，Orchestrator 凭什么精确识别“这条评论是要叫醒原型 Runner 改一版”，而不是把每条闲聊都当指令烧 Token？
4. **首建 vs 迭代的双态逻辑**：Orchestrator 第一次启动原型 Runner（从零创建）与后续收到评论再次启动（读取已有原型 + 完整讨论历史做增量修改）在输入上下文上有何不同？

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中白板画布起点原文（`00:44–01:49`）

```text
Title:    Prototyping
Subtitle: Automatically turn exploration into prototypes

Existing Exploration Branches:
[Runner] Agent explores a feature request
  ├──> [Ticket Tracker] If complex, post a comment on the ticket
  ├──> [Runner] If simple...
  │      ├──> [Ticket Tracker] Post a comment on the tracker
  │      └──> [Orchestrator] Kick off an implement runner
  └──> [Runner] If a prototype needed...   <-- NEW 3RD BRANCH (To Be Designed)
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/prototype/SKILL.md`、`UI.md`、`LOGIC.md` 与 `docs/engineering/prototype.md`：
- **核心理念完全同源**：`SKILL.md` 开宗明义——**"A prototype is throwaway code that answers a question. The question decides the shape."**（跳过单元测试、跳过生产级错误处理与持久化、显式呈现状态、一切只为最快验证设想）。
- **官方 `prototype` Skill 已分化出完美契合非技术人员审阅的两种产物形态**：
  1. **UI 原型（`UI.md`）**：优先采用 **Sub-shape A**（挂载在现有真实页面内，通过 `?variant=` URL 参数与底部悬浮切换条提供 **3–5 套结构级迥异的布局变体**，依托真实导航栏与真实数据密度评审，避免空白路由失真）；仅当无宿主页面时退回独立路由 Sub-shape B。这正好对应本课重点提及的“偏视觉特性需求”。
  2. **逻辑原型（`LOGIC.md`）**：演进自早期的终端 CLI Demo，如今已升级为**零构建、双击可开的单一自包含 HTML 文件**（纯领域语言标签、实时状态面板、自由操作按钮 + 分 Tab 引导式场景 Walkthrough，底层隔离为无 DOM 依赖的纯 Reducer/状态机模块）——`docs/engineering/prototype.md` 明确说明这次演进的初衷就是**让 PM、设计师与领域专家无需本地环境即可亲自试玩**，与本课“赋能非技术干系人”的立意完全一致。
- **尚未出现在 `software-factory/EXAMPLE-TASKS.md` 中的前沿模式**：当前官方 `EXAMPLE-TASKS.md` 的 `Explore task` 仅列出了 `easy call` / `needs a human` / `not a bug` 三类归宿，尚未收录“Explore 触发 Prototype 迭代循环”这一高阶范式——本课与 [100](./100-prototyping-solution-工厂自动化原型实战解答.md) 等于抢先示范了软件工厂向产品探索上游延伸的蓝图。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Exploration Verdict — Prototype Needed（探索裁决：需要原型）** | 软件工厂 `Explore` 任务在 `Complex`（需人工拆解）与 `Simple`（直接自动实现）之外新增的第三出口，专门捕获偏视觉/交互模糊、用可点击原型对齐远胜于文字讨论的新功能工单。 | 把视觉需求直接丢给 `Implementer` 盲做 |
| **UI Prototype vs Logic Prototype（界面原型 vs 逻辑原型）** | `prototype` Skill 的两条正交分支：UI 分支在真实宿主路由上用 `?variant=` 呈现 3–5 套结构迥异布局（`UI.md`）；Logic 分支产出零依赖单文件 HTML 交互演示并隔离纯状态机模块（`LOGIC.md`）。 | `Full-App Prototype`, `Sales Demo` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **软件工厂不止能“擦屁股”，还能前置赋能“想清楚要做什么”**：把原型的生成与迭代纳入自主工厂后，AI 介入产品研发的节点从“写好 Spec 之后”大幅前移到“刚提 Feature Request 之初”。
2. **凡是偏视觉与交互的工单，先给链接再聊文字**：让干系人直接点击 3 套差异巨大的原型变体（“我要 B 的顶栏配 C 的侧边栏”），沟通信噪比远超工单里来回十楼的文字辩论。
3. **一次性原型不是“一锤子买卖”**：设计工厂级原型任务时，从第一张草图就要把“首版生成 + 异步多轮迭代”作为一等公民来设计，而非事后打补丁。

### 动手画图自检清单（在翻看 `100` 解答前先完成你的白板）
- [ ] **谁启动、按什么顺序通知**：探索 Runner 判定需要原型后，应该先评论工单还是先等原型 Runner 跑完再把预览链接一起发到工单？
- [ ] **存储与防误合护栏**：原型代码存到 Git Host 的哪里？用什么状态和标签防止同事顺手点 Merge？
- [ ] **异步迭代回路**：非技术人员看完预览后在哪里提意见？怎么精准触发 Orchestrator 再次唤醒 Runner？第二次跑 Runner 需要喂进哪些历史上下文？
- [ ] **人工直达入口**：如果探索 Agent 没判定需要原型，但 PM 或工程师自己就想要一版原型，有没有跳过探索直接触发的快捷方式？

---

## 🔍 批判性思考 & 时效性提醒

- **严防原型工厂失控沦为“需求蔓延机器”**：
  - 官方 `docs/engineering/prototype.md` 中有一条极有见地的警告：**不要把 `/prototype` 用成“给整款未开发应用做全站 Demo”**——每个原型必须只回答**一个收窄的单一设计问题**（one sitting 可收尾）。在自主工厂中开放给非技术人员迭代原型时，更需要设置**最大迭代轮次上限或单次范围约束**，否则很容易把原本当作“抛弃式探针”的原型一路魔改成臃肿且毫无测试的准产品，最后倒逼研发“干脆直接上线吧”。
- **警惕“探索 Agent 过度触发原型”的 Token 浪费**：
  - `docs/engineering/prototype.md` 专门提过一个已知模型倾向：LLM 特别喜欢主动推荐 `prototype`（因为这个词听起来既专业又安全）。在工厂 `Explore` Prompt 中必须明确划清界限：**唯有“靠文字说不清的视觉布局/复杂交互/状态流转”才走 `prototype needed`**；规则清晰的小改动走 `simple`，底层架构或业务政策歧义走 `complex`（留给人类文字拍板）。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/prototype/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/SKILL.md)
- [mattpocock/skills — `skills/engineering/prototype/UI.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/UI.md)
- [mattpocock/skills — `skills/engineering/prototype/LOGIC.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/LOGIC.md)
- [mattpocock/skills — `docs/engineering/prototype.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md)
- 上一课：[098 - The Slow-Query Monitor Solution（慢查询监控实战解答）](./098-the-slow-query-monitor-solution-慢查询监控实战解答.md)
- 下一课：[100 - Prototyping Solution（工厂自动化原型实战解答）](./100-prototyping-solution-工厂自动化原型实战解答.md)
