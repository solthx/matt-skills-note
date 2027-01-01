# 048 - Searching For Shallow Modules（寻找浅模块练习）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `048 Searching For Shallow Modules.mp4` |
| **视频时长** | `01:47` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/codebase-design`（`.agents/skills/codebase-design/SKILL.md`） |
| **前置 / 关联课次** | 上一课：[047 A Language For Good Codebases（好代码库的通用语言）](./047-a-language-for-good-codebases-好代码库的通用语言.md) ｜ 下一课：[049 Searching For Shallow Modules Solution（寻找浅模块实战解答）](./049-searching-for-shallow-modules-solution-寻找浅模块实战解答.md) |
| **一句话结论（TL;DR）** | 一节 1 分 47 秒的实战热身布置：用 **The Deletion Test（删除测试）** 区分两类浅模块处置路径——毫无隐藏的透传包装（如 `stringify` → `JSON.stringify`）直接**删除内联**，多处重复拼装调用的薄封装（如 `deepGit.pull`）向上**加深合并**；随后只读运行 `/codebase-design` 审计仓库并检验术语体感。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 典型的 **Problem / 作业布置短片**（仅 `01:47`），没有执行 Agent 运行，只在终端输入框里敲了 `/codebase-design ` 就收尾。
- 全片唯一的增量知识点是 **The Deletion Test（删除测试）** 的 4 行代码演示（`src/stringify.ts`），已在下方完整还原；看完本笔记即可直接动手做练习或跳到 [049 实战解答](./049-searching-for-shallow-modules-solution-寻找浅模块实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:12` | 回顾 `Module` 图示与 `codebase-design/SKILL.md` 词表 | 与 `047` 完全重复，直接跳过 |
| `00:12–01:04` | **The Deletion Test**（`src/stringify.ts` 删掉改调 `JSON.stringify`）vs 加深（`src/deep-git.ts`） | 仅 6 行极简代码，看本文档代码块即可 100% 替代 |
| `01:04–01:47` | 布置只读练习 Prompt 与术语检查要点 | 笔记已完整提炼操作步骤与只读红线，可直接跳过 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 45 秒读完这一节，即可拿走全部新概念与练习指令。

- **背景与要解决的问题**：光背诵 `codebase-design` 词表毫无意义，必须立刻用到真实代码库上——那面对一个可疑的浅模块，到底该**删掉它**还是**加深它**？
- **核心观点与判断法则**：
  1. **判别标尺 —— The Deletion Test（删除测试）**：想象把当前模块直接删掉，并把其实现内联回调用方。
     - **如果复杂度凭空消失（甚至变得更简单）**：说明它只是一个毫无隐藏价值的透传包装（Pass-through），**直接删除**。典型例子：`export function stringify(value: unknown) { return JSON.stringify(value); }`——删掉它后调用方直接写 `JSON.stringify({ id: 1 })`，不仅行为等价，维护者还省去了记忆自定义包装层的负担，直接复用 JS 内建常识。
     - **如果复杂度被迫在 N 个调用方之间反复重现**：说明背后隐藏了真实的工作，不能一删了之。
  2. **面对浅模块的二元处置策略**：
     - **路径 A — Delete（删除）**：未通过删除测试的纯透传包装（`stringify` 型），干脆删掉。
     - **路径 B — Deepen（加深）**：当多个调用方反复用同一种繁琐方式拼装调用（`shallowGit` 型），把重复编排全部拉进单一简洁接口后面（`deepGit.pull()`）。
  3. **本次练习的严格边界（只读演练）**：打开 Claude Code 输入 `/codebase-design`，要求 Agent 给出“可用删除测试删掉”或“值得加深”的候选模块，**严禁在本轮改动任何一行代码**——只做审查，并重点观察 Agent 如何使用 `interface`、`implementation`、`leverage`、`locality` 四个词，确认自己真正吃透每条定义。
- **最容易漏掉的隐形细节**：为什么删除 `stringify` 反而“降低”了复杂度？因为内置原语（如 `JSON.stringify`）属于所有人类工程师与所有大模型预训练权重里的**零学习成本公共知识**；多包一层无增益的自定义函数，等于白白凭空增加了一个需要查阅和记忆的新接口。

---

## 🧠 核心脉络与深度拆解

### 1. 用「删除测试」给浅模块做二分诊断（`00:12–01:04`）

```mermaid
flowchart TD
    Start["怀疑某模块是 Shallow Module"] --> Test{"执行 Deletion Test：<br/>想象删掉它并内联回调用方"}
    Test -->|"复杂度消失，甚至更易懂<br/>（纯透传，如 stringify → JSON.stringify）"| Del["路径 A：直接删除（Delete）<br/>消除多余自定义接口，回归内建原语"]
    Test -->|"复杂度在 N 处调用方重复爆开<br/>或调用方反复按固定顺序拼装"| Keep{"当前接口是否过宽 /<br/>逻辑是否散落调用方？"}
    Keep -->|"是（如 shallowGit 三步调用）"| Deepen["路径 B：向上加深（Deepen）<br/>收敛到单一高杠杆接口（如 deepGit.pull）"]
    Keep -->|"否（小而必要的共享常量/契约）"| Leave["保留不动（通过删除测试）<br/>见 049 课 lib/notes.ts 实战例证"]
```

- **删除测试（The Deletion Test）的双重妙用**：
  - 既能抓出“画蛇添足的纯转发包装”（如 `stringify`），也能在下一课 `049` 中防止你误杀“体积虽小但真正在消重的小模块”（如前后端共享的 `MAX_NOTE_LENGTH`）。
  - 它彻底破除了“按代码行数判断深浅”的误区——**关键不是文件长不长，而是删掉它之后，调用方是变轻松了还是变痛苦了**。

### 2. 练习指令与隐藏教学意图（`01:04–01:47`）

Matt 布置的动作极其克制，包含三个明确要求：
1. **调用技能**：显式键入 `/codebase-design`，指示 Agent 扫描仓库并给出 **Delete（按删除测试）** 或 **Deepen（加深）** 候选清单。
2. **只读不改（Read-Only Constraint）**：严禁 Agent 修改代码，防止在还没校准人类判断力之前，让“战术龙卷风”把仓库改花。
3. **双轨检验**：
   - **检代码**：评估 Agent 挑出的候选到底准不准、是不是真痛点（为后续真正重构积累清单）；
   - **检自己**：紧盯 Agent 报告里出现的 `interface`、`implementation`、`leverage`、`locality`，只要读到哪个词心里打鼓，就立刻回到 `047` 或 `SKILL.md` 校准。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中真实代码演示与练习起手指令

**① 未通过删除测试的纯透传浅模块 — `src/stringify.ts`（`00:17` → `00:39`）：**
```ts
// Before：Shallow module: nothing hidden.
export function stringify(value: unknown) {
  return JSON.stringify(value);
}

// After：删除包装后调用方直接内联，认知成本更低
const caller = () => {
  JSON.stringify({ id: 1 });
};
```

**② 应选择加深而非删除的对照 — `src/deep-git.ts`（`01:01`）：**
```ts
import { execSync } from "node:child_process";

const git = (command: string) => execSync(`git ${command}`);

// Deep module: one method, and the order lives in exactly one place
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

**③ 课中布置的口头练习指令（`01:04–01:22`）：**
```text
/codebase-design Give me candidates for either deletion using the deletion test, or deepening. Do not modify any code yet — just present the candidates and explain them using the glossary terms.
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 中的 `skills/engineering/codebase-design/SKILL.md` 与 `skills/engineering/improve-codebase-architecture/SKILL.md`：
- **删除测试原文完全一致**：`codebase-design/SKILL.md` 第 63 行原话为 *"The deletion test. Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep."*
- **官方仓库的后续演进（为什么生产中后来拆出了 `/improve-codebase-architecture`）**：
  - 本课练习用 `/codebase-design` + 手写 Prompt 做全仓扫描，本质上是“教学阶段手动模拟架构巡检”。
  - 在最新版 `mattpocock/skills` 中，官方已将“全仓扫描找浅模块”升级为专门的驱动型技能 **`/improve-codebase-architecture`**（`disable-model-invocation: true`）：它底层自动调用 `codebase-design` 词表，增加 **YAGNI 热点聚焦（先扫 `git log --oneline` 优先查高频变更文件）**、**强制只读输出临时目录 HTML 可视化前后对比报告**、以及 **Strong / Worth exploring / Speculative 推荐强度分级**——专门解决直接对参考型技能 `/codebase-design` 下指令容易缺乏停机边界的问题（详见 `docs/engineering/codebase-design.md` 中的 [issue #449](https://github.com/mattpocock/skills/issues/449)）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **The Deletion Test（删除测试）** | 辨别浅模块是否该删掉的核心试金石：想象删除该模块并内联其实现，若复杂度随之消失则属纯透传应删除；若复杂度散落重现于 N 个调用方则说明它在承重。 | 仅按“代码行数少”判断该删 |
| **Pass-through（纯透传模块）** | 未隐藏任何真实复杂度、仅将入参原样转发给底层原语或单一依赖的浅模块（如 `stringify` 包 `JSON.stringify`），删掉反而降低认知负荷。 | `Thin Adapter`（接缝处确有替换价值的薄适配器） |
| **Deepening（模块加深）** | 将原本分散在多个调用方的重复编排、顺序约束或碎片浅模块，向上收敛合并到单一窄接口背后的重构动作。 | `Big Bang Rewrite` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **面对浅模块永远先问“能不能直接删”，再问“要不要加深”**：最好的代码是不需要维护的代码，先用删除测试清掉零价值包装，再把精力花在真正值得加深的痛点上。
2. **先只读审计、再决定动手**：把“找候选（只读）”与“改代码（写入）”拆开，既保护代码库不被 Agent 乱动，也强迫人类先用设计词表建立判断力。
3. **语言内建原语零认知税**：任何无实质增强的自定义薄封装（`stringify`、`parse`、`isEmpty` 透传），在 AI 时代都在白白增加 Agent 跳转读取文件的工具调用成本。

### 可直接复用的操作清单
- [ ] 打开你正在维护的仓库，执行下方只读审计 Prompt（记住：先划定你最关心的高风险子目录或后端边界，效果会像下一课 `049` 一样锋利得多）。
- [ ] 逐条核对 Agent 返回的候选：对每一条追问“如果删掉它，复杂度是消失了还是爆开到了 N 处调用方？”
- [ ] 核对 Agent 报告里的每一个 `interface` / `implementation` / `leverage` / `locality` 用法，确认无理解盲区后，再进入 [049 实战解答](./049-searching-for-shallow-modules-solution-寻找浅模块实战解答.md) 对照 Matt 的示范。

```text
# 可直接复用的只读浅模块巡检 Prompt（已加入防乱改与范围约束）
/codebase-design Inspect `<path-or-subsystem>` (read-only — do NOT edit any files).
Give me 3–5 concrete candidates of shallow modules that we should either:
1. Delete (using the deletion test), or
2. Deepen (pulling repeated caller orchestration or leaked details behind a smaller interface).
Also note any small modules that *pass* the deletion test so we don't delete them by mistake.
Use the exact glossary terms (module, interface, implementation, depth, leverage, locality).
```

---

## 🔍 批判性思考 & 时效性提醒

- **防踩坑提醒 — 显式加“不要改代码”与“限定范围”**：
  由于 `codebase-design` 本身是无流程参考技能，且很多工程师习惯开着 `auto mode`，若只含糊输入 `/codebase-design find shallow modules`，部分模型可能直接在全仓无头苍蝇般扫描数百个文件甚至直接动手重构。务必像 `049` 一样**框定目标子域（如后端/安全核心区）并明确声明只读**。
- **警惕删除测试的边界例外——真实接缝处的 Thin Adapter**：
  并不是所有只有 3 行代码的转发模块都该删！如果该模块坐落在一个**真实接缝（Seam）**上、承担着“生产实现 vs 测试 Fake 切换”的适配器角色（详见 `050` 课的 `Adapter` 与官方“一个适配器是假想接缝，两个适配器才是真接缝”原则），删掉它会导致调用方与外部 I/O 死耦合——此时复杂度并未消失，而是转移到了测试侧，因此它实际上**通过了删除测试**。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/codebase-design/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)
- [mattpocock/skills — `skills/engineering/improve-codebase-architecture/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md)
- 上一课：[047 - A Language For Good Codebases（好代码库的通用语言）](./047-a-language-for-good-codebases-好代码库的通用语言.md)
- 下一课：[049 - Searching For Shallow Modules Solution（寻找浅模块实战解答）](./049-searching-for-shallow-modules-solution-寻找浅模块实战解答.md)
