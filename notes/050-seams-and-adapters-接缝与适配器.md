# 050 - Seams & Adapters（接缝与适配器）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `050 Seams & Adapters.mp4` |
| **视频时长** | `04:41` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/codebase-design`（`.agents/skills/codebase-design/SKILL.md`、`DEEPENING.md`） |
| **前置 / 关联课次** | 上一课：[049 Searching For Shallow Modules Solution（寻找浅模块实战解答）](./049-searching-for-shallow-modules-solution-寻找浅模块实战解答.md) ｜ 关联：[034 Spec To Implement Solution](./034-spec-to-implement-solution-从Spec到实现实战解答.md) ｜ 下一课：[051 Making Legacy Code Testable（让遗留代码可测试）](./051-making-legacy-code-testable-让遗留代码可测试.md) |
| **一句话结论（TL;DR）** | 补齐 `codebase-design` 词表最后两块拼图——源自 Michael Feathers 的 **Seam（接缝：模块接口所在、无需改内部代码即可替换行为的位置）** 与源自 Ports & Adapters 的 **Adapter（适配器：在接缝处满足接口的具体角色实现）**；用 4 行 `daysSince(iso)` → `daysSince(iso, now: Date)` 改造瞬间消除 `vi.useFakeTimers()` 样板地狱，并打通给 `access.server.ts` 注入 `db` 开缝测试的底层逻辑。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节节奏极快的 `04:41` 概念收口课，没有 Live Agent 演示，结构清晰：回顾 `049` 里 `access.server.ts` 为什么测不了 → 拿两张盒子箭头图定义 **Seam** 和 **Adapter** → 用 4 行 `daysSince` 函数对比有没有 Seam 的测试代码 → 映射回 `resolveAccess(db, ...)` 并合上完整 8 词词表。
- 本文档已 100% 逐字还原 `without-seam` vs `with-seam` 全套代码、两张架构图以及官方 `DEEPENING.md` 里的 4 类依赖分诊表与“双适配器原则”——**看本文档获得的信息密度远超原视频，可直接跳过原片进入 [051 实操课](./051-making-legacy-code-testable-让遗留代码可测试.md)**。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:13` | 回扣 `access.server.ts` 痛点 + 举起 Michael Feathers《修改代码的艺术》定义 **Seam** | 概念与轶事（Opus 4.8–5 痴迷 "seam" 一词）笔记已完整记录，可跳过 |
| `01:13–02:40` | `Loader → access.server.ts → Live/Test Database` 图示引入 **Seam** 与 **Adapter** | 已用 Mermaid 完整还原，可跳过 |
| `02:40–04:02` | **`daysSince` 改造实战**：`Date.now()` 强迫写 `vi.useFakeTimers()` vs 传 `now: Date` 开缝 | 极简 4 行对比代码，看下方代码块 20 秒秒懂 |
| `04:02–04:41` | 映射回 `resolveAccess(db, ...)` + 完整回顾 `codebase-design` 8 词词表 | 收口串讲，笔记已完整覆盖 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可吃透 Seam、Adapter 及其如何把“不可测的遗留代码”变成可测模块。

- **背景与要解决的问题**：`049` 抓出 `access.server.ts` 是全站最核心的安全模块却**零测试**，原因是它自己读 Cookie、调 `resolveCountry(request)` 且直连全局 `db`——但仅靠 `047` 的 6 个词，我们还没办法精准命名“它到底缺了什么导致测不了”。
- **核心观点与判断法则**：
  1. **Seam（接缝，源自 Michael C. Feathers *Working Effectively with Legacy Code*）**：在不修改该处代码的前提下能够改变程序行为的位置——在 `codebase-design` 词表中精准定义为 **“模块接口所在的位置（The location at which a module's interface lives）”**。Vibe-coded 代码库本质就是遗留代码，拯救它的第一步就是**先找到要改动的模块，在它周围切出足够的 Seam**。
  2. **Adapter（适配器，源自 Ports & Adapters / 六边形架构）**：坐在某个 Seam 处、负责满足该接口的具体事物（如 `Live Database` 与 `Test Database`，或 `Real Time` 与 `Fake Time`）。它描述的是**角色（填补哪个插槽）**而非体量：一个 Postgres 仓库可以是“小适配器 + 庞大实现”，一个内存 Fake 可以是“大适配器 + 微小实现”。
  3. **最小示例秒懂开缝威力（`daysSince`）**：
     - **无 Seam**：`daysSince(iso: string)` 内部硬调用全局 `Date.now()` → 单测被迫上重武器 `vi.useFakeTimers()`、`vi.setSystemTime(...)`、`vi.useRealTimers()` 篡改全局时钟。
     - **有 Seam**：改成 `daysSince(iso: string, now: Date)`，仅仅多传一个参数就在函数与时钟之间切开了一条 Seam——生产传真实 `new Date()`（Real Time Adapter），测试直接传固定日期对象（Fake Time Adapter），全局假定时器样板代码瞬间清零。
  4. **映射回真实项目（`access.server.ts`）**：`049` 提议把 `getAccess` 拆出 `resolveAccess(db, userId, courseId, currentCountry)`，把全局 `db` 改成显式入参，本质上就是在模块与数据库之间切出一条 Seam，使测试能无缝挂入 `Test Database` Adapter 而不会误删生产库。
- **最容易漏掉的隐形细节 / 金句**：Matt 顺口吐槽了一个有趣的模型现象——大约从 Opus 4.8–5 时代起，前沿 LLM 莫名其妙极度迷恋 “seam” 这个词（让他这个多年 Feathers 死忠粉有点不爽）；同时他也强调**不必对词源搞教条主义**——如果你们团队早有一套严格统一的架构词表可以沿用，但一旦选定就绝不混用，这正是 `codebase-design` 把 8 个词全部配齐闭环的意义。

---

## 🧠 核心脉络与深度拆解

### 1. 从「不可测」诊断出缺失的词汇：Seam（`00:00–01:13`）

- 回到 `049` 留下的核心悬念：为什么最关键的 `access.server.ts` 一行测试都写不出来？因为它直接绑死了三个隐形外部依赖——Session Cookie、`resolveCountry(request)` 与全局 `db`。
- Matt 举起软件工程经典著作 **Michael C. Feathers — *Working Effectively with Legacy Code*（《修改代码的艺术》）**，直截了当点破关联：**所有 Vibe-coded 代码库都是不折不扣的 Legacy Code**。
- **Seam（接缝）的双层含义**：
  - Feathers 原义：你无需编辑该处代码即可改变其行为的切入点；
  - `codebase-design` 统一定义：**模块接口所处的具体位置（Location）**——“把接缝切在哪里”是一个独立的设计决策，与“接缝后面塞什么实现”正交。
  - **为何严禁混用 `boundary`？** 因为 `boundary` 在 DDD 语境下已被 `Bounded Context（限界上下文）` 占满，混用会让 Agent 在架构层次与领域层次之间迷失。

### 2. 在 `access.server.ts` 下方切出 Seam，挂载两个 Adapter（`01:13–02:40`）

```mermaid
flowchart TB
    subgraph NoSeam["无 Seam：直接硬依赖全局数据库（测一次可能毁掉生产库）"]
        L1["Loader"] --> A1["access.server.ts"] --> DB1["Database（硬绑定全局实例）"]
    end

    subgraph WithSeam["切出 Seam：接口位置独立，可无缝切换 Adapter"]
        L2["Loader"] --> A2["access.server.ts<br/>resolveAccess(db, ...)"]
        A2 -. "━━ Seam（接口位置）━━" .-> LiveDB["Live Database<br/>（Adapter：生产角色）"]
        A2 -. "━━ Seam（接口位置）━━" .-> TestDB["Test Database<br/>（Adapter：测试角色）"]
    end
```

- **拯救遗留代码的第一铁律（Feathers）**：遗留代码之所以“不敢动”，是因为它缺乏足够多的 Seam 让你挂上保护性测试。你接手遗留代码要改功能时，第一件事不是猛写业务逻辑，而是**找出待改模块，先在它周围切出 Seam**。
- **Adapter（适配器）的精准语义**：来自 **Ports and Adapters（六边形架构）**，指坐落在 Seam 处满足接口契约的具体实现体（例如 `Live Database` 与 `Test Database`）。
  - 记住 `SKILL.md` 里的绝妙辨析：**谈接缝插槽角色时叫 `Adapter`，谈模块内部代码实体时叫 `Implementation`**——两者描述的是不同维度。

### 3. 4 行代码的降维打击：`daysSince` 无 Seam vs 有 Seam（`02:40–04:02`）

```mermaid
flowchart LR
    DS["daysSince(iso, now)"] -. "━━ Seam（now: Date 参数）━━" .-> RT["Real Time（Adapter）"]
    DS -. "━━ Seam（now: Date 参数）━━" .-> FT["Fake Time（Adapter）"]
```

- `daysSince` 本身是一个**有价值的非浅模块**（负责将 ISO 时间戳换算成距今整天数，并把未来日期截断钳位到 `0`）。
- 但因为它在函数体里悄悄写了 `Date.now()`，导致调用方与“系统全局时钟”死焊在了一起，测试文件被迫引入一整套 `beforeEach` / `afterEach` + `vi.useFakeTimers()` + `vi.setSystemTime(...)` + `vi.useRealTimers()` 的脆弱全局劫持。
- **最小成本开缝**：把 `now: Date` 提升为显式参数！**接缝不一定需要庞大的抽象类、DI 容器或端口文件——在 TypeScript 里，一个普通的函数参数就可以是一条完美的 Seam**。

### 4. `codebase-design` 完整 8 词闭环关系图（`04:02–04:41`）

经过 `047` → `050` 四课铺垫，`codebase-design` 的全部 8 个词汇形成严密闭环：

```mermaid
flowchart LR
    Mod["Module（模块）"] -->|"对外呈现唯一"| Int["Interface（接口）"]
    Int -->|"坐落于"| Seam["Seam（接缝位置）"]
    Adapter["Adapter（适配器）"] -->|"在接缝处满足"| Int
    Mod -->|"内部隐藏"| Impl["Implementation（实现）"]
    Mod -->|"由接口衡量的核心属性"| Depth["Depth（深度）"]
    Depth -->|"赋予调用方与测试"| Lev["Leverage（调用杠杆）"]
    Depth -->|"赋予维护者与 Agent"| Loc["Locality（维护局部性）"]
```

下一课 [051](./051-making-legacy-code-testable-让遗留代码可测试.md) 将把这 8 个词完整投入 `cohort-005-project` 实战，真正把不可测的遗留代码改造为高杠杆可测模块。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中真实代码原文对比：`without-seam` vs `with-seam`

**① 无 Seam 实现 — `src/without-seam/utils.ts`（`02:54`）：**
```ts
/** Whole days between an ISO timestamp and now. Negative values clamp to 0. */
export function daysSince(iso: string): number {
  const elapsed = Date.now() - new Date(iso).getTime();
  return Math.max(0, Math.floor(elapsed / 86_400_000));
}
```

**② 被迫使用全局假定时器的测试 — `src/without-seam/utils.test.ts`（`03:16`）：**
```ts
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { daysSince } from "./utils.js";

describe("daysSince", () => {
  beforeEach(() => {
    vi.useFakeTimers();
    vi.setSystemTime(new Date("2027-02-18T12:00:00Z"));
  });

  afterEach(() => {
    vi.useRealTimers();
  });

  it("clamps a future date to zero", () => {
    expect(daysSince("2027-03-01T00:00:00Z")).toBe(0);
  });

  it("counts whole days", () => {
    expect(daysSince("2027-02-15T11:00:00Z")).toBe(3);
  });
});
```

**③ 切出参数 Seam 后的实现 — `src/with-seam/utils.ts`（`03:38`）：**
```ts
/** Whole days between an ISO timestamp and now. Negative values clamp to 0. */
export function daysSince(iso: string, now: Date): number {
  const elapsed = now.getTime() - new Date(iso).getTime();
  return Math.max(0, Math.floor(elapsed / 86_400_000));
}
```
> 测试无需 `vi.useFakeTimers()` / `afterEach` 清理，只需在测试里 `const now = new Date("2027-02-18T12:00:00Z")` 并直接调用 `daysSince("2027-02-15T11:00:00Z", now)`。

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版 `skills/engineering/codebase-design/SKILL.md` 与进阶参考文档 [DEEPENING.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/DEEPENING.md)：
- **词表逐字一致**：视频 `04:24` 滚动展示的 `SKILL.md` 第 14–29 行与官方仓库当前主干 100% 吻合。
- **官方 `DEEPENING.md` 对“何时切 Seam、放什么 Adapter”的 4 类依赖权威分诊表（本课未展开，实战极宝贵）**：

| 依赖类别 | 典型示例 | 是否需要外部 Port / Adapter | 官方推荐测试与接缝策略 |
| :--- | :--- | :--- | :--- |
| **1. In-process（进程内纯计算）** | 纯计算、内存状态、无 I/O | **不需要 Adapter** | 直接合并加深，穿透新接口直接测 |
| **2. Local-substitutable（本地可替代）** | Postgres（本地 **PGLite** 替身）、内存文件系统 | **接缝留在内部**，不在外部接口暴露 Port | 在测试套件里直接跑本地替身（如 `createTestDb()`），不污染外部签名 |
| **3. Remote but owned（自有远程服务）** | 自家微服务、内部 API | **在 Seam 定义 Port + 双 Adapter** | 深模块掌握业务逻辑，注入传输 Adapter（生产用 HTTP/gRPC/队列，测试用内存 Adapter） |
| **4. True external（不可控第三方）** | Stripe、Twilio 等外部 SaaS | **注入 Port + Mock Adapter** | 深模块接收注入的外部依赖端口，测试传入 Mock Adapter |

- **两条核心 Seam 纪律（`SKILL.md` + `DEEPENING.md`）**：
  1. **One adapter = hypothetical seam; two adapters = real one**：如果一个接缝从头到尾只有 1 个 Adapter（没有生产 + 测试，或两种真实变体），它只是无意义的间接跳转（Indirection），绝不要提前乱切 Seam！
  2. **Internal seams vs External seams**：一个深模块可以有仅供自身内部测试使用的**内部接缝**，但**绝不能只为了方便单测就把内部接缝捅穿暴露到对外公共接口上**；同时测试策略坚持 **Replace, don't layer（替代而非叠加）**——一旦深模块外部接口测试就位，立即删掉旧浅模块的碎片单测。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)（其中 `Seam` 首次在 `034` 课 `/to-spec` 实践出现，本课完成 `codebase-design` 体系下的正式定义与 `Adapter` 配对）。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Seam（接缝）** | 源自 Michael Feathers：无需修改该处代码即可替换其行为的切入点，即**模块接口所处的具体位置**；“接缝放哪里”是独立于内部实现的设计决策。 | `boundary`（与 DDD `Bounded Context` 撞词） |
| **Adapter（适配器）** | 源自 Ports & Adapters：坐落在 Seam 处、满足该接口契约的具体实现（如 `Live Database` vs `Test Database`、`Real Time` vs `Fake Time`）；强调插槽角色而非代码体量。 | 在非接缝语境下替代 `Implementation` |
| **One-Adapter vs. Two-Adapter Seam Rule（双适配器真实接缝原则）** | 官方 `codebase-design` 铁律：只有一个 Adapter 的接缝只是假想接缝（多余间接层），至少存在两个合理 Adapter（常见为生产 + 测试替身）的接缝才是真接缝。 | 预防性提前给每个依赖包一层无用接口 |
| **Internal Seam vs. External Seam（内部接缝 vs 外部接缝）** | 外部接缝位于深模块对外公开的接口处；内部接缝私有于模块实现内部供自身组装或测试，严禁为图测试省事把内部接缝泄露到公开接口。 | 为写单测把内部所有依赖全暴露给调用方 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **切 Seam 可以轻量到只加一个参数**：从全局隐式依赖（`Date.now()`、全局 `db`、环境变量）改成显式入参（`now: Date`、`db`），往往 2 行改动就能把地狱级全局 Mock 测试变成零样板的纯函数测试。
2. **用“两个 Adapter 检验法”防过度抽象**：每次准备新建一个接口/端口时，问自己“现在真有两个 Adapter 吗（例如生产实现 + 测试 Fake）？”答不上来就别切 Seam。
3. **看到测试里满屏 `vi.useFakeTimers()`、`vi.mock()` 或 `monkeypatch`，就是缺少 Seam 的报警灯**：与其和 Mock 框架斗智斗勇，不如回到源码在合理位置切开一条干净的 Seam。

### 可直接复用的操作清单
- [ ] 排查测试套件中依赖 `vi.useFakeTimers()` / `vi.mock("...")` / 模块级打补丁的脆弱测试，检查被测模块是否隐式读取了时钟、随机数、全局 `db` 或环境变量。
- [ ] 优先用**最小参数注入**（或默认值 `now: Date = new Date()`）在核心逻辑与副作用之间切出 Seam，把核心逻辑收进纯函数/深模块，让路由或外层入口只做薄适配器。
- [ ] 参照官方 `DEEPENING.md` 的 4 类依赖分诊表（In-process / Local-substitutable / Remote-owned / True-external），决定每类依赖该用本地替身（如 PGLite）、内存 Adapter 还是 Mock Adapter。

```text
# 让 Agent 帮不可测遗留模块切出最小 Seam 的直接复用 Prompt
Using the `codebase-design` vocabulary (module, interface, implementation, depth, seam, adapter) and `DEEPENING.md` rules:
1. Diagnose why `<target-file>` is currently hard to test (list every implicit dependency: global db, clock, request/cookies, external I/O).
2. Propose the smallest possible seam(s) that follow "two adapters = real seam" (production + test), keeping internal seams private where a local stand-in (like `createTestDb`) works.
3. Show the before/after interface and the exact table-driven behavioral tests we can write across the new seam without module-level mocking.
```

---

## 🔍 批判性思考 & 时效性提醒

- **细节权衡：`daysSince(iso, now)` 要不要给 `now` 设默认值 `now: Date = new Date()`？**
  - 视频为直观展示 Seam，把 `now: Date` 写成了必填参数。在真实工程里要权衡**调用方 Leverage** 与 **显式确定性**：如果全站有 30 处业务调用方都只是想算“距今几天”，强制每处调用都传 `new Date()` 会略微增加接口噪音；此时采用 `daysSince(iso: string, now: Date = new Date())` 既保留了零痛点测试 Seam，又不牺牲业务调用方的简洁度。反之，在涉及计费、审计、幂等重放等强确定性核心域里，故意**不设默认值**强迫调用方显式传时间，反而能防止隐式时间漂移 Bug。
- **反模式警示——切太多细碎的 Seam 反而把深模块切碎成浅模块**：
  初学 Feathers 的工程师最容易矫枉过正，把模块里每一步内部调用都拆出 Port + Adapter + DI 注入，结果对外接口暴涨成 8 个参数，彻底背离了 `047` 的深模块原则。牢记 `DEEPENING.md` 的黄金护栏：**本地可替代依赖（如 Postgres → PGLite）优先让替身跑在内部或测试夹具里，不为单个 Adapter 造假想接缝，测试永远站在外部接口上替代而非叠加旧单测**。
- **跨 Harness 与生态演进提醒**：
  当前 `codebase-design` 配套的 `DESIGN-IT-TWICE.md`（并行多方案对比 Seam 选址）在官方源码中仍显式依赖 Claude Code 的 `Agent` 工具（[issue #564](https://github.com/mattpocock/skills/issues/564)）；在 Codex / Cursor 等其他 Harness 中执行时，若无自动并行子 Agent 能力，可手动开 2–3 个干净会话各自提出 Seam 方案，再交由人类横向对比择优。

---

## 🔗 延伸参考

- 原著参考：Michael C. Feathers — *Working Effectively with Legacy Code* (2004)
- [mattpocock/skills — `skills/engineering/codebase-design/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)
- [mattpocock/skills — `skills/engineering/codebase-design/DEEPENING.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/DEEPENING.md)
- [mattpocock/skills — `docs/engineering/codebase-design.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/codebase-design.md)
- 上一课：[049 - Searching For Shallow Modules Solution（寻找浅模块实战解答）](./049-searching-for-shallow-modules-solution-寻找浅模块实战解答.md)
- 下一课：[051 - Making Legacy Code Testable（让遗留代码可测试）](./051-making-legacy-code-testable-让遗留代码可测试.md)
