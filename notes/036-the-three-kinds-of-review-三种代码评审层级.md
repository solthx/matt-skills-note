# 036 - The Three Kinds Of Review（三种代码评审层级）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `036 The Three Kinds Of Review.mp4` |
| **视频时长** | `02:11` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/pr`, `/code-review`, `/retro`（前置提及 `/implement-spec`） |
| **前置 / 关联课次** | 上一课：[035 Grill vs Wayfinder vs Ship First](./035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md) ｜ 下一课：[037 The PR Skill](./037-the-pr-skill-PR技能设计与合并风险评估.md) |
| **一句话结论（TL;DR）** | 模块 3 开篇定调：只给 Software Factory 踩油门而不装刹车，只会造出一门“巨型垃圾代码大炮（Massive Slop Cannon）”；代码质量需要由 **Automated Checks（确定性检查，烧 CPU）→ Automated Review（LLM-as-a-Judge，烧 Token）→ Human Review（人类把关，烧注意力）** 三层刹车协同兜底，本模块先攻后两层并打通“用人类评审反哺自动化评审”的正循环。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节仅 **2 分 11 秒的纯 Excalidraw 白板开篇导览课**，作用是为模块 3（`036–045`）建立“三层评审刹车”的心智框架与后续路线图。
- 全片没有 Live Demo、没有代码展示，也没有 Agent 交互过程；白板上的唯一三层堆叠示意图与所有核心判断均已 100% 无损提炼在下方。
- **直接跳过原视频**，花 60 秒读完本笔记，立刻进入 [037 The PR Skill](./037-the-pr-skill-PR技能设计与合并风险评估.md) 看 Human Review 的落地方案。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:34` | “学开车先学踩刹车”隐喻与 *Massive Slop Cannon* 警示 | 核心观点已在下方精华总结中完整保留 |
| `00:34–01:34` | Excalidraw 展示三层 Review 定义与成本经济学 | 三层架构定义、示例与成本对比已完整还原为结构表与流程图 |
| `01:34–02:11` | 灰掉 Automated Checks，宣布模块 3 路线图与终局目标 | 后续拆解路径（先优化 Human Review → 再反哺 Automated Review）已完整呈现 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走本课 100% 的概念框架与模块 3 导航图。

- **背景与要解决的问题**：前两模块解决了「怎么对齐领域语言」和「怎么跨会话规划大需求」，即将迈向高吞吐的 Software Factory。但如果只顾着提速交付、不建立对应的质量刹车机制，工厂产出的不是高质量软件，而是拖垮维护者的海量垃圾代码，最终导致工程师严重倦怠（Burnout）。
- **核心观点与判断法则**：
  1. **学开车先学踩刹车（Brakes Before Acceleration）**：想让 Software Factory 跑得快，必须先装好可靠的刹车系统；只踩油门加速，只会把工程流水线变成一门 **Massive Slop Cannon（巨型低质代码大炮）**。
  2. **三层评审刹车体系（自底向上叠加，成本模型截然不同）**：
     - **Layer 1 — Automated Checks（自动化确定性检查）**：单元测试、类型检查（Type Checking）、Linter 等确定性脚本；**只消耗 CPU 周期、不消耗 Token**，成本极低，可以“疯狂堆满（go nuts with this）”来锁死 Agent 行为。
     - **Layer 2 — Automated Review（自动化智能评审）**：**LLM-as-a-Judge** 模式，让独立 Agent 审阅另一段代码产出（如之前在 `implement-spec` 里露过面的 `code-review` Skill），仍有极大潜力待压榨。
     - **Layer 3 — Human Review（人类代码评审）**：由人类工程师亲自把关代码，是最稀缺、最昂贵的注意力资源。
  3. **模块 3 的两步演进路线**：本模块暂时把 **Automated Checks** 留到后续 *Feedback Loops*（模块 5）深挖，聚焦 **Human Review + Automated Review**：
     - **第一步（优化 Human Review）**：搞清楚人类究竟该看多少代码、在什么场景下必须深看、什么场景可以少看（对应 `037–039` 的 `/pr` 技能）；
     - **第二步（用 Human Review 喂养 Automated Review）**：把人类每次评审抓出的问题沉淀回自动化评审规则（对应 `040–045` 的 `/code-review` 与 `/retro`），理论上让 Automated Review 干得越来越多、Human Review 负担越来越轻。
- **最容易漏掉的隐形细节**：Matt 把“防倦怠（prevent burnout）”与“提质量”放在同等高度——在 Agent 时代，审查永无止境的 AI Slop PR 正是导致资深工程师迅速精疲力竭的首要元凶，评审体系本质上也是在保护人类的认知续航。

---

## 🧠 核心脉络与深度拆解

### 1. 核心隐喻：没有刹车的 Software Factory = Massive Slop Cannon（`00:00–00:34`）
- 完成了领域对齐（模块 1）与大型规划（模块 2）后，团队很容易陷入“纯加速陷阱”——不断堆并发 Agent、压榨出码速度。
- Matt 用学开车作类比：**任何驾校的第一课都不是教你怎么踩地板油，而是教你怎么把车稳稳刹住。**
- 如果没有刹车，Software Factory 只会以极高效率制造垃圾代码（*"turn your software factory into a massive slop cannon"*）。装上刹车的目的有两个：
  1. 实质性提升合入主干的代码质量；
  2. 避免工程师在无穷无尽的垃圾 diff 中陷入审阅疲劳与职业倦怠。

### 2. 三层评审防线全景拆解（`00:34–01:34`）

```mermaid
flowchart TB
    Code["Agent 产出代码变更 / Diff"] --> L1
    subgraph Brakes["Software Factory 三层质量刹车体系"]
        L1["Layer 1: Automated Checks（确定性检查） - 单元测试 / 类型检查 / Linter - 仅耗 CPU 周期，不耗 Token"]
        L2["Layer 2: Automated Review（LLM-as-a-Judge） - 独立 Review Agent 审阅 Diff - 消耗少量 Token，拦截规范与 Spec 偏差"]
        L3["Layer 3: Human Review（人类评审） - 人类工程师按风险优先级把关 - 消耗最稀缺的人类注意力"]
    end
    L1 --> L2 --> L3
    L3 -.->|"将人工踩坑沉淀为规范与新检查（/retro）"| L2
    L3 -.->|"将高频违规下沉为确定性 Lint/测试"| L1
```

| 评审层级 | 视频原定义（Excalidraw 原文） | 典型载体 | 资源消耗 | 工程策略 |
| :--- | :--- | :--- | :--- | :--- |
| **Automated Checks** | *"Deterministic checks that check on the quality of the code."* | 单元测试、TypeScript 类型检查、ESLint/自定义 Lint、静态分析 | **CPU 周期（0 Token）** | 廉价且稳定，**"go nuts with this"**——能用确定性规则锁死的绝不留给 LLM 或人 |
| **Automated Review** | *"LLM-as-a-judge checks, where you run an agent on the output."* | `/code-review`（双轴并行子 Agent 审查）、PR 自动自检 | **Token（中低成本）** | 绝大多数团队严重低估的一层，用廉价 Token 挡掉大量低级/规范/Spec 缺陷 |
| **Human Review** | *"A human, checking the code."* | 工程师结合 `/pr` 摘要、Evidence 与风险分级做最终裁决 | **人类注意力（极昂贵）** | 只把精力花在真正高风险、不可逆的变更上，并把发现的模式反向沉淀给下两层 |

### 3. 本模块（模块 3）路线图与“评审飞轮”（`01:34–02:11`）
- 在 `01:40`，Matt 刻意将白板上的 **Automated Checks** 调暗（该层将在模块 5 *Feedback Loops* 专门拆解，涵盖自定义 Lint 规则、变异测试与加速检查），只高亮 **Automated Review** 与 **Human Review**。
- 模块 3 的递进逻辑并非孤立优化两层，而是构建一个**单向降载飞轮**：
  1. **先让 Human Review 变快、变聚焦**（`037–039` `/pr`）：不再盲目把每个 PR 从头读到尾，而是根据可逆性与影响面决定“看多少”；
  2. **再把 Human Review 的经验编译进 Automated Review**（`040–045` `/code-review` + `/retro`）：人每抓到一类新毛病，就更新规则让 Review Agent 以后自动抓，持续压缩人类需要介入的面积。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中 Excalidraw 白板原文还原

```text
Automated Checks
  Deterministic checks that check on the
  quality of the code.

Automated Review
  LLM-as-a-judge checks, where you run an
  agent on the output.

Human Review
  A human, checking the code.
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 中与模块 3 对应的官方文档链条（`docs/engineering/code-review.md`、`docs/engineering/pr.md`）：
- **标准交付流水线完全印证本课分层**：官方在多篇文档中给出的全链路为：
  `grill-with-docs → to-spec → to-tickets → implement → code-review → pr → retro`
- **执行顺序上的关键呼应**：在官方链路里，**`code-review`（Automated Review）严格排在 `pr`（准备给 Human Review 看的 PR Body）之前**，而 `retro` 排在最后——当一次会话或人工评审暴露出 `code-review` 漏掉某类错误时，`retro` 负责提议新增 `CODING_STANDARDS.md` 规则或确定性检查，完美对应本课 `01:51–02:01` 提出的“用 Human Review 持续强化 Automated Review”闭环。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Automated Checks（自动化确定性检查）** | 通过单元测试、类型检查、Linter 等确定性工具验证代码质量的第一层刹车；只消耗 CPU 周期、不消耗 Token。 | `Automated Review`（不要与 LLM 评审混为一谈） |
| **Automated Review（自动化智能评审）** | 采用 LLM-as-a-Judge 模式，用独立 Agent 对代码 Diff 做规范与 Spec 合规审查的第二层刹车；消耗 Token，但远比人类注意力便宜。 | `CI Lint`, `Static Analysis` |
| **Human Review（人类评审）** | 由人类工程师亲自审阅代码变更的最终刹车层，核心优化方向是提速、按风险分优先级，并将发现的模式反向沉淀到下两层。 | 逐行通读所有 AI PR |
| **Massive Slop Cannon（巨型低质代码大炮）** | Matt 对“只追求 Agent 产码速度、却缺少质量刹车机制的 Software Factory”的形象警示，后果是代码腐烂与工程师倦怠。 | 高效研发流水线 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **质量分层决定成本结构**：能用 **CPU（Automated Checks）** 拦住的错误绝不花 **Token（Automated Review）**，能用 **Token** 拦住的错误绝不消耗 **人类注意力（Human Review）**。
2. **加速的前提是刹车够硬**：在把多个 Agent 并行放出去疯狂提 PR 之前，必须先建立对应的 Automated Review 与风险分级体系，否则交付越快、审阅崩盘越快。
3. **Human Review 的副产品比本次 Approve 更值钱**：每次人工审查发现一类通用坏味道，都应该思考“它能不能下沉成一条 `CODING_STANDARDS.md` 规则，甚至一条 Lint/测试？”。

### 可直接复用的自检清单（接入团队现有工作流）
- [ ] **盘点你的第一层刹车（Automated Checks）**：当前仓库是否已有能在秒级跑完的 `typecheck` + `lint` + 核心单测？凡是确定性可判定的规范（格式、禁用语法、类型），优先写入这一层。
- [ ] **检查第二层刹车是否缺失（Automated Review）**：Agent 写完代码后，是直接丢给你做 Human Review，还是先过了一遍独立上下文的 LLM Review？如果没有，优先补齐这一层（详见 `040`）。
- [ ] **为第三层刹车建立“反馈下沉”习惯**：每次你在 PR 里手写了超过 2 次相同的 Review 意见，立刻将其转化为 `CODING_STANDARDS.md` 条目或自动化检查脚本。

---

## 🔍 批判性思考 & 时效性提醒

- **三层刹车不是串行官僚主义，而是“成本过滤漏斗”**：
  有些工程师看到“三层 Review”会担心拖慢研发节奏。实际上恰恰相反——前两层跑得越扎实，低风险、可轻松回滚的 PR 就越有可能实现“零阻塞甚至免人工精读”（下一课 `037` 会给出精确的免审前置条件），从而把省下来的全部时间砸在高风险核心变更上。
- **警惕用 Layer 2 替代 Layer 1 的反模式**：
  很多团队懒得写 ESLint 规则或完善 TypeScript 严格模式，试图把“不准用 `any`”“import 排序”“禁止 `console.log`”全写进 LLM Review Prompt。这既浪费 Token 又引入概率性漏检——正如本课强调的，确定性规则永远属于烧 CPU 的 Layer 1，LLM-as-a-Judge 只应处理需要语义理解的判断。

---

## 🔗 延伸参考

- [mattpocock/skills — `docs/engineering/code-review.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md)
- [mattpocock/skills — `docs/engineering/pr.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/pr.md)
- 上一课：[035 - Grill vs Wayfinder vs Ship First（三种模式选型决策）](./035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md)
- 下一课：[037 - The PR Skill（PR 技能设计与合并风险评估）](./037-the-pr-skill-PR技能设计与合并风险评估.md)
