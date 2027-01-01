# 033 - Spec → Implement（从 Spec 到实现）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `033 Spec → Implement.mp4` |
| **视频时长** | `00:52` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/clear`, `/to-spec`, `/to-tickets`, `/implement-spec` |
| **前置 / 关联课次** | 上一课：[032 Finish The Map Solution](./032-finish-the-map-solution-完成Wayfinder地图实战解答.md) ｜ 下一课：[034 Spec → Implement Solution](./034-spec-to-implement-solution-从Spec到实现实战解答.md) |
| **一句话结论（TL;DR）** | 一节 52 秒的收尾练习布置短片：展示如何以「`/clear` → `/to-spec #12` → `/to-tickets` → `/clear` → `/implement-spec`」三步，把已 10/10 结案的 Wayfinder 地图交接给自主实现流水线，并点明“一次就做对”背后的核心杠杆——由地图、Spec 与工单构成的**互链上下文图谱**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是典型的 **Exercise Brief（练习布置）** 极短片，全长仅 `00:52`。画面只展示已 10/10 结案的 GitHub Issue `#12`（*Wayfinder: In-app notifications for Cadence*）以及在 Claude Code 中依次敲出 `/to-spec`、`/to-tickets`、`/implement-spec` 的操作意图，**没有任何真实执行日志、代码生成或人机纠偏**。
- 对高频使用 Coding Agent 的工程师而言，本课有价值的仅两件事：① 明确 Wayfinder 结案后**标准的三段交接链路及 `/clear` 的精确落点**；② 点出为什么在充分前置规划后可以期待 `/implement-spec` 一次性交付可 QA 的 PR（互链上下文图谱）。
- **直接跳过原视频**，1 分钟读完本笔记后，立即进入下一课 [034 Spec → Implement Solution](./034-spec-to-implement-solution-从Spec到实现实战解答.md) 看长达 11 分半的完整 2 小时无人值守实现复盘。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:05` | 展示已完成 `10 / 10` 子工单的 Wayfinder Map `#12`（Destination 与 Notes） | 屏幕上全部文字内容已在下方完整还原 |
| `00:05–00:16` | 切到 Claude Code 终端，布置先 `/clear` 再跑 `/to-spec`（传入 `#12`）与 `/to-tickets` | 仅口头布置步骤，无运行结果；实操见 `034` |
| `00:16–00:52` | 布置再次 `/clear` 后运行 `/implement-spec`，解释互链上下文为何能让实现“一次跑通” | 核心逻辑已无损提炼在下方精华总结中 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——本课本身仅 `00:52`，读完本节即 100% 等价于看完原片。

- **背景与要解决的问题**：在 `ai-hero-dev/cohort-005-project` 仓库中，Cadence 站内通知系统的 Wayfinder 地图（GitHub Issue `#12`）已经完成全部 `10 / 10` 张决策子票。现在要离开“规划/排雷阶段”，正式进入“规范化 → 切切片 → 无人值守施工”的交付流水线。
- **核心观点与判断法则**：
  1. **标准三步交接链路与两次 `/clear` 边界**：
     - **Step 1**：`/clear` 清空上下文，运行 `/to-spec` 并传入 Wayfinder Map `#12`，把分散在 10 张决策票里的结论压平为一份完整 Spec（PRD Issue）。
     - **Step 2**：**留在同一上下文窗口**，紧接运行 `/to-tickets`，将 Spec 拆成带阻塞依赖边的纵向实现工单（Tracer Bullet Tickets）。
     - **Step 3**：**再次 `/clear`**，运行 `/implement-spec`，让编排 Agent 自主实现所有工单并提 PR，交还人类进入 QA 验收。
  2. **Wayfinder 地图的终点不是代码，而是可移交的 Spec**：`#12` 的 Destination 锁死了生产级站内通知的核心边界——仅用一家托管第三方厂商（绝不自建）、含四类角色（`Student`、`Instructor`、`Platform Admin`、`Team Admin`）通知目录、支持 DevUI 切换器的真实签名用户 Token、自带 Headless Feed API（UI 自己写），且 v1 虽只做 `Notification Feed`（无邮件、无 Web Push），但偏好模型按 `category × channel` 预留邮件扩展位。
  3. **“一次就能跑通（just work first time）”的真正底气**：不是盲信模型推理能力，而是实现 Agent 启动时拿到了一张**三层互链的高密度上下文图谱**——`Wayfinder Map #12`（及 10 张决策票 + 原型分支）← 互链 → `Spec` ← 互链 → `Implementation Tickets`。每个子 Agent 都能顺着指针直达一手决策与原型代码。
- **最容易漏掉的隐形细节**：注意两次 `/clear` 的位置——**`/to-spec` 与 `/to-tickets` 之间刻意不 `/clear`**，确保切票时无需重新从 Issue Tracker 拉取可能被截断的超长 Spec；而进入 `/implement-spec` 之前**必须 `/clear`**，让编排器以干净窗口读取任务图并给每个实现子 Agent 分配轻量 Context Pointers。

---

## 🧠 核心脉络与深度拆解

### 1. 验收起点：一张 10/10 结案的 Wayfinder 地图交付了什么（`00:00–00:05`）
进入施工前，画面先亮出了 Wayfinder Map `#12`（`Open`，`10 / 10` sub-issues completed）的完整收敛状态。它为下游 `/to-spec` 锚定了 7 条硬约束：
- **明确终点（Destination）**：产出一份生产级 Cadence 通知系统的 Spec，涵盖托管第三方厂商选型、全平台四类角色的通知目录、用户偏好模型以及 `Notification Feed` 的外观与交互；**v1 仅交付站内 Notification Feed，不包含邮件与 Web Push**。
- **领域词汇锁死**：延续 `GLOSSARY.md`，引入 `Notification` 与 `Notification Feed`，接收者严格限定为 `Student`、`Instructor`、`Platform Admin`、`Team Admin`。
- **生产级安全 + 本地开发体验兼容**：面向第三方厂商必须使用真实的用户级鉴权（如签名 User Token），同时必须无缝兼容本地开发态的 DevUI 角色切换器。
- **托管厂商硬边界**：只选托管 SaaS（绝不自托管）；开发环境必须有免费额度；由于前端 UI 自研，厂商的现成 React 组件无所谓，但 **Headless Feed API** 是刚需；**不做多家横向对比（No bake-off）**，选定一家靠谱厂商直接做原型验证。
- **前瞻性架构预留**：Cadence 没有原生移动端 App，因此所谓“Push”仅指浏览器 Web Push；同时 v1 绝不能把后续接入邮件的路堵死——偏好设置按 `category × channel` 二维建模，v1 仅启用 `in_app_feed`。

### 2. 三段交接链路与上下文卫生（`00:05–00:27`）
Matt 在 Claude Code（`v2.1.294` · `Opus 5.5` · `auto mode on`）中清晰划出从规划到落地的切换动作：
```text
Wayfinder Map (#12, 10/10 决策票结案)
  │
  ▼  [/clear] — 甩掉上一轮收尾会话的杂讯
/to-spec #12     ──▶  拉取 #12 及全部决策子票，先确认 Seam，再输出单一 Spec Issue
  │
  ▼  (不 /clear，保持同一窗口！)
/to-tickets      ──▶  基于完整 Spec 拆出带阻塞边的纵向切片（Tracer Bullets）
  │
  ▼  [/clear] — 甩掉写 Spec/切票的对话历史，腾出干净编排窗口
/implement-spec  ──▶  读取 Spec + 任务图，自主并行实现并开 PR 等待人工 QA
```
这一节奏背后藏着两条关键的 **Context Hygiene（上下文卫生）** 法则：
- **`/to-spec` → `/to-tickets` 保持同窗口**：刚生成的 Spec 完整留在当前上下文中，`/to-tickets` 切票时零信息损失，也能规避 GitHub CLI / API 回拉超长 Issue 时被截断的问题。
- **`/to-tickets` → `/implement-spec` 强制 `/clear`**：进入编排施工后，Spec 与所有工单已经持久化到 Issue Tracker，旧会话里的讨论过程全部变成噪音；清空窗口让编排器只靠轻量指针驱动子 Agent。

### 3. 为什么这套架构敢赌“一次就做对”（`00:27–00:52`）
Matt 指出，跑完 `/implement-spec` 后，预期拿到的是一个可直接拉下来做 QA 的可用 PR，甚至“大概率第一次就能跑通（just work first time）”。底气来自**结构化的三层上下文图谱**：
1. **底层决策与原型证据**：Wayfinder Map `#12` 及其 10 张已结案的决策票（含厂商技术调研、Knock 尖峰原型 `prototype/knock`、以及浏览器标签页中可见的 UI 变体 `variant=A2`）；
2. **中层压平蓝图**：`/to-spec` 生成的单一 Spec（回链到 Wayfinder Map `#12` 及原型分支）；
3. **顶层可执行切片**：`/to-tickets` 生成的纵向工单（每张票回链到父 Spec、相关 Wayfinder 决策与原型）。

与其把 3 万字需求塞进一条巨型 Prompt，不如让每个子 Agent 带着**精确指针**按需追溯事实源——这正是 *Software Factories* 把模糊想法转化为高确定性代码的底层飞轮。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中演示环境与三步交接指令

```text
# 演示环境
# - Harness: Claude Code v2.1.294 (Opus 5.5 · Claude Max, auto mode on)
# - Repo:    ~/repos/ai/cohort-005-project (ai-hero-dev/cohort-005-project)
# - Browser: Dashboard — Cadence | .env.example | localhost:5199/prototype/knock | ?variant=A2

# Step 1: 压平 Wayfinder 地图为单一 Spec
/clear
/to-spec #12

# Step 2: 在同一会话中拆解为带阻塞边的实现工单
/to-tickets

# Step 3: 清空窗口，交由自主编排器按任务图并行施工
/clear
/implement-spec <spec-issue-number>
```

**Wayfinder Map `#12` 屏幕可见的 Destination 原文**：
```markdown
A spec (PRD issue) for production-grade Notifications in Cadence, delivered through one hosted third-party vendor. It covers the vendor, the notification catalogue across all four roles, user preferences, and how the Notification Feed looks and behaves in the app. v1 is Notification Feed only: no email, no web push.
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `skills/engineering/to-spec/SKILL.md`、`to-tickets/SKILL.md`、`implement-spec/SKILL.md` 及对应 `docs/engineering/*.md`：

1. **术语正式统一：`PRD` → `Spec`**：
   - 课程录制时 Issue `#12` 的 Destination 仍沿用了 `spec (PRD issue)` 说法；最新仓库已在 v1.1 将旧命令 `/to-prd` 彻底重命名为 `/to-spec`，确立全套工具的二元核心词汇：**Spec（目的地与决策快照）** vs **Tickets（可丢弃的施工切片）**。
2. **`/to-spec` 铁律：只综合、绝不追问（No Interview）**：
   - 官方 `to-spec/SKILL.md` 开篇明示 *"Do NOT interview the user; just synthesize what you already know."* 唯一的人机确认点是在落笔前**先敲定测试接缝（Seams）**，且原则是“尽量复用已有 Seam、位置尽量高、数量越少越好（理想为 1 个）”。
3. **本地离线与 PR 解耦（最新演进）**：
   - 课中 Matt 默认对接 GitHub Issues 并预期产出 PR；最新 `to-tickets` 与 `implement-spec` 已完全兼容本地 Markdown Tracker（按依赖顺序输出为 `.scratch/<feature-slug>/issues/<NN>-<slug>.md` 一票一文件），且 `/implement-spec` **仅当 Tracker 依赖 PR 结单或用户主动要求时才开 PR**，离线模式下直接停在集成分支（Integration Branch）。
4. **`/implement-spec` 并非唯一落地方式**：
   - 官方 `docs/engineering/implement-spec.md` 明确区分了两种消费工单的路线：若想每完成一张票就人工审查把关，或依赖图很小没有并行度，应逐票 `/clear` 后用 `/implement`；只有工单构成真实 DAG 且你愿意把代码审查延后到整条集成分支末尾时，才动用 `/implement-spec`。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Spec (Specification)** | 跨会话开发的单一决策快照（由 `/to-spec` 无追问综合生成），记录问题、方案、详尽用户故事、测试 Seam 与 Out of Scope；交付后即用即弃，长期知识沉入 `GLOSSARY.md` 与 ADR。 | `PRD`（v1.1 前旧名 `/to-prd`）, `Living Doc` |
| **Tracer Bullet Ticket（曳光弹工单）** | 贯穿全技术层（Schema、API、UI、测试）的窄而完整的功能切片，体量匹配单次干净会话且完成后即可独立验证，每张票声明其阻塞边。 | `Horizontal Slice`, `Layer-by-layer Task` |
| **Context Pointers（上下文指针）** | 编排器与子 Agent 间传递的轻量引用（地图/Spec/工单编号、原型分支名、共享探索笔记路径），替代大段粘贴以保持各会话窗口清爽。 | `Copy-paste Summary` |
| **Notification** | Cadence 平台向四类角色发出的站内事件提醒；v1 经由单一托管厂商交付，偏好按 `category × channel` 建模并预留邮件扩展位。 | `Alert`, `Message`, `Email`（v1 仅站内流） |
| **Notification Feed** | Cadence 站内自研 UI 呈现的实时通知列表（底层对接厂商 Headless Feed API），是 v1 唯一启用的通知渠道（`in_app_feed`）。 | `Inbox`, `Activity Log` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **Wayfinder 结案后必须经过 `/to-spec` 压平，不要拿地图直接去写代码**：地图里放的是零散的决策与调研结论，直接喂给实现 Agent 会漏掉关键约束；`/to-spec` 把跨会话结论压缩为单一真相源，`/to-tickets` 再把它切成可并行施工的切片。
2. **上下文清空要有外科手术般的精确度**：`/to-spec` 到 `/to-tickets` **不断开**（防止大 Spec 回拉截断），`/to-tickets` 到 `/implement-spec` **必断开**（用轻量指针代替陈旧对话历史）。
3. **“一次做对”是前置信息架构的副产品，不是 Prompt 魔法**：决定自主编码上限的，是上游有没有通过原型、术语表与决策票把歧义提前排干。

### 可直接复用的操作清单
- [ ] 检查 Wayfinder 地图所有子票是否全部结案、原型分支是否已推送且在决策票中留有引用。
- [ ] 执行 `/clear`，然后运行 `/to-spec #<map-issue>`，在它开始写正文前认真把关它提出的测试 Seam 与 Out of Scope。
- [ ] **不要 `/clear` 或 `/compact`**，直接在当前窗口运行 `/to-tickets`，审核工单颗粒度与阻塞依赖边后再发布。
- [ ] 执行 `/clear`，运行 `/implement-spec #<spec-issue>` 启动自主实现，或改用多窗口逐票 `/implement`。

---

## 🔍 批判性思考 & 时效性提醒

- **官方最常踩的坑：`ready-for-agent` 标签挂在父 Spec 上**：
  根据最新 `docs/engineering/to-spec.md`，`/to-spec` 会自动给父 Spec Issue 打上 `ready-for-agent` 标签（原意是“无需再 Triage”）。但如果你同时接了自动轮询 `ready-for-agent` 的 AFK Coding Agent，它分不清“父 Spec”和“子 Ticket”，会直接试图在一个会话里把整份 Spec 一把写完！实战中务必在跑完 `/to-tickets` 后**手动摘掉父 Spec 的 `ready-for-agent` 标签**，或在 AFK Prompt 中显式排除 Spec Issue。
- **警惕对“一次就跑通”的浪漫化误解**：
  本课虽然提出“有望一次跑通”，但下一课 [034](./034-spec-to-implement-solution-从Spec到实现实战解答.md) 的真实复盘马上给出了极其诚实的注脚——即便有了 10/10 结案的 Wayfinder 地图，`/implement-spec` 跑完 8 张票后，双轴 `/code-review` 依然扫出了 15 处真实缺陷（含数据覆盖级 Bug），外加第三方厂商 Workflow 的 API 联调排错。**自主流水线的正确定位是“高效交付 90 分的初稿 + 自动化质检把关”，而非彻底免审上线。**
- **过度工程化警示**：
  只有当功能确实跨越多个会话、且存在多条可并发切片时，才值得走 `Wayfinder → /to-spec → /to-tickets → /implement-spec` 完整链条；常规单会话需求直接从 `/grill-with-docs` 进入 `/implement` 即可。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/to-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md)
- [mattpocock/skills — `skills/engineering/to-tickets/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md)
- [mattpocock/skills — `skills/engineering/implement-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md)
- [mattpocock/skills — `docs/engineering/implement-spec.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/implement-spec.md)
- 上一课：[032 - Finish The Map Solution（完成 Wayfinder 地图实战解答）](./032-finish-the-map-solution-完成Wayfinder地图实战解答.md)
- 下一课：[034 - Spec → Implement Solution（从 Spec 到实现实战解答）](./034-spec-to-implement-solution-从Spec到实现实战解答.md)
