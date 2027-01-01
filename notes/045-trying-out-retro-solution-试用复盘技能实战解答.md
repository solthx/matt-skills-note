# 045 - Trying Out Retro Solution（试用复盘技能实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `045 Trying Out Retro Solution.mp4` |
| **视频时长** | `07:16` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/retro`, `writing-for-agents`, `/code-review`, `CODING_STANDARDS.md`, `GLOSSARY.md` |
| **前置 / 关联课次** | 上一课：[044 Trying Out Retro（试用复盘技能练习）](./044-trying-out-retro-试用复盘技能练习.md) ｜ 关联：[042 Testing Out The Code Review Skill Solution](./042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md) ｜ 下一课：`046 Rescuing A Legacy Codebase` |
| **一句话结论（TL;DR）** | 模块 3 的压轴实战：Matt 在 PR `#34` 留下 5 条流程导向评论后运行 `/retro`，跨 6 个本地会话日志一举挖出**「修复提交未再审导致 5 条评论中 4 条命中」**与**「主干旧代码里的横幅注释反过来教坏 Agent」**两大震撼洞察；随后示范人类如何克制裁决（否决过度硬核的规则、清理主干反面教材、沉淀 `CODING_STANDARDS.md`，并将注释约束升级为 TypeScript Branded Types 编译期防线）。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- 这是整个模块 3（评审体系 `/pr` → `/code-review` → `/retro`）**最具颠覆性、体感最强的一场 Live Demo**（仅 `07:16`，全程零废话）。
- 强烈建议完整观看原片，因为有四个现场细节只看抽象理论绝对体会不到：
  1. **如何写“高杠杆 PR 评论”**（`00:00–02:04`）：看 Matt 怎样把 5 条零散不适（UI 文案、局部 `TestDb`、测试裸插库、废话 JSDoc、纯文本注释）全部写成能喂给 `/retro` 的系统级线索。
  2. **跨 6 个会话的真实日志考古**（`02:05–03:56`）：`/retro` 翻开 `~/.claude/projects/`，竟然顺藤摸瓜揪出——PR `#34` 的 `+556` 行修复提交 `9ada875` 从未被二次审查，而 Matt 的 5 条人工评论里有 **4 条全打在这次未审提交上**！
  3. **惊人发现——“既有代码在教坏 Agent”**（`04:02–05:03`）：为什么 Agent 明明没被要求，却在修复提交里硬生生多写了 32 行 `// --- X ---` 注释？因为它模仿了 `main` 分支 5 个既有模块里的旧横幅注释！**只往规范里加规则、不清理主干里的坏榜样，Agent 照样会被带偏。**
  4. **克制的人类品位 vs 盲目自动化**（`03:12–06:05`）：看 Matt 如何严词警告**绝不能让 `/retro` 自动套用修改**，果断否决“修改 `code-review/SKILL.md` 强制复审”的过度硬核方案（#1），同时果断放行把脆弱注释升级为 **`Markdown`/`PlainText` Branded Types 编译期护栏**（#6）并用一次性探针文件验证编译失败。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:00–02:04` | Matt 在 GitHub PR `#34` 逐条写下 5 条流程导向评论 | 绝佳示范：同样是审 PR，资深工程师如何把代码挑刺升维成规范/类型线索 |
| `02:05–03:25` | 触发 `/retro` 挖出 6 个历史会话 + 25+ 会话子 Agent 分批技巧 + 禁止自动应用警告 | 掌握 `/retro` 底层工作机制、token 成本控制与防“自我劣化闭环”红线 |
| `03:25–05:44` | **全片最高能**：逐条拆解 6 条复盘发现（未审修复提交、主干旧代码教坏 Agent、Spec vs Glossary 冲突、Prettier `644` 权限故障） | 直观看到 `/retro` 如何通过日志+代码交叉取证挖出人类凭直觉根本想不到的根因 |
| `05:44–06:42` | Matt 选择性拍板（拒 #1/#3/#4，批 #2/#5/#6）+ 落盘 `CODING_STANDARDS.md` 与 `Markdown`/`PlainText` Branded Types 探针验证 | 看懂人类在“放行什么、否决什么”上的工程克制与类型级防线闭环 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可完整掌握这 7 分钟压轴实战的全部根因、裁决与产出。

- **背景与要解决的问题**：接续 `044`，Matt 对经过 `/code-review` 修复后的 PR `#34` 执行真正的人工审查并留下 5 条流程导向评论，随后运行 `/retro all the sessions that went into creating #34. Grab all the PR comments too.`，检验“Human Review → 反向升级 Agent 环境”的完整闭环。
- **核心发现与判断法则**：
  1. **Matt 留下的 5 条高杠杆 PR 评论**：① `sidebar.tsx:R69`（`label: "Saved"`）违背 Glossary；② `bookmarks.server.test.ts:15` 局部声明 `TestDb` 应全局共享；③ `bookmarks.server.test.ts:R23` 测试 `beforeEach` 直接 `db.insert(...)` 裸插表，应改调被测模块自身函数；④ `bookmarks.server.ts:R59` 冗余解释性 JSDoc 注释应删除；⑤ `courses.$slug.lessons.$lessonId.tsx:1360` 仅靠注释区分纯文本与 Markdown，应上 TypeScript **Branded Types**（`PlainText` / `Markdown`）让 `tsc` 强制校验。
  2. **`/retro` 跨 6 个历史会话挖出的 6 条重磅发现（按严重度）**：
     - **#1（最高严重度 — 被 Matt 否决）**：`/code-review` 只审了种子提交 `31d8500`，同一上下文随后写出的 `+556` 行修复提交 `9ada875` 从未再审，**5 条人工评论中 4 条命中它**。`/retro` 建议改 `code-review/SKILL.md` 自动复审修复 diff，Matt 认为 *"too hardcore"* 果断拒绝改 Skill。
     - **#2（震撼根因 — 部分采纳）**：`CODING_STANDARDS.md` 原本只有 3 条规则，而 `main` 上 5 个既有 `app/lib/*.server.ts` 模块带着 `// --- X ---` + `"(project convention)"` 横幅注释、3 个既有测试文件直接写 `db.insert`，**既有代码反过来把 Agent 教坏了**（修复提交因此硬加了 `+32` 行横幅注释！）。Matt 采纳**往 `CODING_STANDARDS.md` 写 2 条新规则 + 立刻清掉主干 5 个模块里的横幅注释**（跳过改 `code-review` 基线与重写旧测试）。
     - **#3（契约冲突 — 暂缓）**：`GLOSSARY.md` 明文把 `"saved item"` 列在 Bookmark 的 `_Avoid_` 里，但 Issue `#35` Spec 和 Spec 审查器却强推 `"Saved page"` / 侧栏 `"Saved"`，直接压过了 Standards 审查器。
     - **#4（环境静默失守 — 暂缓）**：仓库既无 `.husky/pre-commit` 也无 `.github/workflows` CI 与 `format`/`lint` 脚本，且 `node_modules/prettier/bin/prettier.cjs` 权限位竟是 `644`（不可执行），导致 PR 中 6 个文件与全仓 47 个 `app/` 文件均未通过 `prettier --check`。
     - **#5（代码重复 — 采纳）**：`type TestDb = ReturnType<typeof createTestDb>` 在 8 个测试文件里各自重复声明 → 集中到 `app/test/setup.ts` 统一导出并改写 7 个测试文件。
     - **#6（注释变类型护栏 — 采纳）**：`renderComment(markdown: string)` 接受任意字符串，靠一句 `"A Note is plain text"` 注释防误传 → 新增 `app/lib/text.ts` 导出 Branded Types `Markdown` / `PlainText`，改造 `schema.ts`、`renderComment`、`renderMarkdown` 与所有调用方，并用一次性探针 `app/lib/zz-brand-probe.ts` 实证 `tsc` 拦截误传，彻底删掉旧注释。
  3. **两条保命运维纪律**：① **绝不让 `/retro` 自动执行修改**——无人工审批的自修改极易陷入“越改越烂的自我优化怪圈（weird self-improvement loop）”，且它的部分建议确实会错；② **`/retro` 很烧 token**——复盘超过 `25` 个会话时，要显式指示它把日志拆给 4–5 个子 Agent 分批扫描。
- **关键实战链路回放**：留 5 条流程导向 PR 评论 → `/retro` 先加载 `writing-for-agents` 并扫 `~/.claude/projects/` 找到 6 个会话 + PR 评论（耗时 `2m 30s`）→ 输出 6 条发现 + 3 条正向肯定 → Matt 精准筛选（拒 #1/#3/#4，批 #2/#5/#6）→ Agent 耗时 `4m 6s` 改完 `CODING_STANDARDS.md`、清掉 5 个主干模块坏注释、抽取 `TestDb`、落盘 `Markdown`/`PlainText` Branded Types 并用探针验编译报错 → `commit and push to the PR`。
- **最容易漏掉的隐形细节**：Matt 在审阅新规则 `A comment earns its place only for a *why* the code cannot express` 时，随口补了一句含金量极高的注解（`04:47–04:54`）——**“其实如果连代码都表达不了 *why*，你多半需要的是一份 ADR，而不是一行注释！”**

---

## 🧠 核心脉络与深度拆解

### 1. Matt 的 5 条人工 PR 评论：从局部代码直指系统缺陷（`00:00–02:04`）
在 GitHub PR `#34` 的 `Files changed` 中，Matt 没有纠结变量微调，而是极其克制地只留下 **5 条高杠杆评论**：

| # | 文件位置 | 评论核心内容 / 原文 | 背后的系统性诉求 |
| :---: | :--- | :--- | :--- |
| 1 | `app/components/sidebar.tsx:R69` (`label: "Saved"`) | `"Saved here feels like it doesn't obey our glossary."` | UI 文案/导航入口必须忠实于 `GLOSSARY.md`（`Bookmarks` / `Notes`），而非随口叫 `Saved` |
| 2 | `app/lib/bookmarks.server.test.ts:15` (`let db: TestDb;`) | `TestDb` 写在单个测试文件里，应该放在更全局的公共位置 | 消灭跨测试文件重复造轮子 |
| 3 | `app/lib/bookmarks.server.test.ts:R23` (`db.insert(schema.modules)...`) | 测试初始化应调用模块自己的已知函数，而非直接裸插数据库表 | 保护测试与底层表结构解耦，防止后续改 DB 访问方式震碎一堆测试 |
| 4 | `app/lib/bookmarks.server.ts:R59`（函数上方 JSDoc） | `"I would prefer comments like this one above not to exist."` | 注释必然随代码腐烂过时；简单函数应靠命名自解释，拒绝解释性注释 |
| 5 | `app/routes/courses.$slug.lessons.$lessonId.tsx:1360` | 用 TypeScript Branded Types（`PlainText` / `Markdown`）在类型系统里区分纯文本与 Markdown | 把靠“自觉看注释”的软约束升级为 `tsc` 强制执行的硬护栏 |

### 2. `/retro` 的底层取证链路与运维红线（`02:05–03:25`）
执行：
```text
/retro all the sessions that went into creating #34. Grab all the PR comments too.
```
- **第一步自动预加载 `Skill(writing-for-agents)`**（`02:10–02:23`）：保证后续任何对 `CODING_STANDARDS.md`、`AGENTS.md` 或 Skill 的修改建议都符合高密度 Agent 写作规范。
- **第二步翻查本地会话持久化日志**（`02:24–02:42`）：执行 `ls -lt ~/.claude/projects/` 定位当前仓库目录，竟然一口气挖出围绕 PR `#34` 的 **6 个独立会话**（连之前被中途打断的会话和后台审查子 Agent 都完整还原）：
  - `b911e6e8`：Agent 曾拒绝从预埋改动直接开 PR；
  - `cae7e435` / `03a6ee0d`：撰写首版 PR 描述；
  - `0cb35ec4`：首次 `/code-review`（被 Matt 手动打断）；
  - `9221020c`：正式的 `/code-review PR #34 And fix what you find`，以及其派生的两个并行审查子 Agent。
- **同时拉取 GitHub PR `#34` 的 5 条评论与 Issue `#35`**，耗时 **`2m 30s`** 产出一份按严重度排序的 6 点诊断报告。
- **两条硬核实战警告（`02:43–03:25`）**：
  1. **Token 成本与分批策略**：`/retro` 需要通读大量原始 transcript，token 消耗很高；若你要一次性复盘超过 **`25` 个会话**，务必明确指示它派发 **4–5 个子 Agent 分批消化日志**。
  2. **严禁自动应用 `/retro` 建议（Anti-Auto-Apply）**：Matt 强烈反对把 `/retro` 挂成全自动修改流水线——它不仅会给出判断失误或过火的建议（见下文 #1），而且在无人把关下容易陷入**自我强化的劣化怪圈（weird self-improvement loop）**，把原本精干的 Agent 环境越改越臃肿脆弱。

### 3. 逐条拆解 6 条复盘发现与人类裁决（`03:01–06:05`）

| # | `/retro` 诊断出的系统根因 | 提议改进方案 | Matt 的裁决与工程考量 |
| :---: | :--- | :--- | :--- |
| **1** | **修复提交完全没被审查（最高严重度）**：`/code-review` 只审了初始提交 `31d8500`，同一上下文接着写并推了 `+556` 行的 `9ada875`；Matt 的 5 条人工评论里 **4 条都打在这份未审修复提交上** | 改 `~/.claude/skills/code-review/SKILL.md`：在 `and fix` 场景记下修前 SHA，修完自动重跑 **Standards** 子 Agent 审 `git diff <pre-fix-sha>`，全清再推 | **❌ 拒绝**：觉得修改 `code-review` 技能强行加二次复审循环 **“too hardcore”**（且我们在 `042` 官方文档中见过：循环复审本身也没有收敛保证，反而增加摩擦） |
| **2** | **团队偏好未成文 + 主干旧代码反过来教坏 Agent**：`CODING_STANDARDS.md` 只有 3 条规则，Agent 于是模仿了 `main` 上 5 个 `app/lib/*.server.ts` 模块里的 `// --- X ---` + `"(project convention)"` 横幅注释（导致修复提交暴增 `+32` 行废话注释）和 3 个测试文件里的裸 `db.insert` | (a) 往 `CODING_STANDARDS.md` 加 2 条规则；(b) 往 `code-review` 基线加 Fowler 第 3 章 `"Comments"` 异味；(c) 删掉主干 5 个模块里的横幅注释 | **✅ 部分采纳**：加 2 条规则进 `CODING_STANDARDS.md` + **立刻删光 5 个既有模块里的横幅注释（拔除坏榜样！）**；但拒绝改 `code-review` 技能基线，也暂不重写既有 3 个老测试 |
| **3** | **Spec 与 `GLOSSARY.md` 正面打架**：`GLOSSARY.md` 把 `"saved item"` 列在 Bookmark 的 `_Avoid_` 下，但 Issue `#35` 和 Spec 审查器强制要求 `"Saved page"` / 侧栏 `"Saved"`，直接压过了 Standards 审查器 | 改写 Spec 技能核对用户可见名词与 `GLOSSARY.md`；加 UI 命名规则；更新 Glossary | **⏸️ 暂缓/留待后续**（为控制本课演示长度，先 `"Leave the rest undone"`） |
| **4** | **仓库护栏真空 + Prettier 静默损坏**：无 `.husky/pre-commit`（`core.hooksPath` 悬空指向 `.husky/_`）、无 `.github/workflows` CI、无 `format`/`lint` 脚本，且 `node_modules/prettier/bin/prettier.cjs` 权限位为 `644`（6 个 PR 文件与 47 个 `app/` 文件均不合规） | `npm rebuild prettier`、补 `"format:check": "prettier --check ."`、跑 `/setup-pre-commit`、接入 `CLAUDE.md` 验证清单 | **⏸️ 暂缓/留待后续**（课程将在模块 5 `058–065` 专项攻克自动化防线） |
| **5** | **`TestDb` 在 8 个测试文件里复制粘贴**：`type TestDb = ReturnType<typeof createTestDb>` 散落在 `app/lib/*.test.ts` | 抽到公共测试启动文件集中导出 | **✅ 采纳**：导出到 `app/test/setup.ts`，7 个测试文件统一改为 import |
| **6** | **纯文本 vs Markdown 仅靠注释软约束**：`renderComment(markdown: string)` 接裸 `string`，Note 的防 XSS/防 Markdown 渲染边界全靠一行 `"A Note is plain text"` 注释撑着 | 在 `app/lib/` 建 Branded Types `Markdown` 与 `PlainText`，让 `tsc` 在编译期直接拒绝把 `PlainText` 传给 `renderComment(md: Markdown)`（顺带契合基线里的 **Primitive Obsession** 异味） | **✅ 采纳**：最高收益的“注释 → 编译期确定性检查”跃迁！ |

- **别忘了看正向反馈（`05:44`）**：`/retro` 同时总结了 3 项做得极好的部分（避免误伤健康设计）：① 导航很快（仅 ~6 次调用就定位了服务模式、`requireContentAccess` 和进度表，无需额外加指针）；② 回答外键问题时靠写了又删的一次性探针测试拿证据；③ 主会话约 13 分钟，工具调用紧凑无显著浪费。

### 4. 精准落地：规则写进文档、坏榜样清出主干、约束升入类型系统（`05:44–06:42`）
收到 Matt 极其干脆的筛选指令后，Claude Code 耗时 **`4m 6s`** 完成所有获批升级：
1. **升级 `CODING_STANDARDS.md`**（仅 3 条高信噪比短规则）：
   - `## Let the code explain itself`
   - `## Arrange tests through the module under test`
   - 明确补录隐私铁律：`no Instructor or Platform Admin view may read a Note`
2. **清理主干“破窗榜样”**：删除 5 个 `app/lib/*.server.ts` 模块中的 `// --- X ---` 与 `"(project convention)"` 横幅注释，彻底断掉后续 Agent 模仿写废话注释的源头。
3. **集中 `TestDb`**：在 `app/test/setup.ts` 导出 `TestDb`，同步改造 7 个测试文件。
4. **Branded Types 编译期护栏（`#6`）**：
   - 新建 `app/lib/text.ts`，定义品牌类型 `Markdown`、`PlainText` 及构造函数（如 `markdown("")`）；
   - 更新 `app/db/schema.ts`（评论正文、课节内容、课程售卖文案标为 `Markdown`）、`renderComment`（`app/lib/comment-markdown.server.ts`）、`renderMarkdown`（`app/lib/markdown.server.ts`）以及评论/笔记服务、讲师路由和种子脚本；
   - **硬核验活**：专门创建一个一次性探针文件 `app/lib/zz-brand-probe.ts`，故意把 `PlainText` / `Note` 正文塞进 `renderComment`，**亲眼验证 `tsc` 编译报错失败**后删掉探针，并顺手删掉课节页上那行再也不需要的 `"A Note is plain text"` 注释！
5. **诚实汇报未改项**：明确列出按指令跳过的内容（未改 `code-review` 基线、未重改旧测试裸插库、未删 `bookmarks.server.ts:59` 单个 JSDoc、未全仓跑 Prettier），随后执行 `commit and push to the PR`。

### 5. 收官总纲：把 `/retro` 放进你的双触发场景（`06:42–07:16`）
Matt 再次亮出完整的人工审查三透镜幻灯片（**Speed** / **Priority** / **Make It Matter**），点出 `/retro` 的两大高频触发时机：
1. **人工 PR Review 结束后**：把人类留下的评论反向喂给系统，升级规范、清掉反面范例、把注释升维成类型或检查，彻底改写 Human Review 的 ROI；
2. **任何一次翻车或引入 Bug 的编码会话结束后**：立刻对那个会话跑 `/retro`，把故障模式焊死在环境层，确保它永不复发。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中三段关键 Prompt 与新写入的 `CODING_STANDARDS.md` 原文

**① 启动多会话 + PR 评论联合复盘（`02:05`）：**
```text
/retro all the sessions that went into creating #34. Grab all the PR comments too.
```

**② 人类精准裁决——拒绝过火修改、批复高价值项（`05:44`）：**
```text
I'm going to ignore your recommendation for number one. I don't want any changes to the code review skill. But everything you've suggested in number two is good. Implement number five and six as well. Leave the rest undone.
```

**③ 沉淀进 `CODING_STANDARDS.md` 的极简规范原文（`04:33` / `06:28`）：**
```markdown
## Let the code explain itself

Name and extract until a comment is unnecessary. A comment earns its place only for a *why* the code cannot express.

## Arrange tests through the module under test

Test setup calls the module's own functions. When the function you need doesn't exist, add it to the module rather than inserting rows directly.
```
> 留意这两条规则的长度——每条只有**两句话**，零废话、极高信噪比，这正是 `retro` 预先调用 `writing-for-agents` 的效果；同时记住 Matt 在 `04:47` 的口头补刀：**如果代码连 *why* 都表达不了，通常该写的是 ADR，而不是代码注释。**

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/retro/SKILL.md` 与 `docs/engineering/retro.md`：
- **高度吻合的三大核心设计**：
  1. **严守“只提议、不擅改”的 Human-in-the-Loop 边界**：视频中 Matt 否决 #1、拆解 #2、暂缓 #3/#4 的全过程，完美印证了官方文档把 `retro` 锁死在 proposal-only 的设计初衷——**并非所有复盘建议都该照单全收**，决定什么值得固化成长期约束必须由工程师本人拍板。
  2. **“能变确定性检查就别只写文档”的完美落地**：Finding #6（注释区分纯文本 vs Markdown）如果只写进 `CODING_STANDARDS.md`，以后仍依赖审查器肉眼去盯；升级为 TypeScript Branded Types 后，直接变成了零成本的编译期确定性检查（Automated Check），与 `SKILL.md` 的 *"Default to building the check over writing the rule"* 原则严丝合缝。
  3. **既有坏代码与未接线工具的深度排查**：Finding #4 查出 `prettier.cjs` 权限位 `644` 与悬空的 `core.hooksPath`，直接对应 `SKILL.md` 中 *"Read the repo's own check command first ... so an existing-but-unwired or silently broken check is the finding, not a reinvention"* 的高阶指令。
- **官方最新文档对本课场景的延伸提醒**：
  - 官方文档专门把 `retro` 与后续模块（`055–056`）的 **`improve-codebase-architecture`** 做了清晰切分：后者只看代码本身找架构债，前者必须读**会话历史**来改进 Agent 环境——两者互补，互不替代。
  - 官方同时提醒：**`/retro` 会给本次会话恰好碰到的问题赋予偏高权重**，且它的严重度排序只是初稿（就像本课它把改 `code-review/SKILL.md` 排成了 #1，但 Matt 认为实际最具杠杆的反而是 #2 清主干坏榜样与 #6 上 Branded Types），因此人类审批时必须自己重排优先级。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **In-Repo Bad Examples（主干反面教材效应）** | 仓库 `main` 分支存量代码里残留的旧惯例（如横幅注释、测试裸插库）；Agent 在缺乏相反规则时会主动效仿存量代码，因此新增规范时必须同步清理主干里的坏范例，否则新旧信号互相打架。 | 只写规范文档不清理旧代码 |
| **Branded Types（TypeScript 品牌类型）** | 利用 TypeScript 结构类型系统附加唯一品牌标记，将易混淆的原始类型（如纯文本 `PlainText` 与 `Markdown` 字符串）变成编译期互斥的名义类型，直接消灭 **Primitive Obsession** 与脆弱的注释约束。 | 用裸 `string` + 注释提醒 |
| **Throwaway Probe（一次性验活探针）** | Agent 为验证编译拦截或运行时行为临时写出的最小探测文件（如 `zz-brand-probe.ts` 或外键删除探测测试），确认预期报错后再删除，用硬证据代替口头臆测。 | 仅凭肉眼推理声称“应该会报错” |
| **Unreviewed Fix Commit（未审查的修复提交）** | 在 `/code-review ... and fix what you find` 流程中，由同一会话一次性写入并直接推送的大体量修复提交（本课 `+556` 行）；因未经过二次独立审查，往往成为人工评审评论最集中的新隐患源。 | 假设“自动修完 = 自动干净” |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **代码库本身就是 Agent 最强的 Few-Shot Prompt**：本课最令人警醒的发现莫过于 Finding #2——`CODING_STANDARDS.md` 没写清的时候，Agent 会把你 `main` 分支里的旧代码当成“项目惯例”疯狂模仿。**立一条新规矩，务必同步清掉主干里最显眼的反面范例**（与 [015](./015-pruning-the-glossary-solution-精简术语表实战解答.md) 的 Broken Windows 原则一脉相承）。
2. **最高级的防线是把「注释/文档约束」升维成「类型/编译期检查」**：能用 Branded Types（`Markdown` vs `PlainText`）让 `tsc` 报错拦截的约束，绝不要留在注释或 `CODING_STANDARDS.md` 里赌模型注意力。
3. **永远保留人类对 `/retro` 的否决权**：`/retro` 像一位极度热心的流程审计员，既能挖出“4/5 评论打在未审修复提交上”的惊人事实，也可能提出“过度硬核、徒增摩擦”的整改方案。**严禁自动合并 `/retro` 改动**，永远由人类挑拣高杠杆项落地。
4. **验证类型护栏要看“负例真的编译失败”**：就像 `028` 用假 Key 验证 `401`，本课 Agent 用 `zz-brand-probe.ts` 验证把 `PlainText` 传入 `renderComment` 确实会让 `tsc` 挂掉——没跑过负例验证的防御都是假防御。

### 可直接复用的操作清单
- [ ] 在团队常用代码库里做一次“反面教材排查”：是不是有大量旧注释（`// --- Helpers ---`）、旧测试裸插数据库或复制粘贴的类型声明正在把 Coding Agent 带偏？结合新写入的 `CODING_STANDARDS.md` 一并清理。
- [ ] 审查代码里所有“靠注释维持安全边界”的地方（例如“此字符串必须是已转义 HTML / 纯文本 / 单位为毫秒 / 已鉴权 UserId”），优先改造成 TypeScript Branded Types 或专用值对象。
- [ ] 批量复盘超过 25 个历史会话时，使用分批子 Agent 模板控制上下文与 token：
  ```text
  /retro 请分析我最近 30 个会话的日志。由于日志较多，请派发 4–5 个子 Agent 分批扫描汇总摩擦点，不要在主上下文里直接全量读取全部日志。只列带日志证据的改进建议，不要直接改文件。
  ```
- [ ] 审批 `/retro` 报告时，直接按编号做“点菜式批复”：
  ```text
  跳过 #1（改动过重）。采纳 #2（同步清理主干里的旧反面示例）和 #5、#6（新类型约束请用一次性探针验证 tsc 确实会拦截误用后再删探针）。其余项暂不处理。
  ```

---

## 🔍 批判性思考 & 时效性提醒

- **关于 Matt 否决 Finding #1（未审修复提交）的再思考**：
  Matt 在本课拒绝把“自动重审修复 diff”写死进 `code-review/SKILL.md`，在日常交互式开发里非常明智（避免无限循环与摩擦）。但请注意他为何后面会在模块 6（`079–080 Splitting Build From Review`、`085–086 Chaining The Whole Factory`）专门把 Build 与 Review 拆开——**在人工值守场景，人本身就是修复提交的兜底审查者；一旦迈向无人值守的自主 Software Factory，修复提交不再被独立上下文重审就会演变成高危漏洞**。同样一条建议，在 HITL 与 AFK 两种模式下的最优解完全不同。
- **Spec 与 `GLOSSARY.md` 冲突（Finding #3）的深层警示**：
  PR `#34` 里出现 `"Saved"` 打败 `GLOSSARY.md` 的根本原因，是**上游 Spec 写歪了，导致下游 Spec 审查器拿着错误 Spec 压制了 Standards 审查器**。这再次印证全课程一条贯穿始终的铁律：上游文档（`GLOSSARY.md` → `Spec`）的污染会沿流水线向下级联放大；`to-spec` 阶段必须强制核对 `GLOSSARY.md`（切忌把这一步省掉）。
- **“先不修旧测试、只写新规则”的务实折中**：
  Matt 在 #2 里选择清理 5 个主干模块里的注释（改动极小、零风险），但故意留着 3 个既有裸插库测试不动（改动大、容易扯出范围外回归）。在真实工程中，这种**“低成本反面教材立刻清零，高成本历史债留待独立重构”**的尺度拿捏，正是区分务实工程师与教条主义者的分水岭（而如何系统拯救更糟的遗留代码库，正是下一模块 `046 Rescuing A Legacy Codebase` 要正面攻克的主题）。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)
- [mattpocock/skills — `skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)
- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- 上一课：[044 - Trying Out Retro（试用复盘技能练习）](./044-trying-out-retro-试用复盘技能练习.md)
- 关联前课：[042 - Testing Out The Code Review Skill Solution（试用代码审查技能实战解答）](./042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md)
- 下一课（模块 4 开篇）：`046 - Rescuing A Legacy Codebase`
