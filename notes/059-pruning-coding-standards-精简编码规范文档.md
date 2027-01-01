# 059 - Pruning CODING_STANDARDS.md（精简编码规范文档）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `059 Pruning CODING_STANDARDS.md.mp4` |
| **视频时长** | `02:16` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/retro`、`writing-for-agents`、`CODING_STANDARDS.md`、`npm run reset seed-bloated-coding-standards` |
| **前置 / 关联课次** | 上一课：[058 Making Bad Code (Nearly) Impossible](./058-making-bad-code-nearly-impossible-让坏代码几乎不可能出现.md) ｜ 下一课：[060 Pruning CODING_STANDARDS.md Solution（实战解答）](./060-pruning-coding-standards-solution-精简编码规范文档实战解答.md) |
| **一句话结论（TL;DR）** | 确立 AI 时代的核心铁律——**凡是能在确定性（Deterministic）与非确定性之间做选择的，几乎永远选确定性**；面对同事日积月累塞成 421 行「沉积物（sediment）」的 `CODING_STANDARDS.md`，瘦身只有两条路——**直接删除**或**转化为 Automated Checks**，并演示如何“反着规则借用” `/retro` 做全量审计而不提前写代码。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长 `02:16`，是一节紧凑的**理念破题 + 练习布置短片**：前 36 秒给出“确定性压倒非确定性”的核心判断法则，中段执行 `npm run reset seed-bloated-coding-standards` 并快速扫了一眼膨胀到 421 行的 `CODING_STANDARDS.md`（lines 383–404），最后 50 秒布置用 `/retro` 审计并瘦身的练习要求。
- 本片并未真正运行 Prompt 或展示审计结果（完整 Live Demo、6 大类拆解、421→111 行瘦身 Diff 与 Secret Gist 技巧全部在下一课 [060](./060-pruning-coding-standards-solution-精简编码规范文档实战解答.md)）。看完本文即可 100% 拿走原理与练习题干，直接进入 [060](./060-pruning-coding-standards-solution-精简编码规范文档实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:36` | AI 时代黄金法则：确定性（Automated Checks）永远优先于非确定性（Automated Review） | 核心论点已在下文无损提炼 |
| `00:36–01:26` | `npm run reset seed-bloated-coding-standards` + 421 行 `CODING_STANDARDS.md` 沉积物抽样 + 上下文负载对比图 | 抽样条目与负载逻辑已完整还原 |
| `01:26–02:16` | 布置练习：借用 `/retro` 审计规范文档（明确不扫历史会话、先不落地实现 Checks） | 完整操作约束与 Prompt 写法已收录在下文与 `060` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走这 2 分钟练习课的全部核心信息量。

- **背景与要解决的问题**：在模块 3 建立 `CODING_STANDARDS.md` 供 `/code-review` 读取后，真实团队里常会出现一种慢性腐化——同事们不断往规范文档里追加各种个人偏好、格式要求、Git 流程规范和泛泛常识，把文件撑爆成 **421 行**的「沉积物（sediment）」，既拖累 `/code-review` 注意力，又把本该由确定性工具兜底的规则交给了概率性的 LLM。
- **核心观点与判断法则**：
  1. **AI 时代的一条黄金法则（One good rule for the AI age）**：只要在**确定性（Deterministic）**与**非确定性（Non-deterministic）**之间有得选，**几乎永远选择确定性**。
  2. **为什么不能靠 Automated Review 兜底机械规则**：`Automated Review`（LLM-as-a-judge）本质是概率性的——它*大概率*会抓出违规，但绝不保证次次抓到；而 `Automated Checks` 每次运行行为完全一致，提供 100% 的可预测性。
  3. **即便 `/code-review` 上下文更宽裕，也要持续给它减负**：课程展示的上下文负载对比图指出，虽然 `/implement` 上下文已经塞满、`/code-review` 相对轻松，但依然应该把能自动化的规则外迁、把废话砍掉，让审查 Agent 把注意力留给真正需要判断力的架构与业务缺陷。
  4. **给 `CODING_STANDARDS.md` 做“大斧瘦身（hatchet job）”的唯二出路**：面对每一条存量规则，只问二选一——**① 直接删掉**（废话、过时、与评审无关、模型默认就会的 No-op），或者 **② 改造成 Automated Check**（交给 Prettier / ESLint / Knip / 测试 / Git Hook）。
- **最容易漏掉的隐形细节 / 金句**：**“刻意逆着 Skill 的默认流程去用它（going against the skill a little bit）”**——`/retro` 本来是用来翻查历史会话日志做复盘的，但你完全可以把 `CODING_STANDARDS.md` 附在上下文里调用 `/retro`，同时在 Prompt 里**显式声明“不要扫描任何历史会话”**，只借用它内置的审核心智与 `writing-for-agents` 规则去嗅探文档里的怪味；而且本步刻意要求**先不实现 Checks，只产出精简后的规范和候选检查清单**，实现审计与落地解耦。

---

## 🧠 核心脉络与深度拆解

### 1. AI 时代黄金法则：确定性压倒一切概率（`00:00–00:36`）
Matt 开门见山把 **Automated Checks** 与 **Automated Review** 拉到同一张天平上做根本性切分：

| 维度 | Automated Checks（确定性检查） | Automated Review（LLM 评审） |
| :--- | :--- | :--- |
| **执行本质** | **Deterministic（确定性）**：相同输入永远给出相同结果 | **Non-deterministic（非确定性）**：基于概率，*大概率*发现问题但会偶发漏网 |
| **核心优势** | 可预测、零幻觉、不消耗 LLM 注意力预算 | 能理解语义、跨文件意图、业务语境与架构权衡 |
| **最适合承载的规则** | 格式、语法、禁用 API、导入边界、类型约束、静态结构不变量 | 真正需要工程判断力的规则（如模块职责边界、反直觉业务约束） |

- **直接推论**：审视团队现有编码规范的第一件事，不是“怎么写得更详细让 AI 听懂”，而是**尽可能把每一条规范从散文形态消灭，转化为确定性自动化检查**。

### 2. 重置仓库体验“同事沉积物”灾难现场（`00:36–01:26`）
为了让练习贴近真实老团队的痛点，Matt 将 `cohort-005-project`（分支 `live-run-through`）重置到特定种子提交 `3699428`（`Grow the coding standards until they are a problem`，丢弃此前 `spec-36-permissions` 上的 32 个提交）：

```bash
npm run reset seed-bloated-coding-standards
# 底层实际执行：
# ai-hero-cli reset --branch=live-run-through \
#   --upstream=https://github.com/ai-hero-dev/cohort-005-project.git \
#   seed-bloated-coding-standards
```

- 重置后的 `CODING_STANDARDS.md` 一夜膨胀到 **421 行**。里面既混着之前辛苦沉淀的真规则（如 *"fail with a thrown response, not a return value"*），又堆满了虚构“同事们”多年沉淀的 **sediment（沉积物）**。
- Matt 在 `01:00` 放出上下文负载对比图：
  - **`/implement`**：上下文槽几乎全满（要探索代码、写实现、调测试、修报错，注意力最贵）；
  - **`/code-review`**：上下文槽大部分空闲（只看 Diff + 规范）；
  - **但“空闲”不是放任规范膨胀的借口**：421 行的杂乱规范会稀释审查 Agent 对真正高危规则（如权限校验、事务、防 N+1）的注意力权重。
- 从抽样展示的 lines `383–404` 就能一眼看出三类典型垃圾：
  1. **本该用工具查的机械规则**：不导出单文件使用的符号（`knip`）、不写编译器能推断的类型（ESLint）、外链加 `rel="noopener noreferrer"`（ESLint）、TODO 必须带人名和日期（ESLint）；
  2. **放错地方的流程规则**：*Rebase, do not merge, before you open a pull request*（Git 合流纪律，跟代码 Diff 毫无关系）；
  3. **泛泛而谈或模型默认已遵守的废话（No-ops）**：*Keep the heading levels in order*、*Do not use a default parameter to hide a required one*、*Do not mock what you own*。

### 3. 练习设计：逆向借用 `/retro` 做无痛“大斧瘦身”（`01:26–02:16`）
Matt 给出本课练习的精确约束，拆成两个关键设计意图：
1. **显式覆盖 Skill 默认行为**：把 `CODING_STANDARDS.md` 附进 Claude Code（`[In CODING_STANDARDS.md] /retro ...`），因为 `/retro` 默认会去读过往会话日志，所以**必须在开场 Prompt 里明确告知它“不要扫描历史会话，只看当前仓库和这份文档”**——只要清晰说明偏离点，就可以借用 `/retro` 内置的规则分诊标准。
2. **明确分离「审计/剪枝」与「落地工具」两阶段**：
   - **本步验收标准**：得到一份大幅缩水的 `CODING_STANDARDS.md` + 一份候选 Automated Checks 创意清单；
   - **明确禁止项**：**本轮先不要动手实现任何 Automated Checks**——先看清清单、做取舍决策，避免 Agent 一口气把不合适的 Linter 全装进仓库。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实示例：膨胀版 `CODING_STANDARDS.md` 抽样（lines 383–404）

```markdown
## Do not export something only one file uses
Keep it private until a second caller appears.

## Keep the heading levels in order

## Rebase, do not merge, before you open a pull request

## Do not write a type that the compiler can infer
`const count: number = items.length` says nothing the compiler did not know.

## Set `rel="noopener noreferrer"` on every external link

## Do not use a default parameter to hide a required one
If the caller must always pass it, make them.

## Do not mock what you own

## No TODO without a name and a date
```

> 仅这短短 22 行就精准集齐了后续 `060` 要清算的三大重灾区：**机械可静态检测项**、**无关 Git 流程规则**、以及**空泛/常识类 No-op**。

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库最新的 [`skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) 与 [`skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)：
- **「Sediment（沉积物）」正是 `writing-for-agents` 的官方核心词**：`writing-for-agents/SKILL.md` 第 80 行（`## Pruning`）直接定义了这一概念——*"Without a pruning discipline the default fate is **sediment**: stale layers that settle because adding feels safe and removing feels risky, until you must core down through them to find what is still live."* 而 `/retro` 第 1 步就会自动加载 `writing-for-agents`，因此用 `/retro` 审计 `CODING_STANDARDS.md` 天然自带全套去沉积物、去重复、去 No-op 的判据。
- **「确定性优先」已硬编码进 `retro/SKILL.md` 第 19 行**：最新源码要求对每条规范违规先做分类——*"a **mechanical** one (a fixed syntactic pattern, a banned API, an import shape, a file-location rule) gets a deterministic check, full stop... Default to building the check over writing the rule. Reserve `CODING_STANDARDS.md` for genuine **judgement calls**."*
- **上下文压力分工一致**：`retro/SKILL.md` 的 `## Reference` → `### Implementation vs Review` 完整保留了本课 `01:00` 图示的原理——实现 Agent 承受最高上下文压力，评审 Agent 压力最低，因此主观规范归 `CODING_STANDARDS.md`（仅在评审读），且官方补充了上限提示：若 `CODING_STANDARDS.md` 超过 **1,000 行**，应改用 **navigation pointers** 指向子文档目录。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Determinism over Non-determinism（确定性优先法则）** | AI 时代的工程分诊第一原则：凡是能通过确定性工具（Linter、类型系统、测试、脚本）稳定校验的约束，绝不交由概率性的 LLM 提示词或代码评审去兜底。 | 靠不断加长 Prompt 规则代替静态检查 |
| **Sediment（规范沉积物）** | 源自 `writing-for-agents`：团队在长期协作中因“新增规则感觉安全、删旧规则感觉有风险”而层层堆积的过时、重复、无关或废话条目，逐渐淹没真正生效的核心规则。 | `Legacy Docs`（未能揭示“只增不减”的心理成因） |
| **No-op Instruction（空操作指令）** | 写入 `CLAUDE.md` / `CODING_STANDARDS.md` 中对当前前沿模型行为不产生实际改变的句子（模型默认已遵守，或过于含糊无法执行），白白消耗上下文注意力预算，测试不通过应整句删除。 | `Best Practice` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **在 AI 时代，凡事优先押注确定性**：LLM-as-a-judge 是宝贵的判断力资源，不是用来数缩进、查分号、抓 `any` 或盯 `console.log` 的廉价正则替代品。
2. **规范文档默认走向腐化，必须定期“挥斧修剪”**：就像 `014` 修剪 `GLOSSARY.md`、`016` 修剪 `docs/adr/` 一样，`CODING_STANDARDS.md` 也必须建立周期性剪枝机制，每条规则只留两条出路——**删掉**，或**变成 Automated Check**。
3. **你可以有意识地“借用 Skill 的一半”**：当某个 Skill 的步骤不完全匹配当前场景、但它的内建参考标准正是你需要的（如 `/retro` + `writing-for-agents`），直接在 Prompt 里显式覆盖其默认步骤即可复用，不必为一次性审计重写新 Skill。

### 可直接复用的操作清单
- [ ] 打开你当前项目的 `CODING_STANDARDS.md` / `CLAUDE.md` / `CONTRIBUTING.md`，统计总行数，看是否存在超过 30% 的格式、语法、Git 流程或常识废话。
- [ ] 按“先审计、后落地”的两段式策略，直接套用下方 Prompt（下一课 `060` 实测有效）：

```text
/retro 请审计当前这份 CODING_STANDARDS.md（或 AGENTS.md），不要扫描任何历史会话，只对照当前仓库真实代码与配置做全量体检。
请把文档里每一条规则归入以下三类之一：
1. 直接删除（过时、自相矛盾、重复、与代码 Diff 无关的流程规则、或模型默认已遵守的 No-op）；
2. 转化为确定性 Automated Check（优先检查仓库里是否已有但未接线的工具，如 Prettier/ESLint/Knip/Vitest/Git Hook，并给出具体规则映射与存量违规数）；
3. 保留在 CODING_STANDARDS.md 中（仅限无法静态化、真正依赖工程判断力的规则）。

本轮先只输出审计清单与推荐的精简方案，不要立刻安装或实现任何新工具。
```

---

## 🔍 批判性思考 & 时效性提醒

- **适用边界 / 过度工程化警示**：
  - 不是每条“技术上可写 AST 规则检查”的规范都值得写自定义 Linter。遵循 `retro/SKILL.md` 的成本视角（*"whichever the repo's language and existing guardrail make cheapest"*）：开箱即用的 Prettier / ESLint / Knip / 10 行 Vitest 测试应该立刻转化；而需要写 300 行复杂自定义 AST 插件才能勉强检测一次的低频规范，留在 `CODING_STANDARDS.md` 交给 `/code-review` 反而更划算。
- **反模式与实战隐患**：
  - **边审计边让 Agent 直接改工具链**：如果不像 Matt 这样显式加上“先不要实现 Checks”，Agent 往往会在同一会话里一口气装一堆插件、改几十个文件，既撑爆上下文，又让你来不及否决不合理的规则（例如 `max-lines` 撞上存量 2,200 行大文件）。
- **时效性与生态演进**：
  - `writing-for-agents` 指出，**No-op 判定是相对模型版本动态变化的（model-relative）**——两年前需要反复嘱咐旧模型“return early / prefer pure functions / never mutate arguments”，到 2026–2027 年的前沿模型（如 Opus 5.5 级别）已经沦为纯粹的噪声。每换一代主力模型，都值得对自己的规范文档重跑一次 Pruning。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- 上一课：[058 - Making Bad Code (Nearly) Impossible（让坏代码几乎不可能出现）](./058-making-bad-code-nearly-impossible-让坏代码几乎不可能出现.md)
- 下一课：[060 - Pruning CODING_STANDARDS.md Solution（精简编码规范文档实战解答）](./060-pruning-coding-standards-solution-精简编码规范文档实战解答.md)
