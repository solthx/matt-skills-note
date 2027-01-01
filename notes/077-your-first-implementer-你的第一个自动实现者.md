# 077 - Your First Implementer（你的第一个自动实现者）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `077 Your First Implementer.mp4` |
| **视频时长** | `03:43` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `git push --force-with-lease`、`gh label create --force`、`agent:implement`、`.github/workflows/agent-implement.yml`、DevUI `Send feedback` |
| **前置 / 关联课次** | 上一课：[076 Running Your Own Coding Agent](./076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md) ｜ 下一课：[078 Your First Implementer Solution](./078-your-first-implementer-solution-第一个自动实现者实战解答.md) |
| **一句话结论（TL;DR）** | 软件工厂首次“点火试车”练习布置：先牢记黄金法则把本地提交推齐远端 `main`（`git push --force-with-lease`），再通过 DevUI `Send feedback` 故意提一张充满情绪、毫无技术细节的原始用户吐槽 Issue `#1`，一次性 `gh label create --force` 配齐 9 个工厂状态机标签，贴上 **`agent:implement`** 并实时盯盘 Actions 日志验活整条链路。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课属于典型的**练习启动与环境预检短片（Problem Video，3 分 43 秒）**，不包含远程 Agent 跑完后的日志剖析、代码结果与问题复盘（那些全部在下一课 [078 Your First Implementer Solution](./078-your-first-implementer-solution-第一个自动实现者实战解答.md)）。
- 笔记已完整还原全部核心操作与细节——包括远端脱节排查、Issue `#1` 的真实原文、全部 **9 个工厂标签的精确名称/色号/语义表**，以及首次运行的观察重点。看完本笔记即可直接动手点火或直奔 `078`。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:54` | 黄金法则：排查本地与 GitHub `origin/main` 脱节（`1↓ 90↑`）并用 `git push --force-with-lease` 同步 | 核心命令已完整记录，看笔记即可 |
| `00:54–02:34` | 登录 Cadence `lessons/18`，借 DevUI `Send feedback` 按钮提一张非技术吐槽 Issue `#1` | 想顺便看一眼旧版 `Your notes` 卡片长什么丑样可扫 10 秒 `01:20–01:49`，否则直接跳过 |
| `02:34–03:00` | 用 `gh label create --force` 一次性创建全部 9 个工厂标签并预览 `on: issues: types: [labeled]` | 全部 9 个标签精确脚本已还原在下文，直接复制更快 |
| `03:00–03:43` | 贴 `agent:implement` 触发首次运行、盯盘 Actions 日志学习原理与首次密钥排障提示 | 练习要求已完整收录，看笔记即可，直接看 `078` 解答 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿到一键点火所需的同步命令、9 标签脚本、Issue `#1` 原文与首次运行观察重点。

- **背景与要解决的问题**：前两课已配齐工作流、密钥与自有 Agent Harness，本课正式完成**第一台远程 Implementer 的点火启动**：把本地最新工厂推送到 GitHub、造一张真实感十足的原始需求单、建齐整套工厂标签状态机，并触发第一次无人值守运行。
- **核心观点与判断法则**：
  1. **远程工厂第一条铁律：本地与 GitHub `origin/main` 必须同步**：软件工厂跑在 GitHub Actions 上，不认你本机未推送的提交。Matt 演示了典型脱节现场——VS Code Source Control 显示 `1↓ 90↑`（远端还停在 `Initial commit`，本地已有 90 个提交含 `add-factory-workflows`），执行 **`git push --force-with-lease`** 推齐并确认 GitHub 仓库已出现 `.github/workflows`、`.sandcastle`、`.agents/skills`、`.husky` 与 `lint-rules`。
  2. **刻意用“真实烂吐槽”而非完美技术 Spec 喂第一单**：Matt 在本地 Cadence（`lessons/18`）借 DevUI 底部新加的 **`Send feedback`** 按钮（以普通用户/讲师视角直接提 GitHub Issue，自动附带来源路由），故意填了一段情绪化、零实现细节的反馈作为 Issue `#1`（`Lesson notes look like garbage.`），只抱怨笔记区丑、显得业余、也许该整合到底部（刻意没写他在口播里提到的双倍顶部 padding、缺字数统计等细节）——以此压力测试自主 Implementer 面对模糊原始反馈的真实表现。
  3. **9 标签构成完整的工厂控制平面（5 个触发标签 + 4 个状态/升级标签）**：一次性通过 `gh label create --force` 建齐后续两个章节所需的全部 9 个标签（触发类：`agent:implement`、`agent:review`、`agent:update-branch`、`agent:explore`、`agent:implement-spec`；状态与人工接管类：`agent:in-progress`、`agent:queued`、`agent:blocked`、`needs-a-human`）。
  4. **第一次运行绝不要“贴完标签就关网页等结果”**：给 Issue `#1` 贴上 `agent:implement` 后，要立刻点进 GitHub **Actions** 实时跟踪执行全过程——看清是什么事件触发了它、每一步跑了什么命令、传给 Agent 的 Prompt 长什么样；同时这也是验证 `FACTORY_PAT` 和模型密钥有没有配错的**第一道冒烟测试（Smoke Test）**。
- **最容易漏掉的隐形细节**：DevUI 的 `Send feedback` 按钮自动把页面路径 `*Sent from the feedback button on \`/courses/introduction-to-typescript/lessons/18\`.*` 注入了 Issue 正文——哪怕用户写的全是情绪宣泄（*"looks like hot garbage"*），这一行**机器自动采集的路由上下文**就是远程 Agent 能够直接定位源码文件、甚至用 `agent-browser` 打开对应页面截图验活的救命锚点！

---

## 🧠 核心脉络与深度拆解

### 1. 点火前必查：同步本地仓库与远端 `origin/main`（`00:00–00:54`）
- **高频新手坑**：本地跑了 `npm run reset add-factory-workflows`（或 `npm run cherry-pick`），在本地改好了 `common.ts`，却忘了推送到 GitHub。因为 GitHub Actions 永远读取远端默认分支（`main`）上的 `.github/workflows/*.yml`，本地没推上去就去贴标签，Actions 页只会一片空白。
- **脱节排查实录（`00:16–00:45`）**：
  - 打开 VS Code Source Control（`Ctrl+Shift+G`），看到 `Sync Changes 1↓ 90↑`——远端 `mattpocock/cohort-005-project-fork-2` 还停留在初始的 `1 Commit`（`9fb7fe9`），而本地 `main` 已经囊括前五章全部 90 个提交（一路从 `relative-comment-links`、`kill-one-survivor`、`diagnosing-bugs`、`agent-browser`、`fix-dev-ui-switcher`、`add-ci-workflow`、`remove-ci-workflow`、`add-dev-feedback-button` 到 `add-factory-workflows` `720b805`）。
  - 执行 **`git push --force-with-lease`**（在课程单人重置分支演进场景下安全覆写远端 `main`；注意日常团队协作主干勿强推）后，刷新 GitHub 仓库确认 90 个提交与 `.github/workflows`、`.sandcastle` 等核心目录均已就位。

### 2. 用真实“非开发者吐槽”构造测试靶子（`00:54–02:34`）
- **模拟真实外部输入通道**：Matt 在 `http://localhost:5175/courses/introduction-to-typescript/lessons/18`（*Error Handling Patterns*）通过 DevUI（`DEVUI · 44 USERS`）切到学员 `Emma Wilson`，点击 DevUI 底部的 **`Send feedback`** 弹窗（副标题：`Files a GitHub issue on your repo, as you.`）。
- **页面真实痛点 vs. 故意写进 Issue 的低信息量文本**：
  - Matt 在页面上口头指出了 4 个具体 UI 毛病：① `Your notes` 卡片不够美观且顶部有奇怪的双重 Padding；② 缺少输入字符数上限提示；③ 位置夹在视频观看进度与课程正文之间显得突兀，最好与底部的 `Questions & Discussion` 整合；④ 整体观感杂乱。
  - **极具教学巧思的一笔**：在真正提交 Issue `#1` 时，Matt **故意没有像高级工程师那样写验收标准**，而是扮演暴躁的非技术用户/讲师只写了短短三句吐槽（见下方原文），仅保留了工具自动附带的来源 URL 路径。这为下一课 [078](./078-your-first-implementer-solution-第一个自动实现者实战解答.md) 埋下了绝佳的观察悬念：把这种“半成品吐槽”直接扔给单兵 `agent:implement`，工厂到底会交出怎样的答卷？又会暴露哪些单步直连的短板（进而引出后续 `079 Splitting Build From Review` 与 `083 Explore Before You Commit`）？

### 3. 一次性配齐 9 个工厂标签状态机（`02:34–03:00`）
软件工厂以 GitHub Issues/PRs 作为状态机数据库，全部控制流由 **9 个语义清晰的标签**驱动（按职责拆解如下）：

| 类别 | 标签名 | 色号 | 官方描述与状态机角色 |
| :--- | :--- | :---: | :--- |
| **动作触发（5 个）** | `agent:implement` | `#1D76DB` | 把单张 Issue 交给 Implementer Agent（对应 `agent-implement.yml` 的 `on: issues: types: [labeled]`） |
| | `agent:review` | `#0052CC` | 要求独立 Review 工作流审查此 PR（对应 `agent-review.yml`） |
| | `agent:update-branch` | `#5319E7` | 让 Agent 将基线分支合入当前 PR 并解冲突（对应 `agent-update-branch.yml`） |
| | `agent:explore` | `#7057FF` | 让工厂先探索、复现并评估此工单（对应 `agent-explore.yml`） |
| | `agent:implement-spec` | `#3E4B9E` | 将整份 Spec 推入自动实现队列逐票推进（对应 `agent-implement-spec.yml`） |
| **状态与升级（4 个）** | `agent:in-progress` | `#FBCA04` | **并发锁/运行态**：某台 Agent 当前正在处理此单 |
| | `agent:queued` | `#FEF2C0` | **排队态**：正在等待 `implement-spec` 依赖链轮到自己 |
| | `agent:blocked` | `#B60205` | **异常熔断态**：Agent 运行失败，并在评论中写明失败原因与重试方式 |
| | `needs-a-human` | `#FF69B4` | **人工接管出口**：工厂主动在此停机，呼叫人类工程师 `HITL` 介入 |

### 4. 首次触发的正确姿势：主动追踪而非盲等（`03:00–03:43`）
- 给 Issue `#1` 贴上 `agent:implement` 后，Matt 给出两条实操叮嘱：
  1. **打开 GitHub Actions 边跑边读**：仔细追踪工作流如何被标签触发、调用了哪份 `.sandcastle` 脚本、给模型喂了怎样的 Prompt——**把工厂当白盒工程系统理解，而非魔法黑盒**。
  2. **把首跑当成配置体检**：如果 `075`/`076` 中有任何一环出错（例如 `CLAUDE_CODE_OAUTH_TOKEN` 复制混进了换行、API Key 名字拼错、`FACTORY_PAT` 漏勾权限或工作流没推上 `main`），都会在这第一跑立刻爆红暴露。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. Issue `#1` 原文还原（`02:54` 帧）

```markdown
Title: Lesson notes look like garbage.

Body:
*Sent from the feedback button on `/courses/introduction-to-typescript/lessons/18`.*

The lesson notes section looks like hot garbage. I don't know how this got approved. It looks amateurish and it gives a bad impression to students. Maybe it could be more integrated with the bit at the bottom.
```

### 2. 一次性创建全部 9 个工厂标签的幂等脚本（`02:39` 帧完整还原）

```bash
gh label create "agent:implement"      --color "1D76DB" --description "Hand this issue to the implementer agent" --force
gh label create "agent:review"         --color "0052CC" --description "Ask the review workflow to read this pull request" --force
gh label create "agent:update-branch"  --color "5319E7" --description "Merge the base into this pull request" --force
gh label create "agent:explore"        --color "7057FF" --description "The factory explores this ticket" --force
gh label create "agent:implement-spec" --color "3E4B9E" --description "Work this spec through the implement-spec queue" --force
gh label create "agent:in-progress"    --color "FBCA04" --description "An agent is working on this right now" --force
gh label create "agent:queued"         --color "FEF2C0" --description "Waiting for the implement-spec chain" --force
gh label create "agent:blocked"        --color "B60205" --description "An agent run failed here. Its comment says how to retry" --force
gh label create "needs-a-human"        --color "FF69B4" --description "The factory stopped here" --force
```

### 3. 与 `mattpocock/skills` 最新官方源码对照（本地 `/implement` vs. 远程 `agent-implement.yml`）

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/implement/SKILL.md`、`docs/engineering/implement.md` 与 `docs/engineering/triage.md`，可以看到**本地 Skill 与远程工厂 Implementer 之间极具启发性的边界差异**：

- **本地 `/implement`（`skills/engineering/implement/SKILL.md`）**：
  - 严格 `disable-model-invocation: true`，只消费已经定案的 Spec/Ticket（*"It never reopens the plan"*），按顺序驱动 `/tdd` → 频繁类型检查与单测 → 全量测试 → `/code-review` → **直接 commit 到当前分支**。
  - 官方 `docs/engineering/implement.md` 明确指出：本地 `/implement` **不建分支、不开 PR、也不关 Issue 或改标签**，一切 GitHub 生命周期流转交由人工或上层编排处理。
- **远程工厂 `agent-implement.yml`（本课启动的自动化外衣）**：
  - 用 GitHub Actions 补齐了本地 `/implement` 刻意不管的外围工程生命周期：`on: issues: types: [labeled]` 监听 `agent:implement` → 切隔离分支 → 挂 `agent:in-progress` 并发锁 → 跑一次性 DB migrate/seed → 调 Sandcastle 执行实现 Prompt → 校验有真实 commit → 推送分支并开 Draft PR（出错则切 `agent:blocked` 写重试指南，超边界则切 `needs-a-human`）。
- **呼应官方已知痛点（`docs/engineering/triage.md` 提及的 [issue #616](https://github.com/mattpocock/skills/issues/616)）**：
  - 官方 `triage.md` 提到 `setup-matt-pocock-skills` 只会把标签词表写进文档，并不会自动帮你调用 `gh label create`，导致 Agent 首次贴标签时报错“label doesn't exist”。本课 Matt 提前用 9 条幂等 `gh label create --force` 一次性建齐全部标签，正是规避这一类静默踩坑的标准起手式！

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Factory Label State Machine（工厂标签状态机）** | 以 GitHub Labels 作为软件工厂控制平面的轻量状态机：分为 5 个 `agent:*` 动作触发标签与 4 个生命周期状态标签（`agent:in-progress` / `agent:queued` / `agent:blocked` / `needs-a-human`）。 | 靠自由文本评论或人工口头约定驱动 CI |
| **`needs-a-human` / `agent:blocked`（人工升级与异常熔断标签）** | 自主工厂的两类显式停机信号：`agent:blocked` 表示执行链路失败并附带评论重试指南；`needs-a-human` 表示命中人工决策边界、工厂主动停止并呼叫人类 `HITL` 介入。 | 静默失败让 Issue 永久悬空 |
| **Context-Enriched Feedback Widget（带上下文的用户反馈入口）** | 课程中 DevUI 的 `Send feedback` 形态：面向非技术人员极简提单，同时由应用自动注入当前路由 URL 等机器上下文，成为远程 Agent 精准定位源码的锚点。 | 让非技术用户手动抄报错堆栈与文件路径 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **好的软件工厂一定把“失败态”和“呼叫人类”做成一等状态**：9 个标签里专设了 `agent:in-progress`（防重入）、`agent:blocked`（失败留重试说明）和 `needs-a-human`（体面停机求救），绝不让失败静默吞没。
2. **给内部用户做带上下文的“一键提单按钮”收益极高**：哪怕用户只能说出 *"looks like garbage"*，只要前端自动带上当前 URL、用户角色或租户 ID，远程 Agent 就能顺藤摸瓜找到组件甚至用 `agent-browser` 复现。
3. **工厂首跑必须开盒盯日志**：把第一次 `agent:implement` 当成端到端集成测试，核验推送同步、事件触发、密钥注入、依赖安装与 Agent Prompt 行为全部符合预期。

### 可直接复用的首跑点火清单
- [ ] **校验远端同步**：在触发任何 GitHub Actions 工厂前，运行 `git status -sb` 确认本地与 `origin/main` 零落后/零未推提交（课程单人实验仓可用 `git push --force-with-lease`，团队共享主干走常规 `git push` 或 PR）。
- [ ] **幂等初始化标签**：运行上方 9 条 `gh label create ... --force` 命令（`--force` 保证可安全重复执行并同步颜色与描述）。
- [ ] **投喂真实测试单并点火**：创建一张包含页面路由或复现路径的 Issue，贴上 `agent:implement`。
- [ ] **白盒盯盘 Actions 日志**：打开仓库 `Actions` 标签页，重点检查 4 个节点是否全部走通——① Workflow 被 `labeled` 正常拉起；② Harness 安装与 DB seed 成功；③ Agent 成功鉴权并开始读代码/跑测试（未在 5 秒内报 401/无效密钥）；④ `Check the agent committed` 过关并成功推送分支开出 Draft PR。

---

## 🔍 批判性思考 & 时效性提醒

- **严禁把 `git push --force-with-lease` 直接照搬到生产主干**：
  - 视频里 Matt 使用 `git push --force-with-lease` 是因为他的课程演示仓库是单人维护、刚刚通过 `npm run reset` 重写了历史。在任何多人协作的真实业务仓库中，对 `main` 开启分支保护（禁止 force-push）是底线，新增 `.github/workflows/agent-*.yml` 应通过常规 PR 合入 `main`。
- **把零 Spec 的情绪化 Issue 直接扔给 `agent:implement` 会怎样？**
  - 本课是一个刻意设计的“基准对照实验”：不经过 `Explore`、不经过 `Grilling`、也没有独立 `Review`，直接把一句 *"looks like hot garbage"* 交给 Implementer，往往会暴露出**过度脑补设计、缺乏视觉审美品味对齐或自我审查盲区**等问题——请务必带着这些预期看下一课 [078 Your First Implementer Solution](./078-your-first-implementer-solution-第一个自动实现者实战解答.md)，你会直观看到为何后续课程要拆出 `Review`（`079`）和前置 `Explore`（`083`）！
- **并发与标签防抖隐患**：
  - 基于 `on: issues: types: [labeled]` 的触发器，如果人在短时间内误删又重新贴上 `agent:implement`，或同时贴多个动作标签，可能引发并发重复执行；生产级工作流通常需要配合 GitHub Actions 原生的 `concurrency: group: implement-${{ github.event.issue.number }}` 与脚本内 `agent:in-progress` 锁检查双重防抖。

---

## 🔗 延伸参考

- 上一课：[076 - Running Your Own Coding Agent（用 Sandcastle 运行自有 Agent）](./076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md)
- 下一课：[078 - Your First Implementer Solution（第一个自动实现者实战解答）](./078-your-first-implementer-solution-第一个自动实现者实战解答.md)
- [mattpocock/skills — `skills/engineering/implement/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement/SKILL.md)
- [mattpocock/skills — `docs/engineering/implement.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/implement.md)
- [mattpocock/skills — `docs/engineering/triage.md`（含标签初始化 issue #616 说明）](https://github.com/mattpocock/skills/blob/main/docs/engineering/triage.md)
