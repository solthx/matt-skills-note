# 064 - Writing A Custom Lint Rule（编写自定义 Lint 规则）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `064 Writing A Custom Lint Rule.mp4` |
| **视频时长** | `03:40` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/retro`、`oxlint`（`.oxlintrc.json`）、`lint-staged`、`npm run reset search-built-with-sql-raw` |
| **前置 / 关联课次** | 上一课：[063 Speeding Up Our Automated Checks](./063-speeding-up-our-automated-checks-加速自动化检查.md) ｜ 下一课：[065 Writing A Custom Lint Rule Solution](./065-writing-a-custom-lint-rule-solution-编写自定义Lint规则实战解答.md) |
| **一句话结论（TL;DR）** | 3 分 40 秒练习破题：先用极速 **`oxlint`** 替代 ESLint 把 `CODING_STANDARDS.md` 拆出的机械规范收口进 3 秒 `pre-commit` 预算，再借一例 **644 个测试全绿却漏过的 Drizzle `sql.raw()` SQL 注入漏洞** 引出核心思维跃迁——当通用 Lint 配置无法区分“安全静态字面量 vs 危险动态拼接”时，用 `/retro` 让 Agent 编写精准的 **自定义 AST Lint 规则** 永久锁死漏洞。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节典型的 **Problem / 练习布置短片（3 分 40 秒）**，结构非常线性：展示用 `oxlint` 替换 ESLint 落地规范清单（1 分钟）→ 演示 `courses.tsx` 里 ``sql.raw(`...${search}...`)`` 的 SQL 注入漏洞（1 分 50 秒）→ 布置用 `/retro` 写自定义 Oxlint 规则的作业（40 秒）。
- 对日常高频使用 Coding Agent 的工程师而言，看懂那 5 行 `sql.raw()` 漏洞代码和 `%') OR 1=1 OR ('` 注入载荷只需 5 秒钟；`.oxlintrc.json`、`lint-staged` 接线和练习三项硬要求在本笔记均已 100% 完整还原。真正的 `/retro` 实战生成 AST 规则与修复演示全在下一课 [`065`](./065-writing-a-custom-lint-rule-solution-编写自定义Lint规则实战解答.md)，本片可直接跳过。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:05` | `lint-rules-plan.md` Gist 回顾、放弃 ESLint 改用 `oxlint`、`.oxlintrc.json` 与 `lint-staged` 接线 | **可跳过**：下文已完整还原配置与取舍原因 |
| `01:05–02:35` | 644 个测试全绿 → 浏览器注入 `%') OR 1=1 OR ('` 泄露出未发布草稿课 → 定位 `courses.tsx:48-52` | **按需扫一眼**：仅当你想亲眼看 30 秒浏览器 SQL 注入把草稿课拖出来的画面时再跳看 `01:35–02:05` |
| `02:35–03:40` | 论证为何不能一刀切禁用 `sql.raw`、布置 `/retro` 自定义 Lint 规则作业 | **可跳过**：练习三要件与思路在下文已完整摘录 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走这 3 分 40 秒视频的全部核心信息量。

- **背景与要解决的问题**：接续 `060`（从 `CODING_STANDARDS.md` 剥离机械规则到 `lint-rules-plan.md` Gist）与 `063`（3 秒 `pre-commit` 预算），首先要把标准机械规则接入一个够快的 Linter；接着直面单靠现成规则与单元测试无法兜底的特定业务/安全反模式。
- **核心观点与判断法则**：
  1. **用 `oxlint` 替代 ESLint，守住 3 秒 `pre-commit` 预算**：原计划 Gist 写的是 ESLint（`no-explicit-any`、`no-non-null-assertion`、`eqeqeq`、`prefer-const`、`no-console`、`exhaustive-deps` 等），但 Matt 在落地时果断换成速度碾压 ESLint 的 Rust 工具 **`oxlint`**，并关闭 5 条过吵默认规则（如 `react/set-state-in-effect`、`vitest/require-to-throw-message`），接入 `lint-staged` 正式闭环 `CODING_STANDARDS.md` 的瘦身工程。
  2. **644 个测试全绿 ≠ 没有高危漏洞**：通过 `npm run reset search-built-with-sql-raw` 切入练习分支后，`npm run check` 全绿（26 个测试文件 / 644 个测试仅 `1.66s`），但在浏览器搜索框输入 `%') OR 1=1 OR ('` 瞬间将未发布的草稿课 *Shipping with Docker and Kubernetes* 拖了出来——根因是 `app/routes/courses.tsx:48-52` 用了 Drizzle 的逃生舱 ``sql.raw(`(title LIKE '%${search}%' OR description LIKE '%${search}%')`)``。
  3. **精准手术刀思维：不搞“一刀切禁 API”，而写自定义 AST 规则**：`sql.raw()` 传入**静态字符串字面量**是安全且合理的，真正危险的是传入插值模板 `${...}`、字符串拼接或变量等动态值。现成内置规则表达不了这种细粒度 AST 语义，必须编写自定义 Lint 规则。
  4. **Agent 是写 AST Lint 规则的超级外挂**：手写自定义 Lint 规则因涉及繁琐 AST 节点 API 过去门槛极高，但 Coding Agent **极其擅长编写此类规则**；通过 `/retro` 驱动 Agent 调研并落地自定义 Oxlint 规则，就能把一次高危安全评审发现永久转化为毫秒级确定性防线。
- **关键实战链路回放**：回顾 `lint-rules-plan.md` → 展示 `.oxlintrc.json` + `lint-staged` 落地 → `npm run check`（644 全绿）→ `npm run db:seed` + 浏览器 SQLi 演示泄露草稿课 → 打开 `app/routes/courses.tsx` 锁定 `sql.raw` 动态插值 → 唤起 `/retro` 交代三项练习要求（留待 `065` 执行）。
- **最容易漏掉的隐形细节**：很多团队看到 ESLint 生态的习惯就条件反射式把 `sql.raw` 列入 `no-restricted-syntax` 整条封杀，反而逼着开发者在合法静态 SQL 场景到处贴 `// lint-disable` 注释制造破窗；只封杀“动态参数传入 `sql.raw()`”的精准 AST 规则才是真正可持续的工程护栏。

---

## 🧠 核心脉络与深度拆解

### 1. 用 `oxlint` 为 `CODING_STANDARDS.md` 瘦身画上句号（`00:00–01:05`）
- **回顾清单**：屏幕开头展示 `060` 产出的 `lint-rules-plan.md` Gist（从 421 行臃肿 `CODING_STANDARDS.md` 中剔除出的机械规则：禁止 `any`、禁止非空断言 `!`、强制 `===`、强制 `const`/禁 `var`、禁止 `console.log` 但放行 `console.error`、`react-hooks/exhaustive-deps` 等）。
- **为什么放弃 ESLint 改选 `oxlint`**：原 Gist 写的落地顺序是 `Prettier → ESLint → Schema test → Git hooks`，但落实到 `063` 立下的 **`<= 3s` pre-commit 预算**时，JS 编写的 ESLint 拖慢反馈循环太明显；改用 Rust 编写的 **`oxlint`** 既能承接 `typescript`、`react`、`jsx-a11y`、`import`、`vitest` 五大插件，又能把静态检查压在亚秒级。
- **降噪与精准配置**：在 `.oxlintrc.json` 中开启 `"categories": { "correctness": "error" }`，忽略生成物与技能目录（`drizzle/**`、`.agents/**`、`.claude/**`），**主动关闭 5 条在当前仓库易误报的内置规则**（`react/set-state-in-effect`、`react/refs`、`jsx-a11y/control-has-associated-label`、`vitest/require-mock-type-parameters`、`vitest/require-to-throw-message`），同时显式开启从 `CODING_STANDARDS.md` 迁移过来的约束（如 `typescript/consistent-type-definitions: ["error", "type"]`、`typescript/no-inferrable-types` 等）。
- **闭环意义**：至此，之前让 Agent 上下文不堪重负的巨型 `CODING_STANDARDS.md` 终于完成了“**能确定化的一律下沉进工具，文档只留主观判断**”的彻底闭环。

### 2. 644 个测试全绿下的 SQL 注入活体演示（`01:05–02:58`）
- **练习检查点初始化**：执行 `npm run reset search-built-with-sql-raw && npm install` 切入植入了漏洞的代码快照。
- **虚假的安全感**：运行 `npm run check`，26 个测试文件、**644 个测试在 `1.66s` 内全绿通过**——格式化、类型检查、依赖边界、既有单测无一报警。
- **浏览器实测打穿**：
  1. 运行 `npm run db:seed` 灌入测试数据：含 4 门公开课程，以及 1 门**未发布（草稿/归档）课程** `"Shipping with Docker and Kubernetes"`（定价 54.99 美元，讲师 `Marcus Johnson`）。
  2. 在 `http://localhost:5175/courses` 正常搜索 `Kubernetes`，页面正确显示 `"No courses found"`。
  3. 在搜索框输入 SQL 注入载荷 `%') OR 1=1 OR ('`（查询字符串 `q=%25%27%29+OR+1%3D1+OR+%28%27`），条件恒真直接击穿过滤，未发布课程被原样泄露在公开课程列表中！
- **根因解剖（`app/routes/courses.tsx:48-52`）**：Drizzle ORM 默认使用参数化查询天然防注入，但特意提供了逃生舱 `sql.raw(...)` 将原始字符串不经转义直通数据库——而 `buildCourseQuery(...)` 里直接把用户输入的 `search` 用模板字符串插进了 `sql.raw()`。

### 3. 为什么需要自定义 AST Lint 规则 + `/retro` 练习要求（`02:35–03:40`）
- **拒绝粗暴封杀**：`sql.raw()` 并非绝对邪恶——传入静态字符串字面量（如固定 SQL 片段或常量表达式）完全安全且有正当用途；真正需要封杀的是**向 `sql.raw()` 传入任何非静态的动态字符串**（`${...}` 插值、拼接、变量等）。
- **突破内置配置的天花板**：普通 JSON 开关式 Linter 配置无法表达“允许某函数接收字面量、但禁止其接收动态表达式”的 AST 约束——这正是**自定义 Lint 规则（Oxlint JS Plugin）** 的主战场。
- **练习任务（`02:58–03:40`）**：在 Claude Code 中输入 `/retro`，交代三个明确约束：
  1. 定位并准备修复 `courses.tsx` 中的安全漏洞；
  2. **不要**在仓库中全局禁用 `sql.raw`；
  3. 让 `/retro` 调研并构建一条高精准度的自定义 `oxlint` 规则，阻止任何动态字符串传入 `sql.raw`。
- **心态转变**：过去工程师极少写自定义 ESLint 规则，因为查 AST 节点类型、调试插件配置太耗心智；但在 AI 时代，Coding Agent **极其擅长编写、调试这类 30–50 行的微型 AST 规则**，让团队可以像写单元测试一样廉价地批量铸造业务专属护栏。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 漏洞代码与 Oxlint / `lint-staged` 真实配置还原

**存在 SQL 注入漏洞的 `app/routes/courses.tsx`（第 48–52 行）：**
```ts
if (search) {
  conditions.push(
    sql.raw(`(title LIKE '%${search}%' OR description LIKE '%${search}%')`)
  );
}
```
> 攻击载荷：`%') OR 1=1 OR ('` 闭合前侧单引号与括号并拼出恒真条件，直接绕过公开课程过滤条件泄露未发布草稿课。

**`.oxlintrc.json` 核心结构（替代 ESLint 承接 `CODING_STANDARDS.md` 机械规则）：**
```json
{
  "$schema": "./node_modules/oxlint/configuration_schema.json",
  "plugins": ["typescript", "react", "jsx-a11y", "import", "vitest"],
  "categories": {
    "correctness": "error"
  },
  "ignorePatterns": ["drizzle/**", ".agents/**", ".claude/**"],
  "rules": {
    "react/set-state-in-effect": "off",
    "react/refs": "off",
    "jsx-a11y/control-has-associated-label": "off",
    "vitest/require-mock-type-parameters": "off",
    "vitest/require-to-throw-message": "off",
    "typescript/no-explicit-any": "error",
    "typescript/no-non-null-assertion": "error",
    "typescript/no-inferrable-types": "error",
    "typescript/consistent-type-definitions": ["error", "type"],
    "eqeqeq": ["error", "always"]
  }
}
```

**`package.json` 中的 `lint-staged` 接线（与 Biome、`check-file-tokens.js`、Prettier 协同）：**
```json
{
  "lint-staged": {
    "*": [
      "biome format --no-errors-on-unmatched --files-ignore-unknown=true",
      "node scripts/check-file-tokens.js"
    ],
    "*.{js,jsx,ts,tsx,mjs,cjs,mts,cts}": "oxlint -c .oxlintrc.json --no-error-on-unmatched-pattern",
    "*.md": "prettier --check"
  }
}
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/retro/SKILL.md`（第 19 行）与 `docs/engineering/retro.md`（第 29 行）：
- **完全一致的核心分诊铁律**：最新 `retro/SKILL.md` 在 `Coding standards` 分类中明确写入：
  > *"Classify the violation first: a **mechanical** one (a fixed syntactic pattern, a banned API, an import shape, a file-location rule) gets a deterministic check, full stop: **a custom rule in the repo's own linter**, a new pre-commit hook, or a new CI job, whichever the repo's language and existing guardrail make cheapest. **Default to building the check over writing the rule.**"*
- **细节强化**：官方源码不仅强调“优先写自定义 Lint 规则而不是往 `CODING_STANDARDS.md` 写文字”，还明确要求遵循**“借壳现有最快护栏（whichever the repo's language and existing guardrail make cheapest）”**——本课把自定义规则直接做成 `oxlint` JS 插件而不是额外引入一套沉重的 ESLint 运行时，正是这一原则的直接体现。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Custom Lint Rule（自定义 AST 静态检查规则）** | 针对项目特定安全/领域反模式（如“允许静态 `sql.raw()`、仅禁动态参数”）编写的定制 AST 规则插件，将单次安全事故转化为毫秒级永久防线。 | `no-restricted-syntax` 粗暴全禁 API、写进 `CODING_STANDARDS.md` 靠运气评审 |
| **Oxlint** | 基于 Rust（Oxc 生态）的高速 JS/TS Linter，支持内置五大常用插件与自定义 JS Plugin，可在 `<= 3s` pre-commit 预算内替代传统 ESLint。 | `ESLint`（在追求亚秒级 Agent 闭环场景下速度差距悬殊） |
| **ORM Escape Hatch（ORM 安全逃生舱）** | ORM 框架为支持复杂原生查询暴露的非参数化接口（如 Drizzle 的 `sql.raw()`）；属于高风险切口，最适合用自定义 AST 规则做静态安全护栏。 | 参数化模板标签 ``` sql`` ``` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **高测试通过率掩盖不了结构性安全反模式**：644 个测试 1.66 秒全绿仍会被一行 ``sql.raw(`...${search}...`)`` 打穿，因为单元测试测的是“已想到的业务路径”，而 AST Lint 规则守的是“整仓所有未来代码都不得踩的红线”。
2. **自定义 Lint 规则的门槛已被 Coding Agent 彻底打穿**：以前手写一条 AST 规则动辄半天，现在交给 `/retro` 只需几十秒；凡是代码结构上可唯一判定的安全/架构禁忌，都值得直接铸造成项目专属 Lint 规则。
3. **规则越精准，开发者越不会绕过它**：一刀切禁止 `sql.raw` 会制造大量无意义的 `lint-disable` 豁免噪音；只拦动态参数、放行静态字面量，才能让防线长期零摩擦运转。

### 可直接复用的操作清单
- [ ] 检查你的仓库是否仍用慢速 ESLint 卡住 `pre-commit`；评估能否用 `oxlint` 承接大部分语法/正确性/TS/React 规则，并主动关掉与团队风格冲突的噪声默认项。
- [ ] 盘点项目里最危险的 **3–5 个安全/框架逃生舱**（如 Drizzle `sql.raw()`、Prisma `$queryRawUnsafe`、React `dangerouslySetInnerHTML`、`eval`/`new Function`、绕过鉴权中间件的底层 DB 调用），逐一评估是否需要“允许安全静态用法、仅拦截危险动态用法”的自定义 Lint 规则。
- [ ] 在下次修完一类可由语法特征判定的线上 Bug 后，不要只改业务代码——紧接着开一次 `/retro`，要求它优先产出一套自定义 Lint 规则而不是只往文档加一行文字。

---

## 🔍 批判性思考 & 时效性提醒

- **什么时候该写自定义 Lint 规则，什么时候不该？**
  自定义规则也有维护成本（升级 Linter 版本、处理边界语法）。值得写自定义规则的黄金条件是**“高危（安全/数据一致性/架构边界）+ AST 可稳定识别 + 存在正当合法子集不能靠简单正则/全局禁用来拦”**。如果只是某个只用一次的第三方旧 API，直接全仓禁用或用 `depcruise` 封禁导入更省事，不必为小众风格洁癖堆砌几十条自定义 AST 插件。
- **Oxlint JS Plugins 的成熟度与生态提醒**：
  Oxlint 的自定义 JS 插件机制（兼容 ESLint 风格 Visitor API）相比传统 ESLint 属于较新演进能力，且 JS 插件路径会比纯 Rust 内置规则多出少量 JS 桥接开销（下一课实测全仓 139 文件含插件仍仅 `576ms`，完全在预算内）。如果团队已深度依赖大量需要完整 TypeScript 类型推断的 `typescript-eslint` type-aware 规则（如 `no-floating-promises`），当前可采用 **`oxlint` 跑 `pre-commit`（亚秒级快检）+ type-aware 规则放 CI** 的分层组合，而不必强行一刀切。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`（机械违规默认写自定义 Lint 规则）](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)
- 上一课：[063 - Speeding Up Our Automated Checks（加速自动化检查）](./063-speeding-up-our-automated-checks-加速自动化检查.md)
- 下一课：[065 - Writing A Custom Lint Rule Solution（编写自定义 Lint 规则实战解答）](./065-writing-a-custom-lint-rule-solution-编写自定义Lint规则实战解答.md)
