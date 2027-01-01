# 055 - The improve-codebase-architecture Skill（代码库架构改进技能）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `055 The improve-codebase-architecture Skill.mp4` |
| **视频时长** | `02:57` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/improve-codebase-architecture`（内部组合 `codebase-design` + `grilling` + `domain-modeling`）、`GLOSSARY.md`、`docs/adr/`、`dependency-cruiser` |
| **前置 / 关联课次** | 上一课：[054 Enforcing Module Boundaries Solution](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) ｜ 下一课：[056 The improve-codebase-architecture Skill Solution](./056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md) |
| **一句话结论（TL;DR）** | 3 分钟技能拆解与练习布置短片：介绍 Matt 最受欢迎的用户显式技能 `/improve-codebase-architecture`——用 `codebase-design` 统一术语 + `git log` YAGNI 热点筛选 + Deletion Test 扫描浅模块，以自包含 HTML 可视化报告（Tailwind + Mermaid + 手工 SVG/div）呈现候选重构但不提前提议接口，选定后再进入 Grilling 与 inline 领域建模；完整实战与 HTML 报告演示全在 `056`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节 **2 分 57 秒的技能源码通读 + 练习布置短片**，全程没有真实运行 `/improve-codebase-architecture`，也没有打开生成的 HTML 报告（真实运行、报告视觉呈现与候选分析全部在下一课 [056](./056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md)）。
- 对高频使用 Coding Agent 的工程师而言，本课的核心价值只有两点：看清 `/improve-codebase-architecture` 的三段式工作流设计（**Explore → HTML Report → Grilling + Inline Domain Modeling**），以及理解为何必须**先可视化诊断、严禁过早提议接口（`Do NOT propose interfaces yet`）**。读完本文档并对照下文完整的 `SKILL.md` 与 `HTML-REPORT.md` 拆解，即可 100% 替代观看原视频，直接跳入 `056`。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:27` | 为什么纯文本难以评估架构重构 + Seam/Adapter 示意图 | 可跳过：一句话点题“纯文本缺乏结构视觉反馈”，看笔记即可 |
| `00:28–02:02` | 逐段速览 `.agents/skills/improve-codebase-architecture/SKILL.md` | 可跳过：本文档已完整还原 `SKILL.md` 核心条款与官方最新 `HTML-REPORT.md` 规范 |
| `02:02–02:57` | 练习布置：定向扫描 `app/lib/access.server.ts` 并提醒新深模块放进 `app/modules/` | 可跳过：纯作业说明，实战过程见 `056` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：在 `054` 用 `dependency-cruiser` 给 `app/modules/` 筑起模块边界防线后，如何系统化地在代码库里找出“值得加深（Deepen）的浅模块”？纯靠终端里的长段文字和 Agent 讨论架构调整，人类很难直观评估改完到底有没有变好。
- **核心观点与判断法则**：
  1. **只诊断不改代码（Survey, not Refactorer）**：`/improve-codebase-architecture` 是用户显式触发技能（`disable-model-invocation: true`），全程**不改动业务代码**，只产出一份落在操作系统临时目录（`<tmpdir>/architecture-review-<timestamp>.html`）的 HTML 视觉报告与一次决策对话；真正写代码留给后续独立会话的 `/to-spec` → `/to-tickets` → `/implement-spec`。
  2. **双词汇锚定，杜绝语义漂移**：启动后第一时间调用 `Skill("codebase-design")` 锁定 7 个架构术语（`module`、`interface`、`depth`、`seam`、`adapter`、`leverage`、`locality`）与三条原则（Deletion Test、"the interface is the test surface"、"one adapter = hypothetical seam, two = real"），严禁漂移成 `component`/`service`/`API`/`boundary`；同时读取 `GLOSSARY.md` 命名好接缝，读取 `docs/adr/` 避免反复推翻已拍板决策。
  3. **两条硬过滤防线（拒绝泛泛而谈的清理建议）**：
     - **YAGNI 热点聚焦**：未指定范围时，先扫近期 `git log --oneline` 定位高频变动热区，不碰没人改的冷代码。
     - **Deletion Test（删除测试）**：假设删掉该模块，复杂度是会**集中收敛（concentrates）**到更小接口后，还是仅仅被搬来搬去？只有“集中收敛”的候选才配进报告。
  4. **可视化优先，严禁过早提议接口**：报告自动调用系统浏览器打开，混合 **Tailwind CDN + Mermaid CDN + 手工 CSS/SVG**（Mermaid 画调用图/依赖图/时序图，手工 div/SVG 画模块质量对比图、截面分层图与折叠图），每张卡片展示 `Files` / `Problem` / `Solution` / `Benefits`（用 `locality` 和 `leverage` 量化）及 `Before / After` 对比图，但**强制约束 `Do NOT propose interfaces yet`**——先选方向，再谈接口。
  5. **选定候选后触发 Grilling + Inline 领域建模**：用户挑中候选后，自动调用 `Skill("grilling")` 沿决策树深挖约束与测试面，并联动 `Skill("domain-modeling")` 边聊边更新 `GLOSSARY.md`；若用户因**承重原因（load-bearing reason）**否决某候选，则主动提议写一份 ADR，防止未来审查反复重提。
- **本课练习布置**：不同于平时无提示扫描全仓，本练习要求把 `/improve-codebase-architecture` 定向指向 `app/lib/access.server.ts`，审阅 HTML 报告、**暂不改代码**、思考要深挖哪些候选（可顺手跑完 Grilling 并提交有价值的 `GLOSSARY.md` 增量），并牢记所有新建深模块一律落入 `app/modules/` 以受 `dependency-cruiser` 边界保护。
- **最容易漏掉的隐形细节**：写到 OS 临时目录（`$TMPDIR` / `/tmp` / `%TEMP%`）不是为了偷懒，而是刻意让**纯只读的架构体检零污染 Git 工作区**——即使你对尚未准备动刀的遗留仓库随手跑一次，也不会留下任何待清理的垃圾文件。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么架构评审必须“可视化”？（`00:00–00:27`）
- Matt 一开场就点破了一个高频使用 Coding Agent 做架构设计的痛点：**代码结构演进很难仅凭纯文本在脑子里渲染出来**。
- 当 Agent 在终端吐出一大段关于“抽离接口、收拢依赖、减少泄漏”的 Markdown 文本时，你很难一眼分辨它到底是在制造新的一层浅封装（Shallow Wrapper），还是真的压缩了复杂度。
- 屏幕上闪过一张前几课复用的设计示意图：`daysSince` 通过一条蓝色虚线 **Seam**（*"The location at which a module's interface lives."*）连接 `Real Time`（标注 **Adapter**：*"A concrete thing that satisfies an interface at a seam."*）与 `Fake Time`。相比文字描述，视觉布局能让“接缝在哪、谁在泄漏、模块是厚是薄”瞬间一目了然。

### 2. `/improve-codebase-architecture` 的三段式流水线设计（`00:28–02:02`）

该 Skill 位于仓库 `.agents/skills/improve-codebase-architecture/SKILL.md`，通过 `disable-model-invocation: true` 锁死为**仅由用户显式调用**（防止 Agent 在普通需求开发途中擅自跑去大范围扫描全仓），内部串联三个阶段：

#### 前置对齐：架构语言 × 领域语言双引擎
1. **调用 `Skill("codebase-design")`**：装入全套统一架构词汇——**module**、**interface**、**depth**、**seam**、**adapter**、**leverage**、**locality**——以及三条铁律：
   - **Deletion Test（删除测试）**
   - **"The interface is the test surface"（接口即测试面）**
   - **"One adapter = hypothetical seam, two = real"（单适配器只是假想接缝，双适配器才是真实接缝）**
   - 严令 Agent 不得漂移使用 `"component"`、`"service"`、`"API"` 或 `"boundary"`。
2. **读取 `GLOSSARY.md` 与 `docs/adr/`**：领域术语表为好接缝提供业务命名（例如说“Order intake module”而非“FooBarHandler”），而既有 ADR 则划定**禁止重复翻案的既有决策边界**。

#### 阶段 1：`Explore` — 热点收敛 + 独立子 Agent 有机探索（`01:14–01:28`）
- **先定范围再扫描（Scope before you scan: YAGNI）**：
  - 加深模块的回报在于让**未来的变更更容易**，因此回报率取决于该区域是否频繁改动。
  - 若用户指定了方向（如本次练习指定 `app/lib/access.server.ts`），直接聚焦该区域跳过推断；
  - 若用户无提示直接运行，则先翻阅 `git log --oneline` 寻找近期高频修改的**代码热点（hot spots）**优先扫描。
- **派发独立上下文子 Agent 有机探查摩擦点**（不套死板规则，直接感受阅读与改动阻力）：
  1. 理解一个业务概念需要在大量碎小文件间反复横跳；
  2. 接口几乎与实现一样复杂的**浅模块（Shallow modules）**；
  3. 仅为了“方便写单测”而拆出来的纯函数，真正的 Bug 却藏在调用方式里（缺乏 **locality**）；
  4. 紧密耦合、跨接缝互相泄漏实现细节的模块；
  5. 无测试或通过现有接口极难测试的模块。
- **硬门槛把关**：对每个疑似浅模块执行 **Deletion Test**——“删掉它之后，复杂度是被**集中收敛（concentrates）**了，还是只是换个地方继续分散？”只有前者才成立。

#### 阶段 2：`Present candidates as an HTML report` — 零污染临时报告 + 禁止早产接口（`01:29–01:39`）
- **输出路径与打开方式**：写入 `<tmpdir>/architecture-review-<timestamp>.html`（按 `$TMPDIR` → `/tmp` 或 `%TEMP%` 解析），绝不落入 Git 仓库；随后调用 `xdg-open` / `open` / `start` 自动拉起浏览器并打印绝对路径。
- **混合渲染栈**：**Tailwind via CDN + Mermaid via CDN + 手工 CSS/SVG**。两者有明确分工——Mermaid 擅长图状关系（调用图、依赖图、时序图），手工 div/SVG 擅长更具视觉信息量的编辑型图示（质量对比图 Mass Diagrams、分层截面图 Cross-sections、折叠图）。
- **每张候选卡片的固定结构**：`Files`（涉及文件）、`Problem`（当前摩擦）、`Solution`（白话方案）、`Benefits`（以 `locality`、`leverage` 和测试收益表述）、`Before / After` 并排可视化图、以及推荐强度徽章（`Strong` / `Worth exploring` / `Speculative`）。
- **关键刹车线（Line 60）**：
  > **`Do NOT propose interfaces yet.`** After the file is written, ask the user: *"Which of these would you like to explore?"*
  - 这一步的意图非常克制：扫描报告的职责是**选对“改哪里”和“为什么值得改”**，一旦在报告阶段就把具体函数签名画死，极易引发过早细节纠缠，把高层次架构选型带偏。

#### 阶段 3：`Grilling loop` — 决策树拷问 + Inline 领域建模（`01:40–02:02`）
- 用户选定某个（或某组）候选后，Skill 立即联动 `Skill("grilling")` 与 `Skill("domain-modeling")`，逐层拷问约束、依赖、深模块形态、接缝背后藏什么、哪些旧测试应被替换/保留。
- 三个 **Inline 副作用** 随决策自然落盘：
  1. 用尚未入表的新概念命名深模块 → 立刻写入 `GLOSSARY.md`（若无则懒创建）；
  2. 讨论中把模糊词磨尖了 → 原地更新 `GLOSSARY.md`；
  3. 用户因**承重原因**否决某候选 → 主动询问 *"Want me to record this as an ADR so future architecture reviews don't re-suggest it?"*，防止下次扫描再次旧事重提。

### 3. 实战练习布置与模块边界提醒（`02:02–02:57`）
- Matt 在编辑器里快速打开 `app/lib/access.server.ts` 布置作业：
  1. 把 `/improve-codebase-architecture` 定向指向 `app/lib/access.server.ts` 运行；
  2. 仔细阅读生成的 HTML 报告，**不要做任何代码修改**；
  3. 挑出想探索的加深方案，可选跑完 Grilling & 领域建模循环，并把有价值的 `GLOSSARY.md` 更新提交掉；
  4. **架构落位提醒（`02:37–02:57`）**：指向侧边栏的 `app/modules/example` 与 `app/modules/instructor-analytics`，强调后续新建的所有深模块都必须放进 `app/modules/`，才能自动享受 [054](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) 配好的 `dependency-cruiser` 边界强制守护。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中展示的 `SKILL.md` 核心设计片段

```yaml
---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.
disable-model-invocation: true
---
```

```markdown
Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones. The aim is testability and AI-navigability.

- Call the Skill tool with "codebase-design" for the architecture vocabulary
  (**module**, **interface**, **depth**, **seam**, **adapter**, **leverage**, **locality**)
  and its principles (the deletion test, "the interface is the test surface",
  "one adapter = hypothetical seam, two = real").
  Use these terms exactly in every suggestion, and don't drift into "component," "service," "API," or "boundary."
- The domain language in `GLOSSARY.md` gives names to good seams;
  ADRs in `docs/adr/` record decisions this command should not re-litigate.
...
Do NOT propose interfaces yet. After the file is written, ask the user:
"Which of these would you like to explore?"
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新仓库中的 `skills/engineering/improve-codebase-architecture/SKILL.md`、`HTML-REPORT.md` 与 `docs/engineering/improve-codebase-architecture.md`：

- **高度一致的核心设计**：
  - 课程屏幕上展示的 `SKILL.md` 与官方最新版几乎逐字一致，完整保留了三段式流程（Explore → Temp HTML Report → Grilling + Inline Domain Modeling）、`git log` YAGNI 热点筛选、Deletion Test、`Do NOT propose interfaces yet` 以及 `Strong` / `Worth exploring` / `Speculative` 三级徽章。
- **官方配套文件与文档补充的关键细节（课中未展开）**：
  1. **联动 `Design It Twice` 并行接口设计**（`SKILL.md` 第 71 行）：在 Grilling 阶段若想探索多个截然不同的深模块接口方案，可再调 `codebase-design` 的 `DESIGN-IT-TWICE.md` 并行子 Agent 模式（这正是 [057](./057-implement-spec-for-refactors-用implement-spec做架构重构.md) 的重头戏）。
  2. **完整的 `HTML-REPORT.md` 视觉规范**：
     - 除推荐强度徽章（`Strong`=绿、`Worth exploring`=琥珀、`Speculative`=灰）外，卡片还附带**依赖分类标签**（`in-process` / `local-substitutable` / `ports & adapters` / `mock`，源自 `codebase-design/DEEPENING.md`），直接指示后续该用何种测试策略。
     - 明确定义 **5 种图示模板**（Mermaid Graph、Hand-built Boxes-and-Arrows、Cross-section 截面分层、Mass Diagram 质量对比、Call-graph Collapse 调用树折叠），要求混用而非清一色 Mermaid，并要求每条 Wins 子弹不超过 6 个词且禁用 `"cleaner code"` / `"easier to maintain"` 等空话。
  3. **官方 `docs/engineering/improve-codebase-architecture.md` 总结的四大最佳实践场景**：
     - **Routine upkeep**：每隔几天跑一次，防止架构在特性迭代间悄然腐烂；
     - **Before a big build（官方认证最高效用法）**：直接指向下一份大 Spec 提问 *"how can we make this change easy?"*；
     - **Brownfield audit**：接手大型杂乱或 Vibe-coded 仓库时的快速摸底；
     - **Legacy test work**：给难以测试的遗留代码补单测前，先找出缺失的 Seam。
  4. **官方公开披露的真实已知坑**：
     - **弱模型跳报告直接拷问 100 题**：部分模型忽略“先出报告”规则，抓住第一个念头就盘问一小时；官方建议必要时显式追加 *"don't grill me, just show the report"*。
     - **CDN / SRI 拦截导致白板网页**：离线或严格内网环境（或安全钩子强加 SRI 哈希不匹配）会拦截 Tailwind/Mermaid CDN；变通方案是要求输出**内联 CSS + 纯手工 SVG**。
     - **Harness 绑定**：Explore 阶段点名了 Claude Code 的 `Agent` 工具（`subagent_type=Explore`），在 Codex 等其他 Harness 上可能退化为串行扫描。
     - **永远倾向于“找出点毛病”**：该 Skill 天生为了产出候选而存在，极少直接说“代码库很好”；如果整份报告全是 `Speculative`，实际上就是在告诉你当前无需折腾。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Deepening Opportunity（模块加深机会）** | 将“接口几乎与实现一样宽”的浅模块或散落多处的逻辑，收拢为“小接口 + 厚实现 + 清晰接缝”深模块的高杠杆重构候选。 | `General Cleanup`, `Refactoring`（过于宽泛） |
| **Deletion Test（删除测试）** | 检验浅模块与加深价值的试金石：假设删掉它，复杂度是会**集中收敛**到小接口背后，还是只被分散到 N 个调用方？前者才值得保留/加深。 | 主观感受“代码不好看” |
| **Scope Before You Scan / YAGNI Hot Spots（热点优先扫描）** | 无指定目标时，先查近期 `git log --oneline` 锁定频繁改动的业务热区再扫描；不为没人修改的冷代码做无回报重构。 | 全仓地毯式静态重构 |
| **Recommendation Strength Badge（候选推荐强度）** | HTML 报告中对加深机会的三级置信度标定：`Strong`（明确通过删除测试且痛点真实）、`Worth exploring`（回报取决于演进方向）、`Speculative`（仅为完整列出，大多可忽略）。 | 不分优先级的一维 TODO 清单 |
| **Load-bearing Rejection ADR（承重否决记录）** | 当工程师因长期有效的架构/业务原因否决某项加深建议时，顺手沉淀为极简 ADR，防止未来再次运行 `/improve-codebase-architecture` 时反复重提同一建议。 | 口头拒绝“现在不想做” |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **架构体检与架构施工必须解耦**：`/improve-codebase-architecture` 的优雅之处在于它“只看不动”——零仓库污染的临时 HTML 报告让你在毫无心理负担的状态下随时给代码库做 B 超，选定目标再转入 Grilling → Spec → Tickets → Implement。
2. **延迟接口设计（`Do NOT propose interfaces yet`）**：在还没对齐“到底合并哪几个模块、接缝切在哪、哪些旧 Bug 顺手修”之前就看具体函数签名，只会过早陷入局部细节。
3. **没有好 `GLOSSARY.md`，架构扫描会退化成机械重命名**：正如官方文档所强调，如果老仓库缺乏共享领域语言，直接扫容易在原地兜圈子，应先用 `/grill-with-docs` 建起术语表再体检。
4. **把 `/improve-codebase-architecture` 当成“大功能动工前的预热器”**：比漫无目的全仓扫描更高效的用法，是把即将开干的 Spec 喂给它，问一句 *"How can we make this change easy?"*（践行 Prefactoring）。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **大功能开工前体检（最高 ROI）**：
  ```text
  /improve-codebase-architecture
  我们接下来要实现 <Spec 路径或 Issue 号>。请围绕这次变更会触及的热点模块扫描加深机会，回答：怎么先重构能让这个功能变得极好实现？先出 HTML 报告，不要改代码。
  ```
- [ ] **定向扫描痛点文件（如本课练习）**：
  ```text
  /improve-codebase-architecture
  我觉得 <目标文件路径> 已经开始失控，是很好的模块加深候选。请围绕它及其调用方做深度扫描并生成 HTML 报告，暂不改代码。
  ```
- [ ] **离线/内网环境或防止模型跳过报告乱提问的防坑补丁**：
  ```text
  /improve-codebase-architecture
  不要跳过报告直接开始追问（don't grill me, just show the report）。另外请使用内联 CSS 和纯手工 SVG 图，不要依赖外部 Tailwind/Mermaid CDN。
  ```

---

## 🔍 批判性思考 & 时效性提醒

- **适用边界与过度工程化警示**：
  - **绝不要把报告里的 4–12 个候选塞进同一个会话全部做完**：官方明确警告，单次会话只应挑 **1 个核心候选**（或强耦合的一组候选）推进到 `/to-spec`，其余候选若真有价值应先记成独立 Issue，否则报告 + Grilling + 术语修订 + 实现很快就会把上下文顶入 Dumb Zone。
  - **警惕“为了加深而加深”的报告偏差**：既然 Skill 的 KPI 是产出候选卡片，它几乎总会给你凑出几个建议。高频 Agent 工程师必须养成习惯——先看徽章，如果满屏 `Speculative`，直接关掉浏览器去写业务功能，不要被 AI 制造出“架构焦虑”。
- **对超大型遗留仓库的现实限制**：
  - 官方文档非常诚实地记录了社区反馈：在一个 8 年历史、完全失控的庞大遗留仓上，单靠这个 Skill 模型可能会陷入原地打转。面对巨型老仓，更务实的做法是**先用 `git log` 或人工指定一个窄子系统**，配合 `GLOSSARY.md` 小步迭代，切忌无约束全仓盲扫。
- **时效性与生态演进**：
  - `HTML-REPORT.md` 依赖外部 CDN（`cdn.tailwindcss.com`、`cdn.jsdelivr.net`）在严格企业安全策略或远程无外网沙箱下容易渲染裸 HTML；如果团队长期复用此 Skill，建议在本地拷贝中直接把模板改成**零外部依赖的内联样式 + SVG**，或者配成本地静态资源，彻底消除白板风险。
  - 该 Skill 不自带具体语言的目录约定（例如 TypeScript 怎么组织 `index.server.ts` / `lib/` / `tests/` 与边界检查），因此必须与 [054](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) 建立的 `app/modules/` 规范和 `dependency-cruiser` 配合使用，否则“发现深模块”与“守住深模块”会断层。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/improve-codebase-architecture/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md)
- [mattpocock/skills — `skills/engineering/improve-codebase-architecture/HTML-REPORT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/HTML-REPORT.md)
- [mattpocock/skills — `docs/engineering/improve-codebase-architecture.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/improve-codebase-architecture.md)
- [mattpocock/skills — `skills/engineering/codebase-design/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)
- 上一课：[054 - Enforcing Module Boundaries Solution（强制模块边界实战解答）](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md)
- 下一课：[056 - The improve-codebase-architecture Skill Solution（代码库架构改进技能实战解答）](./056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md)
