# 078 - Your First Implementer Solution（第一个自动实现者实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `078 Your First Implementer Solution.mp4` |
| **视频时长** | `05:40` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `@ai-hero/sandcastle`, `agent:implement` / `agent:in-progress` / `agent:blocked` 标签, `pr` skill, `agent-browser`, `.github/workflows/agent-implement.yml` |
| **前置 / 关联课次** | 上一课：[077 Your First Implementer（你的第一个自动实现者）](./077-your-first-implementer-你的第一个自动实现者.md) ｜ 下一课：[079 Splitting Build From Review（分离构建与审查阶段）](./079-splitting-build-from-review-分离构建与审查阶段.md) ｜ [080 Splitting Build From Review Solution](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md) |
| **一句话结论（TL;DR）** | 拆解自主软件工厂首条全自动流水线 `Agent — Implement A Ticket`：单标签 `agent:implement` 触发无令牌隔离的 Sandcastle Implementer（耗时 `10m 45s`），硬扛 Husky `5,000` Token 单文件限制拆路由、跑满 `675` 测试 + `100%` 变异测试 + `agent-browser` 三视图复验，最终由外层 Workflow 自动开出带 Before/After 截图与 `Merge Danger` 的 Draft PR `#3`，同时暴露了原始标题继承与新抽模块零单测两个典型短板。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一次 `05:40` 的**端到端无人工介入 CI 工厂首秀复盘**（而非互动式 Live Steering）。核心架构——`.github/workflows/agent-implement.yml` 的 16 步编排、三凭证隔离机制、`implement.ts` 完整源码、`prompt.md` 全文、以及 Draft PR `#3` 的每一处优点与缺陷——均已在下文无损还原。
- 如果你已经熟悉 GitHub Actions 与 Claude Code 无头运行模式，读完本笔记即可直接吸收 **95% 以上**的工程设计；但如果你第一次把 Coding Agent 放到远程 CI 里跑完整闭环，非常值得花 **2 分钟定向跳看** `03:02–05:21`，亲眼感受 Agent 在无人值守日志里撞上 `5,000` Token Pre-commit Hook 后如何自我拆文件、重跑全套 `agent-browser` 验收，并自动生成带截图对比的 Draft PR。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:52` | 给 Issue `#1` 贴 `agent:implement` 标签、跳过其他 Workflow、实时日志流 | 常规 GitHub Actions 触发界面，文字已覆盖，可跳过 |
| `00:52–02:27` | 通读 `.github/workflows/agent-implement.yml`、`implement.ts` 与 `prompt.md` | **按需跳看**：若想对照文件结构看三把密钥隔离与 Husky 校验位置可快速扫过；全文源码已完整收录在下文 |
| `03:02–04:15` | 实时日志追踪：撞上 `5,000` Token 限制拆出 `lesson-viewer/`、复测全/测验/锁定三视图 | **最值得看**：建立“远程 Agent 被确定性 Hook 倒逼重构后还会主动重测浏览器”的体感信任 |
| `04:20–05:40` | 审阅 Draft PR `#3`（Before/After 截图、`Merge Danger`、原始标题与零测试隐患） | **值得跳看**：直观看清无人值守 Implementer 产出的真实质量边界，为下一课引入独立 Reviewer 埋下伏笔 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 5 分 40 秒工厂实录的全部核心架构与实战细节。

- **背景与要解决的问题**：在 [077](./077-your-first-implementer-你的第一个自动实现者.md) 中，Matt 用 DevUI 提了首条测试反馈 Issue `#1`（`Lesson notes look like garbage.`）并配齐 9 个工厂标签。本课给 Issue `#1` 贴上 `agent:implement`，完整拆解首次无人值守远程构建如何跑通并交出 Draft PR `#3`。
- **核心观点与判断法则**：
  1. **构建去人化，合并留人审（Always Open a Draft PR）**：给 Issue 打一个 `agent:implement` 标签即触发，不靠评论指令或 `@mention`；流水线**永远只开 Draft PR**——我们从 *Build* 环节移除了人工检查点，但绝不从 *Merge* 环节移除。
  2. **最小权限凭证三分离（Zero-Token Agent Isolation）**：Agent 进程（`Build the ticket` 步骤）只拿 `CLAUDE_CODE_OAUTH_TOKEN`，**绝不注入 `FACTORY_PAT`**；它只能在临时 GitHub Actions VM（`noSandbox()`）内改文件并走本地 `git commit`（被迫接受 Pre-commit Hook 拷打），所有 `git push`、上传图片与开 PR 全部交给可读可审计的外层 Workflow 步骤。
  3. **三道结构性防作弊护栏**：Workflow 显式校验 `core.hooksPath == ".husky/_"` 防止 Hook 未装好静默跳过；`prompt.md` 封杀 `--no-verify` 与篡改 `.husky/` / `.github/`；提交后由 `Check the agent committed` 检查 `git rev-list --count "$BASE..HEAD"`，**0 提交直接报红失败**，杜绝“绿灯空跑”。
  4. **确定性 Hook 倒逼架构拆分 + 强验证闭环**：Implementer 先装 `agent-browser` 拍 Before 截图、在 `app/modules/lesson-notes/lib/draft.ts` 写深模块（`describeNoteDraft()` + 7 单测，总测试 `668 → 675`，变异测试 `100%` `23/23` 击杀）；提交时两次撞上 `5,000` Token 单文件上限（先是 `lesson-note.tsx`，后是约 `13,800` Token 的路由 `courses.$slug.lessons.$lessonId.tsx`），被迫拆分出 `app/components/lesson/` 与 `app/modules/lesson-viewer/` 将路由压到 `~4,100` Token，随后又自主重跑 `npm run build` 并用浏览器逐一验证全量/测验/锁定三视图。
  5. **Implementer 单跑的真实短板**：总耗时 `10m 45s`（Agent 占 `9m`）交出 Draft PR `#3`（`22` 文件，`+1,620 -1,365`），虽附上 S-tier Before/After 截图与诚实的 `Merge Danger`（`Door: two-way`，`Blast Radius: lesson-page`），但仍存在两个明显缺口——**PR 标题照抄吐槽式 Issue 原名**，以及为过 Hook 临时拆出的 **`app/modules/lesson-viewer/` 零单元测试**。
- **关键实战链路回放**：贴 `agent:implement` 标签 → Workflow 挂载 `agent:in-progress` + 迁库造种子 + 校验 Husky → 无 GitHub 令牌的 Sandcastle Agent 读 `/tmp/ticket.md` 拍 Before 图、建深模块并过 `100%` 变异测试 → 两次撞 `5,000` Token Pre-commit Hook 被迫拆路由 → 重跑构建与三视图浏览器复验并提交 → 外层校验提交数、传图、开 Draft PR `#3`、回帖报喜并摘掉 `agent:in-progress`。
- **最容易漏掉的隐形细节**：为什么需要单独配 `FACTORY_PAT` 而不能复用默认 `GITHUB_TOKEN`？不仅因为默认 `GITHUB_TOKEN` 开 PR 受限，更致命的是**默认 `GITHUB_TOKEN` 贴上去的标签不会触发下游 GitHub Actions Workflow**——没有 `FACTORY_PAT`，后续工厂多阶段串联（Implement → Review）根本链不起来！

---

## 🧠 核心脉络与深度拆解

### 1. 标签驱动的状态机与并发可观测性（`00:00–00:52`）
- **单标签触发契约**：给 Issue `#1` 贴上 `agent:implement` 后，`Agent — Implement A Ticket` 立即进入 `In progress`，同仓库监听其他标签的 `Agent — Explore The Tickets` 与 `Agent — Implement A Spec` 在 `1s` 内静默跳过。没有评论斜杠命令、没有 `@bot` 暗号，降低人类触发摩擦。
- **生命周期标签（Label State Machine）**：
  - 启动时立即挂上 `agent:in-progress`（黄色），方便团队在多个任务并发跑工厂时一眼分辨谁在施工；
  - 失败时由 `Mark blocked on failure` 挂上 `agent:blocked`（红色，Issue `#1` 时间线上可见此前调试失败留下的红标）；
  - 结尾无论成败，必定执行 `Always remove in-progress`（`gh issue edit "$ISSUE_NUMBER" --remove-label "agent:in-progress" || true`），避免异常退出留下僵尸状态。
- **流式日志**：进入 `Build the ticket` 后，Claude Code 的每一步工具调用（读 `agent-browser.md`、查 `sqlite3 data.db`、调 `POST /api/switch-user`、截 `/tmp/evidence/throwaway.png`）实时输出到 Actions stdout，提供完整的事后审计与 `/retro` 一手数据源。

### 2. `.github/workflows/agent-implement.yml` 的 16 步编排与三凭证隔离（`00:52–01:43`）
Matt 在文件头注释里直接写清了自主工厂的安全与治理契约：

```text
GitHub Secrets 三权分立：
├── GITHUB_TOKEN             ──▶ 仅用于 actions/checkout（最小 permissions）
├── CLAUDE_CODE_OAUTH_TOKEN  ──▶ 仅注入 `Build the ticket` 步骤（供 Claude 订阅认证；API 计费替代项在 shared/common.ts）
└── FACTORY_PAT              ──▶ 仅注入外层 GitHub 动作（读/写 Issues, PRs, Contents, Workflows, Actions）
                                 ※ 严禁传给 Agent 步骤！避免 Agent 绕过流程直接 Push 或开 PR
```

完整的 16 步流水线骨架把**不可信的 LLM 执行**夹在**确定性的前后置工程护栏**中间：
1. **前置状态与环境（Steps 1–8）**：`Transition labels`（挂 `agent:in-progress`）→ `Checkout` → `Setup Node.js 22`（带 `cache: npm`）→ `npm ci` → 全局安装 `@anthropic-ai/claude-code` → **`Migrate and seed the database`**（每次跑起一份一次性全新 SQLite，因为半数检查依赖真实库）→ **`Open the branch`**（设置 `git config user.name "agent-factory[bot]"`、记录 `base=$(git rev-parse HEAD)` 到 `$GITHUB_OUTPUT`、**强校验 `core.hooksPath == ".husky/_"`**）→ `Read the ticket`（拉取 Issue 及有写权限者的评论写入 `/tmp/ticket.md`）。
2. **受限的 Agent 执行（Step 9）**：`Build the ticket` 运行 `npx tsx .sandcastle/agent-workflows/implement/implement.ts`。
3. **后置核验与交付（Steps 10–16）**：**`Check the agent committed`**（检查 `$BASE..HEAD` 提交数，`0` 则打印 `git status --short` 并 `exit 1`）→ `Verify` → `Push` → `Open the draft pull request`（自动上传 `/tmp/evidence/*.png` 并将 `/tmp/pr-body.md` 写进 Draft PR）→ `Mark blocked on failure` → `Report back on the ticket`（回帖附日志与 PR 链接）→ `Always remove in-progress`。

### 3. Sandcastle 封装与「不给 Agent 令牌」的隔离边界（`01:40–02:26`）
- **为什么在 CI 里用 `noSandbox()`？** 因为整个 GitHub Actions Runner 本身就是阅后即焚的临时虚拟机（Ephemeral VM），嵌套容器沙箱徒增复杂度；真正的安全边界转向了**凭证隔离**与**确定性外层脚本**。
- **为什么让 Agent 自己 `git commit` 却不让它 `git push`？**
  - 让它自己 `git commit`，是为了让仓库的 **Husky Pre-commit Hook 真正咬在 Agent 身上**——被拒之后由 Agent 自己修到过为止；
  - 扣留 `FACTORY_PAT` 不让它 `push` 或 `gh pr create`，是把所有对外副作用收口到静态、可审查的 YAML 步骤里（外层同时保证开的一定是 **Draft** PR、图片按规则托管、空提交一定变红）。

### 4. 真实执行轨迹：被 Pre-commit Hook 逼出重构与超预期自检（`02:44–04:15`）
整趟 Run 耗时 `10m 45s`（其中 `Build the ticket` 占 `9m`），清晰展现了“好环境 + 紧闭环”如何约束自主 Agent：
1. **先抓现状证据**：安装 `agent-browser`，调 `POST /api/switch-user`（`userId: '5'`）切到已报名学员，打开 `/courses/introduction-to-typescript/lessons/18`（`1400×900`）拍下 `/tmp/evidence/before.png` 与笔记/讨论区特写。
2. **先写深模块再过全量检查**：新增 `app/modules/lesson-notes/lib/draft.ts`（`NoteDraft`、`describeNoteDraft()`）与 7 个单测；`npm run check`（`675` 测试全绿、typecheck、boundaries、oxlint、biome format 全过）+ `npm run test:mutation`（`lesson-notes` 达成 **`100%`、`23/23` mutants killed**）。
3. **两次撞墙 `5,000` Token 单文件上限**：
   - 第一次 `app/components/lesson-note.tsx` 超限 → 拆出 `NoteHeader()` 等子组件；
   - 第二次因为改动了原本高达 `~13,800` Token 的路由文件 `app/routes/courses.$slug.lessons.$lessonId.tsx`，提交被 Husky 拒之门外 → Agent 顺手把 UI 子组件拆到 `app/components/lesson/`（`locked-lesson.tsx`、`lesson-breadcrumb.tsx` 等），把数据查询函数迁到 `app/modules/lesson-viewer/`（`course.server.ts` 等），把路由压到 `~4,100` Token 才成功提交。
4. **令 Matt 动容的细节（`03:35–04:10`）**：做完大规模文件拆分后，很多人类工程师可能看单测绿了就收工，但 Agent 跑完 `npm run build` 后，又打开 `agent-browser` 挨个复验了 **Full 视图（Lesson 18）、Quiz 视图（Lesson 3，`"Best score: 100%, Retake"`）、Locked 视图（`userId: '20'`）**，并真实敲字验证 `"Unsaved changes"`、`"50 / 2000"`、点击保存出现 `"Saved just now"` 以及 `agent-browser errors` 零报错。
   - *注*：Actions 收尾时 `Post Setup Node.js 22` 报了一条无害警告 `Unable to reserve cache with key node-cache-Linux-x64-npm-...`，是因为并发被跳过的其他 Workflow 抢占了同一个 npm 缓存键。

### 5. 审视 Draft PR `#3`：亮眼交付背后的两处裂缝（`04:10–05:40`）
Draft PR `#3`（分支 `agent/issue-1-39446275038` → `main`，`1` commit，`22` 文件，`+1,620 -1,365`）完全按 `pr` Skill 口吻组织：
- **Summary**：简述样式对齐 `Questions & Discussion` 卡片、加入 `50 / 2000` 字数计数与脏状态禁用保存按钮、贴出 `<FullLesson>` 内联组件 Diff 草图，并交代了 `<5000` Token 路由拆分。
- **Evidence**：直接嵌入已上传到 `private-user-images.githubusercontent.com` 的 Before/After 截图、三视图浏览器实测记录、`675` 测试与 `100%`（`23/23`）变异测试结果。
- **Merge Danger**：标注 `Door: two-way`、`Blast Radius: lesson-page`，并在末尾**诚实自曝风险**——*"I spot-checked the full, quiz and locked views, but nothing tests the moved data functions."* 附带 `Closes #1. Built unattended by this run.`。
- **暴露的两处缺口（直接引出 079–082 的演进）**：
  1. **原始标题照搬**：PR 标题直接继承了用户吐槽式的 Issue 原题 `Lesson notes look like garbage.`，缺少规范化提炼；
  2. **新模块零单测**：为过 `5,000` Token Hook 临时迁出来的 `app/modules/lesson-viewer/` 竟然没有任何单元测试（虽然在 Merge Danger 里坦白了，但仍是质量缺口——这也正是单靠 Implementer 自我把关不够、下一课必须引入冷启动独立 Reviewer 的直接证据）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中真实核心源码还原

**① `.github/workflows/agent-implement.yml` 关键防线片段（`01:49`, `02:27`）：**
```bash
# Step 7: 强校验 Husky 钩子必须处于激活状态，防止静默失效
if [ "$(git config core.hooksPath)" != ".husky/_" ]; then
  echo "::error::The pre-commit hook is not installed (core.hooksPath is '$(git config core.hooksPath)')."
  exit 1
fi

# Step 10: 校验 Agent 至少提交了 1 个 commit，防止“绿灯空跑”
commits=$(git rev-list --count "$BASE..HEAD")
if [ "$commits" -eq 0 ]; then
  echo "::error::The agent finished without committing anything..."
  git status --short
  exit 1
fi
```

**② `.sandcastle/agent-workflows/implement/implement.ts` 完整原文（`02:19`）：**
```ts
import * as path from "node:path";
import * as sandcastle from "@ai-hero/sandcastle";
import { noSandbox } from "@ai-hero/sandcastle/sandboxes/no-sandbox";
import { claudeAgent } from "../shared/common";

// The agent edits files and commits them itself, so the repo's pre-commit
// hook runs on its work and it has to fix whatever the hook rejects. It does
// not push or open the PR, and it holds no GitHub token to do either – the
// workflow steps after this one do, where you can read them.
await sandcastle.run({
  name: "implement",
  agent: claudeAgent(),
  sandbox: noSandbox(),
  logging: { type: "stdout" },
  promptFile: path.join(import.meta.dirname, "prompt.md"),
});
```

**③ `.sandcastle/agent-workflows/implement/prompt.md` 完整原文（`02:27`）：**
```markdown
You are the implementer in this repository's software factory.

Your ticket is /tmp/ticket.md: the issue, then comments from people with write
access, including the explore run's findings. Read those findings before you
open any code. Build the ticket, and only the ticket.

Read CODING_STANDARDS.md.

- Behaviour goes in a deep module under app/modules/, behind an entry point a
  test can call, never inline in a loader.
- Ship tests with the code. End with more passing tests than you started
  with, and none failing.
- `npm run build` must pass too.
- Commit with `git commit` on the current branch. When the pre-commit hook
  rejects a commit, fix the work and commit again. The hook stays as it is:
  no `--no-verify`, no edits to `.husky/`, `scripts/pre-commit.sh` or
  `core.hooksPath`.
- Finish with at least one commit and a clean working tree. The workflow
  pushes and opens the pull request.
- Leave `.github/` untouched.
- When the change shows in the UI, save a before and an after screenshot as
  PNGs in /tmp/evidence/.

Write /tmp/pr-body.md in the voice of the `pr` skill: what the ticket asked
for, what you built, what you deliberately left out. In its Evidence section,
reference each screenshot by its absolute path, e.g.
`![after](/tmp/evidence/after.png)`. The workflow uploads them.
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 的 [`skills/engineering/pr/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md) 与 [`skills/engineering/implement/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement/SKILL.md)：
- **与 `pr/SKILL.md` 高度一致**：`prompt.md` 要求用 `pr` Skill 口吻生成 `/tmp/pr-body.md`，而 Draft PR `#3` 的实际输出精准兑现了 `pr/SKILL.md` 的三段式（`## Summary` 内联组件 Diff 草图 + `## Evidence` S-tier 前后截图与 A-tier 变异测试数字 + `## Merge Danger` 单/双向门与爆炸半径）。
- **与本地 `/implement` 的关键架构分叉**：官方 `skills/engineering/implement/SKILL.md` 面向本地交互式会话，最后一步会在**同一个会话内**调用 `code-review` 并把修复提交叠在顶部；而远程自主工厂的 `implement/prompt.md` **刻意剥离了 review 阶段**——只负责构建并开出 Draft PR，把审查拆给下一课（`079–080`）零共享上下文的独立 `agent-review.yml`！
- **一个值得玩味的反差细节**：注意 `implement/prompt.md` 第 7 行写了 `Read CODING_STANDARDS.md.`，这与官方 `retro/SKILL.md` 及 [040](./040-the-code-review-skill-双轴代码审查技能.md) 强调的“Implementer 承受最大上下文压力，规范留给 Reviewer”略有张力——正如我们在 [082](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md) 将看到的，Implementer 虽然读了 `CODING_STANDARDS.md` 甚至 `wc -c` 算了字节数，依然在 7 分钟后提交时才撞上 `5,000` Token Hook，说明文档提示远不如硬性护栏与简洁的 `AGENTS.md` 预警可靠。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Tokenless Agent Execution（无令牌 Agent 执行）** | 在 CI 工厂中刻意不向 Agent 步骤注入 `FACTORY_PAT` / GitHub 写权限，只允许其本地编辑并通过 Pre-commit Hook 提交，将 Push、传图与开 PR 全部收口到确定性外层 Workflow 步骤的隔离架构。 | 把管理员 PAT 直接透传进 Agent 环境变量 |
| **FACTORY_PAT（工厂专用细粒度 PAT）** | 具备 `Issues`、`Pull requests`、`Contents`、`Workflows`、`Actions` 读写权限的细粒度个人访问令牌，用于突破默认 `GITHUB_TOKEN` 无法触发下游 Workflow 与开 PR 的限制。 | 默认 `GITHUB_TOKEN` |
| **Draft-PR Contract（草稿 PR 契约）** | 自主 Implementer 流水线的硬性交付约束：构建阶段完全无人值守，但产出的 PR 永远先落为 `Draft`（而非直接 `Open` 或自动合并），保留人类在 Merge 前的终审与上游自动审查插槽。 | Auto-merge, 直接开 Ready PR |
| **Empty-Commit Guard（空提交拦截）** | Workflow 在 Agent 运行结束后检查 `git rev-list --count "$BASE..HEAD"` 的确定性断言；若为 `0` 则强制报红失败，防止 Agent 什么都没做却交出“绿灯成功”假象。 | 仅凭退出码 `0` 判定 Agent 构建成功 |
| **Label State Machine（标签状态机）** | 用 GitHub 标签串联工厂触发与可观测性的轻量化机制：如 `agent:implement` 触发、`agent:in-progress` 标示执行中（结束必移除）、`agent:blocked` 标记失败待介入。 | 靠评论关键字或隐式状态轮询 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **外层 Workflow 负责“管权限和管流程”，内层 Agent 只负责“改代码和过 Hook”**：不把 GitHub Token 交给 Agent，既防越权操作（如偷改 `.github/` 或绕过流程强推），也让整个 CI 交付逻辑白纸黑字写在 YAML 里。
2. **Pre-commit Hook 在远程 CI 里比在本地更关键**：本地人还能盯着看，远程无人值守时，唯有让 Agent 自己跑 `git commit` 并在前置步骤校验 `core.hooksPath == ".husky/_"`，才能确保 Lint、边界检查、Token 上限真正卡住每一笔提交。
3. **只读 `ticket.md` 中“有写权限者的评论”是关键防注入设计**：`prompt.md` 明确指出 `/tmp/ticket.md` 只包含 Issue 正文与*有仓库写权限者的评论*，从数据源头隔离了公开仓库里外部路人评论注入恶意 Prompt 的风险。
4. **单靠 Implementer 自律永远不够**：即便这次跑出了 `100%` 变异测试和三视图浏览器复验，它依然留出了未测试的 `lesson-viewer/` 模块——这从实战上证明了“构建与审查分离”的必要性。

### 可直接复用的操作清单
- [ ] 为自主工厂配置独立细粒度 `FACTORY_PAT`（Issues / PRs / Contents / Workflows / Actions 读写），严禁在 `Build` 步骤的 `env:` 中暴露它。
- [ ] 在 CI 跑 Agent 之前显式写入两道防呆门禁：
  ```bash
  # 1) 启动前确认 Git 钩子真的生效
  test "$(git config core.hooksPath)" = ".husky/_" || exit 1
  # 2) 结束后确认真的有新提交
  test "$(git rev-list --count "$BASE..HEAD")" -gt 0 || { git status --short; exit 1; }
  ```
- [ ] 在 Implementer 的 `prompt.md` 中写死三条防逃逸底线：禁止 `--no-verify`、禁止修改 `.husky/` 与 `.github/`、必须带新测试且 `npm run build` 通过。
- [ ] 为工厂设计带 `always()` 清理逻辑的状态标签（`agent:in-progress` 进场加、散场 `|| true` 必删；失败加 `agent:blocked`）。

---

## 🔍 批判性思考 & 时效性提醒

- **关于 `5,000` Token 单文件 Hook 引发的“隐蔽范围蔓延”**：
  本课看似完美地展示了 Agent 被 `5,000` Token Hook 倒逼把 `13,800` Token 巨型路由拆干净，但细看 PR `#3` 的 diff（`22` 文件，`+1,620 -1,365`），为了改一个小笔记卡片样式顺手挪动了 `~1,400` 行代码，且新拆出的 `lesson-viewer/` 零测试。这是存量老仓库引入强约束时的典型阵痛——我们在 [080](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md) 和 [082](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md) 会看到它如何与独立 Reviewer 剧烈冲突，以及如何通过规范与分拆提交化解。
- **关于 `CLAUDE_CODE_OAUTH_TOKEN` 与服务条款/额度边界**：
  课中采用订阅制 OAuth Token 在 GitHub Actions 运行 Claude Code，并注明了 API 计费替代入口在 `shared/common.ts`。在生产团队落地时，务必核查所用模型供应商当时对无头 CI/自动化工厂使用个人订阅 OAuth Token 与按量 API Key 的最新条款及并发限流，避免触发封号或配额突停。
- **何时不该上远程 GitHub Actions 工厂？**
  单次任务冷启动（装依赖 + 装 CLI + 迁库 + 装浏览器 + 跑 Agent）花了 `10m 45s`。对于需求模糊、需要高频来回打磨交互的探索期任务，本地 HITL（`/grill-with-docs` / `/wayfinder`）效率远高于远程 CI；自主工厂最适合**需求边界清晰、测试/浏览器验证闭环完备的常规 Bug 与独立 UI/功能切片**。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/pr/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md)
- [mattpocock/skills — `skills/engineering/implement/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement/SKILL.md)
- 上一课：[077 - Your First Implementer（你的第一个自动实现者）](./077-your-first-implementer-你的第一个自动实现者.md)
- 下一课：[079 - Splitting Build From Review（分离构建与审查阶段）](./079-splitting-build-from-review-分离构建与审查阶段.md)
- 相关回顾：[071 - Verifying Frontend Apps（前端应用自动化验证）](./071-verifying-frontend-apps-前端应用自动化验证.md) ｜ [066 - Mutation Testing（变异测试实战）](./066-mutation-testing-变异测试实战.md)
