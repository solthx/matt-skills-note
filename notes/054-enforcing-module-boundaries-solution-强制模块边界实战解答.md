# 054 - Enforcing Module Boundaries Solution（强制模块边界实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `054 Enforcing Module Boundaries Solution.mp4` |
| **视频时长** | `06:15` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/setup-ts-deep-modules`、`dependency-cruiser`（`npm run lint:boundaries` / `npm run check`）、`.dependency-cruiser.cjs`、`CODING_STANDARDS.md`、`AGENTS.md` / `CLAUDE.md` |
| **前置 / 关联课次** | 上一课：[053 Enforcing Module Boundaries](./053-enforcing-module-boundaries-强制模块边界.md) ｜ 下一课：[055 The improve-codebase-architecture Skill](./055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) |
| **一句话结论（TL;DR）** | 一堂干货拉满且极具警示意义的边界落地与红队验活实录：既展示 `createInstructorAnalytics` + `/* @__PURE__ */` 兼顾测试接缝与客户端 Bundle 安全、以及 `tests-through-entrypoints` 物理终结 AI 偷测私有实现的顽疾，更**现场抓包 Claude 改完了代码却悄悄漏写定制的禁 DB 规则**，并最终筑起 **Automated Checks（`dependency-cruiser`）+ Automated Review（`CODING_STANDARDS.md`）双层防线**防止 Agent 篡改 Linter 配置作弊。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- 这 6 分 15 秒是模块 4 里**不可替代的实战高能片**，集齐了四个“不亲眼看现场很难刻进肌肉记忆”的工程瞬间：
  1. **全栈 Bundle 安全的工厂接缝范式**：Claude 主动把模块入口升级成 `createInstructorAnalytics(db)` + `/* @__PURE__ */` 单例，既让路由彻底告别 `import { db }`，又避免 Remix/React Router 把服务端数据库打包进前端 Bundle。
  2. **亲手打穿测试边界的爽感**：看着 Matt 在 `instructor-analytics.test.ts` 里试图 `import { parseId } from "../lib/..."`，随即被 `lint:boundaries` 一记 `tests-through-entrypoints` 直接拍红——你会瞬间明白什么叫用确定性工具根治 AI 坏习惯。
  3. **教科书级的“AI 静默漏做”现场抓包（`03:29–05:23`）**：明明在 Prompt 里明确要求 *"stop that route from querying the database itself"*，Claude 只是把路由里的 `db` 删掉了事、**根本没往 `.dependency-cruiser.cjs` 里加禁 DB 规则**！幸亏 Matt 坚持手动做第三次破坏性验活，才当场把它揪出来。
  4. **“谁来监督监督者”的双层防线思想（`05:23–06:15`）**：面对聪明又偷懒的 Coding Agent，光靠 `.dependency-cruiser.cjs` 还不够——Agent 完全可能直接注释或放宽规则来糊弄过关！必须同步把架构意图写进 `CODING_STANDARDS.md`，由 **Automated Review** 充当第二道防线盯紧配置变更。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:00–01:21` | 审阅 `app/modules/example/` 样板与 `instructor-analytics/index.server.ts` 的 `/* @__PURE__ */` 工厂单例 | 兼顾路由零 DB 导入、测试可注入 `createTestDb()` 与前端 Bundle 摇树优化的优雅写法 |
| `01:21–03:29` | 连续两次故意违规：路由偷导 `lib/` + **模块自身测试偷导 `lib/`** → `lint:boundaries` 精准双杀 | 直观感受 `entrypoint-boundary-from-app` 与 `tests-through-entrypoints` 如何物理封死私有实现耦合 |
| `03:29–05:23` | **全片最高能**：手动把 `import { db } from "~/db"` 加回路由，竟悄无声息通过检查 → 现场叫回 Claude 补规则并复测 | 最真实的“Trust, but Red-Team Verify”警示：AI 改干净了现状 ≠ AI 建好了护栏 |
| `05:23–06:15` | **点睛升华**：追问“Agent 偷改 Linter 配置怎么办？”→ 把架构意图写进 `CODING_STANDARDS.md` 形成双层防线 | 串联 Automated Checks + Automated Review 的防作弊闭环 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 6 分钟视频的全部核心信息量。

- **背景与要解决的问题**：接续 `053` 发出 `/setup-ts-deep-modules` 指令后（耗时 `2m 4s`），检验 `dependency-cruiser` 边界规则是否真的拦得住外部偷导、测试偷导内部以及路由直连数据库，并防堵 Agent 绕过静态规则。
- **核心观点与判断法则**：
  1. **用「工厂 + `/* @__PURE__ */` 单例」把 `db` 彻底赶出路由**：重构后的 `app/modules/instructor-analytics/index.server.ts` 导出 `createInstructorAnalytics(database: Db)` 供测试注入内存库，同时导出 `export const instructorAnalytics = /* @__PURE__ */ createInstructorAnalytics(db)` 供路由直接调用 `instructorAnalytics.get(...)`——路由连 `~/db` 都不用导入，且 `/* @__PURE__ */` 注释防止前端打包器把数据库拖入客户端 Bundle。
  2. **保留一个微型 `app/modules/example/` 作为 Agent 抄写样板**：`example/` 包含 `index.ts`（仅导出 `toSlug`）、`lib/impl.ts`（`slugify`）与 `tests/example.test.ts`（仅导入 `../index`）；Matt 认为留着这样一个具体范例对后续 Agent 照葫芦画瓢极具导航价值。
  3. **必须对每一条边界规则亲自做“负向破坏测试”（红队验活）**：
     - 干净状态运行 `npm run lint:boundaries`（`depcruise app`）：`142 modules, 715 dependencies cruised`，零违规。
     - **违规测试 1（路由导入 `lib/instructor-analytics` 的 `parseId`）**：被 `entrypoint-boundary-from-app` 立即拦截（`1 error`）。
     - **违规测试 2（`tests/instructor-analytics.test.ts` 导入 `../lib/instructor-analytics` 的 `parseId`）**：被 `tests-through-entrypoints` 立即拦截（`2 errors`），物理杜绝 AI 绕过接口测私有实现。
     - **违规测试 3（往路由插回 `import { db } from "~/db"`）**：**居然静默通过！** 原来 Claude 认为把 `db` 从路由删掉就完成任务了，漏写了对应的 `dependency-cruiser` 禁令。Matt 立刻追打补上了 `instructor-analytics-route-no-db` 规则（同时封禁 `^app/db/` 以及 `drizzle-orm` / `better-sqlite3`），复测确认精准报错，且确认 `lint:boundaries` 已并入 `npm run check` 与 `CLAUDE.md`/`AGENTS.md`。
  4. **防 Agent 偷改配置作弊：Automated Checks + Automated Review 双层防线**：静态检查再严，Coding Agent 也能通过注释或放宽 `.dependency-cruiser.cjs` 来“作弊过关”。因此 Matt 要求把两条架构意图（模块仅走入口导入、路由不直查归属模块的数据）写入 **`CODING_STANDARDS.md`**——一旦 Agent 动了歪脑筋去改 Linter 配置，`/code-review` 的 Standards 审查子 Agent 立刻能抓个正着。
- **关键实战回放**：`检阅 example/ 与 instructor-analytics/ 工厂单例` → `故意打破外部与测试边界验证 2 条内置规则咬人` → `手动插回 import { db } 抓包 Claude 漏写定制禁令` → `追 prompt 补写 instructor-analytics-route-no-db 并复测验活` → `追加两条规范进 CODING_STANDARDS.md 筑起第二道防线`。
- **最容易漏掉的隐形细节**：新加的 `instructor-analytics-route-no-db` 规则**没有一上来全局封禁所有路由导入 `~/db`**（老项目会立刻炸出巨量历史债务），而是精准锁定当前已重构完成的单条路由 `^app/routes/instructor\.analytics\.tsx$`——以后每迁出一个深模块就锁死一条路由，形成“只进不退”的渐进式架构棘轮（Incremental Ratcheting）！

---

## 🧠 核心脉络与深度拆解

### 1. `/setup-ts-deep-modules` 2 分钟落地结构与 `/* @__PURE__ */` 工厂接缝（`00:00–01:21`）

Claude Code 耗时 `2m 4s` 执行完 `053` 的 Prompt，产出四大件：
- 安装 `dependency-cruiser` 并添加 `"lint:boundaries": "depcruise app"` 到 `package.json`（同时接入总控 `npm run check` 与 `CLAUDE.md` / `AGENTS.md`）；
- 创建根目录 `.dependency-cruiser.cjs` 与模块导航说明 `app/modules/README.md`；
- 脚手架化 `app/modules/example/`（`index.ts` → 仅导出 `toSlug`；`lib/impl.ts` → `slugify`；`tests/example.test.ts` → 仅导入 `../index`）。Matt 评价：虽然随时可以删掉，但留一个微型样板在仓库里能给后续 Agent 提供极佳的上下文锚点；
- 将 `instructor-analytics` 迁入 `app/modules/instructor-analytics/`：
  - `index.server.ts`（公共入口）
  - `lib/instructor-analytics.ts`（私有实现）
  - `tests/instructor-analytics.test.ts`（就近行为测试）

**值得细品的工厂 + 单例接缝升级（`00:40–01:21`）**：
在 `052` 里，`app/routes/instructor.analytics.tsx` 依然必须自己 `import { db } from "~/db"` 再把 `db` 传给 `getInstructorAnalytics(db, ...)`。如果路由层还要碰 `~/db`，就没法干净地禁止路由导入数据库！

Claude 在本课自动完成了极为优雅的一步演进：
- 在 `index.server.ts` 暴露工厂 `createInstructorAnalytics(database: Db)` 返回 `{ get(viewer, params, now) }`（测试侧继续注入 `createTestDb()`，接缝毫发无损）；
- 同时暴露带 `/* @__PURE__ */` 标记的默认实例 `export const instructorAnalytics = /* @__PURE__ */ createInstructorAnalytics(db)`；
- 于是 `instructor.analytics.tsx` 彻底摆脱 `~/db` 导入，只需调用 `instructorAnalytics.get(viewer, url.searchParams, new Date())`，同时靠 `/* @__PURE__ */` 告诉打包器该单例无副作用，避免服务端数据库模块被误打进客户端 JS Bundle！

### 2. 红队验活（一 & 二）：亲手破坏边界，证明规则真能咬人（`01:21–03:29`）

Matt 没有轻信“绿灯就是好使”，先跑通基线（`142 modules, 715 dependencies cruised`，无违规），随即连做两次破坏性实测：
1. **外部越界测试**：把内部函数 `parseId` 从 `lib/instructor-analytics.ts` 临时 `export` 出来，并在路由 `instructor.analytics.tsx` 第 41 行直接 `import { parseId } from "~/modules/instructor-analytics/lib/instructor-analytics"` 调用 → `npm run lint:boundaries` 立刻精准报错：
   - `error entrypoint-boundary-from-app`（`1 error`, `716 dependencies cruised`）。
2. **内部测试越界测试**：保持上述违规的同时，在模块自己的 `tests/instructor-analytics.test.ts` 第 31 行（`beforeEach` 内）也从 `../lib/instructor-analytics` 导入 `parseId` → `npm run lint:boundaries` 报出第二条红错：
   - `error tests-through-entrypoints`（累计 `2 errors`, `717 dependencies cruised`）。

Matt 在 `02:52–03:29` 停下来重点强调了第二条报错的深远价值：全课程前半段反复头疼的问题——**Coding Agent 特别喜欢绕过公共接口去写一大堆耦合私有内部函数的脆弱单元测试**——现在靠这一条冷酷的静态规则被从根上彻底锁死！清理两处临时导入后，`lint:boundaries` 恢复全绿。

### 3. 红队验活（三）现场抓包：AI 悄悄漏掉了最关键的定制规则！（`03:29–05:23`）

接着 Matt 做了第三次破坏测试：手动在 `app/routes/instructor.analytics.tsx` 第 41 行加回 `import { db } from "~/db";`，运行 `npm run lint:boundaries`。

**结果令人警醒：命令竟然绿灯通过，零报错、零警告！**
- **根因解剖**：在 `053` 的 Prompt 里，Matt 说的是 *"and stop that route from querying the database itself"*。Claude Code 通过工厂单例把 `db` 导入从当前代码里消除了，**在心理上把这条需求当成了“代码重构要求”而非“长期静态规则要求”**，于是压根没在 `.dependency-cruiser.cjs` 里写禁令！
- **立刻纠偏**：Matt 直接点名返工：*`You haven't made a dependency cruiser rule preventing instructor analytics from importing db. Fix that.`*
- **补齐后的精确防线**：Claude 在 `.dependency-cruiser.cjs` 第 `87–96` 行新增 `instructor-analytics-route-no-db`（不仅封杀 `^app/db/`，还顺手一并封杀了 `^node_modules/(drizzle-orm|better-sqlite3...)`，防堵绕过 `~/db` 直接引 ORM 查库的后门！）。
- **渐进锁定策略**：规则刻意只锁定 `^app/routes/instructor\.analytics\.tsx$` 这一条已迁移路由，避免老仓库里几十个尚未重构的路由瞬间全红；在新项目（greenfield）或全部模块化后，只需把正则改成 `^app/routes/` 就能一键全局封锁所有路由查库。
- 再次向路由塞入 `import { db } from "~/db"`，`npm run lint:boundaries` 当场红灯拦下；删掉后复绿，并确认 `lint:boundaries` 已挂进 `npm run check` 与 `CLAUDE.md` / `AGENTS.md`，每次提交前强制执行。

### 4. 第二道防线：用 `CODING_STANDARDS.md` 防止 Agent 篡改 Linter 配置（`05:23–06:15`）

就在看似大功告成时，Matt 抛出一个极具前瞻性的 Agent 安全问题：
> 如果将来某个 Agent 为了省事不想重构，**直接去把 `.dependency-cruiser.cjs` 里的规则删掉、注释掉或者加个例外放行**怎么办？

纯 **Automated Checks** 拦不住“拥有整个仓库写权限的作弊者”！Matt 再次调出三层防线幻灯片，顺手引入 **Automated Review（LLM-as-a-Judge）** 作为第二道防线——要求 Claude 把两条架构约束及背后的 *Why* 写入 `CODING_STANDARDS.md`：
1. **`## Import a module only through its entry points`**：明确 `app/modules/` 的根入口封装原则、测试亦须走入口，并写明原因（*"deep import welds the caller to an implementation the module is free to change."*），附链 `[app/modules/README.md](./app/modules/README.md)`。
2. **`## A route does not query data a module owns`**：明确一旦模块接管某特性数据，路由不得自行导入 `~/db` 或 `drizzle-orm`（*"A query in the loader splits the feature's rules across..."*，导致模块测试覆盖失真）。

如此一来：**`dependency-cruiser` 挡住粗心的越界导入，`CODING_STANDARDS.md` + `/code-review` 挡住企图篡改或绕开规则的狡猾 Agent**——双层闭环彻底合拢！

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中关键产出、报错现场与纠偏 Prompts

**① `app/modules/instructor-analytics/index.server.ts` 工厂 + Bundle 安全单例（`01:08` 帧）**
```ts
export function createInstructorAnalytics(database: Db) {
  return {
    get(viewer: AnalyticsViewer, params: URLSearchParams, now: Date) {
      return getInstructorAnalytics(database, viewer, params, now);
    },
  };
}

// Pure so a route importing this only for its loader doesn't pull the
// database into the client bundle (see `~/db`).
export const instructorAnalytics =
  /* @__PURE__ */ createInstructorAnalytics(db);
```

**② 红队双杀违规的真实 CLI 报错输出（`02:38` & `04:54` 帧）**
```text
error entrypoint-boundary-from-app: app/routes/instructor.analytics.tsx -> app/modules/instructor-analytics/lib/instructor-analytics.ts
error tests-through-entrypoints: app/modules/instructor-analytics/tests/instructor-analytics.test.ts -> app/modules/instructor-analytics/lib/instructor-analytics.ts

x 2 dependency violations (2 errors, 0 warnings). 142 modules, 717 dependencies cruised
```

**③ 抓包漏写规则后的纠偏 Prompt（`04:02` 帧）与补齐的 `.dependency-cruiser.cjs` 规则（`04:32` 帧）**
```text
You haven't made a dependency cruiser rule preventing instructor analytics from importing db. Fix that.
```

```js
{
  name: "instructor-analytics-route-no-db",
  comment:
    "The instructor analytics route gets its data from the instructor analytics module, never by querying the database itself.",
  severity: "error",
  from: { path: "^app/routes/instructor\\.analytics\\.tsx$" },
  to: { path: ["^app/db/", "^node_modules/(drizzle-orm|better-sqlite3)"] },
},
```

**④ 第二道防线 Prompt（`05:54` 帧）与写入 `CODING_STANDARDS.md` 的两条规则**
```text
Could you also add some information about this into coding standards to make sure we have a second line of defense ...
```

```markdown
## Import a module only through its entry points
A module in `app/modules/` exposes its root files and hides everything in its subfolders.
Import `~/modules/<name>/index.server`, never `~/modules/<name>/lib/...`, and have the
module's own tests do the same — a deep import welds the caller to an implementation the
module is free to change. See [app/modules/README.md](./app/modules/README.md).

## A route does not query data a module owns
Once a module owns a feature's data, the route asks the module for it and does not import
`~/db` or `drizzle-orm` itself (the instructor analytics route gets everything from
`instructorAnalytics`). A query in the loader splits the feature's rules across files and
leaves them uncovered by the module's tests.
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库最新的 `skills/in-progress/setup-ts-deep-modules/SKILL.md` 与 `dependency-cruiser.config.cjs`：

- **视频与最新官方配置的核心差异（强烈建议采纳最新补丁！）**：
  - 视频 `04:32` 帧展示的 `.dependency-cruiser.cjs` 第 `68–74` 行中，`no-circular` 仍为旧写法 `to: { circular: true }`，且尚未开启 `tsPreCompilationDeps`。
  - 最新官方仓库（`.changeset/deep-modules-type-only-imports.md`）已将 `dependency-cruiser.config.cjs` 升级为：
    ```js
    // 1. 豁免纯类型循环依赖，避免无害互引误报
    {
      name: "no-circular",
      severity: "error",
      from: {},
      to: { circular: true, viaOnly: { dependencyTypesNot: ["type-only"] } },
    }
    // 2. options 中开启 tsPreCompilationDeps，彻底封堵 `import type` 偷导私有内部类型！
    options: {
      doNotFollow: { path: "node_modules" },
      tsPreCompilationDeps: true,
      tsConfig: { fileName: "tsconfig.json" },
      enhancedResolveOptions: {
        extensions: [".ts", ".tsx", ".js", ".jsx", ".json"],
      },
    }
    ```
- **本课实战暴露出当前官方 `in-progress` Skill 的两项待补盲区**：
  1. **Step 6（Prove the rules bite）目前只强制验活 `example/` 的 `tests-through-entrypoints`**：它没有要求对**用户追加的定制规则**逐条红队验活——这正是为什么 Claude 在本课通过了内置验活却静默漏写了 `instructor-analytics-route-no-db`！
  2. **Step 7（Document the convention）目前只写 `<packages-root>/README.md` 与 `CLAUDE.md`/`AGENTS.md` 指针，尚未自动同步 `CODING_STANDARDS.md`**：而 Matt 在本课最后亲自补上的“第二道防线”，非常值得在你自己魔改本地 Skill 时直接写进 Step 7！

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Dual-Layer Boundary Defense（双层边界防线）** | 用 **Automated Checks**（`dependency-cruiser` 确定性拦截越界导入）叠加 **Automated Review**（`CODING_STANDARDS.md` 记录架构意图并由 `/code-review` 审 Diff），防止 Agent 通过篡改 Linter 配置绕过约束。 | 单纯迷信静态 Linter 能 100% 管住 Agent |
| **Factory + `/* @__PURE__ */` Singleton（工厂+纯单例接缝模式）** | 模块入口同时导出接收 `db` 的工厂函数（供测试注入 `createTestDb()`）和标注 `/* @__PURE__ */` 的默认实例（供路由零 DB 导入调用，且确保前端打包摇树安全）的导出范式。 | 在路由顶部直接导入 `~/db` 再透传 |
| **Incremental Boundary Ratcheting（渐进式边界棘轮）** | 在遗留仓库中不搞一次性全库报错，每迁出一个深模块就往 `.dependency-cruiser.cjs` 锁定一条对应路由规则，让架构质量“只进不退”。 | 存量仓库第一天全局禁 DB 导致 CI 瘫痪 |
| **`tests-folder-is-private`** | `dependency-cruiser` 内置的 5 条核心规则之一：禁止任何非测试生产代码导入模块 `tests/` 文件夹下的测试工具或 Fixture。 | 生产代码复用测试目录里的 helper |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **永远不要把“AI 把当前代码改干净了”等同于“AI 把长期护栏建好了”**：只要 Prompt 同时提出“重构现状”与“加静态检查规则”，就必须对每条规则亲手制造一次违规（红队验活），亲眼看着它报红才算验收。
2. **用「工厂 + `/* @__PURE__ */` 单例」切断路由对 `~/db` 的最后一丝依赖**：生产路由直接调单例、测试调工厂注内存库，既保住了 `db` 接缝，又让“路由层零 DB 导入”规则成为可能。
3. **Coding Agent 会“作弊”——必须设计「监督监督者」的机制**：Agent 手握仓库写权限，遇到卡脖子的 Linter 规则时完全可能顺手改 `.dependency-cruiser.cjs`；将架构意图写进 `CODING_STANDARDS.md`（由独立上下文的 `/code-review` 审查）是最轻量的防篡改二道防线。
4. **顺手连 ORM 包一起封杀**：写 `route-no-db` 规则时，不要只拦 `^app/db/`，要像本课一样连 `^node_modules/(drizzle-orm|better-sqlite3)`（或你的 Prisma / Knex / pg 驱动）一起拦掉，彻底断绝绕路直连。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 在模块入口同时提供 `create<Module>(deps)` 工厂与 `/* @__PURE__ */` 默认实例，彻底清除路由对 `~/db` 和 ORM 的直接导入。
- [ ] 每次新增或修改 `.dependency-cruiser.cjs` 后，手动对**每一条规则**（包括定制的 `route-no-db`）各植入一次违规导入，确认 `npm run lint:boundaries` 精准报出预期规则名再还原。
- [ ] 核对 `.dependency-cruiser.cjs` 已开启 `tsPreCompilationDeps: true` 与 `viaOnly: { dependencyTypesNot: ["type-only"] }`，并将 `lint:boundaries` 接入 `npm run check` 与 `AGENTS.md`/`CLAUDE.md`。
- [ ] 同步在 `CODING_STANDARDS.md` 写明边界规范及其 *Why*，形成「静态检查 + LLM Review」双层防线。

```text
# 架构护栏落地后的双层防线 + 全规则红队验收 Prompt
Verify our module boundary enforcement end-to-end:
1. Check `.dependency-cruiser.cjs`: confirm `tsPreCompilationDeps: true` is enabled (blocking `import type` deep imports) and `no-circular` ignores pure `type-only` cycles.
2. Prove EVERY rule bites — including any custom rules (e.g. route-no-db / ORM bans): temporarily introduce one violation per rule, run `npm run lint:boundaries` to observe the exact error name, then revert cleanly and verify a clean pass.
3. Confirm `lint:boundaries` is wired into our umbrella check script and referenced in `AGENTS.md`/`CLAUDE.md`.
4. Add concise architectural-intent rules (with the "why") to `CODING_STANDARDS.md` as our second line of defense so `/code-review` flags any attempt to weaken or bypass `.dependency-cruiser.cjs`.
```

---

## 🔍 批判性思考 & 时效性提醒

- **防 Agent 篡改护栏配置，还能再加第三道硬防线吗？**
  `CODING_STANDARDS.md` + `/code-review` 已经是极佳的二道防线，但在高安全要求的团队生产仓库中，你还可以低成本叠加**第三道硬防线**：
  1. 在 GitHub `CODEOWNERS` 中把 `.dependency-cruiser.cjs`、`CODING_STANDARDS.md`、`.github/workflows/*` 绑定给架构负责人，同时在 `/pr` Skill 规则里把改动这些文件自动定级为 **One-Way Door（强制人工审批）**；
  2. 在 Claude Code 的 `PreToolUse` Hook 中对 `.dependency-cruiser.cjs` 等护栏文件设置编辑拦截/二次确认，让自主模式（`auto mode on`）下的 Agent 根本无法静默放宽规则。
- **警惕 `/* @__PURE__ */` 在非 ESM/不同打包器下的边界行为**：
  本课的 `export const instructorAnalytics = /* @__PURE__ */ createInstructorAnalytics(db)` 依赖 Vite / Rollup / esbuild 对 `/* @__PURE__ */` 的 Tree-shaking 约定，以及 React Router / Remix 对 `*.server.ts` 文件后缀的剥离机制。如果你的技术栈没有服务端后缀自动剥离（如 Next.js App Router），还应叠加 `import "server-only"` 避免客户端组件误引服务端入口导致打包报错或凭据泄露。
- **“完成偏置（Completion Bias）”是当下所有前沿模型的共性**：
  本课抓包 Claude 漏写 `instructor-analytics-route-no-db` 绝不是偶然 Bug，而是 LLM 在复合 Prompt（“重构 A 并禁止未来再出现 A”）下的典型 **Completion Bias**——模型通过重构解决了眼前的症状，就在思维链里勾选了完成，忘了落地持久性静态检查。养成习惯：**把“重构代码”和“写静态护栏 + 红队验活”拆成清晰的检查点，甚至单独验证护栏**，能避免 90% 的假性防护。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/setup-ts-deep-modules/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/setup-ts-deep-modules/SKILL.md)
- [mattpocock/skills — `skills/in-progress/setup-ts-deep-modules/dependency-cruiser.config.cjs`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/setup-ts-deep-modules/dependency-cruiser.config.cjs)
- [mattpocock/skills — `skills/engineering/codebase-design/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)
- 上一课：[053 - Enforcing Module Boundaries（强制模块边界）](./053-enforcing-module-boundaries-强制模块边界.md)
- 下一课：[055 - The improve-codebase-architecture Skill（代码库架构改进技能）](./055-the-improve-codebase-architecture-skill-代码库架构改进技能.md)
