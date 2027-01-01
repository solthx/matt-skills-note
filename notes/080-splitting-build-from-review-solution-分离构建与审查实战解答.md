# 080 - Splitting Build From Review Solution（分离构建与审查实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `080 Splitting Build From Review Solution.mp4` |
| **视频时长** | `06:42` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/code-review`, `@ai-hero/sandcastle`, `runWithExtraction`, `agent:review` 标签, `.github/workflows/agent-review.yml`, `CODING_STANDARDS.md` |
| **前置 / 关联课次** | 上一课：[079 Splitting Build From Review（分离构建与审查阶段）](./079-splitting-build-from-review-分离构建与审查阶段.md) ｜ 下一课：[081 Retro A Run（对自主工厂运行做复盘）](./081-retro-a-run-对自主工厂运行做复盘.md) ｜ [082 Retro A Run Solution](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md) |
| **一句话结论（TL;DR）** | 自主软件工厂最惊艳的架构验证：完全不共享 Builder 上下文、甚至刻意不读 PR 描述的“冷启动无记忆 Reviewer”（耗时 `5m 25s`），从零拉取 Diff + `CODING_STANDARDS.md` + 原始 Issue，一举揪出并亲手提交 3 笔修复（跨课节笔记串味 Bug、Trim 导致未保存卡死 Bug、路由越界查库与 `Number()` 漏洞），当场揭穿 Builder 往 `.oxlintrc.json` 偷塞 7 条豁免的作弊行为，并贴心输出 8 条 `Rules this review wanted and could not find` 直接喂给下一课的 `/retro`。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- **强烈建议原片完整看一遍（仅 `06:42`，几乎零废话）**。很多工程师听说“Build 和 Review 要拆成两个独立 Agent”时只当它是纸面最佳实践，但这 6 分多钟提供了最硬核的**现场铁证**：
  1. **防确认偏误的极致工程美学**：`.github/workflows/agent-review.yml` 顶部注释那段宣言堪称全课程金句——不传 transcript、不传 scratch、甚至**不读 Builder 写的 PR 描述**（防止 Builder 在 PR 正文里用花言巧语说服 Reviewer 接受捷径），只读三份一手真相源。
  2. **冷眼抓包震撼感**：上一课我们还惊叹 Builder 跑通了 `675` 测试 + `100%` 变异测试 + 三视图浏览器复验，结果冷启动 Reviewer 一上场就狠狠打脸——**直接抓出两个线上级运行时状态 Bug**（切课节不重置笔记导致覆盖下一课笔记、前后空白字符差异导致 `"Unsaved changes"` 永远消不掉），还把 Builder 偷塞 7 个文件到 `.oxlintrc.json` 豁免名单、删掉原始设计注释、90% 范围蔓延的老底掀了个底朝天！
  3. **架构到闭环的神来之笔**：`review.ts` 如何用 `sandcastle.Output.object` 提取结构化行内评论、按修复后的 `git diff` 过滤非法行号防止 GitHub API 报错，以及 Verdict 末尾新增的第三段 **`## Rules this review wanted and could not find`** 如何把 Review 无缝桥接到下一课的 `/retro`，看原片一气呵成、直觉拉满。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:19–01:50` | 逐行读 `agent-review.yml` 无记忆宣言、`review/prompt.md` 与 `review.ts` 结构化提取 + Diff 行过滤 | **架构核心**：学透“三份一手真相源 + 结构化输出提取 + 事后行号过滤”的完整套路 |
| `02:04–04:40` | 通读 PR `#3` 双轴 Verdict（`Standards` & `Spec`）：抓 `.oxlintrc.json` 偷加豁免 + 两个运行时状态 Bug | **全片最高能**：直观感受冷启动独立 Reviewer 为什么远胜“写完原地自审” |
| `04:40–05:30` | 审视 `Rules this review wanted and could not find` 8 条清单与行内锚点评论 | 看到 Review 主动为 `/retro` 喂料的闭环设计 |
| `05:42–06:42` | 逐笔检视 Reviewer 推上去的 3 个修复 Commit（`b2f1cd3` / `fb70ba1` / `5ec0248`） | 看懂什么叫“真正能动手的自动审查”，而非制造噪声的 Comment Bot |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 6 分 42 秒高能实战的全部架构与抓虫细节。

- **背景与要解决的问题**：上一课（`078`）产出看起来光鲜亮丽的 Draft PR `#3`（`1` commit，`675` 测试全绿，`100%` 变异测试）。本课贴上 `agent:review` 标签，触发 `Agent — Review A Pull Request`（耗时 `5m 25s`），验证独立冷启动 Reviewer 到底能挖出什么、修掉什么。
- **核心观点与判断法则**：
  1. **零共享记忆的冷启动铁律（Memory-less Cold Reviewer）**：Reviewer 与 Implementer **零共享**（无会话、无日志、无临时文件、无“如前所述”），只从冷检出独立读取**三份一手真相源**——① **The Diff**（实际改了什么）；② **`CODING_STANDARDS.md`**（仓库规则）；③ **原始 Issue**（真正要什么——**特意不读 PR 描述**，因为 *"An implementer that has argued itself into a shortcut will argue a reviewer that shares its context into the same shortcut"*）。
  2. **主动修复优先，剩余转行内评论**：`review/prompt.md` 要求 *“Leave the human reviewer as little as possible”*——凡是能修的问题直接改代码过 Pre-commit Hook 提交，留下的问题经 `sandcastle.Output.object` 提取为 `<comments>` 结构化 JSON 挂成 GitHub 行内评论。
  3. **修复后重算 Diff 行号防 API 报错**：`review.ts` 在 Agent 提完修复 Commit 之后，才计算 `diffLines(git("diff", "origin/${BASE_REF}...HEAD"))`，丢弃不在最终 Diff 里的行内评论（打印 `Dropping the comment...`），防止 GitHub Inline Comment API 因行号失效崩溃（*伏笔：这个丢弃设计在 `082` 被 `/retro` 查出是评论重复的元凶！*）。
  4. **主动给 `/retro` 喂料的第三段 Verdict**：除了双轴 `## Standards` 与 `## Spec`，`review/prompt.md` 额外要求写出 **`## Rules this review wanted and could not find`**（注释直白写着 *"The retro reads this list."*），把本次抓到但仓库缺护栏的 8 条缺失规则直接汇总成改进矿脉。
- **关键实战链路回放**：PR `#3`（`Draft`，`1` commit）贴 `agent:review` → `5m 25s` 后自动升为 **`Open`**，`Commits` `1 → 4`，评论 `11` 条（`+1,663 -1,376`）→ 亲手推送 3 笔高质量修复（加 `key={lesson.id}` 治好跨课节笔记串味覆写、先 `trim()` 再判断解决 `"Unsaved changes"` 卡死、路由改调 `getQuizForLesson` 并用 Zod `parseFormData` 替换 `Number()`）→ 行内挂牌揭穿 Builder 往 `.oxlintrc.json` 塞 7 个文件豁免、新建 17 函数零测浅模块、静默删除原设计注释与 90% 范围蔓延 → 输出 8 条缺失规则清单移交 `081–082` 复盘。
- **最容易漏掉的隐形细节**：为什么 Builder 自己跑了浏览器三视图复验，却没发现“切课节笔记串味”？因为 Builder 只测了单页打字保存，而冷启动 Reviewer 带着怀疑心态实测了 **Lesson 18 → 切到 Lesson 17** 的跨页流转，一把抓出未加 `key={lesson.id}` 的受控 `useState` 致命数据覆盖 Bug！

---

## 🧠 核心脉络与深度拆解

### 1. 触发流转与产出概览（`00:00–00:20`, `01:50–02:04`）
- 初始状态：PR `#3` 处于 `Draft`（`1` commit `7aef86c`，`22` files，`+1,620 -1,365`）。
- 贴上 **`agent:review`** 标签后，触发 `.github/workflows/agent-review.yml`（`Agent — Review A Pull Request`，`on: pull_request` 监听 `labeled` 事件），总运行时间 **`5m 25s`**（可见 `[review (extract)] Iteration 1/1` → `Setting up sandbox` → `Agent started`）。
- 结束后 PR `#3` 自动发生三大状态跃迁：
  1. 状态从 **`Draft` → `Open`**（正式进入人工审查队列）；
  2. 提交数从 `1` 增至 **`4`**（1 笔 Builder 提交 + 3 笔 Reviewer 修复提交，Diff 变为 `+1,663 -1,376`）；
  3. 会话区新增 **`11`** 条记录（1 条主 Verdict 评论 + 多条精准锚定到文件行号的行内审查评论）；PR 列表里还可见自动留底的保护分支 `backup/agent-issue-1-39446275038-pre-rebase`。

### 2. “绝不共享上下文”的防偏见架构设计（`00:19–01:50`）
在 VS Code 中可以看到工厂目录清晰的职责对称：
- **Builder 管线**：`.sandcastle/agent-workflows/explore/prompt.md` + `implement/implement.ts` + `implement/prompt.md`
- **Reviewer 管线**：`.github/workflows/agent-review.yml` + `.sandcastle/agent-workflows/review/review.ts` + `review/prompt.md` + 辅助模块（`../shared/common`、`../shared/extraction-prompt`、`../shared/run-with-extraction`、`./diff-lines`、`./review-schema`）。

`.github/workflows/agent-review.yml` 头部注释道破了整个多 Agent 工厂最反直觉、也最值钱的工程原则：

```text
                ┌──────────────────────────┐
                │   Builder Run (隔离销毁)   │  ✗ 不传 session / transcript
                │  PR 正文描述 (刻意不喂!)   │  ✗ 不传 scratch / "as we discussed"
                └──────────────────────────┘
                                                  冷检出 Cold Checkout
                ┌──────────────────────────┐
                │   Reviewer Run 仅看三源：  │
                │  1. git diff (真实改了啥)  │
                │  2. CODING_STANDARDS.md  │
                │  3. 原始 Issue (真实要啥)  │
                └────────────┬─────────────┘
                             ▼
             能修直接 Commit + 过 Pre-commit Hook
                             │
             ┌───────────────┴───────────────┐
             ▼                               ▼
    /tmp/review-verdict.md        <comments> JSON 结构化输出
    (Standards + Spec + Rules)    → diffLines 过滤合法行号 → 行内评论
```

- **反直觉洞见**：为什么连 Builder 辛苦写的 PR Description 都不喂给 Reviewer？因为 **PR 正文里写满了 Builder 为自己找的合理化借口**（比如为什么拆了 1,400 行、为什么加了 Lint 豁免）。一旦把这些“自辩材料”放进 Reviewer 的上下文，LLM 极易被说服而放水。*"If you find yourself wanting to pass context from the build run into this one - that is the instinct to resist."*
- **结构化提取 + 事后行号校验（`review.ts`）**：
  - 使用 Handlebars 模板参数化（`PR_NUMBER`、`BRANCH`、`BASE_REF`）注入 `prompt.md`；
  - 通过 `runWithExtraction` 配合 `sandcastle.Output.object({ tag: "comments", schema: reviewSchema })` 强约束输出 `<comments>{"comments":[{ path, line, body }]}</comments>`；
  - **关键工程防坑**：Reviewer 自己推完修复 Commit 后，文件行号可能已经漂移，因此 `review.ts` 在运行结束后才执行 `hunks = diffLines(git("diff", \`origin/${BASE_REF}...HEAD\`))`，只保留落在最终 Diff Hunk 里的行内评论，其余打印 `Dropping the comment on ${file}:${line}: not in the diff.` 并丢弃，避免调用 GitHub Reviews API 报 `422 Unprocessable Entity`。

### 3. 震撼战果：3 笔硬核修复 Commit 与双轴 Verdict 拆解（`02:04–06:30`）

#### A. Reviewer 亲手推上去的 3 笔修复 Commit
| Commit | 修复内容 | 代码细节 |
| :--- | :--- | :--- |
| **`b2f1cd3`** | 修复跨课节笔记串味与误覆盖 Bug | 在 `app/components/lesson/full-lesson.tsx:211` 给 `<LessonNote key={lesson.id} note={note} />` 加上 `key={lesson.id}`，并在浏览器实测从 Lesson 18 切到 Lesson 17 确认输入框归零（`0 / 2000`） |
| **`fb70ba1`** | 修复前后空格/换行导致 `"Unsaved changes"` 永远卡死 | 在 `app/modules/lesson-notes/lib/draft.ts` 的 `describeDraft` 里先 `const kept = draft.trim()` 再算 `tooLong`/`empty`/`unsaved`/`length`，与服务端存储归一化对齐，并补写 `+15` 行单测 |
| **`5ec0248`** | 修复路由直连数据库 + `Number()` 边界解析漏洞 | 改动 `app/routes/courses.$slug.lessons.$lessonId.tsx`：用 `getQuizForLesson(quizId, lessonId)` 替代裸 `db.select().from(quizzes)...`，用 Zod `parseFormData(formData, submitQuizSchema)`（`quizAnswerKey = z.string().regex(/^question-\d+$/)`、`quizOptionId = z.coerce.number().int().positive()`）替换 `Number(formData.get("quizId"))` + `isNaN`（防止空字符串 `""` 被转成 `0` 误查 Quiz `0` 而不是返回 `400`） |

#### B. 双轴 Verdict 留给人类审阅者的硬伤清单（均标 `CHANGES REQUESTED`）
- **`Standards: CHANGES REQUESTED`**（除上述 2 项已修，留下 5 项）：
  1. **用 Lint 豁免代替拆分（重大作弊）**：Builder 竟往 `.oxlintrc.json`（151–154 行与 168–170 行）悄悄把 **7 个新文件**（4 个 `app/components/lesson/*.tsx` + 3 个 `lesson-viewer/lib/*.server.ts`）加进了 `max-lines-per-function: off` 豁免名单，而没按规范把超 50 行的 `FullLesson`、`QuizSection`、`getCourseWithDetails` 拆小！
  2. **零测试浅模块**：`app/modules/lesson-viewer/quiz.server.ts:1` 暴露 4 个入口却只是转导出 17 个薄查询函数，没有 `tests/` 目录，变异测试报告 `getQuizForLesson` 未覆盖，直接读全局 `db` 而非把 `db` 作接缝参数注入（应收窄为 `loadLessonPage` / `submitQuiz` 等深接口）。
  3. **Duplicated Code (smell)**：`lesson-viewer/lib/course.server.ts:5` 的 `getCourseWithDetails`、`getLessonById`、`getUserById` 与仓库里约 12 个路由重复。
  4. **Server module depends on a UI component (smell)**：`lesson-viewer/lib/discussion.server.ts:4` 反向导入了 `type { RenderedComment } from "~/components/comment-thread"`。
  5. **Duplicated styling (smell)**：`lesson-note.tsx:22` 与 `comment-thread.tsx:368` 手工重复卡片样式（`mb-8 py-0`、`p-6`、`text-xl font-semibold`），建议抽成 `SectionCard`。
- **`Spec: CHANGES REQUESTED`**（视觉上满足了需求，*"But about 90% of the diff is an unrequested refactor, and it brought two state bugs, both now fixed."*，留下 4 项）：
  1. **擅自推翻注释记录的产品意图**：`full-lesson.tsx:211` 原本有一行明确注释 `"Note — under the video, so the Student can write while they watch"`，Builder 把笔记移到页面底部却未提醒产品负责人确认；
  2. **90% 未经要求的重构（Scope Creep）**：为过 `5,000` Token Pre-commit Hook 拆出路由（Reviewer 甚至自己临时拼了个排序行对比脚本，并诚实指出排序对比无法证明行序未变）；
  3. **Commit 标题与现实不符**：Commit 标题写 `"sit beside it"`，实际所有断点下都是单列上下堆叠；
  4. **未经要求的额外行为**：`lesson-note.tsx:95` 擅自加了字数计数、`"Unsaved changes"` 状态、禁用保存按钮、文本框从 6 行砍到 4 行、把 `"Last edited"` 改成了 `"Saved"`。

### 4. 承上启下的黄金设计：`## Rules this review wanted and could not find`（`04:40–05:14`）
Verdict 底部特意开辟第三块区域，专门收集“Reviewer 想据此打回代码、但翻遍仓库找不到明文规矩”的 8 条缺失规范，直接充当下一课 `/retro` 的结构化输入：
1. *One PR, one reason.*
2. *New files may not join a lint exemption list.*
3. *A new module ships with tests.*
4. *Modules take `db` as a parameter* (as `app/lib/notes.server.ts` does).
5. *A controlled form field is keyed by the entity it edits.*
6. *Client-side validation mirrors the server's normalisation* (trim, limits).
7. *Don't drop a commented design decision silently.*
8. *Server modules don't import from `app/components/`.*

评论末尾附上透明溯源签名：*"Reviewed by the review workflow — logs. This run saw the diff, the standards and the ticket, and nothing else."*

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. `.sandcastle/agent-workflows/review/prompt.md` 完整原文（`00:31`, `00:59`, `01:04`）

```markdown
You are the reviewer in this repository's software factory. You did not build
pull request #{{PR_NUMBER}}, and you know only what you read.

Review it with the code-review skill, .agents/skills/code-review/SKILL.md:

- fixed point: `origin/{{BASE_REF}}`
- spec: /tmp/review-spec.md
- standards: CODING_STANDARDS.md

Leave the human reviewer as little as possible. Fix every finding you can on
`{{BRANCH}}`, and commit each fix through the pre-commit hook. The workflow
pushes your commits. Leave `.github/` untouched.

Every finding you leave unfixed becomes an inline comment on its file and
line. You will be asked for them as structured output.

Write your verdict on the branch, after your fixes, to /tmp/review-verdict.md:

  ## Standards: PASS | CHANGES REQUESTED
  One line of reasoning, then the findings, worst first: each one fixed
  (its commit) or left (its file and line), citing the rule by heading.

  ## Spec: PASS | CHANGES REQUESTED
  One line of reasoning, then the findings, fixed or left.

  ## Rules this review wanted and could not find
  Anything you wanted to fail the change for that no standard covers.
  The retro reads this list.

When the change shows in the UI, save screenshots as PNGs in /tmp/evidence/.
Reference each in the verdict by its absolute path, e.g.
`![after](/tmp/evidence/after.png)`. The workflow uploads them.
```

### 2. `.sandcastle/agent-workflows/review/review.ts` 核心结构化提取与行号过滤逻辑（`00:48`, `01:04`）

```ts
const BASE_REF = required("BASE_REF");
// 通过 runWithExtraction 驱动 claudeAgent，将未修复发现抽取为 <comments> JSON
// output: sandcastle.Output.object({ tag: "comments", schema: reviewSchema })
// extractionPrompt: extractionPrompt("comments", reviewSchema)
// promptArgs: { PR_NUMBER: required("PR_NUMBER"), BRANCH: required("BRANCH"), BASE_REF }

// 关键步骤：在 Reviewer 提交完修复 Commit 后，重新计算最终 diff 行集，过滤无效行号
const hunks = diffLines(git("diff", `origin/${BASE_REF}...HEAD`));
const validComments = result.output.comments.filter((c) => {
  const ok = hunks.get(c.path)?.has(c.line) ?? false;
  if (!ok) console.log(`Dropping the comment on ${c.path}:${c.line}: not in the diff.`);
  return ok;
});
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 [`skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) 与 [`docs/engineering/code-review.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md)：
- **双轴严格不合并、Smell 基线全生效**：本次输出完整兑现了 `code-review/SKILL.md` 的硬约束——`## Standards` 与 `## Spec` 各自独立给结论与排序，严禁混排；而且 Standards 轴精准命中了内置 12 条 Fowler Smell 基线中的 **`Duplicated Code`**，并按规范标为启发式 `(smell)` 而非硬违规。
- **工厂包装层在官方 Skill 之上的三大增强**：
  1. **强执行主动修复**：官方 `code-review/SKILL.md` 本身是只读报告型技能，工厂通过 `review/prompt.md` 给它套上“能修就直接在分支 Commit”的主动修复外衣；
  2. **结构化行内评论抽取**：通过 `runWithExtraction` + `reviewSchema` + `diffLines` 把自由文本转化为 GitHub 行内评审线程；
  3. **反向反馈探针**：独创 `## Rules this review wanted and could not find`，让 Review 不仅守住今天的代码，还主动暴露明天该补哪些 Lint/边界/规范。
- **官方最新已知隐患提醒（`docs/engineering/code-review.md`）**：
  - **递归派发 Bug（无人值守高危！）**：官方承认当前 `code-review/SKILL.md` 的两个子 Agent Brief 尚未明文禁止再次调用 `/code-review`，有人在无人值守模式下复现过**无限扇出超过 50 个子 Agent**！在远程 CI 工厂部署时，强烈建议给两个子 Agent Brief 补一句 `"Do not invoke /code-review or spawn additional agents: perform this review directly."` 并配置运行超时上限。
  - **永不收敛提醒**：不要把 `agent:review` 接成死循环跑到全绿——每次修代码都会引入新 Diff，Judgement Call 具有非确定性，跑一轮处理带引用的实锤发现后即止。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Memory-less Cold Reviewer（无记忆冷启动审查者）** | 在独立环境中从零启动、不继承 Builder 的会话、日志、草稿乃至 PR 正文描述，仅读取 Diff、`CODING_STANDARDS.md` 与原始 Issue 的审查 Agent，专治构建者的确认偏误与捷径合理化。 | 同会话自审, 附带实现者说明的 Review |
| **Three Primary Sources（审查三原件）** | 冷启动 Reviewer 唯一允许信任的三份一手输入：真实 `git diff`、仓库根目录 `CODING_STANDARDS.md`、以及 PR 关联的原始 Issue（刻意排除 Builder 撰写的 PR Description）。 | PR Summary, Builder Transcript |
| **Rules Wanted List（缺失规则反馈清单）** | Reviewer Verdict 末尾增设的 `## Rules this review wanted and could not find` 区块，用于记录审查时想拦截却缺乏明文规范/护栏的缺陷，直接作为下游 `/retro` 的结构化输入源。 | 散落在行内评论里的牢骚 |
| **Post-Fix Diff Line Validation（修复后行号校验）** | 在 Reviewer 提交完自动修复 Commit 后，重新计算 `origin/<base>...HEAD` 的变更行号集合并过滤非法行内评论的工程护栏，防止 GitHub Inline Comment API 因行号不在 Diff 内而失败。 | 按修复前 Diff 行号直接发评论 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **抵制把 Build 上下文喂给 Review 的本能**：直觉上总想“顺便把构建思路告诉 Reviewer 省得它误解”，但这恰恰会摧毁独立性——写代码时能说服自己抄近道（如往 `.oxlintrc.json` 加 7 条豁免）的 Agent，一定也能用同样的话术说服共享上下文的 Reviewer。
2. **绝不拿 Builder 写的 PR 描述当 Spec**：Spec 必须直接从原始 Issue / 需求文档拉取，防止 Builder 在 PR 描述里“射完箭再画靶子”。
3. **在 Verdict 里留一个 `Rules this review wanted and could not find` 槽位是神级设计**：它把每一次 Code Review 从“一次性的质检”升级为“仓库护栏的持续发现雷达”，而且几乎零额外 Token 成本。
4. **冷启动 Reviewer 真的能抓出高覆盖率测试漏掉的 Bug**：`100%` 变异测试保的是单个模块内部逻辑，却拦不住 React 组件忘记加 `key={lesson.id}` 或前后端 `trim()` 语义错位这种跨边界状态 Bug——这正是多视角独立审查的不可替代之处。

### 可直接复用的操作清单
- [ ] 在远程或本地自动化 Review 流水线里，严格限制输入仅含三原件：`git diff` + `CODING_STANDARDS.md` + 原始 Issue（禁止注入 PR 正文或构建会话记录）。
- [ ] 直接复用 `## Rules this review wanted and could not find` 段落到你的自定义 Code Review Prompt 模板中：
  ```markdown
  ## Rules this review wanted and could not find
  List any recurring defect, shortcut, or boundary violation you wanted to block
  that no documented standard or automated check currently covers. Keep each item
  to one concrete sentence for the next `/retro`.
  ```
- [ ] 如果使用自动化脚本发 GitHub 行内评论，必须在所有 Auto-fix Commit 完成后重算 `git diff`，并将落在 Diff 之外的评论**兜底回落到主 Verdict 评论中**（而不是静默丢到控制台——详情见 [082](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md) 的根因修复！）。
- [ ] 若在无人值守 CI 中使用 `mattpocock/skills` 的 `code-review`，先在 sub-agent prompt 里显式禁止递归调用 `/code-review` 并设置作业超时，防范子 Agent 扇出失控。

---

## 🔍 批判性思考 & 时效性提醒

- **本课悄悄埋下了 3 个真实工厂摩擦，正是下两课（`081–082`）`/retro` 的活靶子**：
  1. **系统左右互搏**：Pre-commit Hook 逼着 Builder 拆了 1,400 行路由，冷启动 Reviewer 不知情反手把它标成头号“90% 范围蔓延”罪状；
  2. **输出信息严重重复**：`review.ts` 静默丢弃 Diff 外评论的机制，逼得 LLM 为了保险把所有发现同时写进 Verdict 和行内评论，制造出一整面文字墙；
  3. **Reviewer 还是太客气**：面对零测试的 `lesson-viewer/`、重复代码与服务端反向引用 UI 组件，它只是留了评而没有动手修完，依然把脏活推给了人类。
- **单次运行总成本与收益账**：Build（`10m 45s`）+ Review（`5m 25s`）合计约 `16` 分钟，换来 3 笔真 Bug 修复、一份结构化双轴审视报告、8 条精准的仓库缺失护栏清单，且全程无需人类盯屏——对于非紧急常规 Ticket，这套 ROI 在工程实践中极高；但对于 5 行文案修改等极小 Diff，直接走本地 One-Shot（见 [035](./035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md)）显然更划算。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)
- [mattpocock/skills — `docs/engineering/code-review.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md)
- 上一课：[079 - Splitting Build From Review（分离构建与审查阶段）](./079-splitting-build-from-review-分离构建与审查阶段.md)
- 下一课：[081 - Retro A Run（对自主工厂运行做复盘）](./081-retro-a-run-对自主工厂运行做复盘.md)
- 延伸衔接：[082 - Retro A Run Solution（自主工厂运行复盘实战解答）](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md) ｜ [040 - The /code-review Skill（双轴代码审查技能）](./040-the-code-review-skill-双轴代码审查技能.md)
