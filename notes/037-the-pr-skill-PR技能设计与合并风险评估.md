# 037 - The PR Skill（PR 技能设计与合并风险评估）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `037 The PR Skill.mp4` |
| **视频时长** | `06:45` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/pr`（`.agents/skills/pr/SKILL.md`）、灵感来源 `show-me`（Humanlayer）、`npm run reset add-pr-skill` |
| **前置 / 关联课次** | 上一课：[036 The Three Kinds Of Review](./036-the-three-kinds-of-review-三种代码评审层级.md) ｜ 下一课：[038 Running The PR Skill](./038-running-the-pr-skill-运行PR技能练习.md) ｜ [039 Running The PR Skill Solution](./039-running-the-pr-skill-solution-运行PR技能实战解答.md) |
| **一句话结论（TL;DR）** | 优化 Human Review 只有两个抓手：**提速（Speed）**与**定优先级（Priority）**；`pr` Skill 借鉴 Humanlayer 的 `show-me` 视觉表达法与 AWS 的单/双向门模型，用 **`Summary（最小可视化草图）+ Evidence（Before/After 铁证）+ Merge Danger（Door × Blast Radius）`** 三段式模板彻底消灭 AI 废话 PR，并确立“小爆炸半径双向门在自动化防线过硬时可免人工精审”的分级原则。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节 **6 分 45 秒的架构讲解 + `SKILL.md` 源码导读课**，系统拆解 `pr` Skill 的设计动机、三段式模板与 AWS 单/双向门评估体系。
- 全片没有运行 Agent 生成 PR（真实运行与翻车诊断都在 [039](./039-running-the-pr-skill-solution-运行PR技能实战解答.md)），视觉内容全部是两张简洁白板卡片（Speed/Priority、Two-Way/One-Way Door）以及逐行浏览 GitHub 上的 `show-me` 与本地 `.agents/skills/pr/SKILL.md`。
- 本笔记已将 `SKILL.md` 核心模板、六种可视化视图、`Evidence` 评级（S-tier / A-tier）、`Door × Blast Radius` 正交决策矩阵以及 `mattpocock/skills` 官方 FAQ 补全坑点 100% 还原，**可直接跳过原视频**，重点把观看时间留给 [039](./039-running-the-pr-skill-solution-运行PR技能实战解答.md) 的真实 PR 效果展示。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:26` | 优化 Human Review 的双轴：Speed 与 Priority | 概念清晰直白，下方已完整拆解 |
| `00:26–01:45` | 痛点吐槽 + 浏览 Dex Horthy（Humanlayer）的 `show-me` Skill | `show-me` 核心指令与全部视觉表达类型已在下文对照呈现 |
| `01:46–04:07` | `npm run reset add-pr-skill` 并逐段解读 `pr/SKILL.md` 三大板块 | 完整模板与原文规则均已无损还原 |
| `04:07–06:45` | AWS 单/双向门、Blast Radius、项目语境差异与免人工评审条件 | 决策矩阵、典型反例（5 万封邮件、公共库破坏性变更）及 95% 比例已全部提炼 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可掌握 `pr` Skill 的完整设计哲学与 Merge Danger 分级标准。

- **背景与要解决的问题**：Coding Agent 默认写出来的 PR 描述通常是冗长乏味、充斥废话的文字墙（*"full of garbage"*），审阅者一眼就不想点开，导致 Human Review 要么流于形式、要么耗尽心神。
- **核心观点与判断法则**：
  1. **Human Review 的两大发力轴**：
     - **Speed（提速）**：让审阅者在打开具体代码 Diff 之前，就以最快速度看懂改动的**形状与意图（Why）**；
     - **Priority（优先级）**：不同 PR 的风险天差地别，必须把时间从无关痛痒的 PR 上撤出来，集中砸到高危 PR 上。
  2. **`pr` Skill 三段式结构（Model-Invoked，写 PR 正文时自动触发）**：
     - **`## Summary`（主攻 Speed）**：完整移植自 **Dex Horthy（Humanlayer）** 的 **`show-me`** Skill——砍掉寒暄废话，强制选**最小的有效视觉表达**（伪代码、调用树、组件树、浅层文件树、Mermaid 图、结构化 Diff 草图）来呈现变更意图，同时遵守 `GLOSSARY.md` 领域语言。
     - **`## Evidence`（建立信任并倒逼自证）**：强制给出 **Before（失败态）→ After（通过态）** 的客观证据。**S-tier** 为截图（界面改动且环境支持截屏时）；**A-tier** 为执行态证据（精确列出原本失败、现在通过的测试伪代码或控制台输出）。迫使 Agent 先复现问题再证明修好，审阅者无需本地切分支复现。
     - **`## Merge Danger`（主攻 Priority）**：由两个**正交维度**组成——**`Door`**（借鉴 AWS 的 **Two-Way Door 双向门** vs **One-Way Door 单向门**）与 **`Blast Radius`**（一词概括 + 潜在连锁后果）。
  3. **单向门（One-Way Door）五大高频雷区**：**数据丢失**、**产生真实财务成本**、**安全隐患**、**不可撤回的外部动作（如给 50,000 人发邮件）**、**公共库的破坏性变更（Breaking Change）**。
  4. **风险分级高度依赖项目语境，且决定能否跳过 Human Review**：
     - 个人软件或极少用户产品中，约 **95%** 的改动是双向门；医疗、金融等强合规领域单向门占比高得多，但并非 100% 都是单向门，依然需要靠 `Door × Blast Radius` 区分轻重。
     - **免人工评审（"review them on main"）的严格前提**：仅限 **Two-Way Door + 小 Blast Radius**，且 **Automated Checks 与 Automated Review 两层防线必须已经足够扎实**。
- **最容易漏掉的隐形细节**：`show-me` 原版带有 `disable-model-invocation: true`（仅显式触发），而 Matt 改造为 `pr` Skill 时**刻意去掉了这一限制**——因为你希望每当 Agent 准备写 PR 正文时，它都会自动套用这套模板，而不是靠人每次手动敲 `/pr`。

---

## 🧠 核心脉络与深度拆解

### 1. 拆解 Human Review 的双轴瓶颈（`00:00–00:26`）
面对 Agent 产出的大量 PR，Matt 将 Human Review 的改进空间收束为两条正交坐标轴：
- **Speed（提速）**：缩短“人类理解一个 PR 到底干了什么、为什么这么改”的认知延迟。
- **Priority（优先级）**：打破“所有 PR 一视同仁逐行细读”的思维惯性——**减少花在琐碎 PR 上的时间，把省下的精力加倍投向高危 PR**。

### 2. 为什么默认 AI PR 很烂 & 引入 `show-me` 视觉表达（`00:26–01:45`）
- **现状痛点**：哪怕前沿模型写代码已经很强，它们默认生成的 PR Description 依然糟糕透顶——长篇大论复述“我修改了 X 文件、添加了 Y 函数”，毫无结构层次，读完还是不知道架构意图。
- **灵感来源**：**Dex Horthy（Humanlayer）** 开源的 [`show-me`](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md) Skill（128 行，核心思想：*"Skip the preamble and keep prose brief. Pick the smallest view that makes the key point clear."*）。
- **视觉先行的价值**：用伪代码算法、调用树（Call Tree）、组件树（Component Tree）、浅层文件树、Mermaid 时序图或带 `+`/`-` 的结构化 Diff 草图，让审阅者在点开 `Files changed` 逐行核对之前，先把全局“心智骨架（Why & Shape）”装进脑子。

### 3. 解剖 `.agents/skills/pr/SKILL.md` 三段式架构（`01:46–04:07`）
通过 `npm run reset add-pr-skill` 注入课程仓库后，`.agents/skills/pr/SKILL.md` 将 PR 正文严格锁定为三个按顺序排列的模块：

1. **`## Summary`（对应 Speed）**：
   - 直接复用 `show-me` 的六种视觉语法与节制原则（*"You may use one of these, you may use several, it is unlikely you will use all of them. Use your judgement and don't overwhelm the user."*）。
   - 开头要求跳过一切寒暄并**使用 `GLOSSARY.md` 的项目领域语言**（下一课 `039` 会看到这一句直接让 Agent 自动用 `Student` 而非 `learner`，甚至反查出隐私违规！）。
2. **`## Evidence`（Before / After 举证梯队）**：
   - **S-tier（顶级）**：真实 UI **截图（Screenshots）**——前提是改动涉及视觉且当前环境具备截屏能力。
   - **A-tier（一级）**：**执行态证据（Execution-based evidence）**——测试结果、控制台输出，特别是用精炼伪代码写出**之前失败、现在通过的那条精确测试**。
   - **工程心机**：强制写 **Before**（失败态）与 **After**（通过态），给 Agent 设了一道极好的自证门槛——修 Bug 时必须证明 Bug 确实存在过，加功能时必须证明确实跑通了，让审阅者不必把分支拉到本地从头搭建验证环境。
3. **`## Merge Danger`（对应 Priority）**：
   - 把“这 PR 合进去安不安全”从审阅者的模糊直觉，变成 Agent **白纸黑字亮出的显性主张（Stated Claim）**，供人类针对性质疑与分级。

### 4. Merge Danger 评估模型：`Door × Blast Radius`（`04:07–06:28`）

Matt 明确指出 **One-Way / Two-Way Door** 源自 **AWS**，并强调 **Door（可逆性）** 与 **Blast Radius（爆炸半径）** 是两个**相互正交**的维度：

```mermaid
flowchart TD
    PR["收到待审 PR"] --> D{"Door 类型（可逆性）"}
    D -->|"Two-Way Door（易低成本回滚）"| BR1{"Blast Radius（爆炸半径）"}
    D -->|"One-Way Door（数据/成本/安全/外部动作/破坏性变更）"| BR2{"Blast Radius（爆炸半径）"}
    BR1 -->|"小爆炸半径"| Q1["最低优先级：自动化防线过硬时可免人工精审（Review on main）"]
    BR1 -->|"大爆炸半径"| Q2["中等优先级：虽可一键回滚，但事故面大，需快扫核心路径"]
    BR2 -->|"局部影响"| Q3["高优先级：不可逆变更，须重点核对数据与权限边界"]
    BR2 -->|"大爆炸半径"| Q4["最高优先级：逐行精审 + 严查数据/安全/发信/兼容预案"]
```

| 评估维度 | 典型判定标准 | 课程列举的具体例子 |
| :--- | :--- | :--- |
| **Two-Way Door（双向门）** | 合入后若出问题，可以低成本一键 Revert / 走回头路 | 个人软件约 **95%** 的日常改动、无持久化副作用的内部 UI/逻辑调整 |
| **One-Way Door（单向门）** | 一旦合入上线就极难甚至无法撤回，会触发永久性或高成本后果 | ① **数据丢失**（破坏性迁移/删除）② **产生真金白银成本** ③ **安全/隐私暴露** ④ **对外触发动作（如向 50,000 人发送邮件）** ⑤ **公共库的 Breaking Change** |
| **Blast Radius（爆炸半径）** | 如果代码有 Bug，会波及多大范围、产生什么连锁反应 | 布局偏移（Layout Shift）、下游消费者崩溃、移动端响应式错乱、用户隐私泄露等 |

- **项目语境校准**：没有放之四海而皆准的比例——独立开发者/小用户量项目 95% 都是双向门，可以高速推进；医疗、金融等强监管高安全行业单向门极多，但**即便在金融/医疗项目里也不是所有 PR 都是单向门**，依然值得用 `Door × Blast Radius` 做分流。
- **跳过 Human Review 的安全护栏（`06:14–06:28`）**：对于 `Two-Way Door + 小 Blast Radius`，团队可以大胆选择直接合并并在 `main` 上观察（*"review them on main"*）——**但绝对前提是 Layer 1（Automated Checks）与 Layer 2（Automated Review）已经搭建牢靠**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. `.agents/skills/pr/SKILL.md` 核心模板与规则（课中与最新仓库完整对照）

```yaml
---
name: pr
description: "Use when writing a PR body."
metadata:
  credits:
    skill: show-me
    author: Dex Horthy
    organisation: Humanlayer
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---
```

```markdown
## Summary

<diagram, diff-sketch, or tree>

## Evidence

- **Before:** <screenshot/output/failing test run>
  **After:** <screenshot/output/passing test run>

## Merge Danger

**Door:** <one-way or two-way>

<optional: description>

**Blast Radius:** <one-word description>

<optional: potential ramifications of merge>
```

**`Summary` 提供的 6 种最小可视化原语（摘自 `SKILL.md`）**：
1. **逻辑/算法** → 极简伪代码（`on(save) ...`）
2. **运行时控制流** → 调用树（`submitForm → createSession → ...`）
3. **UI 结构** → 组件树（标注关键 State 与模块边界）
4. **文件职责/大重构** → 浅层文件树（`src/commands/ # ...`）
5. **交互/时序/数据流** → Mermaid 图（`sequenceDiagram` 等）
6. **在既有结构上的增删改** → 对应形状的 `diff` 草图（组件 diff / 文件布局 diff / 调用栈 diff / 状态流 diff）

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/pr/SKILL.md`（171 行）与 `docs/engineering/pr.md`：
- **核心 `SKILL.md` 高度稳定**：最新仓库中的 `SKILL.md` 与本课展示版本逐行一致，末尾 `### Merge Danger` 还补充了 Blast Radius 的具体启发示例（`layout shift, breakages for consumers, mobile responsiveness, etc.`）。
- **官方 `docs/engineering/pr.md` 补充了 5 条极高价值的实战避坑指南**：
  1. **绝不能盲信 Agent 自己填的 Door 结论**：写代码的 Agent 在给自己的作业打分，因此**当它宣称 `two-way, small blast radius` 时最应该起疑心**！纯看代码 Diff 往往会隐藏不可逆性（例如 *"rolling back a commit won't unsend a batch of emails"*，或者带 Feature Flag 的上线一旦**第一条新格式数据落库**就立刻退化为单向门）。**解法**：写 PR 时把 Ticket/Spec 一并喂给 Agent，并在仓库文档中显式列出本团队**一律视为 One-Way Door 的硬清单**（Schema 迁移、发外链消息、删除数据等）。
  2. **它只是格式规范，不是 Git 工作流**：`pr` 不会帮你推分支、开 PR、自动同步后续二次修改，也不会分拣 Review 评论（`implement` 默认只提交到当前分支，只有 `implement-spec` 会在需要时开 Draft PR；改完代码后若 PR 变化大，需显式让 Agent 重写 PR 正文）。
  3. **与既有 `.github/pull_request_template.md` 冲突**：`pr` 默认**不会读取**仓库原生的 PR 模板；若团队已有模板，必须在仓库的 Agent 文档里约定合并方式（例如先填公司模板，再在下方附带 `Summary` / `Evidence` / `Merge Danger`）。
  4. **终端不渲染 Mermaid**：在 CLI 里预览时 Mermaid 只是纯文本代码，而调用树、文件树和结构化 `diff` 草图在终端与 GitHub 上阅读体验完全一致。
  5. **标准顺序是先 `/code-review` 再 `pr`**：官方文档明确标出 `to-spec → to-tickets → implement → code-review → pr → retro`——PR 正文应该描述一份**已经过自动化评审**的 Diff（下一课 `039` 正是反面验证了跳过 `code-review` 直接发 PR 会立刻露馅）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **One-Way Door / Two-Way Door（单向门 / 双向门）** | 源自 AWS 的变更可逆性分类：双向门指可低成本回滚的变更；单向门指涉及数据丢失、成本、安全、不可撤回外部动作或公有破坏性变更的难逆转操作。 | 笼统的“高危/低危” |
| **Blast Radius（爆炸半径）** | 与 Door 类型正交的风险维度，衡量“一旦该变更出错，会波及多大用户面/系统范围及引发何种连锁后果”。 | `Door Type`（可逆性 ≠ 影响面） |
| **Diff-Sketch（结构化差异草图）** | 借鉴 `show-me` 的低噪声可视化视图：用极简 `+`/`-` 组件树、文件树、调用栈或 Schema 摘要呈现改动骨架，而非贴原始代码 Diff。 | 冗长文字摘要 / 贴原始 `git diff` |
| **S-tier / A-tier Evidence（分级举证）** | `pr` Skill 对 `Evidence` 板块的质量分级：S-tier 为视觉改动的 Before/After 截图；A-tier 为失败→通过的执行态测试伪代码或控制台输出（纯文字声称“测试全绿”不算合格证据）。 | `"Tests pass"` 口头声明 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **PR 描述的核心指标不是“写了多少字”，而是“审阅者几秒看懂意图与风险”**：用最小可视化草图取代 AI 废话段落，让审阅者在开 Diff 前就掌握全貌。
2. **把“是否安全合并”显性化为可证伪的主张**：哪怕 Agent 偶尔误判 `Door` 或 `Blast Radius`，把它白纸黑字写出来也迫使审阅者主动审视可逆性与爆炸半径，远胜于凭感觉点 Approve。
3. **“测试全绿”不是 Evidence，Before → After 才是**：要求 Agent 交出改动前失败/缺失与改动后通过的对比，能瞬间戳穿偷懒未补测试的伪完成状态。
4. **免人工评审是挣来的特权，不是默认开关**：只有在自动化检查与自动化评审过硬的前提下，才能对“小爆炸半径双向门”放行免精审。

### 可直接复用的操作清单
- [ ] 将 `mattpocock/skills` 的 `skills/engineering/pr/SKILL.md` 安装到自己项目的 `.agents/skills/pr/`，保持 model-invoked（不加 `disable-model-invocation: true`）。
- [ ] 在团队的 `AGENTS.md`（或仓库 Agent 文档）补充两条本地规则，补齐官方 Skill 的盲区：
  ```markdown
  ## PR Conventions
  - Always treat the following as **One-Way Doors** in `Merge Danger`: database migrations (including additive ones once user data is written), outbound emails/webhooks/notifications, public API/SDK contract changes, auth/permission changes, and billing/payment logic.
  - If `.github/pull_request_template.md` exists, fill its required checkboxes first, then append `## Summary`, `## Evidence`, and `## Merge Danger` per the `pr` skill.
  ```
- [ ] 在每次审阅 AI 生成的 PR 时，养成固定扫描动线：**先看 `Merge Danger` 定投入时间 → 再看 `Summary` 视觉草图建心智 → 再查 `Evidence` 抓测试缺口 → 最后决定精读还是快扫 Diff**。

---

## 🔍 批判性思考 & 时效性提醒

- **“小爆炸半径双向门免人工评审”的团队落地边界**：
  Matt 在视频结尾提出“双向门 + 小爆炸半径可直接在 `main` 上观察”，这在个人项目、内部工具或高成熟度 CD（含金丝雀发布、实时告警与一键回滚）团队中威力巨大；但如果团队**尚无一键回滚机制、监控告警滞后，或受 SOC2 / ISO27001 / 金融合规“强制双人审批（Four-Eyes Principle）”约束**，切勿直接免审——更务实的落地方式是用 `Two-Way + Small` 触发**“1 分钟快扫模式”**，把节省的 80% 精力转移到 `One-Way` PR 上。
- **单向门的“时间延迟陷阱”**：
  很多人误以为只有 `DROP TABLE` 才算单向门。正如官方文档提醒（以及 `039` 实战马上要演示的），哪怕是一次**纯新增表（Additive Migration）**或**带开关灰度（Feature Flag）**，只要上线后**第一条真实用户数据写入新结构**，它就在那一刻变成了单向门——因为回滚意味着丢弃用户刚产生的数据或留下脏表。评估 Door 时必须把“上线后数据落盘”纳入考量。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/pr/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md)
- [mattpocock/skills — `docs/engineering/pr.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/pr.md)
- [Humanlayer — `show-me/SKILL.md`（Dex Horthy 原版灵感来源）](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md)
- 上一课：[036 - The Three Kinds Of Review（三种代码评审层级）](./036-the-three-kinds-of-review-三种代码评审层级.md)
- 下一课：[038 - Running The PR Skill（运行 PR 技能练习）](./038-running-the-pr-skill-运行PR技能练习.md)
