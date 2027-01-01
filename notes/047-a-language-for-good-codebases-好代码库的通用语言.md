# 047 - A Language For Good Codebases（好代码库的通用语言）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `047 A Language For Good Codebases.mp4` |
| **视频时长** | `10:19` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/codebase-design`（`.agents/skills/codebase-design/SKILL.md`） |
| **前置 / 关联课次** | 上一课：[046 Rescuing A Legacy Codebase（拯救遗留代码库）](./046-rescuing-a-legacy-codebase-拯救遗留代码库.md) ｜ 下一课：[048 Searching For Shallow Modules（寻找浅模块练习）](./048-searching-for-shallow-modules-寻找浅模块练习.md) ｜ [050 Seams & Adapters](./050-seams-and-adapters-接缝与适配器.md) |
| **一句话结论（TL;DR）** | 别再责怪 Agent 爱写同义反复的烂测试（如 `assert.equal(MAX_RETRIES, 3)`）——**要通过“深模块（Deep Modules）”设计让烂测试在结构上根本写不出来**；引入 `codebase-design` 严格词表，系统拆解 `Module` / `Interface` / `Implementation` / `Depth` / `Leverage` / `Locality` 与信息隐藏如何同时释放调用方杠杆、维护局部性与高价值行为测试。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课是整个模块 4 的**理论基石**（`10:19`）。虽然它没有跑 Agent 对话，核心概念（`codebase-design` 词表、`shallowGit` vs `deepGit` 代码对比）看本文档已经能吃透 90%，但视频里有两段**动画极佳的视觉心智模型**——尤其是 `07:10–08:06` 的「12 个模块 4×3 网格蓝盒切换」动画（从全蓝认知过载 → 仅接口条变蓝 → 编辑单个模块时只点亮那一个实现体）——2 分钟内就能把“深模块为什么能同时降低人类与 Agent 认知负荷”刻进直觉里。
- 建议直接读完本文档，再按下方时间戳跳看 2–3 分钟的高能视觉段落即可。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:33` | X 争论“该不该禁止 Agent 写测试” + `foobar.test.ts` 同义反复反例 + “Make Bad Tests Impossible” | 观点犀利但简短，看笔记即可完整吸收 |
| `01:34–02:54` | 切分支加载 `.agents/skills/codebase-design/SKILL.md` 并速览严格词表 | 笔记已完整收录 `SKILL.md` 逐字原文，可跳过 |
| `02:55–04:52` | **`JSON.parse` 深模块解剖 + Deep vs Shallow 几何对比图** | **推荐跳看**：用 `JSON.parse` 隐藏 6 项底层复杂度直观建立“深度 = 接口杠杆率”的空间感 |
| `04:53–06:58` | `src/shallow-git.ts` vs `src/deep-git.ts` 代码对照 + Leverage 与 Locality 双箭头图 | 代码很短，看笔记即可；需要听口播语感可顺带浏览 |
| `07:10–08:06` | **全片最佳视觉隐喻：12 个模块 4×3 网格信息隐藏与认知负荷切换** | **强烈推荐跳看（仅 56 秒）**：瞬间看懂人类与 Agent 如何在大仓库里只记接口、按需展开单一实现 |
| `08:07–10:19` | 回到测试问题：为什么 `shallowGit` 诱发碎片测试而 `deepGit.pull()` 倒逼全链路行为测试 | 笔记已完整还原逻辑闭环 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可掌握 `codebase-design` 核心词汇体系与“以深模块消灭烂测试”的完整推演。

- **背景与要解决的问题**：社区常抱怨“Coding Agent 写的测试全在测实现细节/重复代码，干脆禁止 Agent 写测试算了”。此外，与 Agent 讨论重构时，它今天飙六边形架构黑话、明天切硬核 DDD 术语，沟通极易失焦。
- **核心观点与判断法则**：
  1. **同义反复测试（Tautological Tests）的锅在代码库，不在 Agent**：如 `const MAX_RETRIES = 3; it("retries three times", () => assert.equal(MAX_RETRIES, 3))` 测的是代码形状而非行为。解法不是禁写测试，而是 **Make Bad Tests Impossible**——如果 `MAX_RETRIES` 藏在深模块内部根本不导出，Agent 就无从针对常量写烂测试。
  2. **锁定唯一设计词表（`codebase-design`）**：强约束 8 个精准术语（`Module`、`Interface`、`Implementation`、`Depth`、`Seam`、`Adapter`、`Leverage`、`Locality`），明令禁止混用 `unit` / `component` / `service` / `API` / `signature` / `boundary`，防止 Agent 在不同架构流派间漂移。
  3. **深度（Depth）= 单位接口学习成本换取的行为量**：`JSON.parse` 是经典深模块——调用方只需学一个入参和抛错约定，背后隐藏了词法分析、转义、代理对、数字格式、报错位置与 Reviver 回调 6 项复杂度。相反，`shallowGit` 暴露 `ensureIsGitRepo` / `fetch` / `merge` 三个透传方法，把调用顺序负担推给每个调用方；合并成单一 `deepGit.pull()` 即变成深模块。
  4. **深模块带来的三重复利**：
     - **Leverage（调用杠杆）**：调用方学得少、拿得多；12 处调用 `deepGit.pull()` 永不会搞错步骤顺序。
     - **Locality（维护局部性）**：改动、Bug 与验证集中在唯一一处；改一次，所有调用方同步生效，Agent 不必满仓库搜寻 12 处调用点。
     - **Information Hiding（信息隐藏）**：面对 12 个模块组成的系统，人类与 Agent 平时只需记住 12 条细窄的接口；只有深入修改某个模块时才把那 1 个实现装进脑子/上下文，改完即忘。
  5. **接口即测试面（双向杠杆）**：暴露 3 个浅函数，Agent 会本能给每个小函数各写单测，却漏测 `fetch` 与 `merge` 间的集成 Bug；只暴露 `pull()`，Agent **别无选择**，只能测试完整流程——每条测试覆盖更多真实行为、抓出更多真实 Bug。
- **最容易漏掉的隐形细节 / 金句**：**`Interface` 绝不只是 TypeScript 的 `interface` 或函数类型签名**——它包含调用方正确使用该模块所需的**一切事实**：类型签名、不变量（Invariants）、调用顺序约束、错误模式、必填配置与性能特征。正因如此，`shallowGit` 即使签名简单，但因强加了“必须先 `rev-parse` 再 `fetch` 再 `merge`”的隐性顺序约束，它的真实接口其实非常庞大。

---

## 🧠 核心脉络与深度拆解

### 1. 从“禁止 Agent 写测试”到「让烂测试写不出来」（`00:00–01:33`）

- **争议起点**：X（Twitter）上常见论调称 Agent 经常写出毫无价值的测试，因此应直接禁止 Agent 写测试。
- **典型反面教材——Tautological Test（同义反复测试）**：所谓 Tautology（重言式/同义反复），指后一句话只是机械复述前一句话。视频里的 `foobar.test.ts` 声明了 `const MAX_RETRIES = 3`，测试却只写了 `assert.equal(MAX_RETRIES, 3)`——既没调用真正的重试函数，也没验证重试行为，仅仅锁死了代码内部的一个配置值（Shape of the code）。
- **思维翻转**：不要怪 Agent 写了烂测试，**要怪你的代码库允许这种烂测试存在**。把上一课“优化 Agent 的 Environment”落地到测试维度，核心原则就是：**Make Bad Tests Impossible（设计代码库结构，让 Agent 根本写不出结构敏感型测试）**。

### 2. 引入 `codebase-design` 技能：为什么要强制锁死术语表？（`01:34–02:54`）

- Matt 在演示仓库 `~/repos/ai/cohort-005-project` 中运行 `npm run reset` 切到 `add codebase-design skill` 分支，打开 `.agents/skills/codebase-design/SKILL.md`。
- **为何要像 `GLOSSARY.md` 一样对架构词汇下禁令？**
  - 当你用模糊词（如 `component`、`service`、`boundary`）和 Agent 讨论架构时，模型会在不同会话间随机抽取互相冲突的流派黑话——这次套六边形架构（Hexagonal Architecture），下次冒出硬核 DDD 术语。
  - `codebase-design` 融合了 **John Ousterhout** 与 **Michael Feathers** 的经典定义，将核心讨论收敛到 8 个精确词：`Module`、`Interface`、`Implementation`、`Depth`、`Seam`、`Adapter`、`Leverage`、`Locality`（其中 `Seam` 与 `Adapter` 留到 `050` 详讲）。

### 3. 解剖 Module、Interface、Implementation 与 Depth（`02:50–04:52`）

```mermaid
flowchart TB
    subgraph Deep["Deep Module（深模块，如 JSON.parse）"]
        direction TB
        DI["窄接口 Interface<br/>输入 JSON 字符串 → 返回 JS 对象 / 抛错"]
        DIM["厚实现 Implementation<br/>1. Tokenizing  2. String Escapes  3. Surrogate Pairs<br/>4. Number Formats  5. Error Positions  6. Reviver Callbacks"]
        DI --- DIM
    end

    subgraph Shallow["Shallow Module（浅模块）"]
        direction TB
        SI["宽接口 Interface（大量方法、复杂参数、隐性调用顺序）"]
        SIM["薄实现 Implementation（几乎只是透传转发）"]
        SI --- SIM
    end
```

- **Module 的尺度无关性（Scale-agnostic）**：任何拥有 Interface 与 Implementation 的代码块都是 Module——可以是一个函数、一个类、一个包，或者跨越前后端的垂直切片。不要被文件夹结构或 `service`/`component` 等框架词汇绑架。
- **Depth（深度）的精准定义**：Ousterhout 的 “Bang for your buck”——**调用方（或测试）每学习一单位接口，所能撬动的行为体量**。`JSON.parse` 用极小的接口隐藏了 6 大解析难题，就是极高深度的典范。

### 4. `shallowGit` vs `deepGit`：Leverage 与 Locality 双重红利（`04:53–06:58`）

- 当 `shallowGit` 把 `ensureIsGitRepo`、`fetch`、`merge` 原封不动透传导出，而 `deepGit` 把三者收口成一个 `pull()` 时，深模块同时兑现两大工程红利：
  1. **Leverage（调用方视角）**：调用方不再需要记住 3 个函数及其严格先后顺序。假设仓库里有 12 处需要拉取代码：用 `shallowGit` 时，早晚会有某个 Agent 会话漏掉 `ensureIsGitRepo` 或写反顺序；用 `deepGit.pull()` 时，12 个调用点零成本共享同一套可靠行为。
  2. **Locality（维护方 / Agent 视角）**：改变、缺陷与验证全部收敛在**同一处实现体**内。将来如果要升级 `pull` 流程（例如改用 `rebase` 或加前置校验），Agent 不必跨 12 个文件逐一排查改序——改一处，全局生效。

### 5. 信息隐藏（Information Hiding）与 12 模块认知负荷模型（`06:58–08:06`）

视频用一组 4×3 排布的 12 个模块方块，直观演示了深模块如何压缩人类与 Agent 的工作记忆：
1. **浅模块/无隐藏状态（`07:18`）**：12 个模块的接口 + 实现体**全部亮蓝**——为了安全改动代码，你（和 Agent 的上下文窗口）必须同时装下整个仓库的实现细节，迅速溢出进入 Dumb Zone。
2. **深模块常态浏览（`07:27`）**：**只有 12 条细窄的顶部接口亮蓝**，下方 12 个庞大实现体全黑——跨全仓推理与协同设计时，人类和 Agent 只需要记住各模块的窄接口即可。
3. **聚焦修改单一模块（`08:02`）**：11 个模块依然只亮顶部接口条，**唯独当前正在改的那 1 个模块点亮完整实现体**——人类可以与 Agent 共同敲定各模块接口，把实现委派给 Agent，只有在需要钻进某一模块内部时才短暂加载其实现，改完即抛。

### 6. 收口回测试：为什么深模块让好测试成为唯一选择？（`08:07–10:19`）

- **浅模块诱发“低杠杆测试”**：面对 `shallowGit` 导出的 3 个函数，Agent 会条件反射般写出 3 个割裂的单元测试，却**可能跳过把 `fetch` 和 `merge` 串起来的整体流程测试**，放跑真正的集成缺陷。
- **深模块倒逼“高杠杆行为测试”**：当模块只导出 `deepGit.pull()` 时，Agent 没有退路，只能针对完整行为写测试。测试获得了和业务调用方一样的 **Leverage**——写更少的测试、覆盖更广的行为、抓到更真的 Bug，且不怕内部重构。
- **首尾呼应 `foobar.test.ts`**：在设计良好的代码库里，`MAX_RETRIES` 只是深模块内部的私有实现细节，根本不会被导出；同义反复测试在结构层面就被彻底封杀了。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中三段真实代码原文对比

**① 同义反复测试反例 — `foobar.test.ts`（`00:18`）：**
```ts
import { it } from "node:test";
import assert from "node:assert";

const MAX_RETRIES = 3;

it("retries three times", () => {
  assert.equal(MAX_RETRIES, 3);
});
```

**② 浅模块 — `src/shallow-git.ts`（`04:53`）：**
```ts
import { execSync } from "node:child_process";

const git = (command: string) => execSync(`git ${command}`);

// Shallow module: three exports on top, three commands underneath.
export const shallowGit = {
  ensureIsGitRepo: () => git("rev-parse"),
  fetch: () => git("fetch"),
  merge: () => git("merge"),
};

// Every caller has to learn all three, in the right order:
function shallowCaller() {
  shallowGit.ensureIsGitRepo();
  shallowGit.fetch();
  shallowGit.merge();
}
```

**③ 深模块 — `src/deep-git.ts`（`05:28`）：**
```ts
import { execSync } from "node:child_process";

const git = (command: string) => execSync(`git ${command}`);

// Deep module: one method, and the order lives in exactly one place.
export const deepGit = {
  pull: () => {
    git("rev-parse");
    git("fetch");
    git("merge");
  },
};

// The caller only needs to remember pull:
function deepCaller() {
  deepGit.pull();
}
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版 `skills/engineering/codebase-design/SKILL.md` 与 `docs/engineering/codebase-design.md`：
- **核心 8 词与禁令 100% 一致**：官方仓库当前 `SKILL.md` 的 `## Glossary` 与视频 `01:54` 展示的 8 个词条逐字吻合（`Module`、`Interface`、`Implementation`、`Depth`、`Seam`、`Adapter`、`Leverage`、`Locality`）。
- **官方源码显式补充的三大高阶细节（课中未展开，实战极关键）**：
  1. **刻意拒绝 Ousterhout 的“代码行数比”定义**：官方 `SKILL.md` 专门列出 `## Rejected framings`——虽然本框架灵感来自 Ousterhout，但**拒绝把 Depth 定义为“实现行数 / 接口行数”**，因为行数比会变相鼓励给实现注水（Padding）；统一采用 **Depth-as-Leverage（单位接口撬动的行为杠杆）**。
  2. **四大核心原则与可测试性三铁律**：最新 `SKILL.md` 凝练出四条原则——① 深度是接口的属性（内部仍可拆成小而可替换的部件与内部接缝）；② **The deletion test**（删掉模块看复杂度是消失还是散落到 N 个调用方）；③ **The interface is the test surface**（想绕过接口测内部，通常说明模块形状错了）；④ **One adapter = hypothetical seam, two adapters = real one**。并给出三条可测试接口守则：注入依赖而非内部 `new`、返回结果而非原地修改副作用、最小化方法与参数面。
  3. **按需加载的两份进阶子文档**：`codebase-design` 替代了旧版 `design-an-interface` 技能，并拆出 [DEEPENING.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/DEEPENING.md)（4 类依赖分类与“替代而非叠加”测试策略）与 [DESIGN-IT-TWICE.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/DESIGN-IT-TWICE.md)（并行派发 3+ 子 Agent 生成截然不同的接口方案再对比择优）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Tautological Test（同义反复测试）** | 仅复述实现代码或断言内部静态常量（如 `assert.equal(MAX_RETRIES, 3)`）、未验证任何真实外部行为的低价值结构敏感测试。 | `Behavioral Test` |
| **Module（模块）** | 任何拥有接口（Interface）与实现（Implementation）的代码单元；刻意保持尺度无关，可以是单个函数、类、包或跨层垂直切片。 | `unit`, `component`, `service` |
| **Interface（接口）** | 调用方为正确使用某模块而必须了解的**全部事实**：不仅含类型签名，还包括不变量、调用顺序约束、错误模式、必填配置与性能特征。 | `API`, `signature`（范围过窄） |
| **Implementation（实现）** | 模块内部隐藏的代码主体；与 `Adapter` 区分：讨论接缝角色时用 `Adapter`，其余语境用 `Implementation`。 | `Adapter`（语义不同） |
| **Depth / Deep vs. Shallow Module（模块深度 / 深浅模块）** | 接口处的行为杠杆率——调用方或测试每学习一单位接口所能撬动的行为量；小接口背后隐藏大量行为为**深模块**，接口复杂度接近实现本身为**浅模块**。 | 用“实现行数/接口行数”机械衡量 |
| **Leverage（调用杠杆）** | 调用方与测试从深模块获得的收益：以极小接口学习成本撬动高价值能力，一套实现在 N 处调用点与 M 个测试中持续复用。 | — |
| **Locality（维护局部性）** | 维护者（含 Agent）从深模块获得的收益：变更、Bug、领域知识与验证全部收敛在单一模块内，改一次即修复所有调用方。 | 逻辑散落跨多处调用方 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **想让 Agent 写出好测试，先消灭暴露实现细节的浅导出**：如果模块只暴露高杠杆行为接口，Agent 就被迫写出抗重构的行为测试。
2. **评估接口宽窄时，务必把“隐性顺序与前置条件”算进接口成本**：哪怕导出函数的类型签名都是 `() => void`，只要调用方必须记住“先 A 后 B 再 C”，这就是一个极宽的浅接口。
3. **深模块 = 给 Agent 上下文窗口减负的终极手段**：信息隐藏让 Agent 跨文件协同只需读窄接口，把宝贵的 Smart Zone Token 留给当前正在修改的单一模块。

### 可直接复用的操作清单
- [ ] 在仓库中安装或引入 `codebase-design` Skill，统一团队与 Agent 的架构词汇（主动纠正 Agent 输出的 `service` / `component` / `boundary` 泛称）。
- [ ] 审查现有工具模块或 `lib/` 目录：凡是导出了一串必须按固定顺序调用的细粒度步骤函数（类似 `shallowGit`），优先合并成一个高杠杆入口（类似 `deepGit.pull()`）。
- [ ] 检查项目里是否有仅为“方便写单测”而强行 `export` 的常量或私有辅助函数；将其收回模块内部，改由外部接口的行为测试覆盖。

```text
# 评审某个模块接口设计时的直接复用 Prompt
Using the `codebase-design` vocabulary (module, interface, implementation, depth, leverage, locality — no "service/component/boundary"), critique `<target-file>`'s interface:
1. Beyond type signatures, what implicit ordering constraints, invariants, or error modes must callers learn?
2. Can we reduce exported entry points or simplify parameters to increase leverage and locality?
3. What internal details are currently leaked that allow tautological or structure-sensitive tests?
```

---

## 🔍 批判性思考 & 时效性提醒

- **重要陷阱：`/codebase-design` 是“纯词典参考”，不是“流程驱动器”**（官方 [issue #449](https://github.com/mattpocock/skills/issues/449)）：
  官方 `docs/engineering/codebase-design.md` 坦诚记录了一个高频踩坑——`codebase-design` 没有内置循环、检查点或停机规则。如果你直接在新会话敲 `/codebase-design` 然后只说一句“帮我推进开放决策”，Agent 会自作主张套用 `DESIGN-IT-TWICE.md` 拉起并行子 Agent 狂烧 `100k` tokens 瞎重构你没让改的代码。**正确用法**：把它当词汇表配合明确约束（如 `048`/`049` 的只读范围指令），或者让驱动型 Skill（`/grill-with-docs`、`/improve-codebase-architecture`、`/tdd`）在底层调用它。
- **TypeScript 无法靠词汇表自动阻止“绕过接口的野导入”**（官方 [issue #458](https://github.com/mattpocock/skills/issues/458) & [issue #95](https://github.com/mattpocock/skills/issues/95)）：
  `codebase-design` 刻意不绑定文件夹规范（因为再精致的目录树也能写出浅模块）。但在真实 TS 仓库里，如果没有确定性护栏，人和 Agent 迟早会直接 `import` 模块内部的私有文件绕过接口。官方在 `#458` 给出的三条落地护栏排序为：① **Effect** 服务层封装（最佳）；② **`dependency-cruiser`**（通过 Lint 规则硬禁止越权导入内部文件，次佳且最易接入现有项目）；③ Monorepo workspace package 或大类/IIFE 封装。
- **不要误把“深度”当成“把一切塞进一个巨型上帝函数”**：
  官方明确强调“深度是接口的属性，不是实现的属性”——深模块内部依然应该拆成清晰的小函数与私有内部接缝，只是绝不把这些内部齿轮暴露给外部调用方。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/codebase-design/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)
- [mattpocock/skills — `docs/engineering/codebase-design.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/codebase-design.md)
- [mattpocock/skills — `skills/engineering/codebase-design/DESIGN-IT-TWICE.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/DESIGN-IT-TWICE.md)
- 上一课：[046 - Rescuing A Legacy Codebase（拯救遗留代码库）](./046-rescuing-a-legacy-codebase-拯救遗留代码库.md)
- 下一课：[048 - Searching For Shallow Modules（寻找浅模块练习）](./048-searching-for-shallow-modules-寻找浅模块练习.md)
