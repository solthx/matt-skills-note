# 053 - Enforcing Module Boundaries（强制模块边界）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `053 Enforcing Module Boundaries.mp4` |
| **视频时长** | `04:02` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/setup-ts-deep-modules`（`skills/in-progress/setup-ts-deep-modules/SKILL.md`）、`/codebase-design`、`dependency-cruiser`（`v18.6.0`） |
| **前置 / 关联课次** | 上一课：[052 Making Legacy Code Testable Solution](./052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md) ｜ 下一课：[054 Enforcing Module Boundaries Solution](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) |
| **一句话结论（TL;DR）** | 解决“今天抽成深模块、明天就被失忆 Agent 改回浅模块”的架构腐化难题：依托三层质量防线把边界护栏下沉到最廉价的确定性 **Automated Checks**，用 `dependency-cruiser` 与隐藏实验技能 `/setup-ts-deep-modules` 以**路径深度**强制执行“根目录多入口文件（而非 Barrel 桶文件）、子目录全私有、测试也必须走公共入口、零循环依赖”，并追加路由禁直连 `~/db` 的定制约束；完整落地与红队翻车抓包见 `054`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节结构极其清晰、纯概念讲解 + Skill 拆解 + 练习 Prompt 布置的 4 分钟视频：没有运行工具也没有真实报错输出（所有落地、红队破坏性测试和抓包 AI 漏写规则都在下一课 [054 实战解答](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md)）。
- 读完本笔记即可 **100% 拿走所有设计原理、4 条核心 `error` 规则、`dependency-cruiser` 选型理由及最新官方源码里的 `import type` 补丁**，把宝贵的观看时间留给 `054` 的实战抓包！

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:09` | 指出 `instructor.analytics.tsx` 第 5 行仍在 `import { db }` + 复盘三层质量防线下沉原则 | **可跳过**：概念已在 `036` 与下节无损提炼 |
| `01:09–01:57` | JS/TS 缺少原生模块可见性机制 → 介绍 `dependency-cruiser`（对比 Rust / Java） | **可跳过**：工具定位与跨语言平替见下节 |
| `01:57–03:08` | 逐段朗读隐藏技能 `.agents/skills/setup-ts-deep-modules/SKILL.md` | **可跳过**：本文已对照官方最新 103 行完整源码与 97 行 `.cjs` 配置做了更全面的拆解 |
| `03:08–04:02` | 指出基础模板挡不住路由直连 `~/db` + 演示完整 Prompt | **可跳过**：完整 Prompt 原文已一字不差还原 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走与直接看原片等价的全部信息量。

- **背景与要解决的问题**：上一课（`052`）虽然把 291 行 `loader` 抽进了 `instructor-analytics.server.ts`，但 `app/routes/instructor.analytics.tsx` 第 5 行仍然挂着 `import { db } from "~/db";`，而且没有任何结构性护栏阻止未来的 Coding Agent 绕过深模块、直接在路由里写 SQL 或伸手引用模块内部实现。
- **核心观点与判断法则**：
  1. **质量护栏必须持续向底层下沉**：沿用模块 3 的三层防线（**Human Review → Automated Review → Automated Checks**），靠人工或每次花 Token 让 LLM Review 去盯每一行 `import` 既昂贵又不稳定——**模块边界违规属于 100% 机械违规，必须下沉为最便宜、每次行为完全一致的确定性 Automated Checks**。
  2. **补齐 TypeScript 的模块可见性短板**：与 Rust、Java 不同，JS/TS 里任何 `export` 出来的符号（如 `app/db/index.ts` 的 `export const db`）都可以被全仓库任意文件随意导入；在 TS 生态下，Matt 推荐用静态依赖分析器 **`dependency-cruiser`**（`v18.6.0`）硬性封锁非法跨界导入。
  3. **隐藏实验技能 `/setup-ts-deep-modules` 的 4 条硬设计**：
     - **以路径深度决定公私（Path-Depth Visibility）**：在扁平的 `app/modules/<name>/`（Skill 默认模板为 `src/packages/<name>/`）下，**根目录文件 = 公共入口（Entry points）**，**任意子目录（约定 `lib/` 放实现、`tests/` 放测试与 fixture）= 绝对私有**；新增子目录无需改配置。
     - **多入口文件，而非 Barrel 桶文件（Entry points, not a barrel）**：允许同一模块在根目录暴露多个小入口（如 `index.ts`、`client.ts`、`index.server.ts`），明确反对把整棵子树重新导出的大 `index.ts` 桶文件。
     - **4 条 `error` 级规则**（全部阻断构建）：① 外部只能导入模块根目录入口；② 模块内部文件彼此自由互调；③ **模块自己的 `tests/` 也只能通过根目录入口测试（严禁钻进 `lib/` 测私有实现）**；④ 零循环依赖（No cycles）。
     - **接口隐藏 ≠ 分层架构**：`setup-ts-deep-modules` 默认只管“**怎么导入**（必须走入口）”，至于“**谁能依赖谁**（Layering）”是独立关注点，在配置里留作可选注释模板。
  4. **基础 Skill 漏掉的最后一公里**：即使上了 `setup-ts-deep-modules`，它只能挡住路由往 `instructor-analytics/lib/` 里钻，**挡不住路由自己继续 `import { db } from "~/db"` 绕开模块另起炉灶**——必须在 Prompt 里额外要求禁止 `instructor.analytics` 路由直接查库。
- **练习起手 Prompt**：`/setup-ts-deep-modules Use the directory app/modules. move in the instructor analytics module we just pulled out of the analytics route, and stop that route from querying the database itself`。
- **最容易漏掉的隐形细节**：规则 #3 **「测试文件也必须通过公共入口导入，连自己模块的 `lib/` 都不准碰」** 是全课含金量最高的机制——它把口头强调了一整门课的 *“测试行为、不要测试私有实现细节”* 直接硬化成了冷酷的 CI 编译报错！

---

## 🧠 核心脉络与深度拆解

### 1. 架构腐化陷阱：为什么抽完深模块只是完成了一半？（`00:00–00:38`）

回头看 `052` 刚重构完的 `app/routes/instructor.analytics.tsx`：虽然 `loader`（第 `67–70` 行）已经缩成了 4 行并调用 `getInstructorAnalytics(...)`，但第 `5` 行依然存在 `import { db } from "~/db";`（为了把 `db` 注入进去）。

这就埋下了一个典型的 **Agent 架构腐化隐患**：几周后，一个完全失忆的新 Coding Agent 来给讲师报表加一个小字段，看到路由顶部现成就有 `db`，最省事的做法就是直接在路由 `loader` 里顺手加一句 `db.select(...)`——或者直接 `import` 模块内部某个还没导出的小函数。只要缺少机械护栏，**精心雕琢的深模块很快又会退化成盘根错节的浅模块**。

### 2. 质量防线持续下沉：把边界锁进 Automated Checks（`00:38–01:09`）

Matt 再次拉出模块 3（`036`）的经典三层质量模型，明确边界治理的落位逻辑：

| 防线层级 | 课程幻灯片定义 | 在模块边界治理中的优劣 |
| :--- | :--- | :--- |
| **Automated Checks（首选目标）** | *"Deterministic checks that check on the quality of the code."* | **最优解**：只烧 CPU 不烧 Token，确定性 100%，每次运行结果绝对一致。 |
| **Automated Review** | *"LLM-as-a-judge checks, where you run an agent on the output."* | 能审查 Diff 里的导入是否越界，但花钱、慢、且存在概率漏判（不过在 `054` 你会看到它仍是防 Agent 篡改配置的关键**第二道防线**）。 |
| **Human Review** | *"A human, checking the code."* | 靠肉眼在每个 AI PR 里抓深层导入与越权查库，人很快就会精力枯竭。 |

**核心铁律**：持续把可机械判定的检查往下压——**Human Review → Automated Review → Automated Checks**。

### 3. TypeScript 的可见性短板与 `dependency-cruiser` 破局（`01:09–01:57`）

展示 `app/db/index.ts`（第 `18–36` 行 `export const db = /* @__PURE__ */ new Proxy(...)`）时，Matt 点破 JS/TS 的语言级痛点：
- 在 **Rust**（`pub(crate)` / 模块树可见性）或 **Java**（包可见性 / 模块系统）中，语言原生就能把实现细节关在包内部；
- 而在 **JavaScript / TypeScript** 中，只要你为了模块内部多文件协作而写了 `export`，全仓库任何文件都能跳过公共入口直接把它 `import` 走。

因此，在 TS 仓库中需要引入 **`dependency-cruiser`**（`github.com/sverweij/dependency-cruiser`，画面展示版本 `v18.6.0`）：它能扫描整个 JS/TS 依赖图，用正则规则精确拦截任何“直接伸进子文件夹偷导内部文件”的红线依赖。

### 4. 深度拆解“隐藏技能” `/setup-ts-deep-modules` 的工程设计（`01:57–03:08`）

Matt 展示了自己私藏的实验性、语言专属技能 `.agents/skills/setup-ts-deep-modules/SKILL.md`（由于他的主力 Skill 集主打语言无关，这个 TS 专用技能放在实验通道里，且设置了 `disable-model-invocation: true` 仅由人类显式触发）。

它的设计极为精巧，处处呼应 `codebase-design` 词汇（Skill 显式指示先调用 `Skill("codebase-design")` 统一术语）：

1. **标准目录形态与路径深度规则**：
   - Skill 默认根目录为 `src/packages/<name>/`，Matt 按本项目 React Router / Remix 约定将其调整为 `app/modules/<name>/`：
     - `index.ts` / `client.ts` / `index.server.ts` ← **根目录文件皆为公共入口（Entry points）**；
     - `lib/` ← 私有实现（外部不可见，同包内各文件可自由互调）；
     - `tests/` ← 就近存放的测试与 fixture（因为也是子目录，所以天然对外私有）。
   - **免维护巧思**：公私完全由**路径深度**判定——任何子目录都自动私有，未来想加 `queries/` 或 `helpers/` 子目录，一条配置都不用改！
2. **明确反 Barrel（Entry points, not a barrel）**：
   - 公共面是**所有根目录文件**，而非强迫塞进唯一一个 `index.ts`。这既避免了巨型桶文件（barrel file）引发的 Tree-shaking / 打包性能与循环依赖噩梦，又天然适配同构框架（服务端走 `index.server.ts`，客户端走 `client.ts`）。
3. **四条 `error` 级核心规则**：
   - **Entry-point boundary**：外部代码（App 路由或其他模块）只能导入目标模块的根目录入口文件。
   - **Intra-package freedom**：模块内部文件之间彼此无障碍导入。
   - **Tests through the entry points**：`<pkg>/tests/` 里的测试文件可以导入任意模块的公共入口以及**自身** `tests/` 下的 fixture，但**严禁导入任何模块的子目录内部实现——连自己模块的 `lib/` 都不行**！
   - **No cycles**：全图禁止循环依赖。
4. **关注点分离（Interface-hiding vs Layering）**：
   - 接口隐藏（管“怎么导入”）与架构分层（管“哪个模块可以依赖哪个模块”）被刻意解耦；分层规则留作配置文件中的注释桩，按项目演进按需开启。
5. **验收标准——Prove the rules bite**：
   - Skill 不允许“写完配置就算完工”，强制要求故意制造一次深层导入违规、确认 `lint:boundaries` 真的报错红灯、再还原并复测绿灯。

### 5. 超越默认模板：补上“路由禁直连 DB”的最后一公里（`03:08–04:02`）

Matt 敏锐地指出了单靠 `/setup-ts-deep-modules` 的盲区：它能锁死 `instructor.analytics.tsx` 不许偷导 `app/modules/instructor-analytics/lib/*`，但**管不到路由自己继续 `import { db } from "~/db"` 直接查表**。

因此他在调用 Skill 时顺手把目标目录、模块迁移和一条定制业务边界规则一并写进了 Prompt（而下一课 `054` 的高潮，正是这条额外要求被 Claude 悄悄漏掉后被 Matt 现场抓包！）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中目录规范与真实执行 Prompt

**① `/setup-ts-deep-modules` 强制执行的深模块目录形态（`02:41` 帧）**
```text
app/modules/                # Skill 默认模板为 src/packages/，本项目适配为 app/modules/
  <name>/
    index.ts                ← 公共入口（Entry point）。允许外部导入
    client.ts               ← 另一个公共入口（全栈项目也常用 index.server.ts）
    lib/                    ← 私有实现：对外不可见，包内文件彼此自由互调
    tests/                  ← 就近测试与 fixtures（子目录即私有；且测试自身也只能走根入口！）
```

**② Matt 在 Claude Code 中敲下的完整 Prompt（`03:53` 帧）**
```text
/setup-ts-deep-modules Use the directory app/modules. move in the instructor analytics module we just pulled out of the analytics route, and stop that route from querying the database itself
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库最新的 `skills/in-progress/setup-ts-deep-modules/SKILL.md`、`dependency-cruiser.config.cjs`、`.changeset/deep-modules-type-only-imports.md` 以及 `docs/engineering/codebase-design.md`：

- **仓库定位与文档滞后勘误**：
  - 该技能目前依然位于实验通道 `skills/in-progress/setup-ts-deep-modules/`（尚无公开 `docs/` 网页）。
  - 注意：`docs/engineering/codebase-design.md`（关于 Issue #458 的问答）里有一句**已过时的描述**称该 beta skill *"ships no lint rule"*——实测仓库最新代码早已内置了完整的 **97 行 `dependency-cruiser.config.cjs` 模板**与 7 步执行流水线（检测包管理器 → 安装依赖 → 写入 `.dependency-cruiser.cjs` → 接入 `lint:boundaries` 与总控 `check` 脚本且**不动 `tsconfig`/path alias** → 生成 `example/` 复制样板 → 红队验活 → 写 `<packages-root>/README.md` 并在 `CLAUDE.md`/`AGENTS.md` 加一行导航指针）。
- **4 条概念规则在最新 `.cjs` 里的 5 条正则实现**：
  - 利用 `dependency-cruiser` 的 `$1` 分组反向引用（`PACKAGE_INTERNALS = ^${R}/[^/]+/[^/]+/`），拆为 5 条 `forbidden` 规则：`entrypoint-boundary-from-app`、`entrypoint-boundary-across-packages`、`tests-through-entrypoints`、`tests-folder-is-private`、`no-circular`。全扁平设计，无需为每个模块单独写规则。
- **视频录制后的重要官方升级（`.changeset/deep-modules-type-only-imports.md`）**：
  - **封堵 `import type` 逃生通道**：最新 `dependency-cruiser.config.cjs` 在 `options` 中新增了 **`tsPreCompilationDeps: true`**，防止代码或 Agent 通过 `import type { Internal } from "~/modules/x/lib/..."` 绕过边界规则偷渡内部类型！
  - **豁免纯类型循环依赖**：同步把 `no-circular` 升级为 `to: { circular: true, viaOnly: { dependencyTypesNot: ["type-only"] } }`，避免纯类型互引触发误报。
  - **0 模块排错指引**：最新 `SKILL.md` 第 6 步补充——若 `depcruise` 输出 `0 modules cruised`，通常是项目 TypeScript 版本超出 `dependency-cruiser` 支持范围，可用 `npx depcruise --info` 排查。
- **官方文档对 TS 深模块执法手段的横向排序（[Issue #458](https://github.com/mattpocock/skills/issues/458)）**：
  - `docs/engineering/codebase-design.md` 列出三种 TS 落地方式（巨型 Class/IIFE、Monorepo 独立 Package、Linter 如 `dependency-cruiser`），并给出作者排序：**Effect 生态机制最佳，`dependency-cruiser` 次之**（后者零运行时入侵、改造成本最低，最适合存量项目）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Entry Points, Not a Barrel（多入口文件而非桶文件）** | 将模块根目录下的所有文件均视为公共接口（如 `index.ts`、`client.ts`、`index.server.ts`），鼓励按职责拆分小入口，明确反对用一个巨型 `index.ts` 全量 `export *` 转卖内部子树。 | `Barrel File`（全量重导出桶文件） |
| **Path-Depth Visibility（路径深度可见性）** | 在无原生包可见性的 TypeScript 中，借 `dependency-cruiser` 用路径层级定义封装边界：`<root>/<pkg>/*`（根目录）为公有，`<root>/<pkg>/*/**`（任意子目录）皆为私有。 | 手动维护每个模块的导出白名单 |
| **Tests-Through-Entrypoints（测试走公共入口铁律）** | `dependency-cruiser` 核心禁令之一：连模块自身的 `tests/` 目录也禁止导入自己的 `lib/` 内部文件，只能像外部调用方一样经由根目录公共入口测试。 | 单元测试直接 `import` 私有 helper |
| **Prove the Rules Bite（验证规则能咬人）** | 配置任何静态检查/架构护栏后的强制验收动作：必须刻意植入一次真实违规，亲眼看到命令报红拦截，再撤销复测通过——没挂过的规则等于没配。 | 配置写完跑一次全绿就以为生效 |
| **Interface-Hiding vs Layering（接口隐藏 vs 分层依赖）** | 两种正交的架构边界约束：接口隐藏管 **HOW**（只能走模块根入口，不准偷看内部）；分层管 **WHICH**（哪个业务域允许依赖哪个业务域，如 `ui` 不可依赖 `billing`）。 | 把两种规则混在一起一次性过度设计 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **没有确定性护栏的深模块，在高频 Coding Agent 迭代下必将回退为浅模块**：永远把“模块可见性”这类机械规则下沉到 `Automated Checks`，别指望靠人眼或靠 Agent 记忆去维持边界。
2. **用 `tests-through-entrypoints` 从物理上治愈“测私有实现细节”顽疾**：与其在 Prompt 里反复苦口婆心劝 Agent “请测公共接口别测私有函数”，不如用一条 `dependency-cruiser` 规则直接让它在 `tests/` 里引用 `../lib/` 时编译报错。
3. **坚持“多小入口，无大桶”**：特别是在 React Router / Remix / Next.js 全栈项目里，把服务端入口（`index.server.ts`）和客户端入口（`client.ts`）拆在模块根目录下，比单一 `index.ts` 桶文件安全得多。
4. **通用模块规则 + 业务专属禁令要分开思考**：通用边界只管“不许钻进模块内部”，像“路由层禁止直接查 `~/db`”这种架构意图必须按需补写定制规则。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 在 TypeScript 项目中引入 `dependency-cruiser`（安装为 `devDependency`），将 `lint:boundaries` 串入总控检查脚本（`npm run check` / CI），确保 Agent 每次提交前自动触发。
- [ ] 直接复用 `mattpocock/skills` 最新 `dependency-cruiser.config.cjs`（务必包含 **`tsPreCompilationDeps: true`** 与纯类型循环豁免），只需修改顶部的 `PACKAGES_ROOT` 常量。
- [ ] 在 `<packages-root>/README.md` 写明目录规范与反 Barrel 原则，并在 `AGENTS.md` / `CLAUDE.md` 加一行极短的 Navigation Pointer。

```text
# 在任意 TypeScript 仓库落地深模块边界的通用 Prompt（若未安装 /setup-ts-deep-modules 也可直接用）
Set up `dependency-cruiser` (`.dependency-cruiser.cjs`) so every directory under `<app/modules or src/packages>/<name>/` is enforced as a deep module:
1. Root files of a module are public entry points (support multiple small entry points like `index.server.ts` / `client.ts`; discourage barrel re-export files). Anything inside any subfolder (`lib/`, `tests/`, etc.) is private.
2. Enforce 5 `error` rules: `entrypoint-boundary-from-app`, `entrypoint-boundary-across-packages` (intra-package freedom via `$1`), `tests-through-entrypoints` (tests cannot import even their own `lib/`), `tests-folder-is-private`, and `no-circular` (excluding type-only cycles).
3. Enable `tsPreCompilationDeps: true` so `import type` deep imports cannot bypass boundaries.
4. Wire `lint:boundaries` into our umbrella check script and add a one-line pointer in `AGENTS.md`/`CLAUDE.md` to `<root>/README.md`.
5. Prove every rule bites by intentionally triggering each violation (including any custom route-to-DB rule), verifying `lint:boundaries` fails with the expected rule name, and reverting cleanly.
```

---

## 🔍 批判性思考 & 时效性提醒

- **与 `codebase-design` 文档哲学（Issues #95 & #458）的张力如何化解？**
  仔细对照 `docs/engineering/codebase-design.md` 会发现一个有趣张力：`codebase-design` 多次强调 *"deep modules are NOT a file-structure convention"*（深模块本质是接口杠杆，不是文件夹套娃），而 `setup-ts-deep-modules` 却明确用文件夹深度来画边界。其实两者并不矛盾：**文件夹深度只是给 TypeScript 静态分析器看的一层低成本“访问修饰符替身”**（相当于模拟 Go 的 `internal/`）；光把文件放进 `app/modules/<name>/lib/` 不会自动变深，它只是防止你辛辛苦苦设计好的深模块被后续导入侵蚀。
- **非 TypeScript 栈的对应最佳实践（不必生搬 `dependency-cruiser`）**：
  - **Go**：语言原生内置 **`internal/` 目录规则**，与本课“子目录自动私有”的理念如出一辙，零工具即可实现！
  - **Rust**：原生模块可见性（`pub` / `pub(crate)`）+ Cargo Workspace 多 crate，集成测试放 `tests/` 天然只能访问公共 API（原生实现 `tests-through-entrypoints`）。
  - **Java / Kotlin**：JPMS 模块或 ArchUnit（在单元测试里断言架构边界与分层）。
  - **Python**：`import-linter`（`forbidden` / `layers` 契约）或 `tach`。
  - **TS 生态替代方案**：若项目已是 pnpm/Turborepo Monorepo，直接用 `package.json` 的 `"exports"` 字段即可获原生入口限制（无需额外正则），但单仓库中小项目用 `dependency-cruiser` 门槛低得多。
- **渐进式迁移切忌一刀切**：
  存量老项目千万不要在第一天就把所有路由和模块一股脑搬进 `app/modules/` 或全局封杀 `routes -> db`；按 `053`→`054` 的节奏，**每重构深挖一个核心热点，就迁入一个模块、锁定一条对应路由规则**，才是真正可持续的演进式架构治理。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/setup-ts-deep-modules/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/setup-ts-deep-modules/SKILL.md)
- [mattpocock/skills — `skills/in-progress/setup-ts-deep-modules/dependency-cruiser.config.cjs`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/setup-ts-deep-modules/dependency-cruiser.config.cjs)
- [mattpocock/skills — `docs/engineering/codebase-design.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/codebase-design.md)
- [sverweij/dependency-cruiser (GitHub)](https://github.com/sverweij/dependency-cruiser)
- 上一课：[052 - Making Legacy Code Testable Solution（让遗留代码可测试实战解答）](./052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md)
- 下一课：[054 - Enforcing Module Boundaries Solution（强制模块边界实战解答）](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md)
