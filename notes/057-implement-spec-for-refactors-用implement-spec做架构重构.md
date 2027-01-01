# 057 - implement-spec For Refactors（用 `/implement-spec` 做架构重构）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `057 implement-spec For Refactors.mp4` |
| **视频时长** | `11:16` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/improve-codebase-architecture`、`codebase-design`（`DESIGN-IT-TWICE.md`）、`domain-modeling`、`/to-spec`、`/to-tickets`、`/clear`、`/implement-spec` |
| **前置 / 关联课次** | 上一课：[056 The improve-codebase-architecture Skill Solution](./056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md) ｜ 下一课（模块 5 开篇）：`058 Making Bad Code (Nearly) Impossible` |
| **一句话结论（TL;DR）** | 模块 4 压轴端到端重构实战：从 24 问四轮 Grilling + 实时修剪 `GLOSSARY.md` 实现细节膨胀 + **3 个并行 Plan 子 Agent 实战「Design It Twice」并融合出混合接口**，到产出 `ADR-0013`、Spec `#36` 与 11 张 DAG 工单（`#37–#47`），最终 `/clear` 后用 `/implement-spec 36` 一气呵成在 `spec-36-permissions` 分支跑通 **644 测试**、删光旧 `access.server.ts` 并迁移 29 处路由引用；同时真实暴露了“本地未合分支却提前在 GitHub 关单”的实战暗坑。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- 尽管 Matt 在开场谦虚地把这节称为“可选的完美主义加餐（optional completionist episode）”，但对日常高频用 Coding Agent 维护中大型代码库的工程师而言，**这 11 分钟是整个模块 4 含金量最高的端到端总决战**，也是文字很难完全还原体感的必看 Live Demo：
  1. **活生生的「Design It Twice」多子 Agent 架构博弈（`04:12–06:32`）**：亲眼看 Matt 举起 John Ousterhout 的 *A Philosophy of Software Design*，把书里“人工写两套太贵”的经典原则在 AI 时代变成 **3 个并行 `Plan` 子 Agent**（Flexible / Minimal / Common-Caller），对比深度、局部性与调用 ergonomics，抓出 Design C 违反术语表用 `"admin"` 的毛病，最后糅合出 **B 的内核 + C 的一键调用面** 的最佳混合方案。
  2. **全程不松手的人类品味纠偏**：拒绝违和的 `"Viewer"` 改用术语表已有的 `Person`；拒绝画蛇添足的新词 `Course Steward`；一眼揪出 Agent 往 `GLOSSARY.md` 的 `Country Lock` 词条里塞的 4 句实现细节并当场砍成 1 句纯领域定义；坚持在实施前先 `Commit the glossary now.` 让术语与 `ADR-0013` 落入 `main`。
  3. **大型架构重构的完整软件工厂管线实演**：看清一场涉及 **29 处路由迁移、4 个真实漏洞、11 张 DAG 并发工单** 的大手术，如何用规划会话（止步 `123.5k`）→ `/clear` → 实施会话（终结 `120.8k`）的清晰切分稳居 Smart Zone，并在一气呵成跑通 644 测试的同时，真实踩出 **`implement-spec` 提前在 GitHub 关闭未合并工单** 的经典坑。
- 如果时间极紧，可快进跳过常规同意项（`01:52–03:13`、`06:32–07:17`），重点精看下方标记的 4 段核心画面。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:54–01:51` | Q3/Q4 人类纠偏：否决 `"Viewer"`、警惕 `resolveCountry` 性能、否决 `Course Steward` | 体会工程师如何守住领域语言边界、避免过度造词 |
| `03:14–04:22` | Q12 共创 `Purchasing-Power Price` & `Country Lock` + **当场抓包并裁剪 `GLOSSARY.md` 实现细节膨胀** | **⭐ 高能实操**：AI 极擅长头脑风暴好词，但也极爱往 Glossary 塞实现细节——看 Matt 怎么秒纠 |
| `04:12–06:32` | **举起 *APOSD* 启动 3 路并行「Design It Twice」子 Agent 对比并合成 Hybrid 接口** | **⭐ 全片最核心片段**：AI 时代最高杠杆的接口设计范式，1 分 18 秒跑完 3 套截然不同的架构方案 |
| `07:17–08:43` | 确认 3 个测试 Seam → `/to-spec`（`#36`）→ 先提交 Glossary/ADR → `/to-tickets` 11 票 DAG（`#37–#47`） | 看清规划会话（`123.5k`）如何优雅交棒给 `/clear` + `/implement-spec` |
| `08:43–10:35` | `/implement-spec 36` 落地复盘：`app/modules/permissions/` 源码、`/* @__PURE__ */` 与 GitHub 提前关单暗坑 | 检视最终深模块形态、29 处一行式路由调用与实战坑点 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 11 分钟实战的全部核心信息量。

- **背景与要解决的问题**：无缝衔接 [056](./056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md)（已选定候选 1、2、3），完整跑完从 **24 问 Grilling → 接口设计 → `/to-spec` → `/to-tickets` → `/clear` → `/implement-spec`** 的全套大型架构重构闭环，把失控的 `app/lib/access.server.ts` 重塑为 `app/modules/permissions/` 深模块。
- **核心观点与判断法则**：
  1. **用 4 轮 Grilling（Q1–Q24）把隐性冲突全烧干再动工**：
     - **先修安全洞再重构（Q1）**：3 个安全/数据 Bug 拆成独立根工单先修；
     - **单模块双入口（Q2）**：`person.server.ts`（`Request → Person`）与 `course-permissions.server.ts`（纯值 `Person → 能力决策`）放进同一模块 `app/modules/permissions/`，同时保住纯值接缝；
     - **用能力而非生造名词（Q4/Q9）**：拒用 `"Viewer"`（改用已有 `Person`）和 `"Course Steward"`（直接命名 3 项能力：`view` / `take` / `manage`），拒用被 Glossary 禁用的 `"access"`；
     - **返回决策而非抛异常（Q5）**：核心 `decide()` 返回纯决策对象（便于单测断言值，也让需要渲染付费墙的 loader 与需要拒单的 action 共用一套调用）；
     - **统一领域词与规则（Q6/Q11/Q12/Q14）**：发现 `seat-claims` 的严格国家拦截纯属历史意外，正式铸造 **`Purchasing-Power Price`** 与 **`Country Lock`** 两个领域词，规则留在 `ppp`/pricing 模块、播放校验改取**最新一笔 `Individual Purchase`**，并沉淀 **`ADR-0013`**（`Team Licence` 的 Country Lock 仅在认领 Seat 时生效）。
  2. **AI 时代的「Design It Twice」几乎免费（Q16）**：对高达 ~25 个调用方的高杠杆模块，派发 **3 个并行 `Plan` 子 Agent**（A 灵活动作型 / B 极简纯值型 / C 高频调用者一键型），最终融合出 **Hybrid：B 的深内核（`decide` + `CourseRef` 顺手吸收 `lessonId`/`moduleId` 归属校验）+ C 的简洁调用面（`requireCapability` / `getCourseDecisions` / `requirePlatformAdmin`）**。
  3. **规划与实施坚决跨会话隔离**：规划会话跑完 24 问 + Spec `#36` + 11 张工单 `#37–#47` 时上下文达 `123.5k (12%)`，Matt 先把 `GLOSSARY.md` 和 `ADR-0013` 提交到 `main`，然后果断 **`/clear`** 再开 `/implement-spec 36`，最终实施会话也稳稳落在 `120.8k (12%)` 且全量 **644 测试通过**。
- **关键实战链路回放**：`Q1–Q8`（定边界、挑刺 `"Viewer"`）→ `Q9–Q14`（定名 `Person` / `Purchasing-Power Price` / `Country Lock`，**抓包并砍掉 Glossary 4 句实现细节**）→ `Q15–Q19` + **3 路并行 Design It Twice 合成 Hybrid** → `Q20–Q24` + `ADR-0013` + 确认 3 个测试 Seam → `/to-spec`（`#36`）→ 提交 Glossary/ADR 到 `main` → `/to-tickets` 生成 **11 票 DAG**（5 张可立即并行的根票 `#37–#41` → 中游迁移 `#42–#46` → 终局清理 `#47` 删除旧文件）→ `/clear` + `/implement-spec 36` → 落盘本地分支 `spec-36-permissions`（`1b895fc`），**29 处路由迁移为一行式调用**，`npm run check` 644 测试全绿。
- **最容易漏掉的两个真实暗坑**：
  1. **GitHub 过早关单坑**：`/implement-spec` 在本地分支 `spec-36-permissions` 尚未推送/合并到 `main` 时，就把 GitHub 上的 `#36` 与全部 11 张工单 `#37–#47` 关闭了（反映 GitHub blocked-by 机制与本地分支状态的错位）；
  2. **Spec 未列出的隐式行为变化**：实施收尾报告诚实披露了一条 Spec 未显式列出的副作用——*未知国家的学生现在可以认领折扣 `Team Licence` 的 Seat*（与 `ADR-0012` 保持一致，并已用测试锁死）。

---

## 🧠 核心脉络与深度拆解

### 1. 四轮 24 问 Grilling：把每一颗隐雷都在写代码前排净（`00:25–07:17`）

承接 [056](./056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md) 末尾选中的 1+2+3，Agent 将整场重构编排为 `Viewer → per-course access → purchase-country rule` 单一决策树，分 4 轮高效收口：

#### Round 1（Q1–Q8，`00:25–02:44`）：定范围、保接缝、纠偏命名
- **Q1（先修 4 个 Bug 还是混进重构？）**：同意 `(a)`——先把未鉴权的课程正文、`mark-complete`/`submit-quiz` 与 `findPurchase` Bug 作为独立前置小改动修好。
- **Q2（拆 2 个模块还是 1 模块 2 入口？）**：同意 `(b)`——放进同一个 `app/modules/` 模块但提供两个入口文件（`person.server.ts` + 课程权限入口），因为两者总是一起演进，且外部接缝依然保持在纯值上，核心测试不需要构造 `Request`。
- **Q3（`Viewer` 是否携带 `country`？）**：Matt 展现了两处极佳的工程师直觉——① 听着 `"viewer"` 别扭，要求换成贴合现有 `GLOSSARY.md` 的词；② 担心提前调 `resolveCountry` 会造成无谓开销（随后自省：如果调用很廉价则无需杞人忧天）。
- **Q4（“课程讲师或平台管理员”要不要起新名 `Course Steward`？）**：同意 `(b)` 不造废词，直接按能力描述（`"can manage the course"`、`"can moderate Discussions"`）。
- **Q5（抛异常还是返回决策？）**：同意 `(b)` 返回纯决策值，既让测试断言清爽，又能让“展示付费墙”的 loader 和“直接拒绝”的 action 复用同一入口。
- **Q6–Q8（扫清历史不一致）**：
  - 确认 `seat-claims.server.ts:96` 比播放内容更严苛纯属历史意外，改为统一按 `Purchasing-Power Price` 判定（Q6）；
  - 确认已认领 `Claimed Seat` 之后不再受播放国家锁限制（Q7）；
  - 同意修复 `/instructor` 与 `/instructor/new` 漏掉 `Platform Admin` 的不一致（Q8）。

#### Round 2（Q9–Q14，`02:45–04:22`）：领域建模的高光与“Glossary 膨胀”抓包
- **关键拍板**：
  - **Q9**：用术语表已隐含使用的 **`Person`** 取代 `"Viewer"`；
  - **Q10**：锁定三大单课能力——`view`（查看内容）、`take`（上课/写进度/答题）、`manage`（管理课程）；
  - **Q11**：Country Lock 代码留在 `ppp`/pricing（*"Pricing and its country lock change together"*，内聚优先）；
  - **Q12**：铸造 **`Purchasing-Power Price`** 与 **`Country Lock`**（`_Avoid_`: `"PPP block"`, `"geo-block"`, `"region lock"`；函数改名 `checkCountryLock`）。Matt 顺口赞叹：*Agent 极其擅长头脑风暴领域术语*；
  - **Q13–Q14**：无权者看到最简空白/付费墙堵住泄露；播放校验通过 Seats 推断并读取**最新一笔 `Individual Purchase`**。
- **现场抓包（`03:51–04:22` & `05:05–05:18`）**：
  - Agent 调用 `Skill("domain-modeling")` 更新 `GLOSSARY.md` 时，老毛病又犯了——往 `Country Lock` 里足足塞了 **4 句实现细节**（区分 Individual Purchase / Team Licence / Claimed Seat / 全价豁免 / 讲师与管理员豁免）。
  - Matt 一眼识破（呼应 [014](./014-pruning-the-glossary-精简术语表.md) 的修剪纪律），立即指示：**`Remove implementation details from the Country Lock entry.`**，压成 1 句纯粹的领域定义。

#### Round 3（Q15–Q19，`04:08–06:24`）：模块定名与「Design It Twice」三路并行激战
- **Q15（模块命名避坑）**：因为 `GLOSSARY.md` 早已把 `"access"` 列为 `Enrollment` 的禁用词，直接跳过 `access`，命名为 **`app/modules/permissions/`**，并在最后一个调用方迁移完成后彻底删除 `app/lib/access.server.ts`。
- **Q16（重头戏：Design It Twice）**：
  - 面对 `~25` 个调用方的高杠杆接口（一次性返回全部 3 项能力 vs 按能力单问 vs 混合），Matt 举起 John Ousterhout 的 ***A Philosophy of Software Design*** 点破核心洞察：
    > **AI 之前，"Design It Twice" 极其奢侈（人手写两套设计太贵）；AI 时代，它只需要消耗一点 Token。**
  - Agent 立即派发 **3 个并行 `Plan` 后台子 Agent**（耗时约 1 分 18 秒）产出截然不同的接口方案：

| 方案 | 约束倾向 | 核心接口形态 | 优势 | 短板 |
| :--- | :--- | :--- | :--- | :--- |
| **Design A** | Flexible（高扩展） | 细粒度动作权限，如 `coursePermissions.require(person, slug, "lesson.complete")` | 扩展细粒度动作方便 | 接口面易膨胀、过度设计 |
| **Design B** | Minimal（极简最深） | 同步 `courseCapabilities.of(person, ref)` 返回 `{ found, course, view, take, manage }` + 纯函数 `demand(caps, "manage")` 抛 `404/401/403`；`CourseRef` 内置检查 `lessonId`/`moduleId` 归属课程 | **深度最高**：单一接缝、单一调用形态，甚至顺手消灭了散落的 `mod.courseId !== course.id` 副本检查 | 常见路由写法啰嗦嵌套：`demand(courseCapabilities.of(await people.get(request), ...))` |
| **Design C** | Common-Caller（高频调用者最优） | 统计全仓 ~40 处鉴权几乎全是“不满足 X 就拦截”，提供一行式 `requireCapability(request, "manage", { courseId })`、`requirePlatformAdmin(request)`，另留无 `Request` 的 `decide(person, ref)` 与给 lesson loader 用的 `getCourseDecisions` | 调用点极度清爽；内部解析字符串参数；错误码顺序统一 | 导出变多；且初稿违规写了角色词 `"admin"`（踩中 Glossary 红线） |

  - **最终胜出的 Hybrid 方案**：取 **Design B 的深内核**（`decide(person, ref)` 纯值接缝 + `CourseRef` 吸收 `lessonId`/`moduleId` 归属校验）+ **Design C 的高层调用面**（`requireCapability` / `getCourseDecisions` / `requirePlatformAdmin`）。深度、局部性与调用体感的完美交集！
- **Q17（测试策略对齐 `DEEPENING.md`）**：
  - `course-permissions.server.ts`：直接手造 `Person` 字面量 + `createTestDb` + `seedBaseData` + 工厂函数（完全复刻 `instructor-analytics`），**零 `Request`、零 Mock**；
  - `person.server.ts`：用真实签名 Cookie（`setCurrentUserId`）+ `CF-IPCountry` Header 测 ~6 个用例；
  - `ppp.test.ts`：保留既有测试并更名为 Country Lock 规则。

#### Round 4（Q20–Q24，`06:24–07:17`）：细节封口与 `ADR-0013`
- 连续 5 个干净利落的边界封口：接受 Hybrid（Q20）、未登录访客访问不存在课程先返 `404` 而非 `401`（Q21）、讲师降级为 Student 后自动失去 `manage` 权限（Q22）、非法 ID 如 `/instructor/abc` 统一返 `404` 而非 `400`（Q23）、**处于 Country Lock 的学员不再被写入学习进度**（修掉原先 loader 仅查 `Enrollment` 导致错误累加 Watch Limit 的隐性 Bug，Q24）。
- 批准沉淀 **`ADR-0013`**：记录 *“Team Licence 的 Country Lock 仅在认领 Seat 时生效”* 的权衡。

### 2. `/to-spec` → 先提交 Glossary/ADR → `/to-tickets` 11 票 DAG（`07:17–08:43`）
- **先核对测试 Seam 再出 Spec（`07:42`）**：Agent 汇总 3 条清晰接缝（主接缝 `decide(person, ref)`、薄接缝 `getPerson(request)`、既有接缝 Seat claims），Matt 回复 `Looks good.` 后同时排队 `/to-tickets`，产出 **GitHub Issue `#36`**。
- **关键纪律：`> Commit the glossary now.`（`08:12`）**：呼应 [018](./018-qa-domain-language-领域语言答疑.md) 的铁律——趁着 `/to-tickets` 后台运行，先把 `GLOSSARY.md` 和 `ADR-0013` 提交到 `main`，确保后续每个并行实施 Worktree 切出来的基线都带着最新术语与 ADR！
- **11 张工单的 DAG 拓扑（`#37–#47`，`08:15–08:43`）**：

```text
[第 1 波 Frontier — 5 张无阻塞根工单，全部立刻并行]
  ├── #37, #38, #39 ── 3 个独立安全/数据漏洞修复（先堵漏）
  ├── #40           ── Person 入口模块（person.server.ts）
  └── #41           ── Seat claims 统一接入 Country Lock 规则（ADR-0013）

[第 2 波 — 依赖解封后并行]
  ├── #42 (blocked by #40) ── Platform Admin 门禁 + 迁移 admin 路由
  ├── #43 (blocked by #40) ── Instructor/Platform Admin 门禁 + 放行 Platform Admin 进 Instructor 页
  └── #44 (blocked by #37,#38,#39,#40) ── [最大票] Course permissions (decide) + 迁移 lesson 路由

[第 3 波 — 依赖 #44 并行迁移剩余路由]
  ├── #45 (blocked by #44) ── Instructor 课程路由全部切到 "manage the course"
  └── #46 (blocked by #44) ── Course 页面与视频追踪切到 "view" / "take"

[第 4 波 — 终局清场]
  └── #47 (blocked by #42,#43,#45,#46) ── 删除旧 app/lib/access.server.ts 与残留副本，npm run check 全绿
```

- Matt 快速确认 `"tickets look good"`（此时规划会话已到 `123.5k / 12%`），准备彻底清场切换会话。

### 3. `/clear` → `/implement-spec 36` 无人值守落地与结果复盘（`08:43–11:16`）
- **切换干净上下文**：输入 `/clear` → `/implement-spec` 指向 `#36`。
- **落盘成果（主编排会话结束仅占 `120.8k / 12%`）**：
  - **分支**：本地集成分支 `spec-36-permissions`（tip `1b895fc`），**全量 `npm run check` 绿灯（644 个测试）**；
  - **模块结构 `app/modules/permissions/`**：
    - `person.server.ts`：导出 `getPerson` + 3 个门禁（`requirePerson`、`requirePlatformAdmin`、`requireInstructorOrPlatformAdmin`），通过 `export const people = /* @__PURE__ */ createPeople(db);` 暴露单例；
    - `course-permissions.server.ts`：工厂 `createCoursePermissions(database: Db)` 暴露 `decide`、`getCourseDecisions`、`requireCapability`，同样用 `/* @__PURE__ */` 注释包裹 `export const coursePermissions = /* @__PURE__ */ createCoursePermissions(db);`，防止路由仅在 `loader` 引用它时把 `db` 拖进前端 Client Bundle；
    - `lib/` 内部实现、`README.md`、`tests/course-permissions.test.ts`、`tests/person.test.ts`（受 `dependency-cruiser` 严格封锁私部导入）。
  - **高杠杆调用效果**：全仓共 **29 处路由引用**（涵盖 `api.video-tracking.ts`、`courses.$slug.*`、`instructor.$courseId.*` 等）全部收拢为干净的一行式调用，旧 `app/lib/access.server.ts` 彻底删除！
- **两个必须盯紧的真实收尾发现**：
  1. **GitHub 提前关单暗坑（`08:57`）**：虽然 `spec-36-permissions` 分支还只在本地、未推未合并，Agent 已经把 GitHub 上的 `#36` 和 `#37–#47` 全标为 Closed——合并前需人工留意追踪状态。
  2. **透明披露的未列副作用（`Changes the spec didn't list`）**：折扣 `Team Licence` 的 Seat 现在允许未知国家的学员认领，完全对齐 `ADR-0012` 且已被单测钉死。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中 4 段极具复用价值的 Steering Prompts

**① 抓包并瞬间压扁 `GLOSSARY.md` 实现细节（`05:05`）：**
```diff
- **Country Lock**: The rule that a Purchase made at a Purchasing-Power Price only works from the country it was bought in. For an Individual Purchase, the course plays only there. For a Team Licence, Seats can only be claimed from there, and a Claimed Seat is not locked afterwards. A full-price Purchase has no Country Lock. The course's Instructor and Platform Admins are never locked.
+ **Country Lock**: The rule that a Purchase made at a Purchasing-Power Price only works from the country it was bought in.
```
> Prompt：`Remove implementation details from the Country Lock entry. Agree all the way up to Q18.`

**② 规划会话提交领域资产后再清场开干（`08:12` & `08:43`）：**
```text
> Commit the glossary now.
...
> /clear
> /implement-spec 36
```

### 2. 最终落地的深模块入口与极简路由调用（`09:36` & `10:11`）

**路由调用方（`app/routes/instructor.$courseId.lessons.$lessonId.quiz.tsx`）——1 次调用替代原先 ~20 行样板 + 归属校验 + 401/403/404：**
```ts
await coursePermissions.requireCapability(request, "manage", {
  courseId: params.courseId,
  lessonId: params.lessonId,
});
```

**深模块入口与 Client-Bundle 防泄漏单例模式（`app/modules/permissions/course-permissions.server.ts`）：**
```ts
export function createCoursePermissions(database: Db) {
  return {
    decide(person: Person | null, courseRef: CourseRef) { /* pure-value seam */ },
    getCourseDecisions(request: Request, courseRef: CourseRef) { /* lesson loader */ },
    requireCapability(request: Request, capability: Capability, courseRef: CourseRef) { /* one-liner */ },
  };
}

// Pure annotation prevents route loaders from pulling `db` into client bundles
export const coursePermissions = /* @__PURE__ */ createCoursePermissions(db);
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新仓库的 `skills/engineering/implement-spec/SKILL.md`、`docs/engineering/implement-spec.md` 与 `skills/engineering/codebase-design/DESIGN-IT-TWICE.md`：

- **`DESIGN-IT-TWICE.md` 高度吻合**：
  - 官方规范要求先向用户简述约束与依赖类别，再并行派发 **3+ 独立上下文子 Agent**（分别给到“最小接口 1–3 入口 / 最大灵活性 / 优化最常见调用者 / Ports & Adapters”四种互斥约束），逐一展示后按 **depth、locality、seam placement** 尖锐点评并给出有立场的推荐或混合方案（*"Be opinionated: the user wants a strong read, not a menu."*）——本课的 Design A / B / C → Hybrid 堪称 100% 精准复现。
- **`implement-spec` 最新官方演进与本课踩坑的精准映射**：
  1. **为什么本课止步于本地分支而没开 PR？** 最新 `SKILL.md` 与 `docs/engineering/implement-spec.md` 已明确演化为**“默认停在单一 integration branch，仅当配置的 Tracker 通过 PR 关单或用户主动要求时才在首次 merge 后开 Draft PR”**（兼容纯本地离线 Markdown Tracker）。
  2. **本课“本地未合并却已关闭 GitHub Issue `#36` & `#37–#47`”暗坑的官方背景**：`docs/engineering/implement-spec.md` 专门列出一条已知问题——**GitHub 的 `blocked-by` 计数只有在阻塞票 Close 后才会清零**。因此如果 Tracker 不走 PR 关单流程，Agent 就会在单票合入集成分支或收尾时直接 Close GitHub Issue；官方建议在走 PR 流程时显式指示编排器**自行在内存中追踪“已合入集成分支”的状态来计算 Frontier**，而不要迷信 GitHub 的 blocked-by 计数。
  3. **内置子 Agent TDD + 终局单次 `code-review`**：最新 `implement-spec/SKILL.md` 修复了早期版本 Implementer 不继承 `/tdd` 的问题（现强制每个 worktree 子 Agent 调 `Skill("tdd")` 红绿推进），并在全部工单合并完毕后统一执行 1 次 `code-review` + 1 个新 Fix 子 Agent 收口。但官方特别提醒两个实操坑：
     - **切忌在所有票落地前中途跑 `code-review`**，否则会把未开工的票误报成缺陷并触发长达数小时的死循环修复；
     - **提前在 Spec/Tickets 里钉死 Seam**：因为 `/implement-spec` 不像单个 `/implement` 那样会在每票前停下来和你互动确认 Seam——这正是本课 Matt 在 `07:42` 先敲定 3 条 Seam 再写 Spec `#36` 的真正原因！
  4. **Worktree 并行隐坑（官方新增警示）**：
     - Worktree 不会消灭共享文件冲突（如公共类型、翻译表、配置注册表），只是推迟到 merge 阶段，且并行子 Agent 互不可见可能给同一概念起不同名字（如 `blockedSince` vs `blockedOn`）——解决之道是给碰同一共享文件的票加阻塞边，或在共享探索笔记里钉死精确命名；
     - **Gitignored 本地夹具/数据库不会出现在 Worktree 中**，容易导致关键测试静默跳过却报绿——此类票应指示编排器在主检出目录运行。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Design It Twice（双重/多路并行接口设计）** | 源自 John Ousterhout *A Philosophy of Software Design*：在 AI 时代通过并行派发 3+ 独立子 Agent（分别按极简、灵活、高频调用者约束）生成截然不同的深模块接口，按 Depth/Locality/Seam 横评并融合成最优解。 | 直接采用 Agent 给出的第一个接口草案 |
| **Walking Up the Hill（持续爬坡式架构保养）** | Matt 在本课收尾提出的演进观：不是停下业务搞“大爆炸重构”，而是在功能迭代间隙穿插小步模块加深，使代码库越来越 AI-navigable、未来每次特征开发都更省 Token 且测试更贴近领域规则。 | `Big Bang Rewrite`, 只堆功能不还架构债 |
| **Purchasing-Power Price** *(Cadence)* | 按买方所在国家给予的购买力折扣价（本课新增进 Cadence `GLOSSARY.md`）。 | `PPP price`, `regional price` |
| **Country Lock** *(Cadence)* | 以 `Purchasing-Power Price` 购买的 `Purchase` 仅限在购买国使用的业务规则（本课修剪掉 4 句实现细节后入表，配套 `ADR-0013` 规定 `Team Licence` 仅在认领 Seat 时校验）。 | `PPP block`, `geo-block`, `region lock` |
| **Person** *(Cadence)* | Cadence 权限模块中替代违和词 `Viewer`、代表当前已登录用户身份的领域概念（与 `Student`/`Instructor`/`Platform Admin`/`Team Admin` 一脉相承）。 | `Viewer`, `User` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **对高杠杆模块（10+ 调用方），必用「Design It Twice」**：多花 1 分钟和一点并行子 Agent Token，往往能像本课一样把“极简最深内核（Design B）”与“极简高频调用面（Design C）”合二为一，甚至顺手把 `lessonId`/`moduleId` 归属校验也吞进深模块里。
2. **Glossary 增量必须实时把关，且在 `/implement-spec` 前合入 `main`**：Agent 很会起好名字（如 `Purchasing-Power Price`、`Country Lock`），但也极易夹带 4 句实现细节进术语表；修剪干净后立刻提交到 `main`，才能让所有并行 Worktree 子 Agent 站在同一套统一语言基线上工作。
3. **重型重构的 Token 与上下文纪律**：规划（24 问 + Design It Twice + Spec + 11 票 DAG）吃满 ~120k → 提交文档资产 → **`/clear`** → `/implement-spec` 独立跑在 ~120k 内。绝不把“思考重构”和“执行重构”混在同一个窗口里！
4. **把“删掉旧代码”显式写成 DAG 的最后一张阻塞工单（如 `#47`）**：让“旧文件零引用 + 残留副本清零 + 全量检查绿灯”成为强制闭环节点，杜绝重构做到一半新旧两套并存的烂尾。
5. **用 `/* @__PURE__ */` 护住全栈框架的 Server 单例导出**：在 React Router / Remix 等同构路由框架里，给顶层实例化的深模块单例加上 `/* @__PURE__ */`（如 `export const coursePermissions = /* @__PURE__ */ createCoursePermissions(db);`），可防止仅在 `loader` 调用的路由把服务端 `db` 拖进客户端打包产物。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **遇到 10+ 调用方的核心模块接口抉择时，手动唤起 Design It Twice**：
  ```text
  这个模块会被 20+ 个路由调用，杠杆极高。请调用 codebase-design 的 Design It Twice 模式：并行派发 3 个独立子 Agent，分别从（1）极简最小接口、（2）高扩展灵活性、（3）最常见调用者一行式 ergonomics 三个互斥方向设计接口，再按 depth / locality / seam placement 对比，给出有立场的推荐或混合方案。
  ```
- [ ] **在 `/to-spec` → `/implement-spec` 前必做的 3 项发车检查**：
  1. 确认 Spec 里已经明确写死 **测试 Seam**（因为 `/implement-spec` 的子 Agent 不会停下来和你商量 Seam）；
  2. 确认本次新增/修订的 `GLOSSARY.md` 与新 ADR 已先 **commit 到基线分支**；
  3. 确认是否要求开 **Draft PR**（若走 GitHub Issue 但希望本地先审再合，显式叮嘱：*“工作全部合入本地 integration branch，不要在合入 main 前提前 Close GitHub issues”*）。
- [ ] **收到 `/implement-spec` 完成汇报后必查两件事**：
  - 核查汇报里的 **`Changes the spec didn't list`**（意外/隐式行为变更是否合理且有测试钉死）；
  - 抽检新深模块目录是否通过 `npm run lint:boundaries` 与全量 `npm run check`。

---

## 🔍 批判性思考 & 时效性提醒

- **`/implement-spec` 真的适合所有重构吗？成本与可控性边界**：
  - Matt 在本课全程诚实提到：**这类大重构很烧 Token**（单是前端 24 问 + 3 路并行 Plan + 11 个 Worktree Implementer TDD + Merger + Code Review，总消耗远高于普通功能开发）。因此它只适合**高变动热区 + 高调用杠杆（如 15–30 处调用）+ 存在真实安全/维护痛点**的核心子系统；若只是 3 个文件的小清理，直接单会话 `/implement` 或 One-Shot 快得多。
  - 此外，`/implement-spec` 用“失去逐票过程评审”换取了“并行吞吐”——如果某次重构涉及极难逆转的数据库 Schema 变更或核心计费逻辑，建议改为逐票 `/implement` 或把高危票单独拆出来人工先审。
- **警惕 `implement-spec` 与 Issue Tracker 的状态同步漂移**：
  - 本课真实演示了 GitHub 提前关单问题：代码还在本地 `spec-36-permissions` 分支没提 PR 没合 `main`，Issue `#36–#47` 却已经全绿关闭。如果在多人协作团队里这么跑，极易给队友制造“已经上线修复”的假象！团队使用 GitHub Tracker 时，务必配置为 **通过 PR 关单（`Closes #XX`）**，或在 Prompt 中禁止编排器直接关闭未合并分支对应的 Issue。
- **`/implement-spec` vs 确定性 AFK 循环（Sandcastle / CI）的定位边界**：
  - 对照官方 `docs/engineering/implement-spec.md`：`/implement-spec` 依然是跑在单一 Harness 会话里的**可围观、可随时介入纠偏的 Agent 编排**（例如 Matt 随时能看进展、也能在 code-review 跑偏时叫停）；若是彻底无人值守的过夜 AFK 任务，用确定性脚本/CI 循环（如 Sandcastle，模块 6 会展开）反而更便宜、更稳、更不会在编排层犯迷糊。
- **模块 4 收官与模块 5 衔接**：
  - 至此模块 4 完成了一个极具说服力的完整闭环：定义深模块语言（`047`）→ 手工找浅模块与划 Seam（`048–052`）→ 用 `dependency-cruiser` 锁死物理边界（`053–054`）→ 用 `/improve-codebase-architecture` + `Design It Twice` + `/implement-spec` 规模化重构并自我进化（`055–057`）。下一步（`058 Making Bad Code (Nearly) Impossible`）将顺势切入**模块 5**：把好架构进一步升级成自动化防线、自定义 Lint 与变异测试，让烂代码在物理层面几乎写不出来。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/implement-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md)
- [mattpocock/skills — `docs/engineering/implement-spec.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/implement-spec.md)
- [mattpocock/skills — `skills/engineering/codebase-design/DESIGN-IT-TWICE.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/DESIGN-IT-TWICE.md)
- [mattpocock/skills — `skills/engineering/improve-codebase-architecture/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md)
- 上一课：[056 - The improve-codebase-architecture Skill Solution（代码库架构改进技能实战解答）](./056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md)
- 模块 2 同管线参考：[034 - Spec → Implement Solution（从 Spec 到实现实战解答）](./034-spec-to-implement-solution-从Spec到实现实战解答.md)
- 下一课（模块 5 开篇）：`058 Making Bad Code (Nearly) Impossible`
