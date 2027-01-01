# 052 - Making Legacy Code Testable Solution（让遗留代码可测试实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `052 Making Legacy Code Testable Solution.mp4` |
| **视频时长** | `04:58` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/codebase-design`、Vitest、`createTestDb()`（内存 SQLite）、`CODING_STANDARDS.md` |
| **前置 / 关联课次** | 上一课：[051 Making Legacy Code Testable](./051-making-legacy-code-testable-让遗留代码可测试.md) ｜ 下一课：[053 Enforcing Module Boundaries](./053-enforcing-module-boundaries-强制模块边界.md) |
| **一句话结论（TL;DR）** | 一场教科书级的 `/codebase-design` 遗留重构实战：用一句“先过接口再动工”逼出 5 项高水准深模块决策（传原始 `URLSearchParams` 把安全规则锁进测试边界、单入口保局部性、拒绝画蛇添足的 DB Repository、将 `now` 穿透进 `rangeStart`），把 2,000 行路由砍半、Loader 缩成 4 行，更借 **12 处人为变异测试（Mutation Testing）** 现场揪出 2 个测试盲区并诚实暴露存疑旧逻辑。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 这 5 分钟信息密度极高，但整段演示里 Agent 一次性交出近乎满分的方案、Matt 几乎没有多轮拉扯纠偏（全程直接回复 *"This looks like a dream"*），且耗时步骤（`46s` 诊断、`4m 19s` 实施与变异测试）均已剪辑快进。因此**核心设计、Diff 与测试结构看本笔记即可完整掌握**。
- 不过其中有 **2 段共计约 2 分 20 秒的精华画面非常值得按时间戳跳看**：一段是看 Opus 在 `/codebase-design` 词汇约束下如何清晰论证 **5 项接口取舍**（特别是“传原始 `URLSearchParams`”为何完胜 Matt 上一课的口述草图）；另一段是结尾 **12 处故障注入变异测试 + 双条诚实 Caveat 汇报** 的现场效果。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:39` | 初始 Prompt（附带口误笑点 `"test the Wazoo"`）与 3 大阻塞点诊断 | **可跳过**：Prompt 原文与 3 处隐藏时钟位置见下节完整还原 |
| `00:39–02:15` | **推荐跳看**：4 参数接口、4 行 Loader 与 **5 项设计取舍评审** | 看 Agent 如何精准运用“深度、局部性、单适配器=假想接缝”论证接口形状 |
| `02:18–04:15` | 浏览 `rangeStart` diff、减半后的路由文件与 `asInstructor` 测试代码 | **可跳过**：关键代码与测试范式已在「关键代码对比」节还原 |
| `04:15–04:58` | **推荐跳看**：`Checking the tests can fail` 12 处变异测试战果 + 2 条 Caveats | 极佳的 Agent 自检范本——主动注错打补丁，并提醒人类有条存疑旧行为被测试锁死了 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 5 分钟视频的全部核心信息量。

- **背景与要解决的问题**：接续 `051`，用 `/codebase-design` 重构长达 ~2,000 行、零测试覆盖的 `app/routes/instructor.analytics.tsx`（含 ~291 行 loader 与上方 ~600 行辅助函数），切入依赖接缝并建立高置信度测试套件。
- **核心观点与判断法则**：
  1. **给参考型 Skill 加停止门禁**：Matt 在 `/codebase-design` Prompt 末尾显式加上 ***`Run the design of the interface by me before you continue.`***——逼 Agent 先用 `46s` 摸清全局 `db`、**3 处时钟读取**（路由第 `1035` 行退款敞口、第 `457` 行图表末桶、以及深藏在 `app/lib/analytics.ts:51` `rangeStart` 里的 `Date.now()`）与混杂的安全规则，先报接口再动工。
  2. **5 项教科书级深模块接口决策**（把 Loader 压到仅 4 行，核心模块 `app/lib/instructor-analytics.server.ts` 只导出 1 个函数 `getInstructorAnalytics(db, viewer, params, now)`）：
     - **传原始 `URLSearchParams` 而非预解析字段**：直接把“非管理员锁定自身数据”“校验 `?course=` 归属权”“非法参数回退默认值”全部吸进可测深模块里（远胜 `051` 的 6 参数口述草图）。
     - **单入口函数，不按面板拆分**：`getTopBuyers`、`getCourseDropOff` 等全设为私有；内存 SQLite 跑全套查询极廉价，换来极高的 **Locality（局部性）**，以后随意重组 SQL 也不破坏测试。
     - **拒绝多余的 DB Fake / Repository 抽象**：直接复用内存 SQLite（`createTestDb()`），遵守 `codebase-design` 铁律——只有一个真实数据库实现时造 Repository 只是无意义的假想接缝。
     - **把 `now` 一竿子穿透到 `app/lib/analytics.ts`**：`rangeStart(range)` 改为 `rangeStart(range, now)`，顺手消灭既有 `analytics.test.ts:97` 的假时钟。
     - **顺手消除重复逻辑**：删掉路由里复制粘贴的 `calendarDay` 与退款窗口辅助函数，统一从 `refunds.server.ts` 导入 `calendarDay` 和 `lastDayOfWindow`。
  3. **用变异测试（Mutation Testing）证明测试真的能抓 Bug**：写完测试不算完，Agent 主动向 `instructor-analytics.server.ts` **逐一注入 12 个刻意 Bug**：测试立刻抓出 **10 个**，漏过 **2 个**（团队买方认领自己的席位被重复记账；漏斗统计误算了注册在*另一门课程*上的学习进度）——随后立刻补写 2 个回归测试并还原源码。
- **关键实战回放**：`带接口门禁的 /codebase-design Prompt` → `46s 定位 3 处隐式时钟与 3 大阻塞` → `提出 4 参数单入口 + 5 项取舍并获批` → `4m 19s 落地深模块（路由 ~2,000 行砍至 ~1,000 行、Loader 缩至 4 行）+ 行为测试 + 12 次变异测试补齐 2 处盲区` → `诚实汇报 2 条 Caveats` → `commit this`。
- **最容易漏掉的隐形细节**：Agent 在收尾时主动坦白了 **2 条关键风险**——其一是测试 Fixture 被迫直接插库（偏离 `CODING_STANDARDS.md` 偏好的“走业务接口构造数据”，因购买/评分等写入散落在路由里无服务函数）；其二是**测试顺手锁死了一条存疑旧逻辑**（选 `7d` 视图时，10 天前仍在退款期内的购买不会出现在退款敞口面板里）。把遗留代码“原样锁进测试”时，必须警惕别把旧 Bug 永固化！

---

## 🧠 核心脉络与深度拆解

### 1. 带门禁的起手 Prompt 与 46 秒精准排雷（`00:00–00:39`）

Matt 通过语音输入（顺带自嘲把 `"test it out the wazoo"` 口误念成了 `"test the Wazoo out of it"`）向 Claude Code（Opus 5.5，`auto mode on`）发出精确指令：要求加载 `/codebase-design`，但明确加了一条关键约束——**先让我审接口设计再继续**。

Claude Code 仅耗时 `46s` 扫描 `app/routes/*analytic*` 及其上游依赖，精准揪出比人工目测更深层的 **3 大不可测阻塞点**：
1. **依赖全局 `db`**：`app/lib` 里其他服务都已接收 `db: Db` 以兼容 `createTestDb()`，唯独该路由还绑死在全局实例上。
2. **三处隐藏时钟读取（连跨文件依赖都挖了出来）**：
   - `instructor.analytics.tsx:1035`：`new Date()` 计算退款敞口；
   - `instructor.analytics.tsx:457`：`new Date()` 计算图表最后一个时间桶；
   - **`app/lib/analytics.ts:51`：`rangeStart` 内部藏着 `Date.now()`**（这是 `051` 仅在路由文件里搜 `new Date` 绝对搜不到的跨文件暗雷！）。
3. **领域安全规则与 HTTP 请求处理纠缠**：非管理员禁覆写 `?instructor=`、`?course=` 归属权校验、未知参数静默降级默认值全写在 `loader` 内。

### 2. 四行 Loader 背后的深模块接口与 5 项教科书级取舍（`00:39–02:15`）

Agent 提出新建深模块 `app/lib/instructor-analytics.server.ts`，只暴露**唯一函数** `getInstructorAnalytics(db, viewer, params, now)`，并明确写出**行为契约（Behavioral Contract）**——不止是 TypeScript 类型签名，而是 `codebase-design` 定义的完整 **Interface**：
- 非法或未知参数静默回退默认值（`30d` / `overview`），绝不抛错；
- 非管理员无论 `?instructor=` 传什么，永远只看到自己的数据；
- 除非 `?course=` 属于当前查看者名下课程，否则忽略（课程明细面板返回 `null`）；
- `now` 是唯一时钟真相：相同 `(db, params, now)` 必然产出 100% 相同结果。

紧接着，Agent 把 **5 项关键架构取舍** 摊开请 Matt 拍板：

| # | 设计决策 | 拒绝的替代方案 | 核心工程权衡（对齐 `codebase-design` 原则） |
| :--- | :--- | :--- | :--- |
| **1** | **直接收原始 `URLSearchParams`** | 外层解析好传 6 个离散参数（如 `051` 草图） | 略微让服务知道 `URLSearchParams`（它本就是页面输入），换来**所有安全越权与参数降级规则全被吸进可测深模块**；测试只需传 `new URLSearchParams({ instructor: "99" })`。Matt 大赞：*隐藏更多秘密，模块更深*。 |
| **2** | **单一导出函数覆盖全部面板** | 每个图表/面板拆一个导出函数（`getTopBuyers`、`getCourseDropOff`...） | 每次测试会跑完所有查询，但内存 SQLite 极快；换来极强的 **Locality（局部性）**，内部查询可任意合并/重组而不改一行测试。 |
| **3** | **不建 DB Fake / Repository 接口** | 为 SQLite 包一层 `AnalyticsRepository` 接口 | 复用项目既有的 `createTestDb()`（如 `refunds.server.test.ts`）；**只有一个真实实现时抽象 Repository 只是徒增间接层（假想接缝）**。 |
| **4** | **`now` 穿透进 `app/lib/analytics.ts`** | 保留 `rangeStart(range)` 并在测试里开假时钟 | 把 `rangeStart(range, now)` 彻底纯化，连带清理旧测试 `analytics.test.ts:97` 的 fake timers。 |
| **5** | **合并重复退款窗口逻辑** | 保留路由里复制的 `calendarDay` 副本 | 删掉重复代码，统一从 `refunds.server.ts` 复用 `calendarDay` 与 `lastDayOfWindow`（同时诚实注明 `calendarDay` 依赖本地时区，测试 `now` 须效仿 `refunds.server.test.ts` 用 `new Date(2026, 9, 6, 12)`）。 |

Matt 看完 5 项论证直接放行：*“This looks like a dream. Nice work. Go ahead and make the changes. Running the tests as you do.”*

### 3. 重构落盘与高质量行为测试编写（`02:18–04:15`）

重构耗时约 4 分钟落地，代码形态发生质变：
- **路由体积直接腰斩**：`app/routes/instructor.analytics.tsx` 从 ~2,000 行骤减至 **~1,000 行**，剩下几乎全是纯 UI/JSX 展示组件（`InstructorAnalytics` 及 `setParam` 辅助），`loader` 缩水至 **4 行**。
- **可维护的测试脚手架**：`app/lib/instructor-analytics.server.test.ts` 搭建了一组干净的领域 Fixture 构造器（`addCourse`、`addModule`、`addLesson`、`addUser`、`buy`）和两个高可读调用封装 `asInstructor(params)` / `asAdmin(params)`。
- **纯行为断言，零内部耦合**：例如 `describe("who sees what")` 直接按用户视角测试越权隔离与管理员聚合视角——测的是契约结果（`result.instructorId`、`result.summary.grossCents`），完全不关心内部怎么写 SQL。

### 4. 压轴杀招：12 处变异测试与双条诚实 Caveats（`04:15–04:58`）

整段视频最令人眼前一亮的收尾是 `Checking the tests can fail` 环节（总实施+验证耗时 `4m 19s`）：
- **自发故障注入（Mutation Testing）**：Claude Code 逐一往 `instructor-analytics.server.ts` 植入 **12 个刻意 Bug** 并跑测试：
  - **10 个**被新测试当场抓获；
  - **2 个**竟然逃逸过关：
    1. 团队买方自己认领名下席位时，数据被**重复计算两次**；
    2. 课程漏斗（funnel）错误计入了**注册在另一门课程**上的学员进度！
  - Agent 立刻为这两处盲区各补一条回归测试，验证均能捕错后才将生产代码恢复原状。
- **主动汇报的两条工程隐患（Caveats）**：
  1. **测试安排方式违背常规偏好**：`CODING_STANDARDS.md` 倾向于通过被测模块自身行为准备测试数据，但购买、评分、进度、测验记录的写入全散落在路由里（尚无服务函数），只能参考 `refunds.server.test.ts` 集中隔离在直接插库 helper 区里。
  2. **把一条存疑的既有行为锁进了测试**：退款敞口目前只统计**所选时间范围之内**的购买（例如切到 `7d` 视图，一笔 10 天前仍在退款窗口期内的订单就凭空消失了），新测试 `"only looks at ... selected date range"` 现已将该行为固化，提醒 Matt 决定这究竟是预期设计还是历史 Bug。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实 Prompts 与核心代码产出

**① 初始 Prompt（`00:01–00:17`，注意末尾的接口审查门禁）**
```text
/codebase-design In the instructor analytics route, there is a loader that is very difficult to test, and I want to test the Wazoo out of it. To do that, we're going to need to insert some seams into there because currently all the logic is in line in the loader. Run the design of the interface by me before you continue.
```

**② 批复 Prompt（`02:08–02:18`）**
```text
This looks like a dream. Nice work. Go ahead and make the changes. Running the tests as you do.
```

**③ 深模块接口与收缩至 4 行的路由 Loader（`01:01` 帧）**
```ts
// app/lib/instructor-analytics.server.ts —— 唯一公共入口
export function getInstructorAnalytics(
  db: Db,
  viewer: { userId: number; isAdmin: boolean },
  params: URLSearchParams,
  now: Date
): InstructorAnalytics

// app/routes/instructor.analytics.tsx —— 291 行骤减为 4 行薄壳
export async function loader({ request, url }: Route.LoaderArgs) {
  const viewer = await requireInstructorOrAdmin(request);
  return getInstructorAnalytics(db, viewer, url.searchParams, new Date());
}
```

**④ 时钟接缝向下穿透：`app/lib/analytics.ts` 真实 Diff（`02:18` 帧）**
```diff
- * The inclusive start of a range, as an ISO timestamp, or null for all time.
+ * The inclusive start of a range counted back from `now`, as an ISO
+ * timestamp, or null for all time.
  *
  * The boundary is decided in exactly one place: a row landing exactly on the
  * cutoff is inside the range. Lives here rather than in the service because
  * panels built on other services have to agree with it.
  */
-export function rangeStart(range: AnalyticsRange): string | null {
+export function rangeStart(range: AnalyticsRange, now: Date): string | null {
   if (range === "all") return null;
-  return new Date(Date.now() - RANGE_DAYS[range] * 86_400_000).toISOString();
+  return new Date(
+    now.getTime() - RANGE_DAYS[range] * 86_400_000
+  ).toISOString();
 }
```

**⑤ 高可读行为测试范式（`app/lib/instructor-analytics.server.test.ts`，`03:24` & `03:46` 帧）**
```ts
// 薄调用封装，把鉴权身份与 URL 参数测试写得像自然语言
function asInstructor(params: Record<string, string> = {}) {
  return analytics({ userId: instructor.id, isAdmin: false }, params);
}
function asAdmin(params: Record<string, string> = {}) {
  return analytics({ userId: admin.id, isAdmin: true }, params);
}

describe("who sees what", () => {
  it("pins an instructor to their own figures, whatever the URL says", () => {
    const student = addUser("Sam Student");
    buy(student.id, course.id, 1000);
    buy(student.id, otherCourse.id, 5000);

    const result = asInstructor({ instructor: String(otherInstructor.id) });
    expect(result.instructorId).toBe(instructor.id);
    expect(result.summary.grossCents).toBe(1000);
  });

  it("shows an admin every instructor's figures when none is picked", () => {
    // ...
    expect(result.instructorId).toBeNull();
    expect(result.summary.grossCents).toBe(6000);
  });
});
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/codebase-design/SKILL.md`、`DEEPENING.md` 与 `docs/engineering/codebase-design.md`：

- **5 项设计决策全部精准踩中官方原则**：
  - 决策 1（收 `URLSearchParams`）命中 `SKILL.md` 的 *Interface 涵盖不变量与错误模式* 以及 *The interface is the test surface*；
  - 决策 2（单一入口）命中 *Small surface area* 与 *Locality*；
  - 决策 3（不包 DB Repository，直传内存 SQLite）一字不差贯彻 *One adapter means a hypothetical seam. Two adapters means a real one* 与 `DEEPENING.md` 第 2 类 *Local-substitutable* 策略；
  - 决策 4（`now` 穿透 `rangeStart` 消灭 fake timers）贯彻 *Accept dependencies, don't create them* 与 `DEEPENING.md` 的 *Replace, don't layer*。
- **Prompt 门禁恰好规避了官方已知陷阱（[Issue #449](https://github.com/mattpocock/skills/issues/449)）**：
  - 最新 `docs/engineering/codebase-design.md` 专门解释：如果直接让会话在 `/codebase-design` 里“自由推进”，Agent 可能自作主张拉起 `DESIGN-IT-TWICE.md` 的 3+ 并行子 Agent 狂烧 100k tokens。
  - Matt 在本课的 Prompt 里随手补上的 ***`Run the design of the interface by me before you continue.`***，正是使用纯词汇参考 Skill 时最简洁有效的防暴走护栏！
- **视频领先于官方 Skill 的一项高价值实践（Mutation Testing）**：
  - 截至当前版本，`codebase-design/SKILL.md` 并未显式要求“注入 12 个 Bug 跑变异测试”，这是高阶模型结合项目测试纪律自发执行的验证环节。你可以把这条规则显式沉淀进自己的 `/tdd` 或重构 Prompt 模板中，稳定复现这一高收益动作。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Mutation Testing（变异测试 / 故障注入自检）** | 测试写完后，刻意逐一往生产代码注入真实逻辑 Bug（本课注入 12 处），验证测试能否变红抓虫，以此揪出只刷覆盖率却没真测住边界的测试盲区。 | 只看 Line Coverage 百分比 |
| **Hypothetical Seam vs Real Seam（假想接缝 vs 真实接缝）** | 背后只有一个适配器（如只有一套 SQLite）的接口抽象属于无价值的假想接缝；至少存在两个真实适配器（如生产库 + 内存测试库，或真实时钟 + 固定日期）才构成真实接缝。 | 无脑套用 Repository / DI 模板 |
| **Behavioral Contract（行为契约）** | `codebase-design` 中 **Interface** 的完整内涵——除类型签名外，还包含非法入参降级策略、权限边界、不变量与确定性承诺，是测试断言的唯一依据。 | 仅指 TypeScript `interface` 签名 |
| **Authorization Pinning（权限钉死）** | 将“非管理员永远锁定查看自身数据、忽略 URL 伪造参数”这类安全不变量拉入深模块入口内部强制执行，而非散落在难以测试的路由层。 | 在前端隐藏参数或在路由层手写零散 `if` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **往模块里“多吞一步解析逻辑”，往往让接口更深、测试更强**：比起把 6 个已经校验过的标量传给深模块，把原始 `URLSearchParams` 直接交进去，顺带把鉴权钉死、归属校验、默认值回退全罩进测试安全网——这才是真正的 **Depth**。
2. **用内存真实数据库取代 Mock Repository**：在 SQLite / PGLite 等具备本地真实替身的栈里，单实现 Repository 只会制造浅层样板代码，直接注入 `db` 接缝能连真实 SQL 联表与过滤 Bug 一起测出来。
3. **测试写完后一定要做一轮“反证测试能不能挂”**：本课的 12 处变异测试抓出了两个肉眼极难发现的业务逻辑漏测（团队自领席位双计、跨课程进度误算漏斗），价值远超多写 50 条水测试。
4. **留意“测试把历史 Bug 永固化”的风险**：重构遗留代码写特征测试时，务必让 Agent 单独列出「代码现状如此、但产品语义存疑」的断言（如 `7d` 视图隐藏 10 天前可退单），交由人类决定是修还是留。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 在用 `/codebase-design` 改造任何遗留模块时，要求 Agent 先列 **阻塞点 + 候选接口 + 行为契约 + 3–5 项核心取舍**，人工批复后再写代码。
- [ ] 检查是否有藏在下游 helper 文件里的隐式时钟（`Date.now()` / `new Date()`），把 `now: Date` 接缝一贯到底，顺手删掉旧测试里的 `vi.useFakeTimers()`。
- [ ] 核心业务模块补完测试后，强制追加一轮 **Mutation Testing**（注入 8–12 个真实业务变异）并要求 Agent 报告所有“被迫锁定的存疑旧行为”。

```text
# 二阶段收尾：变异测试 + 存疑旧行为审计 Prompt
Before we commit, verify that these tests can actually fail:
1. Introduce 8–12 realistic, targeted bugs into the new deep module one at a time (e.g. off-by-one date boundaries, dropped ownership/auth checks, double-counting edge cases, cross-entity join leaks), run the test suite for each, and record which bugs slipped through.
2. Add focused regression tests for every bug that slipped through, then restore the production code cleanly.
3. Flag any caveats: where test setup had to bend CODING_STANDARDS.md, and any debatable legacy behaviors that the new tests have now locked in.
```

---

## 🔍 批判性思考 & 时效性提醒

- **存疑遗留行为的“特征测试陷阱”**：
  Agent 汇报的第二条 Caveat（`7d` 视图下 10 天前仍在退款窗内的订单从“退款敞口”里消失）非常有洞察力——从业务直觉看，“当前面临多少退款风险敞口”很可能是实时全局指标而非受日期筛选截断。在遗留代码重构里，先用特征测试（Characterization Test）锁定现状是对的（保证本次重构零行为变化），但**绝不能看完就忘**：应当立刻为这类存疑点开一张后续 Issue 或发起 `/grill-with-docs`，防止半年后别人看到测试以为那是神圣不可侵犯的产品规格。
- **单入口“一把梭查全表”的性能边界**：
  本课选择把全部面板查询合进一个 `getInstructorAnalytics` 入口，前提是 **SQLite 本地查询极快、且测试跑内存库成本趋零**。如果你的业务后端是高延迟分布式数仓、多微服务 RPC 或某个 Tab 含重度慢查询，硬把所有 Tab 塞进单入口会拖垮 P99 响应与测试速度——此时可在模块内部保持统一入口、但由入参 `tab` 惰性跳过非激活面板的昂贵查询（依然保住单一小接口与高局部性！）。
- **埋下的本地时区隐患（`calendarDay`）**：
  Agent 坦诚提到 `calendarDay` 依赖宿主机器本地时区，因此测试里必须像 `refunds.server.test.ts` 一样写 `new Date(2026, 9, 6, 12)`。在跨时区团队或本地 macOS 与 UTC CI 容器混跑时，本地时区依赖是经典 Flaky Test 温床；后续迭代中值得把 `timeZone` 显式作为参数或统一固定为 UTC 日历边界。
- **变异测试的成本与适用范围**：
  12 次人工变异测试耗时 `4m 19s`、消耗不菲的 Token。把它留给**核心资金、权限隔离、报表聚合与状态机模块**，而不要对简单表单校验或一次性脚本例行开启。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/codebase-design/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)
- [mattpocock/skills — `skills/engineering/codebase-design/DEEPENING.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/DEEPENING.md)
- [mattpocock/skills — `docs/engineering/codebase-design.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/codebase-design.md)
- 上一课：[051 - Making Legacy Code Testable（让遗留代码可测试）](./051-making-legacy-code-testable-让遗留代码可测试.md)
- 下一课：[053 - Enforcing Module Boundaries（强制模块边界）](./053-enforcing-module-boundaries-强制模块边界.md)
