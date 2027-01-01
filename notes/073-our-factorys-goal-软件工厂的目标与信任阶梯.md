# 073 - Our Factory's Goal（软件工厂的目标与信任阶梯）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `073 Our Factory's Goal.mp4` |
| **视频时长** | `04:49` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | 全系列概念总纲（衔接模块 3–5 的 Automated Checks / `/code-review` / `/pr` / `/retro` 与模块 6 自主工厂） |
| **前置 / 关联课次** | 上一课：[072 Verifying Frontend Apps Solution](./072-verifying-frontend-apps-solution-前端应用自动化验证实战解答.md) ｜ 下一课：[074 Sandboxing The Factory](./074-sandboxing-the-factory-为工厂构建安全沙箱.md) |
| **一句话结论（TL;DR）** | 模块 6 自主工厂开篇总纲：先用前五章装稳「刹车（Brakes）」，再踩下「油门（Accelerators）」攀登 **Trust Ladder（1–5 → 50+ 并发 Agent）**，把软件交付 5 个检查点（`Explore → Approve → Implement → Review → Merge`）按风险逐步从 `HITL` 迁往 `AFK`——否则无刹车的自动工厂只会沦为“垃圾代码大炮（Slop Cannon）”。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课为纯 Excalidraw 概念讲解与白板架构图（无 IDE、无仓库代码、无 Live Demo），用于从模块 3–5 的“质量防线（Brakes）”正式切换到模块 6 的“高吞吐自主工厂（Accelerators）”。
- 核心信息集中在 **Trust Ladder 曲线** 与 **5 阶段 `HITL → AFK` 演进路线图**，本文档已完整还原所有图示逻辑、边界条件与原文金句，花 60–90 秒读完笔记即可 100% 替代原视频，直接进入后续实战课。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:33` | **Brakes vs. Accelerators** 定义与顺序原则 | 纯概念承上启下，看笔记即可 |
| `00:33–01:44` | **The Trust Ladder** 曲线（源自 Lauren Tan / Pstack）与手动 Prompt 的规模天花板 | 若想直观感受 `1–5` 到 `50+` 并发 Agent 的信任-并发曲线，可快速扫一眼 `00:33–01:39` |
| `01:44–03:59` | **5 阶段软件工厂流水线**（`Explore → Approve → Implement → Review → Merge`）逐站 `HITL → AFK` 演化 | 核心框架已完整文字+图示还原；偏好动效推演可看 `02:45–03:51` |
| `03:59–04:49` | 软件工厂定义、“Slop Cannon” 警示与下节预告 | 纯收束口播，看笔记即可 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60–90 秒读完这一节，即可拿走与直接看原片等价的全部心智模型。

- **背景与要解决的问题**：前五章（模块 1–5）都在搭建确保 AI 代码质量的**刹车系统（Brakes）**；但手动在本地一次盯 1–5 个 Agent 的 Prompt 存在天然人力瓶颈，本课正式定义模块 6 的目标——如何在不牺牲质量的前提下把并发规模推上 `10–50+` 个自主 Agent。
- **核心观点与判断法则**：
  1. **Brakes 必须先于 Accelerators**：
     - **Brakes（刹车）**：*"Things that slow agents down and increase the quality of the outputs."*（Human Review、Automated Checks、Automated Review）。
     - **Accelerators（油门）**：*"Things that speed the agent up, or schedule work autonomously."*
     - 没有可靠刹车就直接踩油门调度自主 Agent，工厂只会变成高速喷射垃圾代码的 **Slop Cannon**。
  2. **The Trust Ladder（信任阶梯，源自 Lauren Tan / Pstack）**：以 **Trust（信任度）** 为纵轴、**同时运行的 Agents 数量**（`1-5` → `6-10` → `10-25` → `26+` → `50+` / `100`）为横轴，呈边际斜率递减的单调递增曲线。信任越强，可安全叠放的并发 Agent 越多，每月吞吐惊人数量的 PR；但并非每个团队都必须冲到 `50+`，最佳落点（*"happy place"*）取决于公司的 Token 预算意愿与交付速率诉求之间的 **Tokens-to-Value Ratio（投入产出比）**。
  3. **手动发 Prompt 撑不住规模化**：当并发量走向 `50+` Agent 时，纯靠人类手动开会话写 Prompt 必然崩盘，必须把软件生命周期里原本由人把守的检查点系统性地改造成自动化触发（`AFK`）。
  4. **5 阶段流水线逐步去人化（`HITL → AFK`）**：
     - **现状基线**：`Explore [HITL]` → `Approve [HITL]` → `Implement [AFK]` → `Review [HITL]` → `Merge [HITL]`（目前大多团队只把 `Implement` 跑成了 `AFK`）。
     - **渐进迁徙顺序**：
       1. `Review → AFK`：由评审 Agent 接管常规把关；人类退出日常纠错，转而用 Review 反馈**反哺改进工厂流程**，并只盯高危 **One-Way Door（单向门）**。
       2. `Explore → AFK`：Agent 自主在仓库内巡检 Bug、核验真伪、编写复现；或自动接手外部 Feature Request，评估合理性并定位受影响文件。
       3. `Approve → AFK`：例如对 Bug 单，只要 `Explore` 产出的复现令人信服，系统自动放行给 Implementer 实施并自动 Review，人类直到最终 `Merge` 信息齐备时才出场。
       4. `Merge → AFK / HITL`：仅对满足 **三条件——Two-Way Door（双向门）+ 小 Blast Radius（爆炸半径）+ 无数据迁移（No Data Migrations）** 的 PR 开启自动合并（`AFK`）；其余高风险变更坚决保留 `HITL`。
- **最容易漏掉的隐形细节 / 金句**：**“把人从流水线检查点移出去” ≠ “把人彻底踢出系统”**——人类只是从*单次 PR 的微操执行层*撤出，上移到**系统与质量治理层（持续加固 Brakes 与调整流程）**；正是因为你确信随时踩得住刹车，才敢放心把油门踩到底。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么现在才踩油门：Brakes vs. Accelerators（`00:00–00:33`）
- 课程前 72 节看似在不断给 Agent “设卡减速”——写 `GLOSSARY.md` 和 ADR、做深模块边界、加 `dependency-cruiser`、跑变异测试、配 `/code-review` 双轴评审、建立 `agent-browser` 端到端验证。
- Matt 在 `00:12` 给出了整门课上下半场的分水岭定义：
  - **Brakes（刹车）**：拖慢 Agent 速度、但显著抬升产出质量的一切机制（Automated Checks、Automated Review、Human Review）。
  - **Accelerators（油门）**：给 Agent 提速，或让工作在无人干预下**自主调度流转**的一切机制。
- **工程顺序铁律**：只有刹车够硬，油门才是生产力；否则提速 10 倍只是把技术债与线上事故的生产速度放大 10 倍。

### 2. The Trust Ladder 与规模化的手动瓶颈（`00:33–01:44`）
- Matt 引用 **Lauren Tan**（**Pstack** 作者）的 **Trust Ladder** 视觉模型来拆解团队扩展 Coding Agent 的演进曲线：

```text
Trust (对 Agent 产出质量的信任度)
  ▲
  │                                       ╭─────────── (50+ / 100 Agents)
  │                             ╭─────────╯
  │                    ╭────────╯
  │            ╭───────╯
  │      ╭─────╯
  │  ╭───╯
  └──┴───────┴───────┴───────┴───────┴───────┴────────▶ Agents (同时运行的并发数)
    1–5    6–10   10–25    26+     50+
```

- **两个关键工程判断**：
  1. **信任是并发的前置变量，而非反向强推**：早期团队只敢同时开 `1–5` 个 Agent；随着测试护栏、模块深度和自动审查不断补齐，信任曲线上升，才自然叠加到 `6–10` → `10–25` → `26+` → `50+`。
  2. **拒绝盲目攀比并发数**：曲线上存在每个团队自己的 **“舒适区（Happy Place）”**——由公司的 Token 预算承受力与业务交付节奏共同决定，真正要优化的是 **Tokens-to-Value Ratio**，而非单纯堆 Agent 数量。
- **人力调度天花板（`01:26–01:44`）**：即便你的刹车足以支撑 50 个 Agent 同时干活，人类工程师也绝不可能靠手动开 50 个终端窗口逐个喂 Prompt 来驾驭它们。要想越过这一瓶颈，必须引入**自动调度机制（Autonomous Scheduling）**。

### 3. 五阶段交付管道的渐进 `AFK` 演进（`01:44–03:59`）

Matt 将软件交付抽象为一条包含 5 个检查点（Checkpoints）的水平流水线：

```mermaid
flowchart LR
    E["1. Explore\n(探索需求 / 复现 Bug)"] --> A["2. Approve\n(拍板立项 / 放行实施)"]
    A --> I["3. Implement\n(编写代码与测试)"]
    I --> R["4. Review\n(规范与 Spec 审查)"]
    R --> M["5. Merge\n(合入主干发布)"]
```

各阶段从当前基线向成熟 Software Factory 演进的 **HITL（Human In The Loop）→ AFK（Away From Keyboard）** 跃迁路径如下：

| 流水线阶段 | 阶段职责 | 现状基线（`02:45`） | 目标工厂态（`03:51`） | 放权给 `AFK` 的前提与边界 |
| :--- | :--- | :---: | :---: | :--- |
| **1. Explore** | 思考做什么：需求 Grilling 或 Bug 调查与复现 | `HITL` | **`AFK`** | Agent 自主巡检代码库发现 Bug、验证真伪并造出复现；接手外部 Feature Request 验证可行性并定位改动文件 |
| **2. Approve** | 决定“做不做”（有时与 Explore 合并或前置） | `HITL` | **`AFK`** | 对明确类型的任务（如附带可靠复现的 Bug 单），满足预设门槛后自动放行进入 Implement，无需人工逐单点头 |
| **3. Implement** | 交由 Coding Agent 实际写代码与跑验证 | **`AFK`** | **`AFK`** | 多数团队目前唯一实现 AFK 的环节（借 TDD、深模块、自动化检查收敛质量） |
| **4. Review** | 自动化审查 + 人类审查 | `HITL` | **`AFK`** | 双轴 Review Agent 承担常规把关与修复；人类不再当“人肉 Linter”，仅把 Review 发现沉淀为工厂规则并拦住单向门 |
| **5. Merge** | 点下 Merge 按钮推向生产 | `HITL` | **`AFK / HITL`** | **条件分流**：同时满足 **Two-Way Door + 小 Blast Radius + 无数据迁移** 才允许 `AFK` 自动合并；其余一律留给 `HITL` |

### 4. 软件工厂的本质定义与“Slop Cannon”红线（`03:59–04:49`）
- **Software Factory 的极简定义（`03:59–04:13`）**：把软件生命周期中原本由人类手工把守的检查点（`Explore / Approve / Implement / Review / Merge`），**系统性地逐个将人类从日常操作回路中解耦出去**。
- **反“Slop Cannon”铁律（`04:13–04:40`）**：
  - 全自动工厂如果拿掉 Brakes，就是一台高速量产劣质代码的 **Slop Cannon**（呼应 [036 - The Three Kinds Of Review](./036-the-three-kinds-of-review-三种代码评审层级.md) 的开篇警告）。
  - 人的角色并没有消失，而是从**流水线工位（Per-PR Gatekeeper）**升级为**工厂总工程师（System & Quality Loop Owner）**——靠 Brakes 托底，才能在地球上最快产出高质量代码。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 本课核心概念架构对照（基线 vs. 目标工厂）

```text
[现状基线 — 仅 Implement 自动化]
Explore [HITL] ──▶ Approve [HITL] ──▶ Implement [AFK] ──▶ Review [HITL] ──▶ Merge [HITL]

[软件工厂目标态 — 人类退守风险分流与系统治理]
Explore [AFK]  ──▶ Approve [AFK]  ──▶ Implement [AFK] ──▶ Review [AFK]  ──▶ Merge [AFK / HITL]
                                                                               │
                                      ┌────────────────────────────────────────┴────────────────────┐
                                      ▼                                                             ▼
                    [AFK 自动合入]                                                        [HITL 人工把关]
                    • Two-Way Door（可低成本回滚）                                        • One-Way Door（不可逆）
                    • Small Blast Radius（影响面极窄）                                    • 大 Blast Radius / 安全隐私
                    • No Data Migrations（无数据结构迁移）                                • 含数据库 Schema/数据迁移
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

虽然本课为纯方法论总纲，但对照 `github.com/mattpocock/skills` 最新仓库中的工程技能文档，可以看到前五章构建的 Skill 体系已经天然为上述 5 阶段 `AFK` 管道预留了标准化交接契约：

- **与课程高度一致的设计**：
  - **`Explore → Approve` 接缝（`docs/engineering/triage.md`）**：`/triage` 的状态机把外部来单分为 `needs-triage` → `needs-info` / `wontfix` / `ready-for-human` / **`ready-for-agent`**，并在移入 `ready-for-agent` 时先做真实复现并附上不包含易过期行号的 **Agent Brief**，恰好对接从人工 Triage 演进为 `Explore [AFK]` + `Approve [AFK]` 的分界线。
  - **`Implement` 与 `Review` 解耦（`docs/engineering/implement.md`）**：官方文档在 FAQ 中明确讨论了“同一 Agent 评审自己刚写的代码存在确认偏误（Self-review bias）”，支持将 `/code-review` 剥离到独立干净上下文中运行——这正是模块 6 后续将 `Implement` 与 `Review` 拆为独立远程工厂作业（见 `079 Splitting Build From Review`）的理论根源。
  - **`Merge [AFK / HITL]` 判定口径（`skills/engineering/pr/SKILL.md`）**：[037](./037-the-pr-skill-PR技能设计与合并风险评估.md) 引入的 **Merge Danger（One-Way / Two-Way Door × Blast Radius）** 并不是为了给 PR 凑字数，而是直接充当本课第 5 阶段“能否 `AFK` 自动合并”的决策表头。
- **官方仓库尚未内置、由模块 6 补齐的部分**：
  - `mattpocock/skills` 仓库本身只提供**单次会话内的 Agent 指令集（Skills）**，不包含跨阶段的事件编排、Webhook/Label 状态机与远程执行容器——这部分调度胶水将在下一课 [074](./074-sandboxing-the-factory-为工厂构建安全沙箱.md) 起由 **GitHub Actions + Sandcastle（`@ai-hero/sandcastle`）** 补齐。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Brakes vs. Accelerators（刹车 vs. 油门）** | 软件工厂的两类互补建设：Brakes 指放慢 Agent 速度以拉升产出质量的机制（Checks / Automated Review / Human Review）；Accelerators 指提速与自主调度工作的机制，必须先建刹车再踩油门。 | 脱离质量护栏盲目追求“全自动” |
| **The Trust Ladder（信任阶梯）** | 源自 Lauren Tan（Pstack）的二维演进模型，刻画团队对 Agent 产出的信任度（Y 轴）与可安全并行运行的 Agent 数量（X 轴：`1-5` 至 `50+`）之间的递增关系。 | 脱离信任基础硬堆并发 Agent |
| **Software Factory（软件工厂）** | 将软件交付 5 个核心检查点（`Explore → Approve → Implement → Review → Merge`）系统性地从 `HITL` 迁移至 `AFK`、仅让人类驻守高风险 Merge 与系统级 Brakes 治理的工程体系。 | `Vibe Coding`, 无护栏批处理脚本 |
| **Slop Cannon（垃圾代码大炮）** | 缺少 Brakes 护栏却强行踩下 Accelerators 的自主工厂反面形态——高并发自动制造大量低质、难以维护且暗藏隐患的 PR。 | `High Velocity Team` |
| **Tokens-to-Value Ratio（Token 价值比）** | 衡量在 Trust Ladder 上选择最佳并发落点（*"happy place"*）的经济指标：在公司 Token 预算意愿与高质量产出增速之间取得最优平衡。 | 单纯比拼月消耗 Token 或 PR 数量 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **刹车决定油门的合法上限**：在考虑把 Agent 接进 CI/Webhook 自主跑单前，先诚实评估仓库的 Automated Checks（类型、单测、依赖边界、变异测试）与 Automated Review 是否足够硬。
2. **自主化不是一蹴而就的开关，而是 5 站逐级放权**：从大家熟悉的 `Implement [AFK]` 出发，按 `Review → Explore → Approve → 低风险 Merge` 的顺序逐站剥离人工机械动作，风险最可控。
3. **Auto-Merge 必须死守三道门禁**：只有同时满足 **Two-Way Door + 小 Blast Radius + 无数据迁移** 的 PR 才有资格进入 `Merge [AFK]`，其余坚决卡在 `HITL`。
4. **不要为了虚荣指标冲 `50+` 并发**：真正优秀的工厂追求的是高 **Tokens-to-Value Ratio**，而不是把账单和人类 Review 队列一起打爆。

### 可直接复用的自检清单（踩油门前的 Brakes 体检）
- [ ] **盘点你的现状位置**：在 `Explore / Approve / Implement / Review / Merge` 五站中标出当前每一站的 `HITL` / `AFK` 状态，确定下一个收益最大且风险最低的迁徙站（通常是独立上下文的 `Review [AFK]` 或只读的 `Explore [AFK]`）。
- [ ] **写死 Auto-Merge 红线清单**：在团队规范或 CI 规则里明确列出**禁止自动合并**的触发条件（如：触及 `migrations/`、修改鉴权/支付模块、修改 `.github/workflows/`、PR `Merge Danger` 标为 `one-way`）。
- [ ] **建立“人类退守系统层”的周节奏**：每当远程 Agent 在 `Implement` 或 `Review` 暴露同类缺陷，不要只在当前 PR 补丁，立刻记入 `/retro` 转化为新的 Brake（确定性检查或 `CODING_STANDARDS.md` 规则）。

---

## 🔍 批判性思考 & 时效性提醒

- **适用边界 / 过度工程化警示**：
  - 对于个人微型项目、一次性原型或每周只有几个 PR 的小团队，停留在 Trust Ladder 的 `1–5` 区间（本地 `HITL` 规划 + 单次 `/implement`）往往就是最高 **Tokens-to-Value Ratio** 的“happy place”。强行搭一套五阶段自动工厂，维护流水线本身的成本可能超过写业务代码。
- **反模式与实战隐患**：
  - **警惕 `Approve [AFK]` 的需求失真风险**：Matt 举的 `Approve [AFK]` 例子刻意选了**有可靠复现的 Bug 单**——因为 Bug 的期望行为通常明确且易证伪。但对于模糊的产品 Feature Request，贸然把 `Approve` 自动化极易让 Agent 沿着错位假设高速烧掉几十万 Token 产出一堆无人要的功能（回看 [035](./035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md) 的分诊原则：高歧义需求仍应坚持人类 `HITL` 拍板）。
  - **“无数据迁移”不等于“零隐性不可逆”**：除显式 DB Migration 外，修改对外 Webhook 契约、发往第三方 API 的不可撤回写操作（如群发邮件/扣款）、或破坏缓存/序列化兼容性的改动同样属于 One-Way Door，在设计 `Merge [AFK]` 过滤器时不能只靠路径匹配 `migrations/`。
- **时效性与生态演进**：
  - 随着前沿模型长程推理与自主验证能力（如 `agent-browser`、CLI 诊断闭环）持续走强，`Implement` 与 `Review` 的自动化可靠度已大幅提升，当前行业真正的瓶颈正从“模型写不写得对”全面转向**“如何隔离并发执行环境（沙箱）”**与**“如何控制自动化权限边界”**——这正是接下来 [074](./074-sandboxing-the-factory-为工厂构建安全沙箱.md) 和 [075](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) 要直接解决的问题。

---

## 🔗 延伸参考

- 上一课：[072 - Verifying Frontend Apps Solution（前端应用自动化验证实战解答）](./072-verifying-frontend-apps-solution-前端应用自动化验证实战解答.md)
- 下一课：[074 - Sandboxing The Factory（为工厂构建安全沙箱）](./074-sandboxing-the-factory-为工厂构建安全沙箱.md)
- 关联前序护栏课：[036 - The Three Kinds Of Review（三种代码评审层级）](./036-the-three-kinds-of-review-三种代码评审层级.md) ｜ [037 - The PR Skill（PR 技能设计与合并风险评估）](./037-the-pr-skill-PR技能设计与合并风险评估.md)
- [mattpocock/skills — `docs/engineering/triage.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/triage.md)
