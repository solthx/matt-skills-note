# 058 - Making Bad Code (Nearly) Impossible（让坏代码几乎不可能出现）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `058 Making Bad Code (Nearly) Impossible.mp4` |
| **视频时长** | `01:15` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/retro`（Automated checks & Information access 两大环境改进类目） |
| **前置 / 关联课次** | 上一课：[057 implement-spec For Refactors（用 `/implement-spec` 做架构重构）](./057-implement-spec-for-refactors-用implement-spec做架构重构.md) ｜ 下一课：[059 Pruning CODING_STANDARDS.md（精简编码规范文档）](./059-pruning-coding-standards-精简编码规范文档.md) ｜ 回顾：[036 The Three Kinds of Review](./036-the-three-kinds-of-review-三种代码评审层级.md) |
| **一句话结论（TL;DR）** | 模块 5「提升 Agent 反馈闭环质量（Increasing the Quality of the Feedback Loop）」的 75 秒开篇总纲：在补齐软件工厂三道刹车中最底层也是最廉价的一道——**Automated Checks（确定性检查）** 的同时，引入另一半常被忽略的杠杆 **Data Sources（环境数据源）**，让 Agent 在代码抵达评审前就能自主验证并兜住底线。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长仅 `01:15`，是典型的章节开篇导览短片，画面仅包含两张概念总览幻灯片（三道质量刹车架构 + 本模块两大部分路线图），没有任何终端操作、代码演示或真实报错排雷。
- 面向每天都在使用 Claude Code / Codex 的工程师，花 45 秒读完下方「无损精华总结」和两层架构拆解即可 100% 吸收本课全部信息，**无需打开原视频**，直接进入下一课 [059](./059-pruning-coding-standards-精简编码规范文档.md) 与实战课 [060](./060-pruning-coding-standards-solution-精简编码规范文档实战解答.md) / [062](./062-our-first-automated-checks-solution-第一批自动化检查实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:26` | 复习「软件工厂三道刹车」幻灯片，引出此前一直在外围打转的 **Automated Checks** | 与 [036](./036-the-three-kinds-of-review-三种代码评审层级.md) 同一框架，下文已完整还原 |
| `00:27–01:15` | 公布模块 5 两大支柱（**Automated Checks + Data Sources**）与核心论点「提升反馈闭环质量」 | 纯口播路线图，核心金句与结构图已完整收录在下文 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 45 秒读完这一节，即可拿走这 75 秒开篇导览的全部信息量。

- **背景与要解决的问题**：前面几个模块已经把软件工厂三道质量刹车中的 **Human Review（人工评审）** 与 **Automated Review（LLM 评审，即 `/code-review`）** 拆透，但最底层、最能防患于未然的 **Automated Checks（确定性自动化检查）** 此前只是零星触碰（如单测与 `depcruise`）。模块 5 将系统性地把坏代码拦截在进入 Review 之前。
- **核心观点与判断法则**：
  1. **三道软件工厂刹车（Brakes to the Software Factory）**：
     - **Automated Checks**：校验代码质量的确定性检查（Deterministic checks）。
     - **Automated Review**：对产出运行 LLM-as-a-judge 的自动化评审。
     - **Human Review**：由人类工程师最终把关代码。
  2. **高质量反馈闭环（Feedback Loop）的双引擎**：
     - **前半段 — Automated Checks**：用具体、可执行的失败报错，把确定性防线前移到代码触达 Automated Review 之前。
     - **后半段 — Data Sources（环境数据源）**：把运行环境本身的高质量事实交给 Agent，让它能独立验证自己的工作，而不是盲写盲猜。
  3. **核心论点（关于信息供给）**：绝大多数人没有给 Coding Agent 提供足够的信息去验证自己的成果——**你喂给 Agent 的环境信息越充分、质量越高，它交付的结果就越可靠**。
- **最容易漏掉的隐形细节 / 金句**：模块 5 表面上叫“让坏代码几乎不可能出现”，但 Matt 特意给这一整个模块起的内在标题是 **Increasing the Quality of the Agent's Feedback Loop（提升 Agent 反馈闭环的质量）**——也就是说，Automated Checks（告诉它*错在哪*）和 Data Sources（让它看见*真实环境发生了什么*）本质是同一枚硬币的两面：把 Agent 改造成一个**会自检、有护栏、更值得信任的闭环系统**。

---

## 🧠 核心脉络与深度拆解

### 1. 回到软件工厂的三道刹车（`00:00–00:26`）
Matt 先用 [036](./036-the-three-kinds-of-review-三种代码评审层级.md) 建立的经典三层漏斗定位本模块的位置：

```text
Agent 产出代码
   │
   ▼  [第一道刹车 — 本模块重点] Automated Checks
      确定性脚本/工具校验（Linter、Formatter、类型检查、测试、自定义脚本）
      → 零 Token 推理成本，结果 100% 确定，在进入 Review 前就把坏代码拦死
   │
   ▼  [第二道刹车 — 模块 3 已覆盖] Automated Review
      LLM-as-a-judge（如 /code-review），检查主观规范与 Spec 符合度
   │
   ▼  [第三道刹车 — 模块 3 已覆盖] Human Review
      人类按 One-Way Door / Blast Radius 把关，并用 /retro 反向强化前两层
```

- 此前课程一直在 Automated Checks 边缘打转（如用 Vitest 测深模块、用 `dependency-cruiser` 锁边界），而从本课开始，模块 5 将作为一个「工具箱（grab bag）」，集中拆解一整套在代码抵达 Automated Review 之前就大幅拉高产出下限的工程技术。

### 2. 模块 5 的两大支柱：Automated Checks + Data Sources（`00:27–01:15`）
为了让 Agent 的反馈闭环真正“长出牙齿”，模块 5 被清晰拆为上下半场：

| 支柱 | 英文定义（课程原话） | 提升反馈闭环的方式 | 典型形态（后续课次展开） |
| :--- | :--- | :--- | :--- |
| **1. Automated Checks** | *"Deterministic checks that check on the quality of the code."* | 以**具体、可操作（specific, actionable）的报错**在出错瞬间拦停 Agent，消除概率性漏检 | 精简 `CODING_STANDARDS.md` → 迁移为 Prettier / Husky / `lint-staged` / 自定义脚本 / 高速工具链 / ESLint / CI |
| **2. Data Sources** | *"Give your agent information about its own environment, so it can verify its work."* | 为 Agent 接通外部与运行时环境真相，消除“闭眼猜结果”导致的反复试错 | Dev Server 日志持久化（tee）、只读数据库/外部服务查询、浏览器/终端自验证信号等 |

- **为什么这两部分必须合在一起看？**
  - 仅有 **Automated Checks**，Agent 知道静态语法、类型和单测过了，却依然可能对运行时报错、UI 渲染异常或数据库真实状态一无所知；
  - 仅有 **Data Sources**，Agent 能看到现场，却缺乏自动触发的硬护栏，容易在重构中静默引入格式腐化、超大文件或越界依赖；
  - 两者叠加，才能把“不可控的生成模型”约束成**能够自我验证（checks its own work）并留在轨道上（has guardrails to keep it on track）的可信工程节点**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实示例（两张总览幻灯片原文还原）

**Slide 1 — Brakes to the Software Factory (`00:00–00:26`)：**
```text
1. Automated Checks
   Deterministic checks that check on the quality of the code.

2. Automated Review
   LLM-as-a-judge checks, where you run an agent on the output.

3. Human Review
   A human, checking the code.
```

**Slide 2 — Section Roadmap: Increasing the Quality of the Feedback Loop (`00:27–01:15`)：**
```text
1. Automated Checks
   Deterministic checks that check on the quality of the code.

2. Data Sources
   Give your agent information about its own environment, so it can verify its work.
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库最新的 [`skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) 与 [`docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)：
- **与课程框架一一对应**：模块 5 的两大支柱，正是官方最新版 `retro/SKILL.md` 第 3 步七大环境改进类目中**最具工程杠杆的两个类目**：
  - **`Automated checks`**（`SKILL.md` 第 18 行）：明确指出不仅要加 Linting、Typing、Tests、Filesystem linters，更要先检查仓库已有但未接线的检查；**一个完全没有 guardrail（既无 pre-commit 也无 CI）的仓库本身就是一项高优先级缺陷**。
  - **`Information access`**（`SKILL.md` 第 23 行，即本课所称的 **Data Sources**）：原文写道 *"look for opportunities to increase the agent's access to information. Teeing dev server logs, readonly access to third-party services."*——这一类目在 [043](./043-why-retro-为什么需要复盘技能.md) 录制时甚至尚未写入旧版 Skill，而在最新官方仓库中已正式落盘。
- **核心设计一致性**：官方 `docs/engineering/retro.md` 强调改进的目标永远是 **Agent 的环境（environment）而非单次业务代码**——模块 5 全篇正是对如何系统化建设这个“确定性检查 + 高保真数据源”环境的完整拆解。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Data Sources（环境数据源）** | 向 Coding Agent 暴露其运行环境真实信息的通道（如 Dev Server 日志流、只读外部服务/状态查询等），使 Agent 能独立验证改动效果而非凭空猜测（在 `retro/SKILL.md` 中对应 `Information access`）。 | `Documentation`, `Prompt Context`（静态说明文档而非实时环境信号） |
| **Feedback Loop Quality（反馈闭环质量）** | 衡量 Coding Agent 能否快速获得精确、可执行纠偏信号的工程指标，由 **Automated Checks（精准报错）** 与 **Data Sources（高保真环境真相）** 共同决定。 | 单纯堆砌提示词规则 |
| **Brakes to the Software Factory（软件工厂三道刹车）** | 防止高产出 AI 工厂批量制造烂代码的三层递增防线：`Automated Checks`（确定性） → `Automated Review`（LLM 评审） → `Human Review`（人工把关）。 | 单靠人工 Review 兜底 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **质量防线越靠左（越靠近生成瞬间），单次拦错成本越低**：能用 Automated Checks 拦住的问题，绝不要留到 Automated Review 烧 Token 去碰运气，更不要留到 Human Review 消耗人类注意力。
2. **报错本身就是最好的 Prompt**：好的 Automated Checks 不只是“让构建变红”，而是要以具体、可行动的方式失败，直接把 Agent 引向正确修法。
3. **验证能力决定信任上限**：Agent 不可信往往不是因为模型不够聪明，而是你把它蒙住眼睛扔进仓库——没有环境 Data Sources，它只能靠猜。

### 可直接复用的操作清单
- [ ] 给当前主力仓库做一次「三道刹车体检」：列清目前已接线的 Automated Checks（本地钩子 + CI）、Automated Review 规则和 Human Review 关注点，找出空白层。
- [ ] 列出 Agent 在你仓库里最常“闭眼瞎猜”的 2–3 类运行时信息（如后端日志、浏览器控制台报错、本地数据库状态），记作后续建设 **Data Sources** 的优先清单。

---

## 🔍 批判性思考 & 时效性提醒

- **适用边界 / 过度工程化警示**：
  - 对于一次性脚本、黑客松原型或几百行的抛弃型 Demo，搭建全套 Automated Checks + Data Sources 会造成明显的 ROI 倒挂；这套双引擎体系主要面向**会经历数十次乃至数百次 Agent 会话迭代的中长期代码库**。
- **反模式与实战隐患**：
  - **只加“静音检查”不接线**：很多团队仓库里躺着 `.prettierrc`、`eslint.config.js` 或 `vitest`，但既没有 pre-commit 也没有 CI 强制执行，或者命令藏在 Agent 看不见的角落——这类“纸面检查”对 Agent 等于不存在（下一课 `059/060` 会迎面撞上这个真实案例）。
  - **只堆 Data Sources 不控制噪声**：把原始冗长日志整坨塞进上下文同样会把 Agent 推入 `Dumb Zone`；高质量 Data Sources 意味着**按需可查、信噪比高**，而非盲目全量倾倒。
- **时效性与生态演进**：
  - 随着前沿模型单步写代码的速度越来越快，**“确定性护栏 + 实时环境可观测性”的相对价值反而持续上升**——模型再强仍是概率系统，软件工厂能否实现高自治，瓶颈越来越从“生成能力”转移到“验证闭环质量”。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)
- 上一课：[057 - implement-spec For Refactors（用 `/implement-spec` 做架构重构）](./057-implement-spec-for-refactors-用implement-spec做架构重构.md)
- 下一课：[059 - Pruning CODING_STANDARDS.md（精简编码规范文档）](./059-pruning-coding-standards-精简编码规范文档.md)
