# 041 - Testing Out The Code Review Skill（试用代码审查技能）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `041 Testing Out The Code Review Skill.mp4` |
| **视频时长** | `01:56` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/code-review`, `/setup-matt-pocock-skills`, `gh issue create`, `gh gist view` |
| **前置 / 关联课次** | 上一课：[040 The _code-review Skill（双轴代码审查技能）](./040-the-code-review-skill-双轴代码审查技能.md) ｜ 下一课：[042 Testing Out The Code Review Skill Solution（试用代码审查技能实战解答）](./042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md) |
| **一句话结论（TL;DR）** | 一节 2 分钟的练习布置短片：核心要领是在调用 `/code-review` 时必须**同时喂给它原始 Spec Issue（`#35`）并明确要求「主动修复发现的问题（`and fix what you find`）」**，避免只留一堆评论反而拖慢人工评审速度；完整排雷与修复演示全部在下一课 `042`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节典型的 **Exercise Brief（练习布置）** 短片，全长仅 `01:56`，没有执行任何代码审查结果输出，也没有人机交互拉扯。
- 视频的核心增量只有两点：**① 提出「主动修复优先于纯评论（Proactive Fixing）」的自动化评审哲学**（只甩评论会拖慢人类，只把含糊/拿不准的决策升级给人）；**② 演示用一行 `gh` 命令从 Gist 导入 Spec 创建 Issue `#35`**，从而激活 `/code-review` 的第二条轴（Spec 轴）。
- 读完本笔记后可直接跳过原片，重点看下一课 [042 Testing Out The Code Review Skill Solution](./042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md) 的真实排雷与修复全流程。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:20` | 展示目标低质量 Draft PR `#34` 与 `/clear` 起手命令 | PR 结构与完整命令均已在下方精确还原 |
| `00:20–00:52` | 讲解「三层评审管线」与「主动修复优化 Human Review Speed」 | 核心理念已完整提炼在无损精华总结与深度拆解中 |
| `00:52–01:56` | 回顾双轴（Standards + Spec），用 `gh` 创建 Spec Issue `#35` 并布置练习 | 完整脚本、Spec 摘要与最终 Prompt 原文均已收录 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走这 2 分钟短片的 100% 信息量。

- **背景与要解决的问题**：课程仓库预埋了一个「质量可疑」的 Draft PR（`PR #34: Add bookmarks and notes in one diff`，1 commit / 11 个文件），准备演示如何在人类点开 `Files changed` 之前，先用 `/code-review` 把代码质量拉高一个量级。
- **核心观点与判断法则**：
  1. **自动化评审必须“主动修”，绝不能“只留评”**：在 `Automated Checks → Automated Review → Human Review` 三段管线中，自动化评审的目标是优化人工评审的 **Speed（速度）** 与 **Priority（优先级）**。如果 Agent 只输出一堆 Review Comment 让人自己去改，反而会让整体交付**更慢**；正确姿势是在 Prompt 里直接加一句 **`and fix what you find`**，只把含糊/拿不准（*"a little bit iffy"*）的边界决策升级给人类。
  2. **双轴缺一不可——Spec 轴专抓“偷工减料”**：代码实现复杂度高，实现 Agent 经常在隐蔽处走捷径（shortcuts）。必须给 `/code-review` 传入书面 Spec（本课为从 Gist 导入的 Issue `#35`），让 **Standards 轴**和 **Spec 轴**分别核查，才能把需求偏离与越界实现一起揪出来。
  3. **务实前提**：现实开发里并非每次都有书面 Spec（比如直接从 Grilling 进入实现），没 Spec 时可只跑 Standards 轴；但只要手里有 Spec，务必显式喂给审查技能。
- **练习操作链路**：`/clear` 清空上下文（开启 `auto mode`） → 用 `gh issue create` 从 Gist 导入 `Spec: Bookmarks and Notes` 生成 **Issue `#35`** → 发出组合指令 `/code-review PR #34 And fix what you find. The original spec is issue number 35`。
- **最容易漏掉的隐形细节**：在 `00:00` 展示的 PR `#34` 摘要里，最后一行赫然写着 `<InstructorStudentRoster>: + Student notes`——而 `01:22` 的 Spec 明确写着 Notes 仅限 *"for themselves and nobody else"*（私有），这个「讲师偷看学生私密笔记」的严重隐私漏洞就藏在第一帧的 PR 简介里，将在 `042` 被双轴审查当场抓包。

---

## 🧠 核心脉络与深度拆解

### 1. 目标演练场：一份“暗雷密布”的 Draft PR（`00:00–00:20`）
- 仓库为课程示例项目 `ai-hero-dev/cohort-005-project`，目标 PR 是 **`PR #34: Add bookmarks and notes in one diff`**（Draft 状态，从 `pr/seed-bookmarks-notes-diff` 合向 `pr-base/seed-bookmarks-notes-diff`，1 个 commit、改动 11 个文件）。
- PR 摘要概括了四块表面功能：
  1. `<LessonViewer>`（`app/routes/courses.$slug.lessons.$lessonId.tsx`）：新增 `<BookmarkToggle>`（`intent=toggle-bookmark`）与 `<LessonNote>`（`intent=save-note`，**并擅自实现了“空文本删除笔记”**）。
  2. `<Sidebar>`：为 Students 新增 `Saved -> /saved` 入口。
  3. `<Saved>`（`app/routes/saved.tsx`）：分别按最新收藏/最近编辑列出 Bookmarks 与 Notes。
  4. `<InstructorStudentRoster>`：**擅自新增了 `Student notes` 展示讲师可见的学生笔记**。
- Matt 在 Claude Code（`v2.1.295`，`Opus 5.5 · Claude Max`，开启 `auto mode`）中先执行 **`/clear`** 确保干净上下文，再键入 `/code-review PR #34` 并补上关键的下半句：**`and fix what you find.`**。

### 2. 主动修复哲学：为什么“只评论的 AI Review”反而拖慢团队？（`00:20–00:52`）
- Matt 回顾了三层验证管线与人类评审的两个优化维度：
  - **三层管线**：`Automated Checks`（确定性检查） → `Automated Review`（AI 审查） → `Human Review`（人工审查）。
  - **Human Review 优化双维度**：
    - **Speed**：让真正的人工审查动作更快；
    - **Priority**：减少花在琐碎 PR 上的时间，把精力集中在高风险/重要 PR 上。
- **反直觉洞察**：市面上大量 AI PR Review Bot 的默认模式是“在 GitHub PR 上刷屏留 20 条评论”。这种只提意见不动手的做法，实际上把「读评论 → 判断真伪 → 自己改代码 → 重推重测」的苦差事全甩给了人类，**反而降低了 Human Review 的速度**。
- **正确人机分工**：让 Automated Review **直接修复所有明确违规与缺陷**，只把「模棱两可、需要产品/架构拍板（*"a little bit iffy or it's not quite sure"*）」的条目整理成决策清单交给人类。

### 3. 激活第二条轴：准备书面 Spec Issue `#35`（`00:52–01:56`）
- 回顾 `.agents/skills/code-review/SKILL.md` 的两条正交审查轴：
  - **Standards**：代码是否符合本仓库文档化的编码规范（以及内置异味基线）？
  - **Spec**：代码是否忠实实现了原始 Issue / PRD / Spec 的要求？
- **为什么要强绑 Spec**：实现代码是一件高上下文压力的复杂任务，实现 Agent 往往会在边界条件、权限校验或 UI 位置上“抄近道（takes shortcuts it shouldn't have taken）”。仅靠看代码很难察觉“少做了一个需求”或“多做了一个越界功能”，必须对照原始 Spec 才能发现。
- **务实免责**：Matt 明确指出，并不是每个任务都有书面 Spec——很多小需求会直接从 Grilling 对话进入实现；但只要手里有 Spec，就应该把它连同 PR 一起交给 `/code-review`。
- **导入 Spec 实战**：Matt 展示了一段标准 `to-spec` / `to-tickets` 风格的 `Spec: Bookmarks and Notes`（明确规定 Bookmark 是无标题、无自定义排序的课节标记，每个 Student 每节课至多一个；Note 对撰写者严格私有；Lesson 标题旁放收藏开关、视频下方放笔记框），并用一行 `gh issue create` 命令直接从 Gist 拉取原文建出 **Issue `#35`**，随后在 Prompt 里补上 `The original spec is issue number 35.`。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实命令与组合 Prompt

**① 从 Gist 一键创建 Spec Issue（`01:28`）：**
```bash
gh issue create \
  --title "Bookmarks and Notes" \
  --body "$(gh gist view ab4bc7adcc8a473054fdd9221d20359f --raw --filename bookmarks-and-notes.md)"
```

**② 发起双轴审查 + 主动修复的完整起手式（`00:11`–`01:40`）：**
```text
/clear
/code-review PR #34 And fix what you find. The original spec is issue number 35.
```
> 注意三个要素缺一不可：**目标 PR/基线（`PR #34`）** + **授权主动修复（`And fix what you find`）** + **书面 Spec 锚点（`issue number 35`）**。

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/code-review/SKILL.md` 与 `docs/engineering/code-review.md`：
- **核心设计高度一致**：
  - `SKILL.md` 明确要求 **Standards** 与 **Spec** 两条轴作为**并行独立子 Agent（fresh context window）**执行，避免一条轴的判断污染另一条轴，且汇总时**禁止合并或跨轴重排**。
  - Spec 源查找按固定优先级执行：① commit message 中的 Issue 编号（依赖 `/setup-matt-pocock-skills` 生成的 `docs/agents/issue-tracker.md`） → ② 用户显式传入的路径/参数 → ③ `docs/`、`specs/`、`.scratch/` 下与分支/功能同名的文档 → ④ 询问用户（若无 Spec 则跳过 Spec 子 Agent 并如实标注 `"no spec available"`，绝不脑补需求）。
- **官方源码与视频演练的关键区别（易踩坑点）**：
  1. **`code-review/SKILL.md` 本身是纯只读报告技能**：最新 `SKILL.md` 的最后一步（Step 5 Aggregate）只负责分栏输出 `## Standards` 与 `## Spec` 报告，**默认并不会改代码**！你在视频中看到的“自动修复行为”，完全是由 Matt 在 Prompt 里显式追加 **`and fix what you find`** 触发的。
  2. **干净会话的官方定论**：Matt 在 `00:11` 先敲 `/clear` 并非随手习惯——官方文档直白指出：*"Same context reviewing itself isn't review, it's confirmation bias with a slash command."*（在写代码的同一个上下文里自审，不是代码审查，只是披着斜杠命令外衣的确认偏误。）
  3. **Claude Code 内置同名命令冲突（官方高亮警告）**：Claude Code 自带同名内置技能 `/code-review`（侧重找代码里的空指针、竞态、越界 Bug，而非 Standards + Spec 双轴审查）。官方建议在 `~/.claude/settings.json` 中设置 **`"disableBundledSkills": true`**，既消除重名遮蔽又省上下文；否则在未加前缀时会发生不可预测的覆盖。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Proactive Auto-Fix Review（主动修复式审查）** | 要求自动化评审 Agent 对明确的规范/Spec 缺陷直接改代码并通过验证，仅将含糊或需拍板的边界决策升级给人类的协作模式，旨在提升 Human Review Speed。 | `Comment-only Review Bot`（只留评不动手） |
| **Two-Axis Review（双轴代码审查）** | 将代码审查硬拆为 **Standards（是否写得对）** 与 **Spec（是否做了对的事）** 两条正交轴，由两个独立上下文子 Agent 并行执行且不合并重排的机制。 | `Single-pass Generic Review` |
| **Bookmark / Note（Cadence 业务词）** | Cadence 中学生挂载到课节的两个私有轻实体：`Bookmark` 是无标题、无自定义排序的课节书签（每人每课至多一个）；`Note` 是严格仅对撰写学生本人私有的课节笔记。 | `Saved item`（`GLOSSARY.md` 中对 Bookmark 的禁用词）, `Public comment` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **衡量 Automated Review 好坏的唯一标尺是“是否帮人类省时间”**：只抛一长串评论让人类去擦屁股的 AI Review 是负收益；能直接修掉 80% 确定性问题、把 20% 模糊取舍浓缩成清晰选项的才是正收益。
2. **用独立干净上下文跑审查**：永远在 `/clear` 后的新会话中发起 `/code-review`，切断实现会话的确认偏误。
3. **没有 Spec 就不编造 Spec，有 Spec 必传 Spec**：实现 Agent 偷工减料或越界发挥（Scope Creep）往往看不出语法毛病，唯有 Spec 轴能将其一网打尽。

### 可直接复用的操作清单
- [ ] 在 `~/.claude/settings.json` 中检查是否配置 `"disableBundledSkills": true`，避免 Claude Code 内置 `/code-review` 与 `mattpocock/skills` 的双轴 `/code-review` 撞名。
- [ ] 确认仓库已通过 `/setup-matt-pocock-skills` 配好 `docs/agents/issue-tracker.md`，让 `/code-review` 能直接通过 `gh` 读取 GitHub Issue。
- [ ] 每次 PR 提交给人审之前，新开会话直接套用下方模板跑一轮自净：

```text
/clear
/code-review <PR编号或目标分支如 main> And fix what you find. The original spec is <Issue编号或spec文件路径>. Only escalate genuine judgement calls or spec ambiguities to me.
```

---

## 🔍 批判性思考 & 时效性提醒

- **适用边界——什么时候不该加 `and fix what you find`？**
  当 PR 处于“探索性草稿”或你尚未信任团队的 `CODING_STANDARDS.md` / Spec 质量时，让 Agent 直接动手修可能会把有争议的改动一股脑推成大 diff。**最佳实践**：首次在一个新仓库跑 `/code-review` 时先只读看报告，确认规则与 Spec 靠谱后再放开 `and fix what you find`（且在 `045` 中我们还会看到一个隐藏暗坑——**修复提交本身默认没有被再审一遍**）。
- **“Spec 轴依赖 Spec 质量”的硬约束**：
  官方 `docs/engineering/code-review.md` 直言：Spec 轴能抓多准，完全取决于上游 `to-spec` / `to-tickets` 写得多清晰。如果 Issue 里只有一句话 *"Add bookmarks and notes"*，Spec 子 Agent 就无从抓出“笔记框该放视频下还是正文下”、“字数上限是 2000 还是 5000”这类精确偏离。
- **生态与 Harness 演进提醒**：
  在 Claude Code 中使用 `auto mode` 配合 `and fix what you find` 时，仍需留意 `docs/engineering/code-review.md` 记录的已知开源 Bug——部分 Harness 下 Standards/Spec 子 Agent 可能递归再次调用 `/code-review` 导致子 Agent 扇出爆炸；无人值守运行时建议留意并发子 Agent 数量，或在自定义副本的 sub-agent brief 末尾加一句禁止递归调用的护栏。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)
- [mattpocock/skills — `docs/engineering/code-review.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md)
- 上一课：[040 - The _code-review Skill（双轴代码审查技能）](./040-the-code-review-skill-双轴代码审查技能.md)
- 下一课：[042 - Testing Out The Code Review Skill Solution（试用代码审查技能实战解答）](./042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md)
