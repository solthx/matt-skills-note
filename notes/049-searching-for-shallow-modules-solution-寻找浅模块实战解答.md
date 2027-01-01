# 049 - Searching For Shallow Modules Solution（寻找浅模块实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `049 Searching For Shallow Modules Solution.mp4` |
| **视频时长** | `04:21` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/codebase-design`（`.agents/skills/codebase-design/SKILL.md`） |
| **前置 / 关联课次** | 上一课：[048 Searching For Shallow Modules（寻找浅模块练习）](./048-searching-for-shallow-modules-寻找浅模块练习.md) ｜ 下一课：[050 Seams & Adapters（接缝与适配器）](./050-seams-and-adapters-接缝与适配器.md) |
| **一句话结论（TL;DR）** | 仅用 1 条定向后端安全与测试覆盖的 `/codebase-design` Prompt（耗时 `1m 12s`、仅耗 `51.1k` tokens），就在真实课程仓库里一举挖出**未授权 POST 刷任意课程 `quizId` 泄露标准答案的线上高危漏洞**、**零测试且被 8 个路由反复复制的鉴权代码（15 处重复归属校验）**，同时精准识别出“文件虽小但通过删除测试”的合法模块（如 `lib/notes.ts`），证明**架构词汇表本身就是最高性价比的战略扫描器**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 这是一段紧凑的 `04:21` 实战报告走读（没有多轮人机拉扯，也没有改写代码）：Matt 输入一条聚焦后端的 `/codebase-design` 指令，快进 `1m 12s` 的只读探索后，带着观众逐条打开真实源码文件验证 Claude Code 的 3 类诊断。
- 核心发现、精确行号、提议的新函数签名与全部逻辑已在本文档完整还原；但如果你想直观感受**“如何仅靠一句面向安全风险的 Prompt 让 Agent 在 72 秒内抓出真实越权漏洞与复制粘贴灾难”**，跳看 `00:35–03:24`（不到 3 分钟）会非常有手感。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:35` | Matt 的精确 Prompt（为何显式限定 Backend + 安全风险 + 测试覆盖）与 `1m 12s` 探索开销 | Prompt 原文已在下方逐字还原，可快速跳过 |
| `00:35–01:17` | **候选 #1：测验评分内联在路由里顺带挖出线上答案泄露漏洞**（打开 `courses.$slug.lessons.$lessonId.tsx`） | **推荐跳看**：直观看到浅模块、滥用 `any` 与安全漏洞为何总成群结队出现 |
| `01:17–03:07` | **候选 #2：`access.server.ts` 零测试 + 8 个讲师路由狂抄鉴权逻辑 + 15 处重复归属检查** | **推荐跳看**：对比打开两个真实路由文件，体会“糟糕的 Locality”在真实仓库里长什么样 |
| `03:07–03:37` | **候选 #3：看似极小却“通过删除测试”的模块**（打开仅 1 行的 `app/lib/notes.ts`） | 打破“小文件 = 浅模块”刻板印象的精彩反转，笔记已完整记录 |
| `03:37–04:21` | 优先级排序建议（#1 → #2 → #3）+ 回顾战术 vs 战略闭环 | 纯总结，看笔记即可 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可完整拿走这次 `4m 21s` 架构体检的精确 Prompt、3 大诊断案例、线上漏洞细节与修复优先级。

- **背景与要解决的问题**：接续 `048`，在真实项目 `cohort-005-project` 中运行只读 `/codebase-design` 审计，检验“用统一词汇表找可删/可加深的浅模块”到底能挖出什么级别的真实问题。
- **核心发现与判断法则**：
  1. **给架构扫描加“风险靶心”，而非盲扫全仓**：Matt 刻意把范围收窄到**后端（back end）**，并明说两个战略动机——**安全风险最高**、**希望逐步补齐测试覆盖**（前端尚无完善测试基础设施）。整轮扫描未派发子 Agent，仅用 `1m 12s`、`51.1k` tokens（`5.0%` 上下文）即产出高质量诊断，且未改任何代码。
  2. **候选 #1（最紧急，附带真实线上漏洞）— `Quiz scoring` 与 `Video progress`**：
     - `computeResult` / `calculateGrade` 直接内联在路由 `app/routes/courses.$slug.lessons.$lessonId.tsx` 中；`submit-quiz`（`:958`）只检查已登录，**既没调 `requireContentAccess` 也没校验 `quizId` 归属**——任何登录用户可 POST 任意未购课程的 `quizId`，直接拿到全部 `correctOptionId`（**整套测验标准答案泄露**）并写入作答记录！
     - 伴生恶果：参数滥用 `any`（Matt 锐评这是先前 Coding Agent 刻意绕过类型系统的“作弊痕迹”）、吞异常返 `null` 变 `500`、无视数据库 `quizzes.passingScore` 字段硬编码 `scoreValue > 0.7`、直连全局 `db` 导致零测试。
     - 隔壁同类漏洞：`mark-complete`（`:953`）与 `app/routes/api.video-tracking.ts` 同样跳过权限与归属校验。
     - **加深方案**：抽深模块 `app/lib/quizzes.server.ts`（`submitQuizAttempt(db, studentId, lessonId, answers)`，强制按 `lessonId` 查测验杜绝跨课传 `quizId`）与 `progress.server.ts`。
  3. **候选 #2（测试覆盖率最高杠杆）— `Course authorization`（`access.server.ts` 及 8 处内联复制）**：
     - `app/lib/access.server.ts` 是全站安全命脉却**没有一个测试文件**，根因是强耦合了三样东西：自行读 Session Cookie、调用 `resolveCountry(request)`、直连全局 `db`。
     - 更糟的是，约 8 个讲师与后台路由（如 `instructor.$courseId.tsx:557-580`、`instructor.$courseId.lessons.$lessonId.quiz.tsx:280-305`）绕开它，把 `getCurrentUserId` → `getUserById` → 角色判断 → `course.instructorId` 检查复制到 `loader` 和 `action` 里，报错文案与状态码已开始漂移（`"not found or not yours"` vs `404`）；单 `instructor.$courseId.tsx:730-845` 内就把 `mod.courseId !== courseId` 复制了 **约 15 遍**！
     - **加深方案**：用删除测试**干掉所有路由里的内联拷贝**；把 `getAccess` 拆成薄请求适配器 + 纯核心 `resolveAccess(db, userId, courseId, currentCountry)`（一个表驱动测试文件即可全覆盖 7 种身份/PPP 状态），并在 `require*` 守卫里内置资源归属校验（如 `requireStaffForLesson(request, courseId, lessonId)`）。
  4. **候选 #3（关键反常识）— “文件极小，但通过了删除测试，绝不能删”**：
     - 如仅 1 行代码的 `app/lib/notes.ts`（`export const MAX_NOTE_LENGTH = 2000;`）以及 `lib/comments.ts`、`lib/enrollments.ts`——它们在**客户端与服务端之间共享常量与谓词**，删掉内联会导致两端重复维护限额；`lib/saved-lesson.server.ts` 保持书签与笔记列表结构一致；`lib/validation.ts` 仅是无害小重复。顺手发现 `Db` 类型错放到了 `bookmarks.server.ts` 而非 `app/db/`。
- **推荐施工顺序**：`#1 测验与进度（小改动、先堵线上高危漏洞）` → `#2 鉴权核心（测试覆盖率最大回报）` → `#3 讲师路由迁到鉴权核心（纯机械替换）`。
- **最容易漏掉的隐形细节**：Matt 读到 Agent 写的 *"one missed copy means a hole"* 时忍不住吐槽这是“糟糕的 AI 腔（horrendous agent speak）”，但它精准戳中了 **Bad Locality 的致命后果**——逻辑分散在 15 处复制粘贴里，只要某次改动漏掉其中 1 处，就会立刻长出候选 #1 那样的安全漏洞。

---

## 🧠 核心脉络与深度拆解

### 1. 高杠杆起手式：带战略意图的精准限定（`00:00–00:35`）

- 同样是执行 `048` 的练习，Matt 没有丢出一句空泛的“帮我找浅模块”，而是直接在 Prompt 里注入了**战略优先级**：
  - **锁定范围**：聚焦 **Back end（后端）**；
  - **锁定目标**：后端承载最高 **Security Risk（安全风险）**，且希望借重构持续提升 **Test Coverage（测试覆盖率）**（前端目前缺乏成体系的测试套件，不宜分散火力）。
- **低成本高回报的实证**：Claude Code（Opus 5.5）没有动用昂贵的多子 Agent 集群，只用 `git ls-files app | grep -v components/ui | head -200` 搭配定向读文件，在 `1m 12s`、仅消耗 **`51.1k` tokens（`5.0%` 上下文窗口）** 的极低代价下，就完成了整套后端安全与深度诊断。

### 2. 候选 #1：浅模块与线上安全漏洞如何狼狈为奸（`00:35–01:17`）

Agent 把最严重的问题主动排在第一顺位，先明确声明 *"Nothing has been changed yet."*：

- **病灶现场（`app/routes/courses.$slug.lessons.$lessonId.tsx`）**：
  - `computeResult` 与 `calculateGrade` 直接内联写在路由文件里，夹杂在 `getLessonThread` / `getQuizByLessonId` / `getQuizWithQuestions` 等杂糅逻辑中。
  - **高危越权漏洞（`:958` `submit-quiz` action）**：只校验用户“已登录”，既**没有调用 `requireContentAccess`**，也**没有检查传入的 `quizId` 是否属于当前课节/课程**。任何注册用户只需构造请求 POST 其他付费课程的 `quizId`，接口就会把每道题的 `correctOptionId` 打包返回（彻底泄露答案），还顺手把作答记录写进未购课程！
  - **典型 Vibe-coded 遗留病症清单**：
    1. **逃逸类型检查**：函数参数被标成 `any`——Matt 一针见血指出，这往往是早期 Coding Agent 为了骗过 `tsc` 报错而刻意耍的小聪明；
    2. **静默吞错**：`catch` 住所有异常返回 `null`，外层路由只好一律吐 `500`；
    3. **忽略 Schema 真相**：数据库表已有 `quizzes.passingScore` 列，代码却硬编码了 `scoreValue > 0.7`；
    4. **完全不可测试**：直接引用全局 `db`，且绑死在路由文件内部。
  - **连带挖出的两处同源漏洞**：同一文件的 `mark-complete`（`:953`）漏了 `requireContentAccess` 与 `requireLessonInCourse`；`app/routes/api.video-tracking.ts` 允许对任意 `lessonId` 无鉴权写观看记录。
- **加深重构蓝图**：
  - 抽离 `app/lib/quizzes.server.ts`，暴露高杠杆深接口 `submitQuizAttempt(db, studentId, lessonId, answers)`——**靠 `lessonId` 内部反查测验**，从接口形状上就消灭了“调用方伪造别课 `quizId`”的可能；按 `passingScore` 计分、返回严格类型结果；路由瘦身为 `requireContentAccess` + `submitQuizAttempt` 两步；测试直接传入 `createTestDb()` 即可覆盖跨课测验、未答题、及格线与分数段边界。
  - 同理抽离 `progress.server.ts` 收口 `markLessonComplete` / `markLessonInProgress` 与观看事件写入，入参改为**已校验归属的 Lesson 对象**而非裸 `lessonId`。

### 3. 候选 #2：灾难级 Locality —— 零测试的核心鉴权与 15 处复制粘贴（`01:17–03:07`）

```mermaid
flowchart LR
    subgraph Before["Before（糟糕的 Locality：鉴权与归属散落复制）"]
        R1["instructor.$courseId.tsx<br/>内联复制鉴权 + 15处 courseId 校验"]
        R2["...lessons.$lessonId.quiz.tsx<br/>内联复制鉴权（文案已漂移）"]
        R3["其余 ~6 个讲师/管理路由<br/>各自复制 loader & action 检查"]
        AS["access.server.ts<br/>零测试（耦合 Cookie + Country + 全局 db）"]
    end

    subgraph After["After（深模块 + 删除内联拷贝）"]
        RA["薄请求适配器 + 资源守卫<br/>requireStaffForLesson(req, courseId, lessonId)"]
        Core["深核心模块<br/>resolveAccess(db, userId, courseId, country)"]
        Test["单一表驱动测试文件<br/>全覆盖 7 种角色 / PPP 场景"]
        RA --> Core
        Test --> Core
    end
```

- **两层叠加失控**：
  1. **核心模块不可测**：`app/lib/access.server.ts` 守着整个应用最关键的权限边界，却**一行测试都没有**——因为它自己解析 Session Cookie、调用 `resolveCountry(request)` 并直连全局 `db`（这直接引出了下一课 `050` 对 **Seam & Adapter** 的深度剖析）。
  2. **调用方疯狂复制粘贴**：大约 8 个讲师及管理路由（如 `instructor.$courseId.tsx:557-580`、`instructor.$courseId.lessons.$lessonId.quiz.tsx:280-305`）干脆绕开了 `access.server.ts`，把 `getCurrentUserId` → `getUserById` → `UserRole.Instructor / Admin` 校验 → `course.instructorId` 校验反复贴进每个 `loader` 和 `action`。
  3. **漂移与隐患已发生**：错误返回已经开始分裂（quiz 路由返回 `"not found or not yours"`，其他路由返回 `404`）；更夸张的是，“检查某模块/课节/评论是否属于当前课程”（`mod.courseId !== courseId`）仅在 `instructor.$courseId.tsx:730-845` 里就重复了 **~15 次**——正是这种极差的 **Locality**，导致只要漏贴 1 次就会直接冒出候选 #1 的越权洞。
- **删除测试 + 加深双管齐下**：
  - 按删除测试，**最该被删除的正是各个路由里的内联拷贝**；
  - 将 `getAccess` 拆分为薄请求适配层与核心 `resolveAccess(db, userId, courseId, currentCountry)`，用一份表驱动单测覆盖 7 类核心场景（未登录、Admin、课程归属讲师、其他讲师、已注册学员、已注册但被 PPP 区域限制、未注册）；
  - 为 `require*` 守卫增加资源归属校验（如 `requireStaffForLesson(request, courseId, lessonId)`），把“归属判定”收敛到唯一真源——**一个测试文件即可保卫全站所有路由的权限边界**。

### 4. 候选 #3：打破误区——“只有 1 行代码，但它通过了删除测试！”（`03:07–03:37`）

这是本课极易被忽略、却含金量极高的工程校准点：
- Matt 点开 `app/lib/notes.ts`，整个文件真的只有一行：
  ```ts
  export const MAX_NOTE_LENGTH = 2000;
  ```
- 如果按“行数少 = 浅模块”的教条，它第一个就会被误杀。但用 **The Deletion Test** 一测立刻现形：
  - `lib/notes.ts`、`lib/comments.ts`、`lib/enrollments.ts` 承载的是**客户端与服务端共享的常量与校验谓词**；如果删掉并内联，2000 字上限会在前后端重复硬编码，一旦修改必然漂移——复杂度没有消失，而是扩散到了两端，因此**通过删除测试，应当保留**！
  - `lib/saved-lesson.server.ts`（书签与笔记共享的列映射，维持 Saved 页双列表结构一致）与 `lib/validation.ts`（`parseFormData` 与 `parseJsonBody` 间的小段错误展平逻辑）同样属于**无需过度折腾的合法小模块**。
  - 唯一顺手抓出的小洁癖：`Db` 类型从 `bookmarks.server.ts` 导出供 `notes.server.ts` 复用，更适合挪回 `app/db/`。

### 5. 排兵布阵与战略闭环（`03:24–04:21`）

- Claude Code 给出极具工程理性的执行排序（并礼貌停住，询问“开 GitHub Issues 还是先从 #1 Test-First 开干”）：
  1. **#1 测验评分与进度**：改动面最小、立即封堵线上答案泄露漏洞、几步 TDD 即可拿下；
  2. **#2 鉴权核心（`resolveAccess`）**：测试覆盖率投资回报最高；
  3. **#3 迁移 8 个讲师路由**：在 #2 稳固后沦为低风险机械替换。
- **战略升华（`04:18`）**：回到 `046` 的战术 vs 战略对照图——当你握有共享架构语言后，你不再亲自写搬砖代码，而是**以将军身份制定战略扫描目标，派遣高产的战术 Agent 在 72 秒内把整片战场的雷区与重构优先级全标出来**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. Matt 的高命中率完整 Prompt（逐字还原，`00:02–00:10` / `00:37`）

```text
/codebase-design Take a look inside the codebase and give me a few potential candidates of shallow modules that we could either delete using the deletion test or deepen. I'm especially interested in the back end of the application because that's the where the most security risk is, and I want to improve the test coverage over time.
```

> **拆解它为何如此管用**：① 调用统一词表（`/codebase-design`）；② 指定明确二元动词（`delete using the deletion test` / `deepen`）；③ 划定高价值子域（`back end`）；④ 给出战略动机（`security risk` + `test coverage over time`），引导 Agent 优先抓越权路由与未测鉴权核心，而非纠结无关 UI 碎文件。

### 2. 加深前后的接口形态对比（提炼自 Agent 报告）

```ts
// Before（候选 #1）：路由内联计算 + 裸传 quizId + 隐式全局 db + any 类型
// app/routes/courses.$slug.lessons.$lessonId.tsx (:958 submit-quiz)
// - 未调 requireContentAccess
// - 未校验 quizId 是否属于当前 lesson/course（泄露别课 correctOptionId）
// - 硬编码 scoreValue > 0.7，忽略 quizzes.passingScore

// After（候选 #1）：深模块接口 — 靠 lessonId 反查杜绝伪造 + 显式注入 db
// app/lib/quizzes.server.ts
submitQuizAttempt(db, studentId, lessonId, answers)
// 路由压缩为两步：requireContentAccess(...) -> submitQuizAttempt(...)
```

```ts
// Before（候选 #2）：access.server.ts 紧耦合 Cookie + resolveCountry(request) + 全局 db（零测试）
// 且 8 个讲师路由内联复制 getCurrentUserId / getUserById / role / instructorId 校验
// 外加 instructor.$courseId.tsx:730-845 内约 15 处 mod.courseId !== courseId 重复检查

// After（候选 #2）：薄请求适配器 + 可表驱动测试的深核心 + 带资源归属的守卫
resolveAccess(db, userId, courseId, currentCountry)
requireStaffForLesson(request, courseId, lessonId)
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 的 `skills/engineering/codebase-design/SKILL.md` 与 `skills/engineering/improve-codebase-architecture/SKILL.md`：
- **本课结果完全印证了官方的设计取向**：`improve-codebase-architecture/SKILL.md` 明确将 *“Which parts of the codebase are untested, or hard to test through their current interface?”* 与 *“Where does understanding one concept require bouncing between many small modules?”* 列为核心摩擦信号，并明确强调 **“If the user named a direction (a module, a subsystem, a pain point), take it”**——这正是 Matt 在本课手动限定 `back end` + `security risk` + `test coverage` 收获奇效的底层原理。
- **官方最新流程如何防止“直接动工”与“大报告难读”**：
  - 本课里 Opus 5.5 表现克制，主动声明 *“Nothing has been changed yet.”* 并停下等待指令；但在官方文档 [issue #449](https://github.com/mattpocock/skills/issues/449) 中指出，并非每次直接跑 `/codebase-design` 都能这么乖。
  - 最新官方配套技能 `/improve-codebase-architecture` 把本课的做法制度化为三步：**Step 1 独立 Explore 子 Agent 只读扫描** → **Step 2 生成临时目录 HTML 前后对比图报告（带 `Strong` / `Worth exploring` / `Speculative` 徽章与 Top recommendation，强制停下问“想深入哪一个？”）** → **Step 3 选中单一候选后触发 `grilling` + `domain-modeling`**，再转交 `/to-spec` → `/to-tickets` → `/implement` 分会话施工。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Inline Copies（内联复制逻辑）** | 绕过集中模块、直接复制粘贴在多个路由 `loader`/`action` 中的鉴权或归属校验代码；是“糟糕 Locality”与漏改出安全洞的主要温床，按删除测试应优先清除。 | `Boilerplate`（轻描淡写其安全危害） |
| **Resource Scoping（资源归属校验）** | 校验子资源（如 `quiz`、`module`、`lesson`、`comment`）是否确实隶属于当前路由上下文课程的防越权检查；应内建于深模块或 `require*` 守卫中而非散落调用方。 | 仅校验“是否登录”或裸 ID 查询 |
| **Passing the Deletion Test（通过删除测试）** | 体积虽小（甚至仅 1 行，如前后端共享的 `MAX_NOTE_LENGTH`）但一旦删除就会迫使复杂度在多处重复出现、引发漂移的模块——应当保留而非误删。 | 见小文件就当成 `Shallow Module` 删掉 |
| **Thin Request Adapter（薄请求适配器）** | 位于路由与核心逻辑之间的薄封装层，仅负责从 HTTP `Request` 解析 Cookie/Header/参数并转交给可独立测试的核心深模块（如 `resolveAccess`）。 | 把业务逻辑直接写死在 `loader`/`action` 中 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **浅模块扫描往往自带“安全审计”副产品**：安全漏洞极少单独发生，它们最常潜伏在“没测试、散落复制、滥用 `any`、逻辑堆进路由”的浅结构里——做结构体检就是在顺手抓高危漏洞。
2. **文件大小 ≠ 模块深度**：`app/lib/notes.ts` 只有 1 行却通过了删除测试，而几百行的路由文件因为把鉴权复制了 15 遍却是最该开刀的重灾区。
3. **定向扫描永远优于无差别全仓体检**：告诉 Agent 你最担心的风险维度（安全、资金、高频变更区、测试盲区），能让 `51k` tokens 的单轮巡检打出极高信噪比。

### 可直接复用的操作清单
- [ ] 在自己项目的后端路由/Controller 层跑一次带安全视角的只读 `/codebase-design` 审计（重点抓“只校验登录未校验资源归属”与“跨路由复制的权限检查”）。
- [ ] 在仓库里全局搜一遍 `: any` / `as any`——把它当成早期 Coding Agent “绕过类型系统偷懒”的红旗信号，优先纳入加深重构清单。
- [ ] 收到多条候选清单后，**切忌在同一会话里一口气全改完**；按本课与官方建议，排好优先级（先堵线上漏洞，再建高覆盖核心），**一次只选 1 个候选进入独立会话推进**，其余转为 Issue 排队。

```text
# 照抄 Matt 实战验证的高信噪比后端安全体检 Prompt
/codebase-design Take a look inside the back end of this codebase (read-only — do not edit any files).
Give me 3–5 concrete candidates of shallow modules or duplicated route logic that we could either delete using the deletion test or deepen.
Focus on areas with the highest security risk (authorization, resource ownership scoping, data integrity) and where deepening would give us the biggest return on test coverage.
Also call out small modules that pass the deletion test and should be left alone, and propose a prioritized order.
```

---

## 🔍 批判性思考 & 时效性提醒

- **警惕把“单次扫描报告”直接当“直接改代码的许可”**：
  虽然本课 Claude 结尾贴心地提示了 `Start on #1 test-first`，但对于涉及鉴权重构（如候选 #2 `access.server.ts`）这类高爆炸半径改动，**绝不要在刚跑完巡检的同一个上下文里直接开改**。遵循官方工作流：先 `/clear`（或带单一候选切新会话），围绕新接口形态走短 Grilling / TDD，确保接口契约（含错误状态码统一、PPP 阻断逻辑等）对齐后再施工。
- **为什么 `access.server.ts` 会被 8 个路由绕开？——“测试困难”与“API 难用”是一体两面**：
  值得深思的是，为什么早期 Agent 在写讲师路由时宁愿手抄 15 遍 `mod.courseId !== courseId`，也不去调用已有的 `access.server.ts`？因为 `access.server.ts` 原来的接口粒度没覆盖“资源归属校验”（缺少 `requireStaffForLesson` 这类高杠杆入口），导致调用方拿不到趁手武器，只能就地内联复制。**如果一个公用模块总是被调用方绕开，往往不是调用方懒，而是它的接口不够深。**
- **时效性与工具演进**：
  如果仓库已有 `GLOSSARY.md` 和 `docs/adr/`，日常周期性体检推荐改用新版 `/improve-codebase-architecture`（自动按 `git log` 热点聚焦、强制出临时目录 HTML 可视化报告并在发现与旧 ADR 冲突时显式标红警告）；而当你明确知道要重点排查哪个风险切面（如“全站后端越权”）时，本课这种带精准方向约束的 `/codebase-design` 单轮只读巡检依然是最轻快犀利的打法。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/codebase-design/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)
- [mattpocock/skills — `skills/engineering/improve-codebase-architecture/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md)
- [mattpocock/skills — `docs/engineering/improve-codebase-architecture.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/improve-codebase-architecture.md)
- 上一课：[048 - Searching For Shallow Modules（寻找浅模块练习）](./048-searching-for-shallow-modules-寻找浅模块练习.md)
- 下一课：[050 - Seams & Adapters（接缝与适配器）](./050-seams-and-adapters-接缝与适配器.md)
