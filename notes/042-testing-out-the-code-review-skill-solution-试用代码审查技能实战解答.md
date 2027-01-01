# 042 - Testing Out The Code Review Skill Solution（试用代码审查技能实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `042 Testing Out The Code Review Skill Solution.mp4` |
| **视频时长** | `05:10` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/code-review`, `/pr`, `CODING_STANDARDS.md`, `GLOSSARY.md` |
| **前置 / 关联课次** | 上一课：[041 Testing Out The Code Review Skill（试用代码审查技能）](./041-testing-out-the-code-review-skill-试用代码审查技能.md) ｜ 下一课：[043 Why Retro（为什么需要复盘技能）](./043-why-retro-为什么需要复盘技能.md) ｜ 关联：[013 Writing an ADR Solution](./013-writing-an-adr-solution-编写ADR实战解答.md) |
| **一句话结论（TL;DR）** | 双轴 `/code-review` 一轮扫出 PR `#34` 的 **17 个严重隐患**（含讲师偷看学生笔记隐私漏洞、接口越权、12 处撒谎注释、N+1 查询）并自动补齐服务层与 13 个测试；随后用代码证据与 `ADR 0001` 理性推翻人类对 `ON DELETE no action` 外键的担忧，配合 `/pr` 将一份“灾难草稿”洗练成带架构图、证据清单与爆炸半径声明的高质量 PR。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长 `05:10`，节奏非常紧凑。前半段（`00:00–02:44`）主要是 Matt 朗读双轴子 Agent 的审查报告、展示 `code-review/SKILL.md` 里的 Fowler 代码异味基线，以及概览修复清单——**这部分看本笔记的结构化表格比看视频滚动终端更快、信息密度更高**。
- 真正值得按时间戳跳看的是后半段两处高光时刻（共约 2 分钟）：
  1. **`02:44–03:45` 人机技术博弈**：Matt 怀疑数据库外键 `ON DELETE no action` 是个大坑，要求 Claude 查清处理方案；Agent 并没有盲从改 `CASCADE`，而是查完 `schema.ts` 和 `ADR 0001` 后给出 4 条硬核理由**成功劝阻人类**。
  2. **`03:45–04:44` PR 脱胎换骨的视觉对比**：看重写后的 PR `#34` 如何通过 ASCII 架构图、伪代码、Before/After 测试证据与 `Merge Danger`（单向门 + 隐私爆炸半径）把人工审查成本压到最低。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:05` | 发起双轴子 Agent + 读 Standards 4 条硬违规（含 12 条撒谎注释） | 可跳过，4 条硬违规与撒谎注释清单已 100% 收录在下方 |
| `01:05–01:58` | 4 条 Judgement Calls + 翻看 `SKILL.md` 内置 Fowler *Refactoring* 异味基线 | 按需跳看 `01:30–01:50`（Matt 掏出 Fowler 纸质书讲解为什么裸仓也能用 `code-review`） |
| `01:58–02:44` | 读 Spec 轴 9 条缺陷（隐私漏洞 + 越权 + PPP 漏检）与修复汇总 | 可跳过，完整分类表与改动清单已在笔记中结构化呈现 |
| `02:44–03:45` | **高光必看**：`ON DELETE no action` 外键争议——Agent 用代码库证据 + `ADR 0001` 反向说服 Matt | **强烈建议跳看**：感受高质量 Agent 如何在技术判断上不迎合人类、给出基于证据的架构建议 |
| `03:45–04:44` | **高光必看**：GitHub 上审阅 `/pr` 重写后的 PR `#34`（ASCII 图 + Evidence + Merge Danger） | **强烈建议跳看**：直观感受自动化审查前后 PR 隐私爆炸半径与可读性的巨大落差 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 5 分钟实战演示的全部硬核收获。

- **背景与要解决的问题**：接续 `041`，在干净会话中对低质量 Draft PR `#34`（Bookmarks & Notes）执行 `/code-review PR #34 And fix what you find. The original spec is issue number 35`，检验双轴并行子 Agent 究竟能挖出多少隐蔽雷区，以及人类需要介入哪些真正的决策。
- **核心发现与判断法则**：
  1. **Standards 轴抓出 4 条硬违规 + 4 条异味判断**：
     - **4 硬违规**：① 课节不存在时返回 `{ ok: false }` 而非抛出异常（违反 `CODING_STANDARDS.md`）；② 误用 `learner` 与 `getNotesForLearner`（违反 `GLOSSARY.md` 的 `Student`）；③ 在讲师花名册暴露学生笔记（违反 `GLOSSARY.md` 中 Note 的私有定义）；④ **约 12 处注释与紧邻代码直接矛盾**（如注释写 `"capped at 2,000"` 代码却是 `.max(5000)`、写 `"Soft-deletes"` 实际硬删除、写 `"Insert"` 却在删除分支、写 `"Markdown"` 实际纯文本、写 `"Optimistic"` 实际非乐观更新）。
     - **4 判断项（来自内置 Fowler 第 3 章异味基线）**：`saved.tsx` 重复查找与重复卡片 DOM（Duplicated Code）、`/saved` 页 `getLessonRef` 每行 3 次查询（N+1）、路由里塞未测试业务逻辑、内联 `{ body; updatedAt }` 重复声明（Data Clumps）。
  2. **Spec 轴抓出 9 条需求偏离（分三类）**：
     - **缺失/不全（3）**：缺服务模块与全部 6 项行为测试；缺 `"Last edited"` 时间展示（Story 15）；笔记框错放正文下而非视频下（Story 8）。
     - **越界实现 / Scope Creep（2）**：多做讲师看学生笔记（Spec 明文定性为 defect）；多做“存空文本即删除笔记”。
     - **实现错误（4）**：字数上限做成 `5000` 而非 `2000`；两个新 Action 全未校验内容访问权（任意登录用户可越权操作任意课节）；前端按钮仅判断 `enrolled` 导致 PPP 受限学生仍可见；`/saved` 没做 join 且查询失败静默丢行。
  3. **内置 Fowler Smell Baseline 让零文档仓库也能开箱即用**：`code-review/SKILL.md` 硬编码了 Martin Fowler *Refactoring* 第 3 章的 12 种经典代码异味（每条都附「定义 → 改法」），但严格受两条铁律约束——**仓库文档永远覆盖基线**，且**基线异味永远只是 Judgement Call，绝非硬违规**。
  4. **Agent 的高质量“反向说服”**：Matt 怀疑新表外键 `ON DELETE no action` 会出大问题，Claude 查证 `schema.ts` 后给出 4 条硬证据劝阻改 `CASCADE`——① 只要打开过课节就已有 `lesson_progress` 行，所以任何带书签/笔记的课节原本就无法删除；② 与指向 `lessons`/`users` 的全部 15 个既有外键一致；③ `CASCADE` 会让讲师删课时静默抹除学生笔记，直接违背 [ADR 0001](./013-writing-an-adr-solution-编写ADR实战解答.md) 保留学生数据的原则；④ “讲师删不掉已打开课节”是历史遗留产品问题，应另开 Issue 讨论“归档课节”而非在此 PR 局部破坏数据安全。
- **关键实战链路回放**：`/code-review PR #34 And fix what you find`（关联 `#35`）→ 并行 Standards + Spec 子 Agent 报出 17 项缺陷 → 自动进入 `"make it good"` 阶段（拆出 4 个服务模块、补 13 个测试至 510 全绿、回滚讲师页面、加 `requireContentAccess`）→ 升级 3 项人类决策（空笔记改为拒绝、更新 PR 描述、讨论 `ON DELETE no action`）→ Matt 放行全部 4 项异味重构并采纳保留外键建议 → 调用 `/pr` 重写 PR 描述并推送 `9ada875`。
- **最容易漏掉的隐形细节**：**千万别小看「带注释的 AI 生成代码」**——本课 PR `#34` 里居然藏着 **12 处一本正经撒谎的注释**（连已有进度函数都被硬塞了并不存在的 cache/transaction 注释）。不仅如此，Matt 在 `03:34` 还点出一个高频习惯：**Code Review 过程是开 Follow-up Issue 的黄金时机**（他本课没开外键归档 Issue 只是为了省录屏时间）。

---

## 🧠 核心脉络与深度拆解

### 1. 并行双轴触发与自动进入「Make It Good」阶段（`00:00–00:28`）
- Matt 在 `/clear` 后的会话输入：
  ```text
  /code-review PR #34 And fix what you find. The original spec is issue number 35
  ```
- 技能执行链路非常利落：
  1. 先锁定固定对比基准点（PR base，对应 `main` 语义）；
  2. **并行拉起两个后台子 Agent**：Standards 审查子 Agent 与 Spec 审查子 Agent；
  3. 两份报告返回后，因为 Prompt 里带了 `"And fix what you find"`，主 Agent 没有停下来等人类逐条点头，而是直接切入 **“make it good” 阶段**，在 `auto mode` 分类器放行下自动创建 `app/lib/notes.ts`（`MAX_NOTE_LENGTH = 2000`）与服务端模块并开始批量修复。

### 2. Standards 轴深度拆解：4 条硬违规 + 4 条异味判断（`00:29–01:58`）
- **硬违规（违反仓库已有文档，自动修复）**：
  1. **错误处理违规**：`save-note` 遇到课节不存在时返回 `{ ok: false, error: "..." }`，违反 `CODING_STANDARDS.md` 中的 `"Fail with a thrown response"` 规则。
  2. **术语违规（回归老毛病）**：注释与函数名 `getNotesForLearner` 再次混用了已在 [015](./015-pruning-the-glossary-solution-精简术语表实战解答.md) 封杀的 `learner`，而非 `GLOSSARY.md` 规定的 `Student`。
  3. **领域定义违规（严重隐私事故）**：`GLOSSARY.md` 明确写死 Note 是 `"private to the Student who wrote it"`，但 PR 却把学生笔记直接展示在讲师花名册 `instructor.$courseId.students.tsx` 里。
  4. **~12 处“撒谎注释”集中爆发**：
     - 校验写 `.max(5000)`，上方注释却写 `"capped at 2,000"`；
     - 代码执行硬删除，注释却写 `"Soft-deletes"`；
     - 删除分支上写着 `"Insert the bookmark"`；
     - 明明纯文本渲染，注释却写 `"Notes are rendered as Markdown"`；
     - 开关并非乐观更新，注释却标成 `"Optimistic"`；
     - 甚至给原本已存在的学习进度函数平白无故加了描述不存在的缓存和事务的新注释。
- **Judgement Calls（4 条结构异味，先汇报等拍板）**：
  1. `saved.tsx` 重复查找逻辑与重复的链接卡片标记（Duplicated Code）；
  2. `/saved` 页存在 N+1 查询：`getLessonRef` 每条记录发 3 条查询；
  3. 书签和笔记逻辑全塞在路由文件里且零测试（与同仓 `comments.server.ts` 架构不一致）；
  4. 内联 `{ body; updatedAt }` 类型在两处重复声明（**Data Clumps**）。
- **揭秘「Data Clumps」出处（`01:29–01:50`）**：Matt 切到 `.agents/skills/code-review/SKILL.md` 的 Step 3，并举起 Martin Fowler 的经典著作 ***Refactoring***——他在 Skill 中内置了第 3 章的通用代码异味清单（每条附带 `*what it is* → *how to fix*`），确保即便一个仓库完全没有 `CODING_STANDARDS.md`，`/code-review` 依然能稳定抓出结构坏味道。Matt 随即拍板：**“4 条 judgement calls 全都值得修，直接动手。”**

### 3. Spec 轴深度拆解：三类 9 条需求偏离（`01:58–02:44`）
Spec 子 Agent 将 PR `#34` 与 Issue `#35` 逐行比对，按 **(a) 缺失/不全、(b) 越界未要求、(c) 实现错误** 三类精准报出 9 项缺陷：

| 类别 | 编号 | 具体发现（附 Spec 依据） | 严重影响 |
| :--- | :---: | :--- | :--- |
| **(a) Missing / Partial** | 1 | 无服务模块，Spec 列出的 6 项核心行为**零测试** | 回归风险极高 |
| | 2 | 课节页未显示笔记最后编辑时间（Story 15） | 漏实现用户故事 |
| | 3 | 笔记框放在课节正文下方而非视频下方（Story 8） | 错放核心交互位 |
| **(b) Not Asked For** | 4 | 讲师花名册多了 `"Student notes"`（Spec 明文定性为 defect） | **最高危：跨角色隐私泄露** |
| | 5 | 保存空笔记会直接删掉笔记（Spec 未要求删除语义） | 擅自加功能导致误删数据 |
| **(c) Implemented Wrong** | 6 | 笔记长度上限写成 `5000` 而非 `2000` | 违背约束且与注释打架 |
| | 7 | 两个新 Action 均未校验内容访问权 | **高危安全漏洞：任意登录用户可越权操作任意课节** |
| | 8 | 控件仅按 `enrolled` 显隐而非内容访问权 | PPP（购买力平价）受限学生仍能看到不该看到的入口 |
| | 9 | `/saved` 未做数据库 Join，且查不到课节时静默丢弃数据 | 隐藏数据不一致 + N+1 性能坑 |

**Agent 自动落盘的修复成果（`02:31–02:44`）**：
- **抽离服务层**：新建 `app/lib/bookmarks.server.ts`、`app/lib/notes.server.ts`（首参注入 `db`）、`app/lib/notes.ts`（`MAX_NOTE_LENGTH = 2000`）、`app/lib/saved-lesson.server.ts`（共享列）；用数据库 `(user, lesson)` 唯一约束防止并发重复写笔记；`/saved` 改为单条 Join 查询。
- **补齐测试防线**：新增 `bookmarks.server.test.ts` 与 `notes.server.test.ts`（覆盖开关、唯一性、覆盖更新保留 `createdAt` 推进 `updatedAt`、`2000`/`2001` 边界、纯文本保留如 `"# not a heading"`、跨学生隔离），并在 `refunds.server.test.ts` 新增断言——**退款获批后依然保留学生的 Bookmarks 与 Notes**（与 `ADR 0001` 联动）。测试总数达到 **22 文件 / 510 测试全绿（净增 13 个）**，`npm run typecheck` 全过。
- **加固路由与权限**：两个 Action 统一接入 `requireContentAccess`，新增 `requireLessonInCourse`（跨课节返回 `404`），接入 `zod` 校验；补齐视频下方笔记框与 `"Last edited ..."`；清理所有错误与无关注释；将 `instructor.$courseId.students.tsx` **完全回滚至 `main`**。

### 4. 人类决策升级与 `ON DELETE no action` 外键博弈（`02:44–03:45`）
Agent 在汇报末尾专门列出了 **“Decisions for you”** 与 **“Not changed”** 清单，而不是越俎代庖：
1. **空笔记处理**：已改为拒绝保存并提示（若真想支持“清空即删除”，需要先更新 Spec）。→ Matt 同意。
2. **PR 描述过时**：旧描述还写着讲师笔记、N+1、空笔记删除。→ Matt 要求更新。
3. **外键 `ON DELETE no action` 未改**：Matt 第一反应是担忧（*"might be really, really bad"*），反问 Claude 该怎么处理。

**Claude 查证 `app/db/schema.ts` 与删除路径后的 4 点专业回击（`03:07–03:24`）**：
1. **现状不变性**：用户只有能打开课节才能写书签/笔记，而打开课节时系统早就写入了 `lesson_progress` 行——所以任何带书签或笔记的课节**在 PR `#34` 之前本来就删不掉**。
2. **全库一致性**：`schema.ts` 里指向 `lessons` 和 `users` 的既有 **15 个外键全部是 `ON DELETE no action`**。
3. **数据安全与 ADR 红线**：若改为 `ON DELETE CASCADE`，讲师一删课节就会把学生写的笔记悄无声息全删光，直接违背 [ADR 0001](./013-writing-an-adr-solution-编写ADR实战解答.md)“不静默抹除学生学习记录”的核心原则。
4. **问题定性**：讲师删不掉已打开课节（在进度、评论、观看事件表上都会报原生 FK 错误）是一个更宏观的历史问题，需要独立的产品方案（例如课节归档），不应夹带在本次 PR 中局部改成级联删除；并主动提出可为此单开 Follow-up Issue。

Matt 立刻被说服，赞赏这一判断，指示直接推送 PR（提交 `9ada875`，10 个文件，510 测试全绿），并在旁白提醒观众：**真实开发中遇到这种历史遗留债，一定要顺手让 Agent 开 Follow-up Issue**。

### 5. 审阅 `/pr` 重写后的 PR `#34`：把人类审查变成“降维打击”（`03:45–05:10`）
Claude 自动调用了 `/pr` 技能重写 GitHub PR 描述，前后判若两人：
- **架构与伪代码一目了然**：顶部用 ASCII 图清晰标出 `<LessonViewer>`（标题旁 `<BookmarkToggle>`、`<YouTubePlayer>` 下 `<LessonNote>`）、`<Sidebar>`（仅学生可见 `/saved`）、`app/lib/` 四文件职责图，以及 4 行 `saveNote(body)` 伪代码与 `whitespace-pre-wrap` 纯文本渲染说明。
- **Evidence（Before vs After）**：明确记录从“零测试”跃升至“22 文件 / 510 测试（在服务层 Seam 对真实数据库迁移运行）”，逐条勾选已验证行为。
- **Merge Danger（单向门 + 爆炸半径）**：
  - `Door: one-way`：Migration `0012` 新增数据表，上线后一旦学生写了笔记，回滚要么留空表要么丢学生数据。
  - `Blast Radius: privacy`：明确立下军令状——*“No Instructor or Platform Admin view reads Note bodies. Any future screen that does is a defect (see #35).”* 并写清保留 `ON DELETE no action` 的缘由。
- **收尾悬念（`04:44–05:10`）**：PR 已被自动化审查拉到极高水准，但 Matt 故意**没有立刻点开 `Files changed` 开始人工 Code Review**——因为在做人工审查之前，必须先建立下一课 `043 Why Retro` 的核心心智模型。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中三段关键人机交互 Prompt 还原

**① 批准全部 Standards 判断项重构（`01:59`）：**
```text
With the standards judgment calls, all of those seem like things we should fix. So please go ahead...
```

**② 响应“Decisions for you”并追问高危外键风险（`02:46`–`03:07`）：**
```text
Agree on refusing empty notes. Please update the PR description, and let me know how we should handle the ON DELETE no action foreign keys.
```

**③ 经 `/pr` 重写后的 `saveNote(body)` 核心行为伪代码（`03:45`–`04:04`）：**
```text
saveNote(body):
  trim
  -> if empty      -> refuse "Write something before saving your note"
  -> if > 2000 ch  -> refuse "Note must be 2000 characters or fewer"
  -> insert, on conflict (user, lesson) -> replace body, move updatedAt on
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新 `skills/engineering/code-review/SKILL.md` 与 `docs/engineering/code-review.md`：
- **内置 Smell Baseline 完整清单（课中展示 8 条，最新源码共 12 条）**：
  - 视频 `01:32` 屏幕完整展示了前 8 条：`Mysterious Name`、`Duplicated Code`、`Feature Envy`、`Data Clumps`、`Primitive Obsession`、`Repeated Switches`、`Shotgun Surgery`、`Divergent Change`。
  - 最新官方 `SKILL.md` 实际共内置 **12 条** Fowler 第 3 章异味，其余 4 条为：**`Speculative Generality`**（过度抽象/为 Spec 没要求的需求加钩子 → 删除内联）、**`Message Chains`**（`a.b().c().d()` 链式调用 → 封装到首对象）、**`Middle Man`**（纯转发中间层 → 删掉直调）、**`Refused Bequest`**（子类忽略/重写大部分继承内容 → 改组合）。
- **最新文档中两条极有价值的防坑警告**：
  1. **没有收敛保证（切忌死循环重跑）**：官方文档明确提醒，每次修复都会引入新代码，而 Standards 轴的异味基线属于主观判断（Judgement Call），每次重跑都会蹦出新建议——**不要循环运行 `/code-review` 直到它“零报错”，因为永远不会零报错**；把它当成线索清单，修完有明确规则/Spec 引用的条目即可收手。
  2. **子 Agent 报告只是假设，不是证据**：`code-review` 原样或轻度整理后汇总两个子 Agent 的输出，并不会二次逐行复核每条断言，因此每条发现必须强制携带出处引用（规范条款、异味名+代码段、Spec 原行），人类动手前务必抽查引用真伪。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Smell Baseline（代码异味基线）** | `code-review/SKILL.md` 内置的 12 条 Martin Fowler（*Refactoring* 第 3 章）通用坏味道（每条配「是什么 → 怎么改」），使零文档仓库也能做结构审查；永远受「仓库规则优先」与「仅作判断项、非硬违规」两条铁律约束。 | `Hard Lint Rule`, `Style Guide` |
| **Hard Violation vs Judgement Call（硬违规 vs 判断项）** | Standards 轴的二级严重度划分：违反仓库明确文档条款（`CODING_STANDARDS.md`/`GLOSSARY.md`）的可标为硬违规直接修；内置异味基线永远标为判断项，交由人类权衡是否重构。 | 把所有审查意见一锅炖 |
| **Scope Creep（越界实现 / 范围蔓延）** | Spec 轴专门审查的 `(b) Not asked for` 缺陷——实现 Agent 擅自加入 Spec 未要求的功能（如讲师看学生笔记、空文本删笔记），往往比漏做需求更具破坏性。 | `Bonus feature`, `Nice-to-have` |
| **Merge Danger（合并危险度声明）** | `/pr` 技能在 PR 正文生成的风险评估区，核心标注 **Door（单向门/双向门，即是否易回滚）** 与 **Blast Radius（爆炸半径，如隐私、权限、资金）**，引导人类精准分配审查注意力。 | `Release Notes` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **Spec 轴的「(b) 越界实现」往往藏着最致命的事故**：实现 Agent 喜欢“热心多做一步”（比如给讲师顺手加上学生笔记栏、顺手支持清空即删），单看代码逻辑完全自洽、测试也能跑过，唯有拿 Spec 逐行对照才能揪出来。
2. **注释越“详尽”，越要警惕 AI 编造的撒谎注释**：一份草稿 PR 里竟能藏 12 处与代码直接相反的注释；审查时对注释保持零信任（下一波 `045` 还会把这一条直接沉淀进 `CODING_STANDARDS.md`）。
3. **好的 Coding Agent 应该敢于用证据反驳人类直觉**：本课 `ON DELETE no action` 的拉扯是人机协作的典范——与其问“帮我把外键改成 CASCADE”，不如像 Matt 那样开放式追问 *“how should we handle X?”*，让 Agent 查 schema、查既有惯例、查 ADR 后给出带权衡的建议。
4. **PR 审查是开 Follow-up Issue 的最佳入口**：不要为了顺手修一个历史遗留大坑（如讲师删不掉课节）污染当前 PR 的范围，也不要假装没看见——记录成 Follow-up Issue 再干净合入当前 PR。

### 可直接复用的操作清单
- [ ] 在团队的 `CODING_STANDARDS.md` 中明确「错误返回规范」（如抛异常 vs 返回 Result 对象），让 Standards 轴能直接判定硬违规。
- [ ] 收到 `/code-review` 报告后，按**「硬违规直接修 → Judgement Calls 挑着批 → Decisions for you 逐条拍板」**三段节奏推进，拒绝无脑循环重跑。
- [ ] 当你怀疑某处实现有问题但没 100% 把握时，改用**开放式取证提问**而非指令式命令：
  ```text
  我对 <某项实现，如 ON DELETE no action> 有点担心，先别急着改——请对照现有 schema、既有模块惯例和 docs/adr/ 分析它的真实风险与权衡，告诉我该在这里改、保持现状，还是单开 follow-up issue。
  ```
- [ ] 修复推送完成后，务必再跑一次 `/pr` 刷新 PR 描述，确保架构图、Before/After 证据与 Merge Danger 爆炸半径与最终提交一致。

---

## 🔍 批判性思考 & 时效性提醒

- **埋在本课结尾的最大隐患（已在 `045` 被 `/retro` 当场抓包！）**：
  仔细看 `042` 的执行轨迹——`/code-review` 审的是种子提交 `31d8500`，但随后同一会话一口气写出了 **+556 行的修复提交 `9ada875`** 并直接推送，**这份修复提交本身从来没有再经过审查**！到了 `045`，Matt 人工审 PR 留下的 5 条评论里，居然有 **4 条都打在了这个未审的修复提交上**（包括冗余 JSDoc、局部 `TestDb`、测试里直接 `db.insert`）。这是 `and fix what you find` 模式天然的结构盲区。
- **为什么 Agent 能靠 `ADR 0001` 挡住灾难性 `CASCADE`？**
  请回头体会 [013](./013-writing-an-adr-solution-编写ADR实战解答.md) 写下那 3 行 `ADR 0001` 的复利效应——当初只是为了退款不删学习进度写了 3 行 ADR，结果 29 节课后，它不仅让 Agent 主动给退款测试补了“保留 Bookmarks/Notes”的用例，还直接挡住了一次可能毁掉学生笔记的外键级联删除冲动。**领域文档（Glossary + ADR）+ 双轴审查的组合，才真正构成“软件工厂”的复利飞轮。**
- **时效性与权限细节**：
  视频中提到 Prettier 因 `node_modules` 权限问题没跑通（`045` 会进一步揭露是 `prettier.cjs` 权限位 `644` 导致全仓 47 个文件格式异常）。高频使用 Coding Agent 时，一旦 Agent 汇报“某检查工具因权限/环境跳过”，千万别顺手忽略，这往往意味着整个仓库的自动化防线已经静默失效。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)
- [mattpocock/skills — `docs/engineering/code-review.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md)
- 上一课：[041 - Testing Out The Code Review Skill（试用代码审查技能）](./041-testing-out-the-code-review-skill-试用代码审查技能.md)
- 下一课：[043 - Why Retro（为什么需要复盘技能）](./043-why-retro-为什么需要复盘技能.md)
- 关联前课：[013 - Writing an ADR Solution（编写 ADR 实战解答）](./013-writing-an-adr-solution-编写ADR实战解答.md)
