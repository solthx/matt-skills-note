# 093 - The Ratchet（棘轮机制消除历史技术债）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `093 The Ratchet.mp4` |
| **视频时长** | `01:37` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/software-factory`（`EXAMPLE-TASKS.md`）、`scripts/check-file-tokens.js`、Excalidraw / TLDraw |
| **前置 / 关联课次** | 上一课：[092 Improve Codebase Architecture Solution](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) ｜ 下一课：[094 The Ratchet Solution](./094-the-ratchet-solution-棘轮机制实战解答.md) ｜ 关联前情：[054 强制模块边界实战](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md)、[061 第一批自动化检查](./061-our-first-automated-checks-第一批自动化检查.md) |
| **一句话结论（TL;DR）** | 1 分 37 秒的白板练习布题短片：以仅作用于暂存文件的 `scripts/check-file-tokens.js`（5,000 Token 上限检查）为例，指出“让业务功能 Agent 顺手踩雷拆历史大文件”的割裂痛点，提出 **Lint Rule Ratchet**（每日自动抓一条违规开 PR 交人审、单向拧紧全仓规则），并给出画图必须覆盖的 4 项硬约束（加速旋钮、去重、未审 PR 积压、保持简洁）。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节 **1 分 37 秒的纯练习布题短片**，没有任何 Live Coding、终端实跑或人机交互拉扯：屏幕仅在标准 5 角色 Excalidraw 白板与已在 [061](./061-our-first-automated-checks-第一批自动化检查.md) / [062](./062-our-first-automated-checks-solution-第一批自动化检查实战解答.md) 拆解过的 `scripts/check-file-tokens.js` 之间切了一次画面。
- 本课真正有价值的工程洞见浓缩为两点：**（1）将存量规则迁移从业务功能开发流中解耦出来**，避免功能 Implementer Agent 改旧文件时被迫顺手重构无关巨型文件；**（2）用“棘轮（Ratchet）”思维定义技术债治理**——单向推进、永不回退。
- 下文已 100% 无损还原口播、可见代码与 4 项白板设计约束，读完即可直接画自己的架构草图，或无缝跳至 [094 The Ratchet Solution](./094-the-ratchet-solution-棘轮机制实战解答.md) 查看参考解法。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:31` | 切入问题：`scripts/check-file-tokens.js` 仅跑在暂存文件上导致功能 Agent 频繁撞墙 | 可跳过：完整代码前 30 行与动机拆解已收录于下文 |
| `00:31–01:12` | 布置 `Lint Rule Ratchet` 白板题及 4 项必须满足的系统约束 | 可跳过：4 项约束（加速旋钮、去重、未审积压、结构简洁）已逐条列出 |
| `01:12–01:37` | 解释“Ratchet（棘轮）”隐喻及课后交接 | 可跳过：核心即“单向拧紧螺丝，直到规则覆盖全仓” |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：在老仓库新引入一条严格的静态检查（例如在 [061](./061-our-first-automated-checks-第一批自动化检查.md) 落地的 `scripts/check-file-tokens.js` 5,000 Token 单文件上限检查）时，为了不让第一天 CI 全红，团队通常会把它配置成**仅检查暂存文件（staged files）**。后果是：日常做新功能的 Implementer Agent 只要碰到历史遗留大文件，就会在业务任务中途被迫停下来拆分毫不相干的代码，既拖慢节奏又污染业务 PR Diff。
- **核心观点与判断法则**：
  1. **把规则铺开从业务交付流中剥离**：与其靠功能开发 Agent “撞一个修一个”，不如建一条独立的后台软件工厂任务，以可控节奏将新规则逐步推广至整个代码库。
  2. **任务核心定义（`Lint Rule Ratchet`）**：`Once a day, find a failing lint rule and make a PR to fix one instance of it`——每天找一条存在违规的 Lint 规则，只修其中**一处实例**并开 PR，终点交给 **Human Review**。
  3. **结构继承**：整体架构应尽量简洁，可直接沿用上一课 [092 Improve Codebase Architecture Solution](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) 的定时扫描 + 防护栏骨架。
  4. **设计白板时必须回答的 4 项工程约束**：
     - **Accelerators（可调加速旋钮）**：哪些数值参数可以调高或调低，用来控制工厂推进的快慢？
     - **Deduplication（去重）**：如何保证工厂不会针对**同一处 Lint 违规**连续开出多条重复 PR？
     - **Unreviewed PR Backlog（未审 PR 积压）**：如果人类这几天忙着发版、根本没空审 PR，系统该如何自保而不是疯狂堆砌垃圾队列？
     - **Simplicity（保持简洁）**：尽量复用已有模式，不要过度发明复杂组件。
- **核心概念隐喻（Why "The Ratchet"）**：棘轮（Ratchet）是一种**只允许单向转动、禁止倒转**的机械结构；对应到软件工程里，就是持续给 Lint 规则“拧紧螺丝”——违规数量只减不增、规则门禁只严不松，直到新规则在全仓彻底立住。
- **最容易漏掉的隐形细节**：Matt 刻意把“如果人类不审 PR 怎么办”单独列成必答题——在自主软件工厂里，**稀缺资源从来不是算力或 Token，而是人类工程师的注意力与审查带宽**，这也直接铺垫了 [094](./094-the-ratchet-solution-棘轮机制实战解答.md) 中的在途 PR 上限（`>5`）与 Merge 触发式自适应油门。

---

## 🧠 核心脉络与深度拆解

### 1. 痛点溯源：为什么“仅校验 Staged Files”只是半成品？（`00:00–00:31`）

引入新 Lint 规则或架构约束时，工程师天然面临两难困境：
- **全仓直接开启 CI 阻断**：历史代码库动辄几十上百处存量违规，CI 瞬间爆红，所有人被迫停工搞“大爆炸式重构”，高风险且阻塞发版；
- **妥协为仅检查 Staged Files（如 `lint-staged` 挂载 `scripts/check-file-tokens.js`）**：看似保护了新增代码，却把历史债转化成了**埋在业务线上的随机地雷**——当一个 Implementer Agent 领到某张功能工单，恰好改到某个 7,000 Token 的历史路由文件时，它在 `git commit` 瞬间被拦截，不得不一边写新功能一边拆旧文件，导致 PR 爆炸半径失控、Code Review 难以聚焦。

Matt 的解法是**职责分离（Decoupling Cleanup from Feature Delivery）**：`pre-commit` 继续守住增量底线，而存量清欠交给一条低频、小步、独立的后台软件工厂任务。

### 2. 白板任务边界与 4 项硬性设计约束（`00:31–01:12`）

沿用 [090](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) 确立的 5 色系统归属图例（`Human` 紫 / `Ticket Tracker` 绿 / `Runner` 黄 / `Git Host` 橙 / `Orchestrator` 蓝），本课要求学员针对如下命题画出完整任务流：

> **Title**: `Lint Rule Ratchet`
> **Subtitle**: `Once a day, find a failing lint rule and make a PR to fix one instance of it`

下表梳理了画图前必须逐一敲定的 4 项约束及其背后的真实工厂风险：

| 设计约束 | 若缺失会发生的真实事故 | 与上一课 [092](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) 的对应关系 |
| :--- | :--- | :--- |
| **1. Accelerators（可调加速旋钮）** | 节奏写死，团队想突击清债时提不了速，发版繁忙期又刹不住车 | 对应 `092` 中的调度周期与单次产出上限 |
| **2. Deduplication（去重机制）** | 第 1 天修了 `fileA.ts` 还没合并，第 2 天新 Runner 无状态冷启动后又挑中 `fileA.ts` 开重复 PR | 对应 `092` 中先拉取带特定标签的既有工单再扫描 |
| **3. Unreviewed PR Backlog（未审积压熔断）** | 人类两周休假没看 PR，工厂机械开出 14 条冲突重重的过时 PR，沦为 `Slop Cannon` | 对应 `092` 中的 `Stop if >5 / >20 existing tickets` 停机门槛 |
| **4. Simplicity（结构简洁）** | 引入多余中间件或把单次 PR 做得过于庞大，拖垮人工评审速度 | 每次只修 **1 处实例**，单 PR 体量极小、秒审秒合 |

### 3. 为什么叫“棘轮（The Ratchet）”？（`01:12–01:37`）

Matt 用“**turning the screw on the lint rule**（一点点拧紧 Lint 规则的螺丝）”来解释命名：
- 机械棘轮（Ratchet）的本质是**单调性（Monotonicity）**——只能朝收紧的方向进一格，卡齿会锁死退路，绝不倒退。
- 这一模式早在 [054 Enforcing Module Boundaries Solution](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) 已有雏形（当时每迁入一个深模块就锁死一条 `dependency-cruiser` 路由，称为 **Incremental Boundary Ratcheting**）；而在本课和 [094](./094-the-ratchet-solution-棘轮机制实战解答.md) 中，Matt 把它泛化成了适用于**任何静态检查、类型严格度、文件体积限制或测试覆盖率门槛**的通用软件工厂 Task。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中展示的真实示例脚本：`scripts/check-file-tokens.js`（`00:11`）

视频中展示的正是仓库里负责拦截超长文件的自定义检查脚本（同时顶部标签页可见 `SKILL.md .../software-factory`、`SKILL.md .../improve-codebase-architecture`、`RUNNERS.md` 与 `#16 Spec`）：

```js
// Fails when a file is too big for an agent to read and edit in one go.
// Tokens are estimated as bytes / 4, which is close enough for code.
// Usage: node scripts/check-file-tokens.js <file>...

import { readFileSync } from "node:fs";

const MAX_TOKENS = 5000;
const BYTES_PER_TOKEN = 4;

// Generated files that nobody edits by hand, and workflow files, which
// GitHub reads as one file each and which cannot be split.
const IGNORED = [
  /(^|\/)package-lock\.json$/,
  /^drizzle\//,
  /^\.github\/workflows\/[^/]+\.yml$/,
];

const isBinary = (contents) => contents.subarray(0, 8000).includes(0);

const oversized = process.argv
  .slice(2)
  .map((file) => file.replaceAll("\\", "/").replace(`${process.cwd()}/`, ""))
  .filter((file) => !IGNORED.some((pattern) => pattern.test(file)))
  .map((file) => ({ file, contents: readFileSync(file) }))
  .filter(({ contents }) => !isBinary(contents))
  .map(({ file, contents }) => ({
    file,
    tokens: Math.ceil(contents.length / BYTES_PER_TOKEN),
  }))
  .filter(({ tokens }) => tokens > MAX_TOKENS)
```

> **代码里的一个细节设计**：`IGNORED` 数组不仅排除了自动生成物（`package-lock.json`、`drizzle/`），还显式豁免了 `.github/workflows/*.yml`（注释直指原因：GitHub 要求每个 Workflow 必须是单文件，无法拆分）。在给任何 Ratchet 规则做全仓铺开前，先清理掉这类“客观不可拆分/不应修改的合法例外”至关重要，否则工厂每天都会对着不可修文件撞南墙。

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/in-progress/software-factory/SKILL.md` 与 `EXAMPLE-TASKS.md`：
- **核心设计高度一致**：`EXAMPLE-TASKS.md` 专门收录了 `## Migrating to a stricter automated check` → **`Ratchet task`**，定位同样是“每日时钟触发、每次只修 1 个文件开小 PR、靠便宜的人类审查持续单向收紧检查”。
- **官方源码的演进与补充细节**：
  1. **落地形态对比**：本课以“仅跑在 staged files 的脚本”引出痛点（下一课 `094` 采用 `lint:all` / `lint:strict` 规则分桶毕业）；而官方 `EXAMPLE-TASKS.md` 则更进一步，推荐使用**文件级例外清单（Exception List）**——新规则对全仓通过文件立即生效，仅将存量未通过文件列入例外清单，Ratchet 每次从清单摘除 1 个文件并修通开 PR，直至清单归零即迁移完成。
  2. **术语规范严格化**：Matt 在视频口播中偶尔随口称其为 `"workflow"`，但官方 `SKILL.md` 明确规定标准术语为 **`Task`**（`_Avoid_: job, workflow, action`），把 CI 厂商的 YAML 配置与业务任务概念彻底解耦。
  3. **串联下游自动审查**：官方 `EXAMPLE-TASKS.md` 明确在 Ratchet Task 末尾接上了 `Triggers: an automated review run`，确保提交给人类之前已经先经过一轮冷启动自动审查。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Lint Rule Ratchet（规则棘轮任务）** | 面向存量技术债的定时单向收紧工厂任务：按固定节拍拾取一处规则违规开出极小修复 PR，单向减少违规直至全仓通过严格门禁，同时避免打断日常业务功能开发。 | `Big Bang Cleanup`, 靠功能 PR 顺手大重构 |
| **Staged-Only Check Trap（仅暂存校验陷阱）** | 为避免历史仓库第一天 CI 全红而仅对 `git add` 暂存文件开启新检查的折中做法；虽能护住新增代码，却会让触碰旧文件的业务 Agent 随机触发无关重构、污染功能 PR。 | 误以为 `lint-staged` 能自动消化存量债 |
| **Exception List / Baseline Allowlist（例外清单 / 存量基线白名单）** | `EXAMPLE-TASKS.md` 推荐的棘轮落盘形态：新规则立即覆盖除清单外的所有文件，仅把已知历史违规文件锁入显式清单并由 Ratchet 逐日消减，从根源阻断新违规回流。 | 长期全局关闭某条 Lint 规则 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **永远把“规则全仓迁移”与“业务功能开发”解耦**：让业务 Agent 在写需求时顺手拆历史遗留巨型文件，是扩大 Diff 爆炸半径、降低人类 Review 速度的典型反模式；存量消化必须由独立 Ratchet 任务承担。
2. **一次只修 1 处实例，才能换来高频人类合并**：Ratchet 之所以能跑得久，靠的不是一次修 50 个文件的壮举，而是每天 1 个极小、意图单一、审查只需 30 秒的 PR。
3. **画自主任务图前先锁四件事**：触发节奏与加速旋钮、跨 Run 去重信号、人类断审时的积压熔断阈值、以及足够简单的架构边界。

### 动手画图自检清单（建议先画再看 `094`）
- [ ] 在白板上铺好 `Human` / `Ticket Tracker` / `Runner` / `Git Host` / `Orchestrator` 5 色徽章。
- [ ] 画出定时触发入口，并标明哪些数字可作为 **Accelerator** 旋钮。
- [ ] 明确 Runner 如何知晓“哪些违规已经在途处理中”，避免跨天重复开 PR（**Deduplication**）。
- [ ] 设计当人类连续多天没审 PR 时的硬刹车条件（**Unreviewed PR Backlog**）。
- [ ] 用 `software-factory/SKILL.md` 的 5 问自检表（触发器 / 读写服务 / 下游触发 / 人类重入点 / 防重复机制）验收你的草图，然后对照 [094](./094-the-ratchet-solution-棘轮机制实战解答.md) 查漏补缺。

---

## 🔍 批判性思考 & 时效性提醒

- **什么时候不该上 Ratchet 任务？**
  - **可全自动机械安全修复（`--fix`）的格式化规则**（如 Prettier、import 排序、简单语法替换）：一次单 commit 跑完自动修复脚本即可，根本没必要拉长战线每天烧 LLM Token 开一条 PR。
  - **Ratchet 真正值得投入的对象**，是需要语义判断与架构重构的硬骨头：如拆分 5,000+ Token 巨型文件、打开 TypeScript `strictNullChecks` / `noUncheckedIndexedAccess`、消灭 `any`、迁移旧版 API 或清理 `dependency-cruiser` 越界依赖。
- **隐藏的“增量倒退”漏洞值得提前思考**：
  - 本课只强调“每天修一处失败”，但如果这条规则本身还没接入 `pre-commit` 或文件级例外清单，一边 Ratchet 每天修 1 个、一边业务开发每天新写 2 个，棘轮就会失去单向性。现代工具链（如 **ESLint v9.24+ 原生 Bulk Suppressions**、`oxlint`、TypeScript Project References 或自定义 JSON allowlist）都能廉价锁死存量水位，配合 Ratchet 才能形成真正的单向卡齿。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- 上一课：[092 - Improve Codebase Architecture Solution（定时自动改进代码架构实战解答）](./092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md)
- 下一课：[094 - The Ratchet Solution（棘轮机制实战解答）](./094-the-ratchet-solution-棘轮机制实战解答.md)
- 前情回顾：[061 - Our First Automated Checks（第一批自动化检查）](./061-our-first-automated-checks-第一批自动化检查.md)
