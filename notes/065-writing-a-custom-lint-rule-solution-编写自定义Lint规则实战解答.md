# 065 - Writing A Custom Lint Rule Solution（编写自定义 Lint 规则实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `065 Writing A Custom Lint Rule Solution.mp4` |
| **视频时长** | `01:48` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/retro`（自动链式加载 `writing-for-agents`）、`oxlint` JS Plugin（`lint-rules/sql-raw.js`）、`.oxlintrc.json`、`npm run lint:oxlint`、`npm run check` |
| **前置 / 关联课次** | 上一课：[064 Writing A Custom Lint Rule](./064-writing-a-custom-lint-rule-编写自定义Lint规则.md) ｜ 下一课：[066 Mutation Testing](./066-mutation-testing-变异测试实战.md) |
| **一句话结论（TL;DR）** | 仅耗 **`38.2k` tokens（`4.0%` 上下文）与 `58s`**，`/retro` 自动加载 `writing-for-agents` 写出仅 **39 行**的自定义 Oxlint AST 插件 `lint-rules/sql-raw.js`（全仓 139 文件 / 170 规则跑完仅 **`576ms`**），不仅在报错中自带“正向修复指南”精准定位 `courses.tsx:50` 的 SQL 注入，还克制地拒绝过早往 `CODING_STANDARDS.md` 灌水；随后一句 `"Fix the bug!"` 用 `like()` 封堵漏洞并全绿验证。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 全片仅 **1 分 48 秒**，节奏非常紧凑：展示输入 `/retro` Prompt → 展示 Agent 产出的 39 行 `lint-rules/sql-raw.js` 与 `oxlint` 报错面板 → 一句 `"Fix the bug!"` 恢复 `like()` 并在浏览器确认注入失效。全程没有意外翻车或复杂多轮纠偏。
- 本笔记已将**完整 Prompt、39 行自定义 AST 插件源码、完整 `oxlint` 终端报错与耗时、以及 `/retro` 拒绝污染 `CODING_STANDARDS.md` 的原话** 100% 无损还原；你花 60 秒读完下方内容即可直接拿走全部技术细节（甚至外加视频里没提到的 AST 绕过盲区审视），完全不必打开原片。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:25` | 输入 `/retro` Prompt、自动触发 `Skill(writing-for-agents)` 与 6 条命令定位漏洞 | **可跳过**：Prompt 原文与执行链已完整还原 |
| `00:26–01:09` | 展示 `lint-rules/sql-raw.js` 源码、`576ms` 报错输出、`38.2k` Token 消耗与 `/retro` 第 2 点克制建议 | **仅按需扫 30 秒**：下文已完整贴出全部代码、终端输出与原话 |
| `01:09–01:48` | `"Fix the bug!"` → 恢复 `like()`、644 测试全绿、浏览器验证注入载荷不再泄露草稿课 | **可跳过**：标准修复闭环，看总结即可 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走这 1 分 48 秒视频的全部核心信息量。

- **背景与要解决的问题**：接续 `064` 在 `app/routes/courses.tsx:50` 暴露的 `sql.raw()` SQL 注入漏洞，需求是让 `/retro` 既不全局封杀 `sql.raw()`，又打造一条精准自定义 `oxlint` 规则永久杜绝任何动态字符串流入 `sql.raw()`。
- **核心观点与判断法则**：
  1. **极低成本产出高壁垒 AST 护栏**：人类手写 AST Visitor 得查 `Literal` / `TemplateLiteral` / `MemberExpression` / `Identifier` 等节点结构，极易劝退；Agent 仅用 **`58s`、`38.2k` tokens（`4.0%` 上下文）** 就写出 39 行干净的 `lint-rules/sql-raw.js` 并完成 `.oxlintrc.json` 注册（同时针对 `lint-rules/**` 放行 `import/no-default-export`）。
  2. **白名单式 AST 判定比黑名单更安全**：规则用 `isStaticString(node)` 严格只放行两种静态 AST 节点——普通字符串 `Literal`（`typeof node.value === "string"`）与无插值表达式的 `TemplateLiteral`（`node.expressions.length === 0`）；其他一切动态插值、拼接、变量甚至漏参都会立刻报红。
  3. **`writing-for-agents` 加持的“正向报错信息”**：`/retro` 首步自动加载 `writing-for-agents`，写出的报错文案既指明违禁事实，又直接给出**唯一正确的正向替换方案**：```"sql.raw() only accepts a static string. Pass dynamic values through the sql`` template tag, which parameterizes them."```——把 `062` 的**报错驱动渐进式披露**贯彻到自定义 Lint 规则。
  4. **性能几乎零开销**：挂上 JS 插件后，`npm run lint:oxlint` 扫描全仓 **139 个文件、170 条规则（10 线程）仅耗时 `576ms`**，精准狙击 `app/routes/courses.tsx:50:15` 且其余 138 文件零误报。
  5. **`/retro` 的反臃肿克制哲学（全片最容易忽略的金句）**：Agent 在 Point 2 主动分析——当前 `CODING_STANDARDS.md` 里没有写 SQL 安全规范，而新 Lint 规则已经确定性覆盖了这一模式；更宽泛的主观原则（如“用户输入只能以绑定参数进入数据库”）虽然可以交给审查 Agent，但**“只有当未来真的有规则抓不到的类似漏洞漏网时，才值得加进去”**——拒绝预防性灌水文档！
- **关键实战链路回放**：输入 `/retro` + 精准需求 → 自动加载 `writing-for-agents` → 6 条命令定位 `courses.tsx:50` → 生成 `lint-rules/sql-raw.js`（39 行）+ 注册 `.oxlintrc.json` → `npm run lint:oxlint` 在 `576ms` 内精准报红拦截（同时拒绝过早加写 `CODING_STANDARDS.md`）→ Matt 追加 `"Fix the bug!"` → `16s` 恢复 `like()` 参数化查询并通过 `npm run check`（644 测试全绿）→ 浏览器重测 `%') OR 1=1 OR ('` 不再泄露未发布课程。
- **最容易漏掉的隐形细节**：注意 `/retro` 恪守了“**改环境不碰业务代码**”的边界——第一轮尽管已经精准定位 `courses.tsx:50` 的漏洞，它只落地了 Lint 护栏并报红验证，直到 Matt 明确下达 `"Fix the bug!"` 后才动手修复业务文件。

---

## 🧠 核心脉络与深度拆解

### 1. `/retro` 链路启动：自动唤起 `writing-for-agents`（`00:00–00:25`）
- Matt 在干净提示词中直接调用 `/retro`，给出三个核心锚点：**指出 `courses.tsx` 有安全漏洞（让 Agent 自己找）、明确禁止全局封杀 `sql.raw`、要求打造高度定向的自定义 Lint 规则拦截动态字符串**。
- 依照 `retro/SKILL.md` 第 1 步，Claude Code 第一时间自动加载 `Skill(writing-for-agents)`，随后仅用 6 条 shell 命令即定位 `app/routes/courses.tsx:50` 的模板插值 SQL 注入，并迅速调研了本地 `oxlint` 的自定义 JS Plugin 写法。

### 2. 39 行 `lint-rules/sql-raw.js` 的精妙工程设计（`00:25–01:02`）
- **最小化 AST 匹配面**：
  - `isSqlRaw(callee)`：匹配非计算属性成员调用 `sql.raw`（`MemberExpression` + `!computed` + `object.name === "sql"` + `property.name === "raw"`）。
  - `isStaticString(node)`：采用**严格静态白名单**，仅放行字符串 `Literal` 与 `expressions.length === 0` 的纯静态 `TemplateLiteral`。相比黑名单去枚举“禁止二进制拼接、禁止模板插值、禁止变量、禁止函数返回值”，白名单写法不仅代码短一半，而且天然覆盖变量中转（如 `const q = ...; sql.raw(q)`）和空参调用！
- **与仓库既有规则自洽**：仓库 `.oxlintrc.json` 默认开启了 `import/no-default-export`，而 Oxlint JS 插件要求 `export default plugin`；Agent 顺手在 `.oxlintrc.json` 里为 `"lint-rules/**"` 精准加了一条局部 override（`"import/no-default-export": "off"`），避免新插件自己撞破仓库既有规矩。
- **Agent 友好型诊断文案**：
  - 报错同时携带 **错误原因**（`sql.raw() only accepts a static string.`）与 **可执行修复指令**（```Pass dynamic values through the sql`` template tag, which parameterizes them.```）。
  - 这让未来任何踩雷的 Coding Agent 无需人肉介入、也无需翻 `CODING_STANDARDS.md`，仅凭终端 stderr 就能在一轮工具调用内自愈改成安全的 Drizzle ``` sql`` ``` 或 `like()`。
- **速度与 Token 经济性**：全仓 139 文件 × 170 条规则（10 线程）仅 **`576ms`**，完全融入 `063` 的 3 秒 pre-commit 预算；整个设计与实现会话仅花 `58s`、占用 **`38.2k` tokens（4.0% 上下文）**。

### 3. 克制的规则分诊 + 职责分离的修复验证（`01:02–01:48`）
- **拒绝向 `CODING_STANDARDS.md` 过度防御（`01:02–01:09`）**：
  - `/retro` 汇报第 2 条极其精彩：它明确指出 `CODING_STANDARDS.md` 当前没有安全章节，但因为 `sql/no-dynamic-raw` 已经确定性封死了同类漏洞，**不建议此刻急着往规范文档塞一条宽泛的“用户输入必须参数化”条文**——只有等未来真出现自定义 Lint 拦不住的新变体时再按需补入。
  - 这正是模块 5 反复强调的反沉淀（Anti-Sediment）纪律：**先建最窄、最硬的确定性护栏；绝不为“万一”提前污染 LLM 审查文档。**
- **两步式闭环（先锁护栏 → 再修代码）**：
  - `/retro` 停在“护栏已装好且已把 `courses.tsx:50` 打红”的节点上（先红后绿，天然证明规则能咬人！）。
  - Matt 紧接着输入 3 个词 `"Fix the bug!"`，Agent 用时 `16s` 恢复 Drizzle 参数化的 `like()`，跑通 `npm run check`（格式化 + 含新规则的 `oxlint` + `typecheck` + `depcruise` + 644 测试全绿）。
  - 回到浏览器重放 `%') OR 1=1 OR ('`，草稿课彻底不再泄露，端到端闭环完成。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中真实 Prompt、完整自定义规则源码与终端输出

**触发 `/retro` 的精准指令（`00:00–00:21`）：**
```text
/retro There is currently a security leak inside courses.tsx. Can you spot it? I want to prevent this ever happening again, but I don't want to prevent the usage of SQL.raw in the repo. Instead, I want a highly targeted lint rule that prevents any dynamic strings being passed in to SQL.raw.
```

**Agent 产出的自定义 Oxlint JS 插件 `lint-rules/sql-raw.js`（39 行）：**
```js
// sql.raw() sends its argument to the database unescaped, so it only accepts
// string literals and template literals without ${}. Pass dynamic values
// through the sql`` template tag, which parameterizes them.

const isStaticString = (node) =>
  (node.type === "Literal" && typeof node.value === "string") ||
  (node.type === "TemplateLiteral" && node.expressions.length === 0);

const isSqlRaw = (callee) =>
  callee.type === "MemberExpression" &&
  !callee.computed &&
  callee.object.type === "Identifier" &&
  callee.object.name === "sql" &&
  callee.property.name === "raw";

const noDynamicSqlRaw = {
  meta: {
    type: "problem",
    messages: {
      dynamic:
        "sql.raw() only accepts a static string. Pass dynamic values through the sql`` template tag, which parameterizes them.",
    },
  },
  create(context) {
    return {
      CallExpression(node) {
        if (!isSqlRaw(node.callee)) return;
        const [arg] = node.arguments;
        if (arg && isStaticString(arg)) return;
        context.report({ node: arg ?? node, messageId: "dynamic" });
      },
    };
  },
};

export default {
  meta: { name: "sql" },
  rules: { "no-dynamic-raw": noDynamicSqlRaw },
};
```

**首次运行 `npm run lint:oxlint` 的精准报红输出（`00:48`）：**
```text
x sql(no-dynamic-raw): sql.raw() only accepts a static string. Pass dynamic values through the sql`` template tag, which parameterizes them.
  ,-[app/routes/courses.tsx:50:15]
49 |     conditions.push(
50 |       sql.raw(`(title LIKE '%${search}%' OR description LIKE '%${search}%')`)
   :               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
51 |     );

Found 0 warnings and 1 error.
Finished in 576ms on 139 files with 170 rules using 10 threads.
```

**`/retro` 第 2 条拒绝过早膨胀 `CODING_STANDARDS.md` 的原话（`01:02–01:09`）：**
```text
The reviewer has nothing on security. CODING_STANDARDS.md doesn't mention SQL or user input.
The lint rule now covers this exact pattern. A broader point, such as 'user input reaches the
database only as a bound parameter', needs judgement, so the reviewer could check for it.
I'd add it only if a similar leak gets through in some form the rule doesn't catch.
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `skills/engineering/retro/SKILL.md`、`docs/engineering/retro.md` 与 `skills/productivity/writing-for-agents/SKILL.md`：
- **高度一致的核心机制**：
  1. **`retro` → `writing-for-agents` 强制链式加载**：`retro/SKILL.md` Step 1 硬性规定先调用 `writing-for-agents`，直接塑造了本课报错文案的风格——符合 `writing-for-agents` 的 **Negation 原则**（第 74 行：*“硬性禁止护栏必须紧贴正向目标行为，让注意力落在「应该怎么做」上”*）。
  2. **“改环境不改业务代码”边界**：`docs/engineering/retro.md` 第 5 行规定 *“It changes the environment, not the code”*——本课 `/retro` 完美守住了这一边界，直到 Matt 追加 `"Fix the bug!"` 才修改 `app/routes/courses.tsx`。
  3. **机械违规优先转自定义 Lint 规则**：完全落实 `retro/SKILL.md` 第 19 行 *“a mechanical one gets a deterministic check, full stop: a custom rule in the repo's own linter... Default to building the check over writing the rule”*。
- **课中演示 vs 官方源码的微妙差异**：
  - 官方 `docs/engineering/retro.md`（第 35 行）强调 `/retro` 默认 **“只提议不落盘（only proposes; nothing changes until you pick a candidate）”**，以防自动装钩子误伤开发；但在本课里，由于 Matt 的 Prompt 已经明确拍板指定了目标方案（`"Instead, I want a highly targeted lint rule..."`），Agent 跳过提议确认直接落地了插件与 `.oxlintrc.json`，仅对未获指令的 `CODING_STANDARDS.md` 保持“只提议不写入”的克制。
  - **官方坦承的短板（`docs/engineering/retro.md` 第 39 行）**：`/retro` 只看单次会话，**不会自动回溯审视或清理上个月提议并落盘的旧自定义 Lint 规则**——如果某条自定义规则日后频繁误伤好代码，仍需人类工程师主动定期修剪。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Static-Literal Allowlist（静态字面量白名单策略）** | 自定义安全 Lint 规则的 AST 判定范式：只显式放行纯静态字面量节点（字符串 `Literal` / 无 `${}` 的 `TemplateLiteral`），默认拒绝一切其他动态表达式，比黑名单穷举更短且更难漏网。 | 黑名单穷举 `TemplateLiteral` 插值或 `+` 拼接 |
| **Positive-Guidance Diagnostic（正向指引型报错文案）** | 贯彻 `writing-for-agents` 反否定原则的 Linter 报错写法：在指出违规的同时，直接给出唯一正确的替代 API 与写法（如改用 ``` sql`` ``` 参数化模板标签），使 Agent 看一眼 stderr 即可一次修对。 | 仅输出 `"Forbidden usage of sql.raw"` |
| **Speculative Standards Bloat（预防性规范膨胀）** | 在确定性 Lint 规则已经封死具体漏洞后，仍出于“以防万一”往 `CODING_STANDARDS.md` 堆砌宽泛自然语言安全口号的反模式；应等真有漏网变体时再补入审查规范。 | 循证增补（Evidence-based Standards） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **先铸护栏打红，再修业务代码**：本课呈现了极佳的“护栏版 TDD”节奏——`/retro` 先写自定义 Lint 规则并亲眼看到它把现存漏洞 `courses.tsx:50` 打红，随后才用 `"Fix the bug!"` 把代码修绿，顺手完成了 **Prove the Rules Bite** 验活。
2. **报错信息就是写给下一任 Agent 的微缩 Prompt**：把 `writing-for-agents` 的“正向指引”原则写进自定义 Lint 规则的 `messages`，等于在 `0` 基准 Token 成本下给所有未来会话装上了随触发即加载的精确纠偏器。
3. **有了硬护栏，就别再用软口号重复灌水**：`/retro` 主动克制不往 `CODING_STANDARDS.md` 添加宽泛 SQL 条文，是保持审查 Agent 高信噪比的关键自律。
4. **AST 静态规则的 ROI 在 AI 时代彻底反转**：39 行代码、58 秒生成、38k Token 一次性投入，换来往后无数次提交 `576ms` 零 Token 消耗的确定性免疫。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 当你发现一个可由语法/AST 特征判定的安全或架构 Bug 时，**先不要急着让 Agent 修 Bug**——先用 `/retro` 让它写出自定义 Lint 规则并运行，确认规则能精准标红当前的 Bug 行。
- [ ] 审查 Agent 生成的自定义 Lint 规则，检查两件事：① 是否优先采用**安全白名单**而非脆弱黑名单；② 报错文案是否包含**具体正向替换写法**（例如推荐替代函数/模式）。
- [ ] （超越原视频的加固一步）为每条自定义 Lint 规则补一个 20 行的微型单测文件（含 2 个合法用例 + 3 个非法用例，覆盖别名导入/变量中转等），防止后续升级 Linter 版本时规则静默失效。
- [ ] 护栏报红验证通过后，再让 Agent 修复业务代码并跑完整检查 + 端到端验活。

```text
/retro 当前 <file_path> 里存在一个 <安全/架构> 漏洞，请先定位它。
我希望永久防止这类问题再次发生，但不要粗暴全局禁用 <target_api>（合法的静态用法仍应保留）。
请优先在仓库现有 Linter（如 Oxlint / ESLint）里编写一条高精准度的自定义 AST 规则：
1. 采用静态白名单拦截所有危险动态用法；
2. 报错信息遵循 writing-for-agents 正向指引原则，直接告诉未来 Agent 应该改用什么安全替代方案；
3. 先跑 Linter 确认能精准打红当前漏洞行，暂不修改业务代码，也不必在规则已覆盖的前提下往 CODING_STANDARDS.md 重复写宽泛口号。
```

---

## 🔍 批判性思考 & 时效性提醒

- **39 行规则的真实 AST 逃逸盲区（生产级安全须知）**：
  本课生成的 `isSqlRaw(callee)` 只匹配字面标识符 `sql.raw(...)`，虽然借助 `isStaticString` 白名单很好地挡住了 `const q = ...; sql.raw(q)` 这类变量传参，但面对几种合法 JS/TS 语法变体依然会**静默漏检**：
  1. **别名导入**：``import { sql as rawSql } from "drizzle-orm"; rawSql.raw(`...${x}`)``（`callee.object.name !== "sql"`）；
  2. **解构调用**：``const { raw } = sql; raw(`...${x}`)``；
  3. **计算属性访问**：``sql["raw"](`...${x}`)``（被 `!callee.computed` 直接跳过）；
  4. **命名空间调用**：`drizzle.sql.raw(...)`（`callee.object` 不是 `Identifier`）。
  对于防范“无意犯错的 Coding Agent 或工程师”，39 行版已经覆盖了 99% 的真实误用场景（性价比极高）；但若目标是防御恶意绕过或超大型多风格团队，应进一步放宽为匹配任意 `.raw()`（结合 import 来源检查）并去掉 `!callee.computed` 盲区。
- **视频中未给自定义规则补单测的权衡**：
  本课仅通过“现场打红 `courses.tsx:50` + 其余 138 文件全绿”完成了一次性验活，没有为 `lint-rules/sql-raw.js` 单独写单元测试。在实战仓库中，随着自定义规则积累到 3–5 条以上，**强烈建议把自定义规则本身纳入 Vitest 回归测试**（验证合法静态字符串通过、插值/变量/拼接报错），否则未来升级 Oxlint 版本导致插件 API 变更时，极易重演 `063` 中 `depcruise` 静默失效的事故。
- **自定义规则也要防「只增不减」的二次沉积**：
  正如 `docs/engineering/retro.md` 坦诚提醒的，`/retro` 只看单次会话，不会回头清理旧 Lint 规则。如果团队热衷用 Agent 疯狂造自定义规则，几个月后就会长出另一堆“规则沉积物”。建议每季度审视一次 `lint-rules/` 目录：凡是长期触发误报、或对应底层库已移除的规则，果断删除。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)
- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- 上一课：[064 - Writing A Custom Lint Rule（编写自定义 Lint 规则）](./064-writing-a-custom-lint-rule-编写自定义Lint规则.md)
- 下一课：[066 - Mutation Testing（变异测试实战）](./066-mutation-testing-变异测试实战.md)
