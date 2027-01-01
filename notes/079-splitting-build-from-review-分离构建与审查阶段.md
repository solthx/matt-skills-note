# 079 - Splitting Build From Review（分离构建与审查阶段）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `079 Splitting Build From Review.mp4` |
| **视频时长** | `00:48` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `agent:review` 标签, `/code-review`, `.github/workflows/agent-review.yml` |
| **前置 / 关联课次** | 上一课：[078 Your First Implementer Solution（第一个自动实现者实战解答）](./078-your-first-implementer-solution-第一个自动实现者实战解答.md) ｜ 下一课：[080 Splitting Build From Review Solution（分离构建与审查实战解答）](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md) |
| **一句话结论（TL;DR）** | 48 秒工厂流水线衔接与练习布置短片：点明 Draft PR `#3` 虽然已通过第一关 **Automated Checks**，但在跑完第二关 **Automated Review** 前绝不能交给人审；引入 `agent:review` 标签触发独立 `code-review` 流水线（自动修能修的 + 将 PR 从 `Draft` 升为 `Open`），核心实现与实战抓包全在 `080`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长仅 `00:48`，是一支标准的 **Problem / 练习布置过渡短片**：快速扫一眼刚建好的 Draft PR `#3`、重温 8 秒的三层评审幻灯片、交代 `agent:review` 标签的三件事，随后请你动手打标签观察。
- 全片没有任何代码展开、日志排障或人机博弈，所有信息已在本笔记完整提炼。高频 Coding Agent 工程师**可直接跳过原视频**，直奔干货密度极高的 [080 Splitting Build From Review Solution](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:14` | 检视 Draft PR `#3` 状态 + 重温三层评审门禁幻灯片 | 与 [036](./036-the-three-kinds-of-review-三种代码评审层级.md) 完全同源的三层漏斗，文字 10 秒读完 |
| `00:14–00:48` | 介绍 `agent:review` 标签触发的 3 个动作与动手练习要求 | 纯操作布置，真正的架构精髓与惊艳抓虫全在 `080` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 45 秒读完这一节，即可完全替代这 48 秒原片并无缝衔接 `080`。

- **背景与要解决的问题**：上一课（`078`）的无人值守 Implementer 刚刚在 `mattpocock/cohort-005-project-fork-2` 上建出了 Draft PR `#3`（`Lesson notes look like garbage.`，`1` commit，`22` files，`+1,620 -1,365`）。仓库里的确定性检查已经全绿，但为什么它还停留在 **`Draft`** 而不能交给人审？
- **核心观点与判断法则**：
  1. **三层质量门禁缺一不可**：PR 从机器产出到合入 `main` 必须依次跨过三道闸门——① **Automated Checks**（确定性检查，检查代码客观质量）→ ② **Automated Review**（LLM-as-a-judge，派独立 Agent 审查产出）→ ③ **Human Review**（人类工程师最终拍板）。
  2. **`Draft → Open` 是 Automated Review 的通关印章**：Implementer 完成后只代表第 ① 关通过，此时 PR 保持 `Draft` 状态以免打扰人类；只有独立审查流水线跑完，才由机器自动把 PR 转为 `Open`（Ready for human review）。
  3. **`agent:review` 标签的三段式契约**：给 PR 贴上 `agent:review` 会自动触发三件事——① 在该 PR 上运行 `code-review` Skill；② **直接在 PR 分支上尝试修复它能修的问题**（不是只留一堆评论丢给人）；③ 完成后将 PR 从 `Draft` 转为 `Open` 交棒给人类。
- **练习动作**：给 Draft PR `#3` 贴上 `agent:review` 标签，切到 GitHub Actions 细读被触发的 Workflow 配置与 Prompt，观察审查与自动修复全过程，最后验收转为 `Open` 的 PR。
- **最容易漏掉的隐形细节**：PR `#3` 此时右侧栏同时挂着 `Reviewers: Copilot (Balanced)` 与 `Labels: None yet`，而 Matt 强调不要把它当成一个只会留言的普通 PR Review Bot——自主工厂里的第二阶段必须**能改代码、能提 Commit、能推进 PR 状态机**。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么 Implementer 跑通检查后，PR 仍停在 `Draft`？（`00:00–00:14`）
打开 PR `#3`（`agent/issue-1-39446275038` → `main`），能看到 Builder 交出的完整摘要：
- 依据 Lesson 18 反馈按钮提交的原始 Issue，把 `<LessonNote>`（`app/components/lesson-note.tsx`）重做成与 `Questions & Discussion` 卡片一致的视觉风格，移到课程正文、`<QuizSection />` 与 `Mark complete / Up next` 下方、紧贴 `<CommentThread />` 上方；
- 新增深模块 `app/modules/lesson-notes`（`describeNoteDraft()` 输出 `length`、`tooLong`、`unsaved`、`canSave`）；
- 为满足 `5,000` Token Pre-commit Hook，把原本 `~13,800` Token 的路由数据逻辑拆到 `app/modules/lesson-viewer/`（`course.server.ts` 等）。

表面看测试、类型、变异测试和截图全部过关，但它仍故意锁在 **`Draft`** 状态——因为按照三层质量漏斗：

```text
1. Automated Checks  ──▶ Deterministic checks that check on the quality of the code.  [✅ 已在 Build 阶段通过]
2. Automated Review  ──▶ LLM-as-a-judge checks, where you run an agent on the output. [⏳ 尚未执行 → 锁在 Draft]
3. Human Review      ──▶ A human, checking the code.                                  [🔒 等 Review 转 Open 后接入]
```

**核心设计原则**：不要把只过了第 1 关的半成品直接推到人类审阅队列里。Draft 状态在 GitHub 上天然充当了“工厂内部加工区”与“人类待审区”的物理分界线。

### 2. 用 `agent:review` 启动独立的第二工厂工序（`00:14–00:48`）
仓库已经预置了 `agent:review` 标签（由 [077](./077-your-first-implementer-你的第一个自动实现者.md) 的 `gh label create` 脚本一次性建好）。打上该标签后，工厂进入第二道独立工序：
1. **运行 `code-review` Skill**：沿 Standards（规范）与 Spec（需求）双轴审视 PR `#3`；
2. **主动修复（Proactive Auto-Fix）**：在 PR 分支上直接修掉它发现且能确定的问题并提交（延续 [041](./041-testing-out-the-code-review-skill-试用代码审查技能.md) 的核心理念：只留评不修等于把苦力转嫁给人类）；
3. **自动交棒（Draft → Open）**：审完修完后自动把 PR 标记为 Ready for review（`Open`），通知人类进入第 3 关。

Matt 给出的练习要求一如既往地强调**白盒理解**：不只是“贴个标签等结果”，而是要**打开被触发的 GitHub Action 源码与日志**，弄懂 Build 与 Review 为什么以及如何在工程上被彻底隔离。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 本课状态流转速览

```text
[Issue #1]
   │  + label: agent:implement
   ▼
[Build Stage: agent-implement.yml]
   │  Automated Checks (Lint / Types / Tests / Mutation / Pre-commit Hook) ✅
   ▼
[PR #3 (Draft)]  ◀── 停在此处，不打扰人类审阅者
   │  + label: agent:review   (本课练习触发动作)
   ▼
[Review Stage: agent-review.yml]
   │  1. Run code-review skill (Standards + Spec)
   │  2. Fix findings directly on PR branch
   │  3. Mark PR Draft ──▶ Open
   ▼
[PR #3 (Open)]   ──▶ 进入 Human Review
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 [`docs/engineering/code-review.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md) 与 [`skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)：
- **为什么必须拆成两道独立工序，官方 FAQ 给出了最毒舌的一针见血总结**：
  > *"Same context reviewing itself isn't review, it's confirmation bias with a slash command."*（在同一上下文里自己审自己不是代码审查，只是披着斜杠命令外衣的确认偏误。）
- **本地 vs 远程的进化**：官方 `skills/engineering/implement/SKILL.md` 在本地单会话收尾时仍会原地调用 `code-review`，官方 `docs/engineering/code-review.md` 已经明确建议——想要真正独立的审查，应当在新开的干净会话中单独跑 `/code-review`。而远程自主工厂把这一原则直接固化到了 CI 架构级：**用两次完全独立的 GitHub Actions Job（`agent-implement.yml` 与 `agent-review.yml`）在物理上切断构建与审查的上下文共享**。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Build–Review Separation（构建与审查分离）** | 将代码生成（Implementer）与代码审查（Reviewer）拆分为两个完全独立、不共享会话记忆的工厂工序，以消除写代码者的确认偏误。 | 同会话自审（Self-Review in same session） |
| **`agent:review` Trigger（自动审查触发标签）** | 贴在 Draft PR 上用于触发远程 `code-review` 流水线的 GitHub 标签，执行审查、在分支上直接提交修复并把 PR 从 `Draft` 转为 `Open`。 | Comment-only PR Bot |
| **Draft-to-Open Gate（草稿转正式门禁）** | 以 GitHub PR 的 `Draft` 状态隔离尚未通过 Automated Review 的机器代码，仅在独立审查 Agent 完成后自动切换为 `Open` 交由 Human Review 的流程门禁。 | 直接向团队发 Ready PR 通知 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **自动化检查全绿 ≠ 可以交给人审**：确定性检查（Automated Checks）抓不住状态 Bug、需求偏航、绕过规范的投机取巧（如乱加 Lint 豁免）；未过 Automated Review 的 PR 应一律停留在 `Draft`。
2. **好的 Automated Review 必须带“动手权”**：把纯评论机器人的清单甩给人类，只会把 Human Review 拖得更慢；工厂第二阶段应该直接把确定性缺陷修成新 Commit 叠在分支上，只把需要做取舍的决策留给人类。

### 可直接复用的操作清单
- [ ] 在团队的自主 Coding Agent 流水线中强制约定：**Implementer 只准建 Draft PR，Reviewer 跑完后才执行 `gh pr ready`**。
- [ ] 避免让同一个 Agent 会话在写完代码后就地自审即交差；即使在本地手工使用 `/code-review`，也在 `/clear` 后的全新上下文中启动。

---

## 🔍 批判性思考 & 时效性提醒

- **为什么要手动贴 `agent:review`，而不是 Implementer 跑完自动链式触发？**
  在学习与调试工厂的早期阶段（`078–082`），刻意把 `agent:implement` 和 `agent:review` 拆成两次手动贴标签，是为了让工程师能逐段打开黑盒、看清每一段的产物与边界；等单段都调稳后，课程在后续 **`085 Chaining The Whole Factory`** 才会把探索、实现、审查串成全自动流水线。
- **警惕“第三方通用审查 Bot（如右侧的 Copilot Reviewer）”与自建工厂 Reviewer 的定位差异**：
  通用审查 Bot 往往不读你仓库定制的 `CODING_STANDARDS.md` 与原始 Issue Spec，也不具备在分支上直接修代码并跑通 `npm run check` 的闭环能力——因此它在自主工厂里无法替代基于 `code-review` Skill 的可写分支 Reviewer。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)
- [mattpocock/skills — `docs/engineering/code-review.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md)
- 上一课：[078 - Your First Implementer Solution（第一个自动实现者实战解答）](./078-your-first-implementer-solution-第一个自动实现者实战解答.md)
- 下一课：[080 - Splitting Build From Review Solution（分离构建与审查实战解答）](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md)
- 前置理论：[036 - The Three Kinds Of Review（三种代码评审层级）](./036-the-three-kinds-of-review-三种代码评审层级.md) ｜ [040 - The /code-review Skill（双轴代码审查技能）](./040-the-code-review-skill-双轴代码审查技能.md)
