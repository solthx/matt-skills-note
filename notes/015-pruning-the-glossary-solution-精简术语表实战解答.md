# 015 - Pruning the Glossary Solution（精简术语表实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `015 Pruning the Glossary Solution.mp4` |
| **视频时长** | `08:09` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/grill-with-docs`（底层加载 `grilling` + `domain-modeling`）、`GLOSSARY.md`、`docs/adr/` |
| **前置 / 关联课次** | 上一课：[014 Pruning the Glossary](./014-pruning-the-glossary-精简术语表.md) ｜ 前置关联：[013 Writing an ADR Solution](./013-writing-an-adr-solution-编写ADR实战解答.md) |
| **一句话结论（TL;DR）** | 示范如何用一句极简 `/grill-with-docs` 提示词对膨胀到 113 行的 `GLOSSARY.md` 动手术：砍掉 9 条数据库/组件/通用词、剥离已过时的硬编码数值、用“代码频次数据（8 vs 180）”临场否决一次高成本全局改名，并趁着 Agent 成本低把新词 `Enrollment` 一次性同步到代码注释、测试和历史 ADR 文件名（零破窗）。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课前半段（`00:00–05:00`）主要是按部就班删掉显而易见的垃圾词条（表名、列名、`Button`、`Component`、`cwd`、`Loader`）并点头同意 Q1–Q7，**看下面的 Before/After 对照表即可 100% 吸收，无需从头看到尾**。
- 真正让你拍案叫绝、值得花 **2 分钟跳看** 的精华集中在 **`05:06–07:13`**：
  1. **打字打到一半突然刹车**：Matt 原本已经同意把全库 `Student` 改成 `Learner`；看到 Claude 报出要改 23 个文件 112 处（含数据库枚举 `UserRole.Student`）时，他敲了一半 `"agree with both recommendations"` 又删掉，反问一句“那 `learner` 在代码里出现了几次？”——查出来 **8 处 vs 180 处**，当场推翻自己上一轮的决定，改用 `Student`！
  2. **推翻 AI 的保守建议，彻底清理“破窗”**：Claude 建议别动历史 ADR 里的 `"place on a course"`，Matt 直接否决——在 Agent 时代，统一术语跨文档、注释、测试和 ADR 文件名的成本极低，**不要留“破窗（Broken Windows）”给未来的 Agent 制造困惑**。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `02:05–02:40` | `Slug` 的去留边界判断 | 体会「精简是一门艺术而非死规矩」：只有当技术概念挂上业务规则/Bug 时才值得进 Glossary |
| `05:06–06:12` | **核心高能**：`Learner` vs `Student` 临场用代码频次（8 vs 180）翻盘 + 强行要求同步改 ADR | **最值得看的 1 分钟**：真实还原工程师如何不被 AI 牵着做高成本无意义重构，同时在关键一致性上果断坚持 |
| `06:45–07:13` | “破窗效应”哲学：连 ADR 文件名和代码注释里的 `"place on a course"` 一并改掉 | 感受 Agent 时代重塑“重构成本边界”的思维转变 |
| `03:16–04:59` & `07:15–08:09` | Q4–Q7 常规确认 & 结尾回顾最终文档 | **可直接跳过**，本文档已完整还原前后差异与最终结构 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 8 分钟实战课的全部核心信息量。

- **背景与要解决的问题**：接上一课预埋的 113 行膨胀版 `GLOSSARY.md`，Matt 现场演示如何用一句大白话启动 `/grill-with-docs` 把术语表修剪干净并同步对齐全仓代码与 ADR。
- **核心观点与判断法则**：
  1. **一刀切掉 9 条垃圾词条 + 杂物抽屉**：删掉数据库表/字段（`Refunds table` 甚至描述错事实、`refunded_at`、`resolved_by_user_id`）、组件路由（`RefundRequestCard`）、通用技术词（`Button`、`Component`、`cwd`、`Loader`）和 URL 路由词（`Slug`），并消灭 `### Other terms` 垃圾堆。
  2. **绝不在 Glossary 写死可调数值**：`Watch Limit` 原写“两小时”，但 `refund-rules.ts` 早已改成“一小时”——术语表只定义概念本身，数值永远以代码为准。
  3. **用代码纠偏臆造定义，用 UI 存在性决定保留**：`Lapsed` 原被错写成“未激活的 Enrollment”（代码里根本无此状态），查 `enrollments.ts` 修正为“失去 `Enrollment` 但保留进度的学员”，因讲师花名册 UI 有此徽章而保留。
  4. **命名 50/50 时用代码存量频次拍板**：Matt 差点批准把全仓 `Student` 改成 `Learner`（23 文件 112 处 + DB Enum），临门刹车反问 `learner` 出现几次——查出 **`8` vs `180`** 后当场翻盘保住 `Student`，只改 8 处 `learner`。
  5. **Agent 时代的“零破窗”哲学**：将 `013` 留下的笨拙短语 `"place on a course"` 正式扶正为 `Enrollment`，并推翻 Claude“别动历史 ADR”的保守建议，顺手把注释、测试、UI 提示和 ADR `0002`/`0004` 文件名一并改齐（402 个测试全绿）。
- **关键实战回放**：`/grill-with-docs` 一句话起手 → 逐条拍板 Q1–Q7 删 9 词、修 `Watch Limit`/`Lapsed`、扶正 `Enrollment` → Q8 临门刹车查 `8 vs 180` 翻盘改回 `Student` → 推翻 Q9 强制同步改历史 ADR 正文与文件名 + 注释测试 → 402 测试全绿 commit & push。
- **最容易漏掉的隐形细节**：关于 `Slug` 的取舍边界——Matt 的原则是让 Glossary **尽可能短**，只有当某个技术词在 UI 或业务规则上真正长出专属逻辑和 Bug 时，才值得把它请进领域术语表。

---

## 🧠 核心脉络与深度拆解

### 1. 一句大白话起手，把“挑刺”交给 `/grill-with-docs`（`00:00–00:12`）
- Matt 并没有手写一份复杂的审计 Prompt，而是用一句极自然的话发起会话：
  > `/grill-with-docs Could we take a look at the glossary.md? It feels a little bit bloated and I think there's stuff in there that's not specific to our domain.`
- 因为 `domain-modeling` Skill 内部已经固化了 `GLOSSARY-FORMAT.md` 的纪律，Claude Code 立刻结合全仓源码扫描出 7 个直击要害的问题（Q1–Q7）。

### 2. 四类“必删项”与三类“必修项”的精准手术（`00:13–05:00`）
Claude Code 与 Matt 联手展示了精简 Glossary 的 7 把手术刀：

1. **Q1 — 一刀切掉实现细节与通用编程词（砍掉 8 条）**：
   - 数据库/Schema 细节：`Refunds table`、`refunded_at`、`resolved_by_user_id`（Schema 一改文档就腐烂；更讽刺的是 `Refunds table` 的描述本身就写错了——表里存的其实是 `Refund Request` 而不是 `Refund`！）。
   - 具体 UI 组件：`RefundRequestCard`（把路由 `/admin/refunds` 和按钮写进术语表毫无意义）。
   - 通用技术词：`Button`、`Component`、`cwd`、`Loader`（属于 React / React Router / Shell 的常识，不是 Cadence 的领域语言）。
2. **Q2 — 灰色地带（`Slug`）的克制原则（`01:56–02:40`）**：
   - 学员、讲师、管理员平时根本不聊 `Slug`，它只是 URL 路由细节。
   - **Matt 的核心取舍原则**：默认让 Glossary **越短越好（as short as possible）**；只有当未来 UI 或业务逻辑在 `Slug` 上长出真实规则和 Bug（比如定制短链冲突规则）时，再把它请回来。
3. **Q3 — 从术语定义里剔除易变的硬编码常量（`02:41–03:15`）**：
   - `Watch Limit` 里写着“两小时（two hours）”，但 Claude 交叉检查 `refund-rules.ts` 发现代码早已改成“一小时（one hour）”！
   - **铁律**：Glossary 只定义**概念本身**（“超过该观看时长就不再允许退款的阈值”），**绝不写死可调业务参数/数字**，具体数值永远以代码为准。
4. **Q4 — 填平 013 留下的尾巴：把冗长短语收口为单一领域词（`03:16–03:33`）**：
   - 还记得在 `013` 里 Matt 砍掉了太泛的 `Access`，导致 ADRs `0002`/`0004` 和 `Approved Refund Request` 不得不写成蹩脚的 `"place on a course"` 吗？
   - 这一步把 **`Enrollment`** 正式扶正为标准词，并将 `Place on a course`、`Access` 一起打入 `_Avoid_`！
5. **Q5 — 用代码纠正错误的领域定义（`03:34–04:09`）**：
   - 膨胀版里把 `Lapsed` 误写成 `"An Enrollment that's no longer active"`（但代码里根本没有“未激活的 Enrollment”这种状态！）。
   - Claude 查完 `app/lib/enrollments.ts` 纠正为：**已失去课程 `Enrollment`、但仍保留学习进度的学员**；并且因为讲师端花名册（Roster）UI 上真实展示了 `Lapsed` 徽章，所以值得保留。
6. **Q6 & Q7 — 角色归位与章节重组（`04:10–05:00`）**：
   - 把原本散落在垃圾堆 `### Other terms` 里的 `Instructor` 移入 `### People`，彻底消灭 `### Other terms` 这个“杂物抽屉”；同时把顶部简介从“只覆盖买卖与退款”扩展为“覆盖购买、学习与退款（buying, taking and refunding courses）”。

### 3. 全课最精彩反转：用「代码存量成本」决定命名（`05:01–05:47`）
- 第一轮里，Matt 对叫 `Learner` 还是 `Student` 本来就是 **50/50 无所谓**，随口选了 `Learner`。
- Claude 重写完 `GLOSSARY.md`（从 113 行压到 87 行）后，敏锐地抛出 **Q8**：代码里有 **112 处 `student` 散落在 23 个文件里**，甚至数据库枚举都是 `UserRole.Student = "student"`、路由是 `/instructor/:courseId/students`，真要全改吗？
- **高光时刻**：Matt 打字敲到 `"agree with both recommendations"` 时突然停手删掉，反问：
  > `What about learner? How often does learner occur within the codebase?`
- Claude 一查：`app/` 下 `learner` 只出现了 **8 次（6 个文件）**，而 `student` 出现了 **180 次（23 个文件）**！
- Matt 立刻翻盘：**既然本来就 50/50，面对 8 vs 180 的迁移不对称，果断留 `Student`、把 8 处 `learner` 改回 `student`！**（同时把 `Learner`、`User` 写进 `Student` 的 `_Avoid_`。）

### 4. Agent 时代的“零破窗”重构哲学（`05:48–07:19`）
- 在 **Q9** 里，Claude 出于对历史文档的敬畏，建议“保留旧 ADR 里的 `place on a course`，不要动历史 ADR”。
- Matt 明确推翻了这个建议，而且在随后 Claude 问要不要连 `docs/adr/0002`、`0004` 的**文件名**以及代码注释/测试名里的 `"place on the course"` 一起改时，干脆回了一句 **`yes to both, then commit`**。
- **底层思考**：在纯人工年代，为了统一一个名词去改注释、改测试名、改 ADR 文件名太费时，团队只能忍受“破窗（Broken Windows）”；但**在 Coding Agent 时代，这类机械术语对齐只需几秒钟且有 402 个自动化测试兜底**——留着旧词反而会在未来几十次会话里持续污染 Agent 的上下文理解，**消除破窗的 ROI 已经彻底反转**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 膨胀版（Before, 113 行）中典型的“反面教材”片段

```markdown
### Other terms

**Watch Limit**:
A Refund is only offered on a course with under two hours watched. Past that,
the Learner has had the course, and the refund form turns them away.
_Avoid_: Watch cap, Viewing threshold
# ❌ 痛点：写死了 "two hours"，但代码 refund-rules.ts 已改成 1 小时！

**Refunds table**:
`refunds` — one row per Refund. Columns: `id`, `purchase_id`, `status`
(`open`, `approved`, `declined`), `reason`, `amount_refunded`, ...
# ❌ 痛点：纯数据库 Schema 实现细节，而且事实错误（行存的是 Refund Request）

**refunded_at**:
Nullable text column on `coupons`. An ISO timestamp, set on every unclaimed
coupon when its team purchase is refunded. `getSeatAvailability` returns `"refunded"` for it.
# ❌ 痛点：把列名 + 函数返回值写进术语表，代码一重构立刻腐烂

**RefundRequestCard**:
The component that draws one Refund Request on `/admin/refunds`, with its Approve and Decline buttons.
# ❌ 痛点：具体前端组件和路由路径

**Button** / **Component** / **cwd** / **Loader** / **Slug**:
# ❌ 痛点：全是通用 UI / React / Shell / Web 路由常识，非本域专有概念

**Lapsed**:
An Enrollment that's no longer active.
# ❌ 痛点：臆造定义，代码里并不存在 "inactive Enrollment" 状态
```

### 2. 精简校准后（After, 94 行，结构彻底清爽）

```markdown
# Cadence

Cadence sells video courses to students. This glossary covers the language
around buying, taking and refunding courses.

## Language

### People
- **Student**: Someone who takes courses on Cadence. (_Avoid_: Learner, User)
- **Instructor**: A person who builds and owns courses, and sees the Students enrolled on them. (_Avoid_: Teacher, Author, Creator)
- **Platform Admin**: ...
- **Team Admin**: A Student who buys and manages a Team Licence. ...

### Enrollment
- **Enrollment**: A Student's place on a course, which lets them take it. A Student has at most one Enrollment per course, whether it came from an Individual Purchase or a Claimed Seat. (_Avoid_: Place on a course, Access)
- **Lapsed**: A Student who has lost their Enrollment on a course but still has progress on it.
- **Watched**: Seconds of video a Student has actually played in a course: the furthest point reached in each lesson, added up. Not lessons opened. (_Avoid_: Viewed, Progress)

### Purchases
- **Purchase** / **Individual Purchase** / **Team Licence** / **Seat** / **Unclaimed Seat** / **Claimed Seat**

### Refunds
- **Refund Request** / **Open~** / **Approved~** / **Declined~** / **Refund** / **Pending~** / **Issued~** / **Failed~**
- **Watch Limit**: The amount of Watched time on a course past which a Student can no longer get a Refund, because they've had the course. (_Avoid_: Watch cap, Viewing threshold)
```

### 3. 联动消除“破窗”的仓库级变更

| 变更对象 | 变更前 | 变更后 |
| :--- | :--- | :--- |
| ADR 0002 文件名 | `0002-a-place-on-a-course-ends-at-approval.md` | `0002-an-enrollment-ends-at-approval.md` |
| ADR 0004 文件名 | `0004-a-place-on-a-course-is-not-tied-to-a-purchase.md` | `0004-an-enrollment-is-not-tied-to-a-purchase.md` |
| ADR 正文 & 8 处源码/UI 提示 | `learner` / `place on a course` | 统一替换为 `student` / `Enrollment`（含 `instructor.analytics.tsx:1665` UI 提示，402 个测试全绿） |

### 4. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `GLOSSARY-FORMAT.md`、`ADR-FORMAT.md` 与 `docs/engineering/domain-modeling.md`：
- **所有 4 条硬规则在本课 100% 落地验证**：
  - `Only include terms specific to this project's context` → 直接对应 Q1/Q2 删掉 `Button`/`Component`/`cwd`/`Loader`/`Slug`。
  - `Keep definitions tight — Define what it IS, not what it does` → 直接对应删掉 `Watch Limit` 里的 `"two hours"` 与 `Refunds table` 的列名列表。
  - `Bold other glossary terms inside a definition` → 精简后 `Enrollment`、`Individual Purchase`、`Watch Limit` 内部相互引用形成语义网。
  - `Cross-reference with code` → 直接对应 Claude 抓出 `Watch Limit` 数值过时、`Lapsed` 定义与 `enrollments.ts` 不符，以及用 `8 vs 180` 频次阻止盲目重构。
- **微妙边界对照（值得注意！）**：
  - 最新 `ADR-FORMAT.md` 在 `When a decision changes` 里说：当**决策本身改变**时，应写新 ADR 并删除旧 ADR。
  - 而本课 `015` 修改并重命名 `0002`、`0004` 并不违背该原则——因为**决策本身没有变**，只是把术语从临时短语 `"place on a course"` 统一成规范词 `Enrollment`，避免旧术语继续误导后续 Agent。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Broken Windows（破窗效应）** | 代码库、注释、测试或 ADR 中残留的旧术语/不一致命名；在 Agent 时代修复成本极低，应顺手彻底清零以免后续会话反复误解。 | `Tech Debt`（范围过宽） |
| **Enrollment** | 学员在某门课程上的学习资格/席位归属（每名学员每门课至多一个，不论来自自购还是团队 Seat）。 | `Place on a course`, `Access` |
| **Lapsed** | 曾失去某门课 `Enrollment`（如退款获批）但数据库中仍保留历史学习进度的学员状态（在讲师花名册中展示为徽章）。 | `Inactive Enrollment`（代码无此状态） |
| **Watch Limit** | 退款规则中的“已观看时长上限”概念本身（不把具体小时数写死在文档里）。 | `Watch cap`, `Viewing threshold` |
| **Watched** | 学员在一门课程中实际播放过的视频总秒数（各课最远播放进度之和），而非“点开过的课节数”。 | `Viewed`, `Progress` |
| **Student** | 在平台上学习课程的人（因代码中已存在 180 处 `student` 而击败 `Learner` 成为规范词）。 | `Learner`, `User` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **术语命名 50/50 摇摆时，先查代码库词频再拍板**：在决定改名之前，永远让 Agent 报出新旧词在代码、DB Enum、路由里的出现次数（`8 vs 180` 一眼分胜负），绝不凭拍脑袋触发一场高风险全局替换。
2. **术语表里严禁写死可调业务常量**：如“14 天 / 2 小时 / 50%”这类数字属于代码配置，写进 `GLOSSARY.md` 迟早和 `refund-rules.ts` 打架；术语表只定义概念名称（`Watch Limit`）。
3. **区分“技术常识词”与“领域承重词”的试金石**：问两个问题——① 非技术角色/产品讨论时会用这个词吗？② 它在代码里有没有专属业务规则或容易踩坑的边界？（`Slug` 两个都否 → 删；`Lapsed` 在讲师花名册有 UI 徽章且语义反直觉 → 留并修准）。
4. **Agent 时代对命名一致性应奉行“零破窗”**：只要已有测试护航，术语一旦确立，就顺手把旧注释、测试名、UI 提示和 ADR 里的旧词一次性扫干净。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **定期给 `GLOSSARY.md` 瘦身（建议每完成一个大 Milestone 跑一次）**：
  ```text
  /grill-with-docs 帮我审计当前的 GLOSSARY.md：
  1. 找出所有数据库表/字段、具体组件名、路由细节和通用编程词（建议删除）；
  2. 找出定义中写死的易变数字/阈值，以及与当前代码实现矛盾的定义；
  3. 找出文档与代码之间同义词打架的地方，在建议改名前先统计两边在代码库中的出现次数与影响范围。
  ```
- [ ] **改名决策前必做一次“影响面核查”**：涉及 DB Enum、URL 路由或核心模型重命名时，先问 Agent “两个词在代码里各出现了多少次、分别分布在哪些层？”
- [ ] **术语拍板后顺手清破窗**：若只需改少量注释/测试/ADR 文件名且测试全绿，直接在同一轮让 Agent 一次扫干净并 commit。

---

## 🔍 批判性思考 & 时效性提醒

- **关于修改已有 ADR 文件名的边界提醒**：
  在本课的个人/课程小仓库里，直接 `git mv` 重命名 `0002`、`0004` ADR 文件名没有任何外部链接破坏；但在**多人协作的企业仓库**里，如果 Jira、Wiki、PR 评论或其他文档已经用绝对路径硬链接了 `docs/adr/0002-a-place-on-a-course-ends-at-approval.md`，直接改文件名会导致外链 404！实战中推荐：**正文术语放心对齐，文件名是否改要看仓库内外部有没有硬链接引用**。
- **关于 `sed` 批量替换的风险**：
  视频尾声 Claude Code 用 `sed` 批量替换注释和测试里的短语，虽然最后跑通了 402 个测试，但字符串级替换在真实大项目里容易误伤子串或快照文件——**务必在 commit 前快速扫一眼 `git diff`（或让 `/code-review` 把关）**，不要只看测试通过就盲目 `push it`。
- **一个有趣的细节反思（`013` → `015` 的演变）**：
  `013` 里 Matt 觉得 `Access` 太模糊砍掉了它，换来了笨拙的 `"place on a course"`；到了 `015` 才意识到代码里现成的 `Enrollment` 才是真正恰到好处的词。这恰恰印证了 Matt 结尾那句话：**Domain Modeling 不是一次写死的静态设计，而是在不断使用、踩坑和 Pruning 中逐渐打磨精确的活系统**。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/domain-modeling/GLOSSARY-FORMAT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/GLOSSARY-FORMAT.md)
- [mattpocock/skills — `docs/engineering/domain-modeling.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/domain-modeling.md)
- [mattpocock/skills — `skills/engineering/domain-modeling/ADR-FORMAT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/ADR-FORMAT.md)
- 上一课：[014 - Pruning the Glossary（精简膨胀的术语表）](./014-pruning-the-glossary-精简术语表.md)
- 前置关联：[013 - Writing an ADR Solution（编写 ADR 实战解答）](./013-writing-an-adr-solution-编写ADR实战解答.md)
