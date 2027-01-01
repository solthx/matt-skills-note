# 051 - Making Legacy Code Testable（让遗留代码可测试）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `051 Making Legacy Code Testable.mp4` |
| **视频时长** | `02:34` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/codebase-design`（`.agents/skills/codebase-design/SKILL.md`） |
| **前置 / 关联课次** | 上一课：[050 Seams & Adapters](./050-seams-and-adapters-接缝与适配器.md) ｜ 下一课：[052 Making Legacy Code Testable Solution](./052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md) |
| **一句话结论（TL;DR）** | 2 分半钟的遗留代码重构破题与练习布置：拆解 ~2,000 行无测试的 `instructor.analytics.tsx`（含 ~291 行内联 loader）不可测的四大病因（全局 `db`、逻辑全内联、请求强耦合签名、6 处 `new Date` 时钟读取），并给出接手“Vibe-coded 遗留代码库”的标准第一动作——用 `/codebase-design` 抽离深模块、切入 `db` 与 `now` 接缝并补齐测试；完整实操演示见 `052`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节典型的 **Problem / 练习布置短片**（全长仅 `02:34`）：没有运行 Agent、没有真实代码 diff 或人机交互纠偏，核心内容是带你看一眼 Cadence 里典型的“Vibe-coded 巨石路由文件”为什么无法测试，然后布置 `/codebase-design` 动手重构任务。
- 对日常高频使用 Coding Agent 的工程师而言，读完下方「无损精华总结」即可 **100% 吸收全部信息**，直接跳到 [052 实战解答](./052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md) 看真正高密度的接口设计取舍与变异测试演示。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:25` | 诊断 `app/routes/instructor.analytics.tsx` 的 ~291 行 loader 为什么测不了 | **可跳过**：四大病因（全局 `db`、逻辑全内联、请求耦合、`new Date` 隐式时钟）本文已逐行还原 |
| `01:25–02:34` | 口述目标函数伪代码草图 + 布置 `/codebase-design` 重构与写测试练习 | **可跳过**：草图与核心练习要求见下节，实际更优的接口方案在 `052` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走与直接看原片等价的全部信息量。

- **背景与要解决的问题**：接续上一课（`050`）学完 `codebase-design` 全部词汇（**Module / Interface / Depth / Seam / Adapter / Leverage / Locality**），本课把仓库重置到 `"untestable date dependency"` 练习起点，首次要求**真正修改代码库并补充测试**——目标对象是 Cadence 里一个长达 **~2,000 行、零测试覆盖** 的讲师数据分析路由 `app/routes/instructor.analytics.tsx`。
- **核心观点与判断法则**：
  1. **巨石路由不可测的四大病因**：
     - **直调全局 `db`**：如第 `850` 行（`courseOptions`）、`875–888` 行（`staffReply`）、`903–912` 行（`questionRow`）直接依赖模块级全局数据库单例，测试无法注入内存数据库。
     - **所有逻辑全内联**：`loader` 横跨第 `835–1126` 行（约 291 行），把鉴权（`requireInstructorOrAdmin(request)`）、URL 参数解析（`parseAnalyticsRange`、`tab`、`parseId`）、越权拦截（非管理员强制锁定自身 `userId`、校验 `selectedCourseId` 归属）、SQL 查询与聚合全塞在一处。
     - **签名被 HTTP 请求锁死**：`loader({ request, url }: Route.LoaderArgs)` 只有 `request` 和 `url`，根本没有可替换依赖的参数接缝（Seam）。
     - **隐式时钟耦合**：全文件搜索 `new Date` 命中 **6 处**（含 `calendarDay(new Date())` 等），时间窗口、图表桶和退款风险敞口（`RefundExposure`）高度依赖系统当前时间，测试极难确定性断言。
  2. **破局架构——薄路由壳 + 深模块 + 双依赖接缝**：把 `loader` 缩成极薄的请求适配层，业务逻辑与查询整体外包给独立深模块函数，显式切出两条核心 **Seam**：
     - **数据库接缝（`db`）**：测试传入内存数据库（in-memory test DB），生产传入真实数据库。
     - **时钟接缝（`Date` / `now`）**：测试传入固定日期，让所有时间窗口查询 100% 确定性。
  3. **接手 Vibe-coded 代码库的标准起手式**：Matt 明确指出，当你接手一个毫无测试、全靠 AI 堆出来的 “vibe-coded codebase”（本质就是 Michael Feathers 定义的 Legacy Code）时，**先识别待改热点 → 抽取深模块并插入依赖接缝 → 补齐行为测试兜底**，永远是降低后续改动风险的第一动作。
- **练习指令**：在 Claude Code 里调用 `/codebase-design`，检查 `app/routes/instructor.analytics.tsx`，用深模块与接缝原则重构其 `loader` 使其可测试，并真正落地代码与测试以拉升覆盖率。
- **最容易漏掉的隐形细节**：Matt 在 `01:34–01:48` 随口给的伪代码草图 `getInstructorAnalyticsData(db, instructorId, range, tab, selectedCourseId, isAdmin)` 只是未经深思的直觉版——到下一课 `052` 你会看到，把这几个“已解析参数”换成直接传原始 `URLSearchParams` 反而能把更多安全校验逻辑拉进可测边界、让模块变得更**深**！

---

## 🧠 核心脉络与深度拆解

### 1. 剖析遗留“巨石路由”：`instructor.analytics.tsx` 的四大不可测病因（`00:00–01:25`）

Matt 打开 `app/routes/instructor.analytics.tsx`（约 2,000 行，上方定义 `type RefundExposure` 等类型，中间 `835–1126` 行为 ~291 行的 `loader`，第 `1128` 行往下是 `function MoneyCard(...)` 等大量 UI 组件），一句话定性它的现状：***"not a lick of tests on it"***（连一丁点测试都没有）。

为什么很难给它直接补测试？四个结构性障碍层层叠加：
1. **全局数据库硬耦合（`00:38–00:41`）**：`loader` 内直接调用全局 `db.select(...)`（如查讲师名下课程列表 `courseOptions`、员工回复 `staffReply`、讨论问题数 `questionRow`），测试一旦跑起来就会打到真实/全局数据库。
2. **业务规则、鉴权、参数解析与 SQL 全堆在路由函数里（`00:41–00:53`）**：
   - 第 `836` 行做登录/角色校验 `await requireInstructorOrAdmin(request)`；
   - 紧接着解析搜索参数（`parseAnalyticsRange`、`tab`、`parseId` 提取 `instructor` 与 `course`）；
   - 再内联做数据权限隔离（非管理员强制钉死只能查自己的 `userId`、验证 `selectedCourseId` 确实属于 `courseOptions`）；
   - 最后执行一长串 SQL 聚合计算。
   - **后果**：哪怕你只想测“非管理员传别人的 `?instructor=99` 会不会越权”，也必须先伪造完整 HTTP `Request`、绕过 Session Cookie 鉴权、还要准备全局数据库。
3. **入口签名无接缝（`00:57–01:12`）**：React Router / Remix 的约定签名 `loader({ request, url }: Route.LoaderArgs)` 是框架写死的，天生没有传入 `db` 或 `now` 的口子。
4. **6 处隐式 `new Date` 依赖（`01:12–01:25`）**：在编辑器里全局搜索 `new Date`，文件内直接命中 6 处（含 `calendarDay(new Date())`）。只要代码内部偷读系统时钟，所有涉及「近 7 天 / 30 天」「图表时间桶」「退款窗口期内敞口」的断言要么随日期推移腐烂，要么被迫动用脆弱的全局 `vi.useFakeTimers()`。

### 2. 目标架构与接缝选位：薄壳路由 + 双接缝深模块（`01:25–02:13`）

根据 `050` 建立的 Michael Feathers 接缝模型，解法不是去给 291 行 `loader` 硬写脆弱的 mock 测试，而是**先切接缝、再写测试**：

```text
【Before：不可测巨石路由】
HTTP Request ──▶ instructor.analytics.tsx::loader (291行)
                    ├── 直接读全局 db (多处 SQL)
                    ├── 直接读系统时钟 new Date() (6处)
                    └── 混杂鉴权、参数解析、越权校验、聚合计算

【After：薄壳路由 + 深模块 + 显式接缝】
HTTP Request ──▶ instructor.analytics.tsx::loader (极薄壳，只做鉴权与依赖装配)
                    │  ◀── Seam: (db, ..., now)
                    ▼
                 独立深模块函数 (纯业务/聚合边界)
                    ├── Adapter 1 (生产): 真实 db + new Date()
                    └── Adapter 2 (测试): 内存测试库 + 固定日期常量
```

- **两条必须切出的接缝（Seams）**：
  1. **`db` 接缝**：把数据库实例作为参数注入，让测试直接传内存 SQLite（in-memory test DB）。
  2. **`Date` / `now` 接缝**：把当前时间作为参数注入，彻底消灭对系统时钟的隐式读取。

### 3. 接手 Vibe-Coded 代码库的标准操作循环（`02:13–02:34`）

与前面多节只读探索型练习不同，本课明确要求**动手改代码并提交测试**：
1. 在 Claude Code 中唤起 `/codebase-design`；
2. 审视 `app/routes/instructor.analytics.tsx`，先对齐深模块接口与接缝设计；
3. 抽离模块、收缩 `loader`，并编写高覆盖行为测试，让这个高风险区域从此拥有可靠的安全网。

Matt 特别强调：这套 **「找热点 → 抽深模块 + 切接缝 → 补测试」** 的三步法，正是他拿到任何一套 **“vibe-coded codebase”** 时的标准第一手牌——先为要改的区域建好安全网，再谈加新功能。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实代码现状与目标草图

**① 现状：`app/routes/instructor.analytics.tsx`（第 `835–1126` 行，关键耦合点还原）**
```ts
// 第 826–833 行：领域返回类型混在路由文件里
type RefundExposure = ...

// 第 835–1126 行：~291 行全内联、零测试的巨石 loader
export async function loader({ request, url }: Route.LoaderArgs) {
  // 1. 耦合 HTTP request 鉴权
  const ... = await requireInstructorOrAdmin(request);

  // 2. 内联 URL 参数解析与权限校验（parseAnalyticsRange / tab / parseId）
  // 3. 直接调用全局 db 单例（多处散落）
  const courseOptions = db
    .select({ courseId: courses.id, title: courses.title })
    .from(courses)
    .where(ownedBy(instructorId))
    .orderBy(courses.title)
    .all();

  const staffReply = db.select({ one: sql`1` }).from(reply)...
  const questionRow = db.select({ inRange: ..., total: count(comments.id) }).from(comments)...

  // 4. 全文件 6 处隐式系统时钟读取，例如：
  //    calendarDay(new Date())
  ...
}
```

**② Matt 口述的粗略目标伪代码草图（`01:34–01:48`，尚未细审全部参数）**
```ts
// 仅作方向示意：把路由 loader 缩成薄壳，查询与业务外包给深模块
getInstructorAnalyticsData(db, instructorId, range, tab, selectedCourseId, isAdmin)
```
> **剧透对比（留到 `052` 验证）**：这个 6 参数口述草图其实把参数解析和“非管理员越权拦截”留在了外层 `loader` 里；下一课 Claude Code 在 `/codebase-design` 词汇引导下，主动提出了更精炼的 4 参数方案 `getInstructorAnalytics(db, viewer, params: URLSearchParams, now: Date)`，一口气把安全校验也吸进深模块里！

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版 `skills/engineering/codebase-design/SKILL.md`、`DEEPENING.md` 与 `docs/engineering/codebase-design.md`：

- **高度一致的核心设计**：
  - `SKILL.md` 中的 **Designing for testability** 三大法则与本课诊断一一对应：
    1. **Accept dependencies, don't create them** → 本课把全局 `db` 与内部 `new Date()` 改为参数注入；
    2. **Return results, don't produce side effects** → 聚合计算返回纯数据结构，与 HTTP 响应解耦；
    3. **Small surface area** → 合并为极少入口函数，减少测试搭建成本。
  - `DEEPENING.md` 把依赖分为 4 类（In-process / Local-substitutable / Remote but owned / True external）：本课的数据库属于第 2 类 **Local-substitutable**（本地内存 SQLite 即可真实替代，无需画蛇添足造 Mock/Repository），而当前时间 `now: Date` 属于第 1 类 **In-process** 值参数。
- **官方最新文档补充的重大踩坑警告（[Issue #449](https://github.com/mattpocock/skills/issues/449)）**：
  - 官方 `docs/engineering/codebase-design.md` 明确提醒：**`codebase-design` 是一份纯词汇参考（Reference），不是流程驱动型 Skill（Process）**——它没有任何检查点（checkpoint）或停止规则（stopping rule）。
  - 如果你像本课画面最后那样只敲 `/codebase-design` 然后笼统地说“帮我重构这个文件”，Agent 可能会擅自启动内部子文档 `DESIGN-IT-TWICE.md` 的多子 Agent 流程，在没问你任何问题的情况下烧掉 100k tokens 把无关代码大改一通。
  - **实战对策**：调用 `/codebase-design` 时，**务必显式加上停止门禁**（如 `052` Matt 实际写的 *"Run the design of the interface by me before you continue."*），或将其交给带流程护栏的驱动 Skill（`/grill-with-docs`、`/improve-codebase-architecture`、`/tdd`）内部调用。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Vibe-Coded Codebase = Legacy Code** | 缺乏测试与清晰接缝、由 AI 快速堆砌而成的存量代码；在工程治理上等价于 Michael Feathers 定义的“无测试遗留代码”，改造第一步永远是切接缝补测试。 | 直接在无测试代码上继续叠功能 |
| **Dependency Seam（依赖接缝）** | 将模块原本直接读取的全局单例或隐式环境依赖（如全局 `db`）改为显式参数注入的切口，使生产与测试可无痛切换不同 Adapter。 | 全局 `vi.mock` 硬劫持 |
| **Clock Seam（时钟接缝）** | 将函数内部对 `new Date()` / `Date.now()` 的隐式读取提升为显式 `now: Date` 参数，使时间窗口与聚合逻辑变为纯确定性函数，免去脆弱的全局假时钟。 | 滥用 `vi.useFakeTimers()` |
| **Local-Substitutable Dependency（本地可替代依赖）** | `codebase-design/DEEPENING.md` 四类依赖之一：具备真实本地替身（如内存 SQLite、PGLite、内存文件系统）的依赖；测试时直接注入真实替身，无需额外抽象出单实现 Repository 端口。 | 为单实现数据库硬写 Mock Repository |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **不要直接给“难测的代码”写扭曲的测试，要先改造代码让它自然可测**：如果一个测试需要伪造 HTTP `Request`、Patch 全局 `db`、再 `vi.useFakeTimers()`，问题不在测试工具，而在被测模块缺少接缝。
2. **四步速诊任何不可测模块**：查是否读全局状态（`db`/env/singleton）、查是否读隐式时钟/随机数（`new Date`/`Date.now`/`Math.random`）、查是否把框架输入（`request`）与业务规则搅在一起、查导出面是否过碎或全内联。
3. **接手 Vibe-coded 项目的最高 ROI 首步**：别急着全库大重写，盯住你**当下要改且零测试**的核心热点路由，抽深模块 + 切双接缝 + 补行为测试，先锁住安全网。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 在改动任何零测试遗留路由/控制器前，先用编辑器搜索该文件内的 `db.`、`new Date`、`Date.now`、`fetch(`、`process.env`，列出所有隐式依赖。
- [ ] 规划一条薄壳路由 + 深模块的重构方案，确认哪些依赖用本地替身直传（`db`），哪些用纯值注入（`now: Date`）。
- [ ] 调用 `/codebase-design` 时，**务必附带先评审接口再改代码的门禁指令**（规避 Issue #449）：

```text
/codebase-design In <path/to/route-or-legacy-file>, the <loader/handler> is hard to test because business logic, auth/param parsing, global db calls, and implicit Date reads are all inlined.
I want to extract a deep module with clean seams (e.g. db and clock) so we can thoroughly test it.
Do NOT edit any files yet—first inspect the code, identify all blockers, and run the proposed interface design and trade-offs by me before you continue.
```

---

## 🔍 批判性思考 & 时效性提醒

- **为什么不直接用 `vi.mock("~/db")` + `vi.useFakeTimers()` 省掉重构？**
  虽然现代测试框架靠模块劫持和假时钟也能“勉强跑通”不改代码的测试，但这种测试死死绑在导入路径与内部实现上——既无法提供清晰的可复用业务边界，又极易在轻微重构或并发测试时变红（flaky）。切出显式 `(db, ..., now)` 接缝的本质不是为了“讨好测试框架”，而是把隐蔽的全局耦合显性化，让人类与后续 Coding Agent 一眼看懂模块到底依赖什么。
- **适用边界 / 过度工程化警示**：
  如果一个路由 `loader` 只有 10–15 行简单 CRUD 查询，强行抽离出独立深模块文件只会制造无意义的“浅模块透传层”（过不了 `codebase-design` 的 Deletion Test）。只有像 `instructor.analytics.tsx` 这样聚合复杂、含权限隔离与时间窗口计算、或即将高频迭代的核心路由，才值得专门拆深模块补接缝。
- **时效性与生态演进**：
  正如官方文档 Issue #449 所示，随着模型自主性越来越强（如 Opus 5.5 搭配 `auto mode on`），向纯词汇参考型 Skill（`/codebase-design`）抛出开放式任务时，“不设停顿点直接开干甚至自启并行子 Agent”的风险比早期模型更高。养成在参考型 Skill Prompt 末尾加一句 **“先过接口设计，我点头再动工”** 的肌肉记忆，能省下大量返工与 Token 消耗。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/codebase-design/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)
- [mattpocock/skills — `skills/engineering/codebase-design/DEEPENING.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/DEEPENING.md)
- [mattpocock/skills — `docs/engineering/codebase-design.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/codebase-design.md)
- 上一课：[050 - Seams & Adapters（接缝与适配器）](./050-seams-and-adapters-接缝与适配器.md)
- 下一课：[052 - Making Legacy Code Testable Solution（让遗留代码可测试实战解答）](./052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md)
