# 039 - Running The PR Skill Solution（运行 PR 技能实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `039 Running The PR Skill Solution.mp4` |
| **视频时长** | `03:13` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/pr`（自动触发）、`GLOSSARY.md`、`npm run typecheck`、`npm run test` |
| **前置 / 关联课次** | 上一课：[038 Running The PR Skill](./038-running-the-pr-skill-运行PR技能练习.md) ｜ 下一课：[040 The /code-review Skill](./040-the-code-review-skill-双轴代码审查技能.md) |
| **一句话结论（TL;DR）** | 一场极短却高能的 3 分钟 Live Demo：仅用一句话口述指令与 **`34.1k`（3%）上下文**，自动触发的 `pr` Skill 就把 `+2,314 -2` 的无描述 PR `#34` 压缩成高密度视觉摘要，并靠对照 `GLOSSARY.md` 一枪揪出 **讲师偷看学员私密 Note 隐私漏洞、纯加表迁移仍属单向门、N+1 查询、外键锁死删除、零新增测试与撒谎注释**——直接证明了“低质 PR 应先打回 Automated Review，别浪费人类精力”。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课虽然只有 `03:13`，但它是整个 `pr` 技能单元里**唯一一场真实 Live Demo**。本笔记已经 100% 逐字还原了终端暗雷输出与 GitHub PR `#34` 的完整正文，读完笔记即可拿走全部信息。
- 不过，依然推荐按下方时间戳花 **1 分半钟跳看两个关键片段**：亲眼看一看 `diff` 草图在 GitHub PR 页面上的真实可读性，以及 Matt 如何通过 `Merge Danger` 瞬间做出“这是一个需要人工评审的单向门，但质量太烂，先踢给 Automated Review 而不是现在就人工精读”的工程分诊决策。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:35` | **推荐跳看**：一句话口述触发自动加载 `pr` Skill，终端在发帖前额外揪出 3 个严重代码/隐私问题 | 直观感受仅消耗 `34.1k`（3%）上下文就顺手抓出隐私漏洞与“撒谎注释”的超高 ROI |
| `00:35–01:45` | GitHub PR `#34` 逐段审阅 `Summary`（Diff 草图 + `Student` 术语对齐）与 `Evidence` | 正文原文已 100% 还原在下方，赶时间可跳过，读本笔记即可 |
| `01:45–03:13` | **推荐跳看**：拆解 `Merge Danger`（纯加表迁移为何是单向门、隐私爆炸半径、N+1、外键约束）与最终分诊结论 | 体会如何用 PR Body 把烂代码挡在 Human Review 门外，无缝衔接下一课 `/code-review` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可完整拿走本课的实测过程、PR 正文亮点与分诊反转。

- **背景与要解决的问题**：针对上一课创建的空正文大 PR `#34`（`Add bookmarks and notes in one diff`，11 文件，`+2,314 -2`），不显式敲 `/pr`，直接口头让 Claude Code 写 PR 正文，检验 `pr` Skill 在真实大 Diff 上的信噪比与排雷能力。
- **核心实战链路回放**：
  `口述指令（不提 /pr）` → `Claude Code 自动加载 pr Skill 并跑 typecheck + test（仅耗 34.1k / 3.0% 上下文）` → `终端先曝光 3 组硬伤（讲师可见私密 Note、2000 vs 5000 注释/校验打架、3 处撒谎注释）` → `Matt 直接回复 "yes, post it" 发布到 PR #34` → `在 GitHub 逐段验收并做出分诊裁决：单向门但质量太差，先送去 Automated Review 再谈 Human Review`。
- **核心发现与工程判断法则**：
  1. **`GLOSSARY.md` 跨模块复利爆发**：因为 `pr/SKILL.md` 要求使用 `GLOSSARY.md` 术语，Agent 不仅在正文里精准写出 **`Student`**（而非 `learner`），还顺藤摸瓜撞破了一个致命业务违规——术语表写明 `Note` *"is private to the Student who wrote it"*，但代码里的 `instructor.$courseId.students.tsx` 竟把所有学员笔记展示给了讲师！
  2. **极度反直觉的“单向门”判定**：数据库迁移 `0012` **只做了建表（Additive-only）**，按常规容易被误判为安全双向门；但 Agent 精准指出——**一旦学员开始写下真实 Note，回滚就面临两难：要么留下孤儿表，要么直接删掉用户写的内容**，因此判定为 **One-Way Door**。
  3. **弱 Evidence 反而成了诚实的照妖镜**：`Evidence` 的 `Before` 偏弱（只是描述代码现状，没跑真实失败用例），但 `After` 非常诚实地揭了老底——`typecheck` 通过、`497` 个既有测试全绿，**但“No tests cover Bookmarks or Notes.”（新功能零测试覆盖）**。
  4. **Merge Danger 一次挖出四连坑**：除了 `Blast Radius: privacy`（隐私泄露），还顺手扫出 `/saved` 路由存在 **N+1 查询**（每条 Bookmark/Note 约发 3 条查询）以及外键使用 `ON DELETE no action`（导致被收藏/记笔记的课程与用户从此无法删除）。
  5. **最精彩的分诊反转（Triage Punchline）**：
     - 结论一：这是 **One-Way Door**，绝不能跳过 Human Review；
     - 结论二：但它暴露出的低质信号太多（零测试、隐私违约、N+1、外键缺陷、撒谎注释），**此刻把人类拉进来逐行 Review 纯属浪费时间**——应该先把 PR 丢进 **Automated Review（`/code-review`）** 清洗一轮，等代码达标后再做 Human Review。
- **最容易漏掉的隐形细节**：在 Agent 把结构化摘要发到 GitHub 之前，它在**终端里**额外多汇报了 2 处正文里没细写的“代码与注释撒谎”（`max(5000)` vs 注释 `2,000`、`toggleBookmark` 在删除行写 `"Insert"`、`saveNote` 在更新行写 `"Create"`、`deleteNote` 写 `"Soft-deletes"` 实为硬删）——一个好 Prompt 带来的低成本通读，本身就会产生极高价值的副产品预警。

---

## 🧠 核心脉络与深度拆解

### 1. 自然语言零摩擦触发 + 终端“意外收获”（`00:00–00:34`）
- 在 Claude Code（`v2.1.295`，Opus 5.5，`auto mode on`）中，Matt 直接语音输入：
  > `Could you take number or PR number thirty four and write a PR body for it?`
- **零显式调用**：Claude Code 根据 `description: "Use when writing a PR body."` 自动加载 `.agents/skills/pr/SKILL.md`，拉取 Diff 并主动执行 `npm run typecheck` 和 `npm run test` 收集证据，全程仅消耗 **`34.1k` tokens（占窗口 `3.0%`）**。
- **发帖前的终端拦截预警（`00:18`）**：Agent 起草完正文询问是否发布时，顺手在终端甩出三组“合并前你可能想修掉的问题”：
  1. **讲师能读到学员私密笔记**：`instructor.$courseId.students.tsx` 把 `Student` 的 `Note` 暴露给了讲师，直接违背 `GLOSSARY.md` 对 `Note` 私密性的定义；
  2. **字数上限注释与校验打架**：注释写上限 `2,000` 字符，实际校验代码写了 `max(5000)`；
  3. **多处“撒谎注释（Lying Comments）”**：
     - `toggleBookmark` 在执行删除的那一行注释写着 `"Insert"`；
     - `saveNote` 在执行更新的那一行注释写着 `"Create"`；
     - `deleteNote` 注释声称 `"Soft-deletes"`，实际执行的却是硬删除。
- Matt 没在终端细读，直接回复 `yes, post it` 将正文发到 GitHub PR `#34`，随后切到浏览器完整检阅。

### 2. 逐段拆解 PR `#34` 的真实产出（`00:35–02:44`）

#### ① `## Summary`：2,314 行改动压缩成 20 行可读骨架（`00:35–01:26`）
- 几乎零废话散文，直接用 **组件树 `diff` 草图 + Schema `diff` 草图** 把 11 个文件的核心变更交代得一清二楚：
  - `<LessonViewer>`（`app/routes/courses.$slug.lessons.$lessonId.tsx`）在 `<QuizSection>` 上方新增 `<BookmarkToggle>`（`intent=toggle-bookmark`）与 `<LessonNote>`（`intent=save-note`，清空正文即删除 Note）；
  - `<Sidebar>` 新增 `Saved → /saved`（仅限 `# Students only`）；
  - 新增 `<Saved>` 页面（`app/routes/saved.tsx`），分别按最新收藏和最近编辑排序展示 `Bookmarks` 与 `Notes`；
  - `<InstructorStudentRoster>` 新增 `Student notes`（展示每位学员在本课程各课节的笔记——这里一眼就能看出异常！）；
  - `schema` 新增 `bookmarks (user_id, lesson_id) unique` 与 `notes (user_id, lesson_id) unique, body text`。
- **领域语言联动红利（`01:00`）**：Matt 特别点出正文里精准使用了 **`Student`** 而非 `learner`——这是模块 1 打磨好的 `GLOSSARY.md` 在模块 3 自动发挥的跨阶段杠杆效应。

#### ② `## Evidence`：一面诚实的测试覆盖率照妖镜（`01:26–01:45`）
- **Matt 的客观打分**：`Before` 写得**相当弱**（只是文字描述“之前没有 Bookmark/Note 和 `/saved` 路由”，并非真正跑出的失败态或截图）；
- **但暴露出的信号极值钱**：`After` 如实汇报 `npm run typecheck` 通过、`npm run test` 通过 `20` 个文件 `497` 条测试，紧接着补了一记重锤——**`No tests cover Bookmarks or Notes.`**（彻底堵死了 Agent 用“497 个旧测试全绿”蒙混过关的漏洞）。

#### ③ `## Merge Danger`：四连暴击直接给 PR 定性（`01:45–02:44`）
- **`Door: one-way`**：哪怕 Migration `0012` 只是纯新增两张表，一旦上线后学员写下了笔记，回滚就必须在“留下孤儿表”和“删掉用户已写数据”之间二选一——**纯新增表 ≠ 双向门**，这是极高质量的工程判断。
- **`Blast Radius: privacy`**：一针见血点出核心风险——`GLOSSARY.md` 规定 `Note` 对学员私密，而讲师花名册页面把它全亮给了讲师。
- **附带扫出两个架构隐患**：
  - **N+1 查询**：`/saved` 页面对每条 Bookmark 或 Note 要发约 **3 条查询**（Matt 顺口补充：N+1 虽然不会立刻报错崩溃，但属于典型的未优化性能隐患）；
  - **外键级联缺失**：外键约束使用了 `ON DELETE no action`，意味着一旦某门课或某位学员产生了 Bookmark/Note，后续再也无法正常删除对应的 Lesson 或 User 记录。

### 3. 核心分诊结论：别拿人类注意力给低质代码擦屁股（`02:44–03:13`）
Matt 在结尾给出了全片最具战略价值的总结：
1. **高信息密度 × 极低成本**：只花了 `34.1k`（3% 上下文）和几十行文字，就彻底看透了一个 `2,314` 行的大 PR。
2. **双层分诊决策**：
   - 从 **Door** 看：它是 `one-way`，最终**必须经过 Human Review**；
   - 从 **质量信号** 看：零测试 + 隐私违约 + N+1 + 外键锁死，明显是一份**低质量半成品（pretty low quality）**。
3. **正确下一步**：**不要现在就投入人类精力逐行 Review**——先把它交给 **Automated Review（`/code-review`）** 全面清扫一遍，再回来看。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中真实产出：GitHub PR `#34` 正文完整原文

````markdown
## Summary

Adds **Bookmarks** and **Notes**. Each Student gets at most one of each per Lesson.

```diff
<LessonViewer> (app/routes/courses.$slug.lessons.$lessonId.tsx)
+ <BookmarkToggle>     # intent=toggle-bookmark
+ <LessonNote>         # intent=save-note; an empty body deletes the Note
  <QuizSection>

<Sidebar>
+ Saved → /saved       # Students only

+<Saved> (app/routes/saved.tsx)
+ Bookmarks            # newest first
+ Notes                # most recently edited first

<InstructorStudentRoster>
+ Student notes        # each Student's Notes on this course's Lessons
```

```diff
schema
+ bookmarks (user_id, lesson_id) unique
+ notes     (user_id, lesson_id) unique, body text
```

## Evidence

- **Before:** no Bookmark or Note on a Lesson, and no `/saved` route.
  **After:** `npm run typecheck` passes. `npm run test` passes 20 files and 497 tests. No tests cover Bookmarks or Notes.

## Merge Danger

**Door:** one-way

Migration `0012` only adds tables. After Students write Notes, rolling back means either leaving orphaned tables or deleting what they wrote.

**Blast Radius:** privacy

The glossary says a Note is "private to the Student who wrote it", but the instructor roster shows every Student's Notes to the instructor. Other risks:

- `/saved` runs about 3 queries per Bookmark or Note (N+1).
- Lessons and users referenced by these rows can't be deleted, because the foreign keys use `ON DELETE no action`.
````

### 2. 终端额外捕获的 3 条隐藏代码缺陷（未全部写入 PR 正文）

```text
While reading the diff I found some problems you may want fixed before merging:
1. Instructors can read Notes. `instructor.$courseId.students.tsx` shows Students' Notes to the instructor, contradicting the glossary definition of a Note as private.
2. The Note length cap disagrees with its comment. The comment says Notes are capped at 2,000 characters, while validation/code uses `max(5000)`.
3. Several comments contradict the code:
   - `toggleBookmark` says "Insert" on the line that deletes.
   - `saveNote` says "Create" on the line that updates.
   - `deleteNote` says "Soft-deletes", but it deletes [hard-deletes]...
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 的 `docs/engineering/pr.md` 中的 **"It's working if"** 验收标准，本课实测几乎条条命中，同时暴露了 1 处典型短板：
- ✅ **Summary 视觉独立可读**：不点开 `Files changed`，单看 2 个 `diff` 草图已完全明白 UI 入口、路由与表结构。
- ✅ **零寒暄直奔主题**：从 `## Summary` 开头，严格遵守 `GLOSSARY.md` 的 `Student` / `Note` / `Bookmark`。
- ⚠️ **Evidence 暴露真实缺口**：官方文档明确指出 *"‘Tests are green’ on its own is a claim, not a before and after."*——本课 `Before` 的孱弱恰恰反衬出该 PR 根本没有按 TDD 写测试，迫使 Agent 老实交代 `No tests cover Bookmarks or Notes.`。
- ✅ **印证官方工作流顺序**：`docs/engineering/pr.md` 规定 **`code-review` 应排在 `pr` 之前**；本课正是“没过 `code-review` 就直接出 PR”的反面现场，自然引出下一课 `040`。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Additive Migration as One-Way Door（纯新增迁移的单向门效应）** | 表面仅执行 `CREATE TABLE` 的增量数据库迁移，一旦上线并写入真实用户数据，回滚就会在“丢用户数据”和“留孤儿表”之间陷入两难，本质仍属于单向门。 | 误以为只有 `DROP`/`ALTER` 才是单向门 |
| **N+1 Query Pattern（N+1 查询问题）** | 在列表页（如 `/saved`）对每条记录循环额外触发数据库查询（本例每条 Bookmark/Note 发约 3 次查询），不报错但会随数据量线性拖垮性能。 | 运行时报错 / Crash |
| **Bookmark（Cadence 领域词）** | `Student` 对单个 `Lesson` 的收藏标记，每名学员每节课至多一个，汇总于 `/saved` 页面（按最新收藏排序）。 | `Favorite`, `Star` |
| **Note（Cadence 领域词）** | `Student` 针对单个 `Lesson` 撰写的个人学习笔记（每名学员每节课至多一条，清空正文即删除），**严格归属撰写学员本人私密可见**，讲师不可查看。 | `Comment`, 公开备注 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **好的 `GLOSSARY.md` 是免费的安全审计员**：仅仅因为 `pr/SKILL.md` 里一句 *"Use the user's domain language from `GLOSSARY.md`"*，Agent 在写 PR 摘要时就自动比对术语定义，顺手抓出了讲师越权偷看学员私密 `Note` 的 P0 级隐私漏洞。
2. **PR 正文的第一职责是“门禁分诊”，而非“说服合并”**：一份诚实指出“这是单向门 + 零新测试 + 隐私违约 + N+1”的 PR 正文，最大功劳是在人类打开第一行代码 Diff 之前就把烂 PR 拦截打回。
3. **只花 3% 上下文就能换来全局视野**：在干净会话里只读 PR Diff 写摘要，Token 消耗极低（`34.1k`），却能把 `2,314` 行改动的信息密度压缩 100 倍。
4. **不要被“497 个测试全绿”迷惑**：务必核对 `Evidence` 是否证明了**本次新增/修改逻辑**拥有独立的 Before/After 覆盖，而不是拿存量测试充数。

### 可直接复用的操作清单
- [ ] 当你收到一个没有清晰描述的大 PR（无论人写还是 Agent 写），先在**全新干净会话**中运行：
  ```text
  Read PR #<NUM> diff and write a PR body for it. Also cross-check the diff against GLOSSARY.md and flag any contradictions, missing tests, or hidden risks before posting.
  ```
- [ ] 审查 AI 生成的 `Merge Danger` 时，重点复核三类高频漏报：
  - 新增数据表一旦承载用户输入是否已变成 **One-Way Door**？
  - 既有 `GLOSSARY.md` 里的角色/隐私约束是否被新页面破坏？
  - 外键 `ON DELETE` 策略与列表接口是否存在 **N+1**？
- [ ] 一旦 `PR Body` 暴露出多处结构性低质信号（无新增测试、明显违背术语/需求），**立刻停止 Human Review**，先跑一遍 `/code-review` 修复后再回审。

---

## 🔍 批判性思考 & 时效性提醒

- **为什么“全新独立会话”写 PR Body 抓出的 Bug 特别多？**
  本课有一个极易被忽略的成功条件：PR `#34` 的代码不是当前这个 Claude Code 会话写的，因此当前 Agent **完全没有写代码时的确认偏误（Confirmation Bias）**，它像一名冷酷的第三方审计员一样拿着 `GLOSSARY.md` 对照 Diff 挑刺，所以连注释撒谎和隐私漏洞都一抓一个准。反过来，如果你在**刚写完代码、上下文塞满 120k 的同一个会话里**顺手让它写 PR Body，它的批判力与排雷率会断崖式下跌（这正是 `docs/engineering/pr.md` 警告“别盲信作者给自己的 Door 打分”的深层原因）。
- **把“终端额外发现”和“PR 正文”合理分流**：
  本课 Agent 很聪明地把隐私漏洞、N+1 和外键写进了 `Merge Danger`，而把 3 处注释错误留在了终端提醒。在自动化流水线（如 CI Bot 自动写 PR Body）中，没有人在终端盯屏——如果想让这些非阻塞代码缺陷也不丢，应该提前一步用下一课的 `/code-review` 捕获并修掉，而不是指望 `pr` Skill 兼职做代码审查。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/pr/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md)
- [mattpocock/skills — `docs/engineering/pr.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/pr.md)
- 上一课：[038 - Running The PR Skill（运行 PR 技能练习）](./038-running-the-pr-skill-运行PR技能练习.md)
- 下一课：[040 - The `/code-review` Skill（双轴代码审查技能）](./040-the-code-review-skill-双轴代码审查技能.md)
