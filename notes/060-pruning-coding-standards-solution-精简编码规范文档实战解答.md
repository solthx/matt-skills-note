# 060 - Pruning CODING_STANDARDS.md Solution（精简编码规范文档实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `060 Pruning CODING_STANDARDS.md Solution.mp4` |
| **视频时长** | `05:42` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/retro`、`writing-for-agents`、`CODING_STANDARDS.md`、`gh gist`（Secret Gist 跨会话暂存） |
| **前置 / 关联课次** | 上一课：[059 Pruning CODING_STANDARDS.md（精简编码规范文档）](./059-pruning-coding-standards-精简编码规范文档.md) ｜ 下一课：[061 Our First Automated Checks（第一批自动化检查）](./061-our-first-automated-checks-第一批自动化检查.md) |
| **一句话结论（TL;DR）** | 一场 1 分 09 秒见效的规范大瘦身实战：通过“关闭历史日志扫描”借用 `/retro`（及其内置 `writing-for-agents`）实证核查仓库，一口气将 `CODING_STANDARDS.md` 从 **421 行砍至 111 行**（保留 15 条附带真实事故背景的判断型规则），顺手抓出“`.prettierrc` 和 `.husky/` 存在但全未接线、37 个文件格式已烂”等隐形债，并示范**用 GitHub Secret Gist 跨会话传递中间计划**与**把 Skill 拆成「步骤 + 参考资料」两半复用**的元技巧。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节节奏紧凑（`05:42`）、信息密度极高的实战解答课。本笔记已完整还原全部 **6 大类审计拆解、15 条留存规则原文（含事故背景）、两段 Prompt 与 Secret Gist 产出**，所以你**完全不必从头看到尾**。
- 真正值得按时间戳跳看 2 分钟的两个看点在于直观感受工作流质感：
  1. **实证审计（`00:25–01:35`）**：看 `/retro` 不是对着文档空谈，而是主动跑 `ls .husky/`、`git config core.hooksPath`、`grep` Schema 与 `prettier --check`，直接揪出“配置摆在那但压根没接线”的真实项目通病。
  2. **跨会话计划暂存 + Skill 两半拆解（`03:50–05:35`）**：看 Matt 如何把审计出来的 Linter 改造清单丢进 GitHub Secret Gist 给后续会话用，并顺带点破“一个 Skill 由 Steps + Reference 两半构成”的底层认知，同时快速过一遍瘦身到 111 行的干净成品。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:25` | 输入完整 `/retro` 审计 Prompt | 原文已在下方完整转录，可跳过 |
| `00:25–01:35` | **⭐ 值得跳看**：Agent 实证查仓库（抓出空 `.husky/`、无 `.github/`、37 个 Prettier 失败文件） | 直观感受高水平 Agent 审计“先查现场证据，再下结论”的标准动作 |
| `01:35–03:42` | 逐项朗读 6 大审计分类（ESLint/Knip、过时/矛盾/重复、Schema 测试、Git 流程、No-ops） | 全部明细与具体行数已整理成下方完整表格，看文字比听读更快 |
| `03:50–05:35` | **⭐ 值得跳看**：Secret Gist 存计划技巧 + **Skill 两半理论（Steps vs Reference）** + 通览 111 行成品 | 两个跨会话/高阶 Skill 复用技巧非常实用，且可直观看清“保留事故故事”的好规范长什么样 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这近 6 分钟实战解答的全部核心信息量。

- **背景与要解决的问题**：接 [059](./059-pruning-coding-standards-精简编码规范文档.md)，面对膨胀到 **421 行**的 `CODING_STANDARDS.md`，用 `/retro`（关闭历史会话扫描）对仓库与文档做一次实证审计，在不急于安装工具的前提下完成文档剪枝并沉淀后续 Automated Checks 路线图。
- **核心观点与判断法则**：
  1. **审计必须以仓库真实状态为证，专抓“假护栏”**：Claude Code 加载 `writing-for-agents` 后执行多条 bash/`grep` 核查，仅用 `1m 9s` 就揭露全仓唯一生效的检查只有 `depcruise`——`.husky/` 虽被 `core.hooksPath` 指向却只剩空壳 `_/`、没有 `.github/` CI、`.prettierrc` 已配好却无人运行且已有 **37 个 `app/` 文件格式违规**。
  2. **6 刀砍掉 74% 垃圾（421 行 → 111 行）**：
     - **格式类（Prettier）**：缩进、分号、80 字符折行、尾逗号、双引号（还重复写了 2 遍）、行尾空格、末尾换行 → 全部交 Prettier + pre-commit；
     - **静态代码类（~30 条 → ESLint + Knip）**：`no-explicit-any`、`no-non-null-assertion`、`eqeqeq`、`prefer-const`/`no-var`、`no-console`（放行 `error`）、`react-hooks/exhaustive-deps`、`jsx-key`/`no-array-index-key`、`jsx-a11y/*`、单文件导出检测（`knip`），并标出 `max-lines` 决策冲突（`instructor.$courseId.tsx` 已达 2,217 行）；
     - **腐化类（立删/合并）**：引用不存在的 `progressCache`、第 187 行（首选 `interface`）与第 326 行（Props 用 `type`）自相矛盾、N+1 与输入校验多条重复、第 56 行虚报 `lint:boundaries` 覆盖范围、错乱的 Markdown 标题与 `## Also` 杂物堆；
     - **Schema 确定性不变量（→ 1 个 Vitest 测试 + 1 条 pre-commit）**：金额用整数分、时间戳用 UTC ISO 字符串、外键必建索引、Drizzle 迁移仅向前（`--diff-filter=M` 禁止改旧迁移）；
     - **Git 流程与生成物（立删 / 移入 `.gitignore`）**：PR 单一职责、分支命名、Commit 写 Why、squash/rebase 等与代码 Diff 无关的规则；
     - **~20 条空泛建议与 No-op（立删）**：`measure before you optimize`、`return early`、`prefer pure functions`、`do not nest > 3 levels` 等模型默认已知或无法判定的废话。
  3. **什么才配留在 `CODING_STANDARDS.md`（留存的 15 条核心规范）**：全都是**静态工具查不出、但真实踩过线上大坑的工程判断准则**——且优秀规范往往附带 1 句话的真实事故（incident story），例如 `Number("") === 0` 导致所有学员打开 `lessonId` 0、Loader 鉴权未拦 Action 导致一周内任意登录用户可批退款、`"pending"` vs `"Pending"` 拼写事故、午夜跑 `Date.now()` 单测必挂等。
  4. **Skill 的两半理论（Steps vs Reference）**：任何 Skill 都由「执行步骤」与「参考知识」组成；本次刻意告诉 `/retro` 别扫历史会话，正是跳过它的 Steps、精准借用它的 Reference（与 `writing-for-agents`）。
- **关键实战链路回放**：附带 `CODING_STANDARDS.md` 发 `/retro` 审计（禁用历史扫描） → `1m 9s` 实证盘点出 6 大类 + 15 条留存 + 4 步落地顺序 → 第二轮指令“直接剪枝文档 + 把推荐的 Lint 规则清单存成 **GitHub Secret Gist**” → `CODING_STANDARDS.md` 从 `421` 行瘦身至 `111` 行，并生成 `lint-rules-plan.md` Secret Gist 留给下一课新会话消费。
- **最容易漏掉的隐形细节 / 金句**：**用 GitHub Secret Gist 作为跨会话中间计划缓冲区**——当一次审计产出了极高价值的改造方案、但你不想立刻在当前会话施工污染上下文（也不想把临时计划提交进 Git 仓库变成新沉积物）时，直接让 Agent 存成 Secret Gist，下一课 `/clear` 后直接贴 Gist URL 就能无缝接棒。

---

## 🧠 核心脉络与深度拆解

### 1. 实证审计开局：为什么 AI 仅用 69 秒就查得比人更细（`00:00–00:38`）
Matt 把 `CODING_STANDARDS.md` 附进 Claude Code（`Opus 5.5 • Claude Max`，`auto mode on`），明确交代两件事：每条规则只有「删」或「变检查」两条路，且**不扫历史会话，只看当前仓库**。

Claude Code 的响应动作展现了极高的工程纪律：
1. 按 `/retro` 第 1 步先加载 `Skill(writing-for-agents)`，把“单源真相 / 环境即缓存 / 去沉积物 / 去 No-op”装入工作记忆；
2. **绝不盲信文档声称的事实**，而是立刻跑命令实证核查：
   - 检查 `.github`、`.husky/`、`git config core.hooksPath`；
   - `grep` 核实文档提到的 `progressCache`、`price|cents|amount`、`deletedAt|deleted_at` 是否真的存在；
   - 试跑 `prettier --check` 并统计现有规则在当前代码库中的存量违规数。
3. `1m 9s` 后给出诊断结论：预计可将 `420`（实为 `421`）行压到 `~80` 行（最终编辑落地为 `111` 行），并给出**按阻力由低到高的 4 步实施路线**：
   1. 先删掉第 3、5、6 类（零新工具依赖，立竿见影）；
   2. 接入 Prettier 与 pre-commit hook；
   3. 引入 ESLint 并修掉少量存量违规；
   4. 落地 Schema 架构测试。

### 2. 六大类清理清单逐层拆解（`00:38–03:33`）

| 分类 | 核心诊断与实证数据 | 处置方式 |
| :--- | :--- | :--- |
| **1. 缺失护栏 & Prettier 规则** | 全仓唯一接线的检查只有 `depcruise`；`.husky/` 仅剩 `_/` 空目录；无 `.github/`；`.prettierrc` 从未运行，**37 个 `app/` 文件违规**；双引号规则在文档第 `243` 和 `289` 行重复写了两次 | 删除 7 条格式散文（2 空格、分号、80 字符折行、尾逗号、双引号、行尾空格、末尾换行），改为 `format:check` + `npm run check` + pre-commit hook |
| **2. 缺失 ESLint / Knip（~30 条）** | 大量机械规则散落在散文中；特别标出 `Files under 500 lines`（`max-lines`）属于**需人类拍板的决策项**——存量 `instructor.$courseId.tsx` 已达 **2,217 行**、`lessons.$lessonId.tsx` **1,868 行**、某测试文件 **1,233 行**，必须决定设白名单还是放弃 | 映射到现成插件：`@typescript-eslint/no-explicit-any` / `no-non-null-assertion`、`eqeqeq`、`prefer-const` / `no-var`、`no-console`（允许 `error`）、`react-hooks/exhaustive-deps`、`react/jsx-key` / `no-array-index-key`、`jsx-a11y/*`、单文件导出检测交 `knip` |
| **3. 过时、矛盾、重复与失真** | ① 过时：`progressCache` 全仓不存在；② 矛盾：第 `187` 行首选 `interface` vs 第 `326` 行组件 Props 用 `type`；③ 重复：N+1 写了两遍，输入校验写了三遍；④ 失真：第 `56` 行谎称 `lint:boundaries` 管住了全部路由，实际只管 `instructor.analytics.tsx`；⑤ 结构损坏：错乱 `###` 层级与 `## Also` 杂物堆 | 立刻删旧、合并重复、修正边界文档实情（或后续扩展 `depcruise`）；`interface` vs `type` 二选一后交给 `@typescript-eslint/consistent-type-definitions` |
| **4. Schema 确定性不变量** | 针对 `app/db/schema.ts` 与 `drizzle/` 的可验证结构事实 | 3 条写成 **1 个 Vitest 测试**（金额禁 `real` 用整数分、时间戳用 UTC ISO 字符串、外键必有索引——当前 Schema 已通过）；“迁移仅向前”写成 **pre-commit 检查**（`--diff-filter=M` 拦截修改 `drizzle/` 既有文件） |
| **5. 流程规范（不属于 Diff 审查）** | 9 条 Git/工作流纪律：PR 单一职责、分支名匹配票号、Commit 写 Why、squash、rebase 禁 merge、非预期 lockfile 变更、push 前跑检查（`CLAUDE.md` 已有）、先写测试再修 Bug（`tdd` Skill 已覆盖）、禁提交生成物 | 全部移出 `CODING_STANDARDS.md`；其中“禁提交生成物”直接变成 `.gitignore` 规则 |
| **6. No-ops 与含糊废话（~20 条）** | 模型默认就会或过于笼统无法执行：`measure before you optimize`、`mobile first`、`lazy load below the fold`、`debounce keystrokes`、`colour is never the only signal`、`keep heading levels in order`、`assert an invariant rather than commenting it`、`don't test the framework`、`hoist constants`、`return early`、`name functions for what they return`、`prefer pure functions`、`catch the narrowest error`、`log the error`、`never log a secret`、`one assertion per test`、`keep fixtures close`、`default parameters`、`prefer composition / wait until second reason to change`、`never mutate an argument`、`Do not nest > 3 levels` | 整条彻底删除，释放审查 Agent 注意力 |

### 3. 幸存者画像：111 行成品里留下的 15 条「真规范」（`03:33–03:42` & `04:54–05:22`）
为什么这 15 条经受住了大斧修剪？因为它们几乎全部满足两个特征：**无法被通用 Linter 廉价捕获**，且**直指具体业务灾难或架构铁律**：

1. **在边界用 Schema 解析不可信输入（`L15`，3 合 1）**：表单、Query、请求体进查询前必须过 Zod；数字转换走 Schema 强制转换而非 `Number()`——*保留了真实事故：`Number("")` 返回 `0`，曾让所有学员意外打开 `lessonId` 0*。
2. **Action 与 Loader 必须分别鉴权（`L23`）**：Loader 守卫护不住独立发起的 Action 请求——*真实事故：`/admin/refunds` 曾有一周允许任意登录用户批准退款*。
3. **路由不直接查询模块拥有的数据（`L29`）**：路由须调用模块接口（如 `instructorAnalytics`）而非直连 `~/db` 或 `drizzle-orm`；**已诚实修正说明** `npm run lint:boundaries` 目前仅强制覆盖 `instructor.analytics.tsx`，其余模块需审查时人工把关。
4. **测试通过被测模块自身完成 Arrange（`L39`）**：调用模块公开函数构造测试前置状态（缺函数就补），禁止测试代码裸插数据库表。
5. **关联写操作必须包在事务中（`L45`）**：必须同成同败的多步写入强制走 Transaction。
6. **禁止在循环内查库（`L52`，合并 N+1）**。
7. **所有会随时间增长的列表必须分页（`L57`）**：*真实事故：讲师学员页在第一门大课上线后直接超时*。
8. **人类可指向的对象必须软删除（`L63`）**：被引用或可链接实体用标记删除并在读路径过滤——*真实事故：硬删一节课连带删光了学员笔记与书签*。
9. **枚举统一收口在 Schema 文件（`L69`）**：状态字符串必须在 `app/db/schema.ts` 定义枚举而非散落字面量——*真实事故：退款状态在 4 个文件里叫 `"pending"`，在 1 个文件里叫 `"Pending"`*。
10. **注入时钟而非硬调 `Date.now()`（`L75`）**：*真实事故：退款窗口测试每天午夜必挂*。
11. **密钥只留在服务端（`L81`）**：凡是浏览器能读到的东西一律视为公开。
12. **失败时抛出 Response 而非返回状态值（`Fail with a thrown response`）**。
13. **渲染路径禁止副作用（`No side effects in the render path`）**。
14. **能派生就不持久化存储（`Derive, don't store`）**。
15. **注释只解释 Why，让代码解释自己（`L108–111`）**：先通过命名和提取消灭注释；只有代码本身无法表达的约束、决策或 ADR 链接才配写注释，复述 *what* 的注释在代码一改就会立刻过期。

### 4. Secret Gist 跨会话技巧 & Skill 的“两半架构”（`03:42–05:42`）
- **为什么存成 Secret Gist 而不是本地临时文件？**
  - 本地 `TODO-LINT.md` 容易不小心提交进 Git 变成新的文档沉积物，切分支也可能丢；
  - 存成 GitHub Secret Gist（`lint-rules-plan.md`），既不污染仓库，又能直接把 URL 贴给下一课 `/clear` 后的全新会话（正是 [061](./061-our-first-automated-checks-第一批自动化检查.md) 的起手式！）。
- **Matt 点破的 Skill 元认知（`04:23–04:53`）**：
  - 每个 Skill 本质上都由 **两半（two halves）** 构成：
    1. **Steps（执行步骤清单）**；
    2. **Reference material（问题域指导原则与参考标准）**。
  - 很多工程师把 Skill 当成死板宏命令，觉得场景不完全匹配就不能用；实际上，你可以像本课调用 `/retro` 那样——**明确禁用或改写它的 Steps，只榨取它的 Reference material**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中两段完整实战 Prompt 原文

**Prompt 1 — 借用 `/retro` 的 Reference 做仓库实证审计（`00:00–00:22`）：**
```text
/retro I have an enormous coding standards.md file that has been, you know, put together by a bunch of my colleagues and built up over time. I want to take a look at it and I want to scan it. There are two things I might want to do with each rule: either delete it or turn it into an automated check. Don't worry about scanning any previous sessions for this. We just want to look at the repo as it is now.
```

**Prompt 2 — 执行剪枝 + 抽离改造计划至 Secret Gist（`04:06–04:18`）：**
```text
Okay, can you cut down the coding standards down to your recommended size? I really like what you've done there. And then can you take all of the recommended lint rules and can you save those to a secret gist? That way I can apply them later in a separate session.
```

### 产出物 1：瘦身前后对比（`CODING_STANDARDS.md` 421 行 → 111 行）

```diff
- ## Debounce anything that fires on keystroke
- ## Prefer a pure function
- ## Do not commit generated files
- ## Assert an invariant rather than commenting it
- ## Do not nest more than three levels
- ## Run the checks before you push
  ... (共计删除 310 行格式/静态规则/过时/重复/流程/No-op)

+ ## Comments explain why
+ Name and extract until a comment is unnecessary. A comment earns its place
+ only for a *why* the code cannot express: a constraint, a decision, a link
+ to the ADR behind it. A comment that restates *what* the code does goes
+ stale the first time the code changes.
```

### 产出物 2：跨会话 Secret Gist（`lint-rules-plan.md`）

```markdown
# Lint rules plan: cohort-005-project
(Extracted from CODING_STANDARDS.md on spec-36-permissions, 2026-10-13)

Suggested order:
1. Prettier and the pre-commit hook.
2. ESLint.
3. The schema test.
4. Git hooks.
Run `npm run check` after each step.
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 的 [`skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)、[`skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) 与 [`CHANGELOG.md`](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md)：
- **「Skill 的两半」在源码结构中清晰可见**：`retro/SKILL.md` 本身就严格分为 `## Steps`（第 9–25 行）与 `## Reference`（第 27–44 行）两大顶层章节；更进一步，`writing-for-agents/SKILL.md` 在 `## Information hierarchy`（第 31 行）将这一理念系统化为所有 Agent 文档的通用结构——*"A document is built from two content types: **steps** (the ordered actions the agent performs) and **reference** (definitions, rules, facts consulted on demand)."*
- **“未接线检查本身即缺陷”与源码逐字吻合**：本课 Claude 主动检查 `.prettierrc`、`.husky/`、`core.hooksPath` 与 `.github/` 并非偶然——正是 `retro/SKILL.md` 第 18 行明确要求：*"Read the repo's own check command first... so a check that already exists but sits unwired or silently broken is the finding, not a reinvention. A repo with no guardrail (no pre-commit hook and no CI job...) is itself a finding."*
- **`code-review` 联动更新**：官方仓库在 PR `#1208`（`CHANGELOG.md`）进一步强化了 `code-review` 自动搜索仓库规范文件并把 `CODING_STANDARDS.md` / `CONTRIBUTING.md` 强制交给 Standards 子 Agent 的机制——这意味着把 `CODING_STANDARDS.md` 从 421 行压成 111 行高信噪比文档，收益会直接乘以未来每一次 `/code-review` 调用。
- **官方诚实指出的边界（`docs/engineering/retro.md`）**：`retro` 很擅长修剪散文文档（No-op 与错位规则），但**它无法自动审计上个月装进去的 Linter 规则是否已经变成噪声**——未来若某条静态规则频繁误伤好代码，仍需人类主动裁剪。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Unwired Guardrail（未接线护栏）** | 仓库中已经存在配置文件或依赖（如 `.prettierrc`、空 `.husky/`），但未接入 `npm run check`、Git Hook 或 CI，导致长期形同虚设并静默积累违规的隐蔽缺陷。 | 重复引入新工具替代已有配置 |
| **Two Halves of a Skill（Skill 的两半结构）** | Skill 文档由 **Steps（执行步骤）** 与 **Reference（参考原则/领域知识）** 两部分构成；实战中可通过 Prompt 显式禁用/覆盖 Steps，单独复用其 Reference 指导非常规任务。 | 把 Skill 当成不可拆解的黑盒宏命令 |
| **Incident-Backed Rule（事故背书型规范）** | 留在 `CODING_STANDARDS.md` 中的高信噪比判断型规则：除写清约束外，附带一句真实线上/测试事故（如 `Number("") === 0`、午夜单测失败），显著强化审查 Agent 对规则权重的理解。 | 无背景的抽象教条清单 |
| **Secret Gist Handoff（私密 Gist 跨会话暂存）** | 将审计产出的多步改造计划存为 GitHub Secret Gist，既避免把临时计划提交进仓库制造新沉积物，又便于在 `/clear` 后的新会话里通过单条 URL 精准接续执行。 | 在仓库根目录堆砌临时 `PLAN.md` / `TODO.md` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **74% 的团队编码规范其实不该以散文形式存在**：从 421 行砍到 111 行的案例揭示了典型真相——绝大多数规范要么该交 Prettier/ESLint/Knip/Schema 单测，要么是过时/矛盾/重复/No-op，真正需要 LLM 审查的主观判断往往只有十几条。
2. **先查“假护栏”，再造新工具**：让 Agent 审计规范时，务必先核对 `.prettierrc`、`.husky/`、`package.json`、`git config core.hooksPath` 与 `.github/workflows`——把已装却没接线的护栏接通，往往比引入新依赖回报高十倍。
3. **好规范保留「事故故事」，砍掉「空洞口号」**：像 `Number("") === 0`、`/admin/refunds` 越权一周、`"pending"` vs `"Pending"` 这种一句话事故背书，既防止后人误删规则，也让评审 Agent 一眼明白这条规则的严重级别。
4. **善用「审计 → Secret Gist → 新会话逐项落地」的解耦节奏**：避免在同一个膨胀会话里既做大范围盘点又装一堆工具改几十个文件。

### 可直接复用的操作清单
- [ ] 在自己项目里跑一次本课同款实证审计（附带规范文件 + 要求 Agent 检查既有 `.husky`/CI/formatter 是否真正接线并统计存量违规）。
- [ ] 检查最终留下的每条规范：凡是能写 10 行 Vitest 结构测试锁死的 Schema 不变量（如金额字段类型、外键索引、枚举定义），立刻从散文移进测试清单。
- [ ] 对审计出的 `max-lines` 等会撞上存量巨型文件的规则，**先做人工决策**（设增量棘轮/只检 staged 文件，或直接放弃），不要让 Agent 盲目开全局报错。
- [ ] 将多步工具链改造清单通过 `gh gist create` 存成 Secret Gist，`/clear` 后分步实施（每完成一步跑 `npm run check`）。

---

## 🔍 批判性思考 & 时效性提醒

- **适用边界 / 过度工程化警示**：
  - **Secret Gist 并非对所有企业仓库都合规**：在严格合规或封闭内网的公司项目里，切忌把含内部文件名、表名或历史安全事故细节的计划发到公网 GitHub Secret Gist（Secret Gist 只是不可搜索，拿到 URL 即可访问）；企业环境应改为发到**私有仓库 Issue / 内部 Wiki / 非提交的 scratch 路径**。
- **反模式与实战隐患**：
  - **盲目删除所有“常识规则”的风险**：`writing-for-agents` 强调 No-op 判定要看当前主力模型的实际默认行为。如果团队同时混用强模型（如 Opus）与轻量/本地小模型，某些对 Opus 是 No-op 的约束（例如 `prefer pure functions` 或 `never log a secret`），对弱模型未必是 No-op——裁剪前应先明确团队审查 Agent 固定使用的模型档位。
  - **Schema 测试替代规范时别忘“防静默失效”**：本课提出用 Vitest 检验“所有外键必有索引”、“金额不用 `real`”是非常聪明的架构测试（Fitness Function），但落地时务必遵循 `053` 的 **Prove the Rules Bite** 原则——故意加一个坏字段确认测试会变红，防止测试因为导入路径或反射逻辑漏扫而永远绿灯。
- **时效性与生态演进**：
  - 本课 Agent 在 `lint-rules-plan.md` 里默认推荐 Prettier + ESLint，但在后续课次（`063+`）与 2026–2027 年的前端工具链演进中，为了压进 `< 3s` pre-commit 预算，团队越来越多采用 Rust/Go 编写的高速替代品（如 `oxfmt`/`oxlint`/`biome`/`tsgo`）。因此**先把审计出的规范清单抽象成“规则意图”**（而非死绑某一套慢速插件），能让你在后续无缝升级高速引擎。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)
- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- 上一课：[059 - Pruning CODING_STANDARDS.md（精简编码规范文档）](./059-pruning-coding-standards-精简编码规范文档.md)
- 下一课：[061 - Our First Automated Checks（第一批自动化检查）](./061-our-first-automated-checks-第一批自动化检查.md)
