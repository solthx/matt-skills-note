# OH-P09 - Day 3, Afternoon: Office Hours（第3天下午答疑实录）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `P09 Day 3, Afternoon _ Office Hours.mp4` |
| **视频时长** | `48:37` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `ea`（原 `chief-of-staff`）、`grill-me`、`grill-with-docs`、`codebase-design`、`to-spec`、`wayfinder`、`GLOSSARY.md`、`ADR`、`Sandcastle` |
| **前置 / 关联课次** | 上一场答疑：[OH-P08 Day 3 Morning Office Hours](./OH-P08-day3-morning-office-hours-第3天上午答疑实录.md) ｜ 前日答疑：[OH-P07 Day 2 Afternoon Office Hours](./OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md) ｜ 关联主课：[046 拯救遗留代码库](./046-rescuing-a-legacy-codebase-拯救遗留代码库.md) · [061 第一批自动化检查](./061-our-first-automated-checks-第一批自动化检查.md) · [074 构建安全沙箱](./074-sandboxing-the-factory-为工厂构建安全沙箱.md) · [093 棘轮机制](./093-the-ratchet-棘轮机制消除历史技术债.md) · [103 结业总结](./103-wrapping-up-全课程总结与结业寄语.md) |
| **一句话结论（TL;DR）** | Cohort 005 收官答疑：中段在 40 万行 TS 生产仓现场跑通 **"Comments Considered Harmful" 四分类审计与棘轮清理**（从 `eslint-disable` 注释下当场揪出真实 React 过期闭包 Bug，并把隐藏数学规格迁入 ADR 0061 与术语表）；同时一口气答清 14 个高阶落地难题——涵盖 `chief-of-staff`（现已官方更名 `/ea`）、用环路复杂度与禁用 `useState` 驯服 Agent 过度工程、以 **Chesterton's Fence** 抢救遗留/失控代码库、巨型 Wayfinder 地图按 Milestone 切片、团队级 Home Repo 权衡，以及让 Agent 进 Slack/Discord 彻底消灭工程师充当 **"Meat Proxy"**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本场为 `48:37` 的 Cohort 005 结营压轴答疑直播（标准 `15 / 15 / 15` 结构：前半段 7 问 + 中段 15 分钟生产仓 Live Demo + 后半段 7 问与告别）。全部 14 个问答均为高密度经验对答，整理成下方的分组精华与拆解后，阅读 3 分钟即可完整吸收，**无需通刷近 50 分钟原片**。
- **真正不可替代、值得精准跳看的是中段 `16:50–31:35` 的 "Comments Considered Harmful" 现场生产仓清理 Demo**：Matt 直接在约 `400k LOC` 的真实仓库 `course-video-manager`（全仓约 `49k` 行注释、占比 `~13%`，预计可安全削减 `35–40k` 行）开独立 git worktree 试点 `packages/core/features/`（40 个文件、~1,500 行注释），亲眼看到 Claude Code 把看似“无害”的注释逐条剥开——如何顺着一条 `eslint-disable exhaustive-deps` 抓出真实的 React 过期闭包 Bug、如何顺着一条 8 处复制的 helper 注释定位表字段命名债、以及如何把一段隐蔽的缩放裁剪数学公式升级为 `ADR 0061` 并顺手发现 `GLOSSARY.md` 缺失核心术语 `overlayTransform`。这一段完美兑现了上午场 [OH-P08](./OH-P08-day3-morning-office-hours-第3天上午答疑实录.md) Q4 的全部论点。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–02:34` | 收官开场、投票板总览（78 题已答）与结构预告 | **跳过**：纯暖场与陪产假倒计时 |
| `02:34–16:33` | 前半段 Q1–Q7（`chief-of-staff`、防过度工程、`.gitignore` 偷跑团队推进、禁 `useState`、Grilling 接 `codebase-design`、拯救失控老码、人机共用规范结构） | **可跳过**：全部实操细节、反例与官方最新 `/ea` 源码演进均已完整写入笔记 |
| `16:50–31:35` | **核心专题："Comments Considered Harmful" 400k LOC 生产仓 Live Demo + 6 个插播微问答** | **⭐ 强烈推荐跳看（15 分钟）**：真实大仓实跑四分类清理 Prompt，直观看到“借口型注释”如何藏匿真实 React Bug 与隐蔽架构决策 |
| `31:38–45:55` | 后半段 Q8–Q14（学习节奏、12-Spec 巨型 Wayfinder 地图切片、Monorepo 单跑工厂、组织 vs 团队 Home Repo、PO 协作与 "Meat Proxy"、遗留代码 Chesterton's Fence、跨模型多 Harness 并行） | **可跳过**：纯问答洞察，看文字结构化提炼效率高出 10 倍 |
| `45:56–48:37` | Cohort 005 结营告别与邮件反馈征集 | **跳过**：收官致谢，告别至 2027 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间刷 48 分钟收官直播的工程师——花 90 秒读完以下 4 组结构化精华，即可 100% 拿走全部 14 个问答、Live Demo 实证数据与 6 个插播微问答。

### 主题 A：现场高能 Demo — "Comments Considered Harmful" 四分类审计与棘轮清理（`16:50–31:35`）
- **四分类清零框架**（源自 Matt 2026-11-20 X 帖 "Prompt of the day"）：
  1. **Tautology（同义反复）** → 直接删；
  2. **Stale（过时/残留会话意图，如 Gemini 爱把用户聊天提示抄进注释）** → 直接删；
  3. **Excuse（为烂实现或 Lint 压制找借口，且会像病毒般扩散）** → 删注释 + 建 Issue 根治底层 Hack；
  4. **Decision Record（非显而易见的架构/设计选择）** → 先核查既有 `docs/adr/` 防重，再迁入正式 ADR；
  - 随后用 **Ratchet（棘轮）** 加禁注释 Lint 规则（切忌单 PR 一锅端），并建可复用的 `/delete-comment` 流程或 Sandcastle 定时后台任务持续推进。
- **400k LOC 生产仓（`course-video-manager`）实跑回放**：
  - 全仓基线：约 `49k` 行注释（占 TS 总行数 `~13%`，源码 `42k` + 测试 `7k`），预计可削减 **`35–40k` 行**（留 `15–25%` 迁为 ADR/JSDoc）；仓内已有 `63` 份 ADR 与 `208` 条指向 ADR/Issue 的注释。
  - 在 `packages/core/features/`（40 文件、`~1,500` 行注释）试点：`清除 Tautology/Stale（如声称保留今天及之后时段但实际只留首个的 utcInstance 过时注释）` → `抓出 Excuse 头号案例：useBrowserLinkCapture 用 eslint-disable 压制 exhaustive-deps 并辩称引用稳定，实际掩盖了真实的过期闭包 Bug（改用 ref 或 useEffectEvent 后压制与注释双双消失）；二号案例 apps/local/app/cli/helpers.ts:58-72 的 displayName 补丁掩盖表字段 name/title 不统一并已复制到 8 个 CLI 文件` → `抓出隐蔽决策与术语缺口：overlay-transform.ts 长段 JSDoc 记录分辨率无关的 offsetX 缩放裁剪数学，删除后迁入 ADR 0061 并揪出 GLOSSARY.md 遗漏核心词 overlayTransform` → `pnpm run check` 验收开 PR。
- **6 个插播微问答要点**：对公共 API 的 **JSDoc** 仍持开放态度（Lint 规则可酌情豁免）；**Pre-commit Hook + 棘轮** 优于 Claude `Write` Hook（后者太吵且 Agent 可绕走 Bash 写文件）；廉价单轮模型（如 "Jev"）扛不住注释分诊，必须用能多轮查调用方的强推理 Agent；"multi-agent system" 是虚浮热词、规则无差别；不塞进 `mattpocock/skills`（准入门槛高），更适合放 Prompt 库或做成 Sandcastle 定时后台代理。

### 主题 B：驯服过度工程、约束 UI 状态与抢救遗留代码库（Q2 / Q4 / Q5 / Q6 / Q13）
- **Q2 防 Agent 过度工程化（如把 2 行 DB 幂等检查写成带建表和并发控制的巨兽）**：代码无限可塑，别重蹈前 AI 时代为“完美 API”争论不休的覆辙，追求“足够好且易导航”即可；最硬的抓手是引入**代码复杂度指标（如环路复杂度 Cyclomatic Complexity 上限）**强制函数保持简洁（呼应 Adam Tornhill）。
- **Q4 自动化 UI 质量（LLM 看截图总爱放行丑陋 UI 状态模式）**：Agent 默认走最小局部改动堆砌多个 `useState`，极易缠成一团。Matt 的硬规则：**在大多数仓库直接封禁 `useState`，强制使用 `useReducer`（复杂流程用 XState）**，把状态转移收敛到可脱离 UI 独立单测的纯逻辑里；并在 PR 强制附截图甚至录屏证据。
- **Q5 架构设计放进 Grilling 还是留给事后？** `/to-spec` 已内置接缝确认（追问在哪些 Seam/模块测试及落点）；若想前置到烤问期，直接显式加载 `codebase-design` 或在 `AGENTS.md` 写明 *"When grilling, use the codebase-design skill."*（不设为默认是因为很多人拿 `grill-me` 做一次性原型）。
- **Q6 & Q13 抢救“失去锚点（lost our tether）”的失控/遗留代码库**：搬出 Michael Feathers《修改代码的艺术》——面对低测试、乱命名、缠绕边界、零 ADR 的老仓，按三步破局：
  1. **头号安全杠杆：先立 *Why*（ADRs）——恪守 Chesterton's Fence（切斯特顿的栅栏）**：弄清为什么立起这道栅栏前绝不拆掉，高风险遗留系统甚至要找回前任/现任工程师访谈补齐 ADR；
  2. **重建 `GLOSSARY.md` 拉回锚点**：失控的典型症状是 Agent 给同一概念起 5 个名字、逻辑碎成一堆浅文件；统一领域命名会自然暴露真实模块边界；
  3. **把子系统重构成深模块 + 边界测试**：让每个模块像 `JSON.parse` 一样成为高信赖黑盒（如 Matt 的 Sandcastle 编排器）。

### 主题 C：长程个人助理、巨型地图切片与多模型编排（Q1 / Q7 / Q9 / Q14）
- **Q1 `chief-of-staff`（现已官方更名 `/ea`）与长运行上下文治理**：按生活/工作领域维护 ~15 个专职长程 Agent（如课程、Cohort 005、Sandcastle、个人、表现极佳的健身 Agent）。父 Agent 绝不亲自改文件，**把几乎全部执行委派给子 Agent**，自身仅留决策、烤问与编排；因为主上下文很短，在 Claude Code 里甚至可以在**后台子 Agent 运行期间对主会话手动 `/compact` 而不丢状态**（Matt 偏好手动压缩而非调低自动压缩阈值）。
- **Q7 兼顾人机阅读的 Coding Standards**：用**渐进式披露**按清晰网站结构组织。**人类才是更紧的瓶颈**——Matt 的 `~170 万字` Wiki Agent 照样检索自如，面向人类清晰度写好结构，Agent 天然如鱼得水。
- **Q9 巨型模糊需求在 Wayfinder 里膨成 12 份 Spec 怎么办？** 坦承 Wayfinder 目前不擅长无边界宏大目标（如 "make me \$1M" 或 "clone Facebook"）。解法：**Milestones / Outposts（里程碑/前哨站）**——别对着迷雾一口气画 12 份 Spec，先定 `1/10` 处首个 MVP 里程碑交付可运行原型、拿真实反馈，再从此起点开第二张关联的 Wayfinder 地图。
- **Q14 受够了跨订阅/多模型/多 Harness 人工盯盘？** 这正是 **Sandcastle** 类软件工厂存在的全部意义：按任务路由给 Sonnet、Opus 或不同推理深度/Harness 并行跑，彻底消灭逐轮人工催促与审阅的认知损耗。

### 主题 D：团队推行、Home Repo 粒度与 PO 协同（Q3 / Q8 / Q10 / Q11 / Q12）
- **Q3 小团队里先本地 `.gitignore` 偷跑工作流怎么推广？** 推广是政治/社交问题而非技术开关；别推销整套大体系，先找同事结对试点单一小切片（如“先试试用 `grill-me` 替代 plan mode 对齐需求”），靠共同试错长出信任。
- **Q8 团队节奏与课程体量**：模块按逻辑划分、体量仅大致相近；本期因忘了做第二周分批释放导致全量一次性上线，反响极好未来大概率沿用；终身有效，按团队节奏学即可。
- **Q10 多工具并存的 Monorepo 团队能否单跑个人工厂？** 完全可行，不必硬打团队政治仗；唯一架构关注点是把编排器的状态与基础设施（本地或云端）干净隔离在只处理你个人任务的范围内。
- **Q11 建全公司唯一 Home Repo 还是每团队一个？** **Home Repo** 是集中存放跨仓 Skills、工作流、工厂、Wiki 与工具的仓库。全公司一份虽能共享维护，但角色过杂会撑坏顶层技能（必须按前后端领域做渐进式披露）——*"Sometimes house parties get crowded and you prefer a dinner party."* **甜点方案：少量按团队定制的 Home Repos**，远胜在每个产品仓重复复制。
- **Q12 Product Owner 如何融入软件工厂？** 绝不能让 Agent 困在工程师本地终端里、逼着开发者当 **"Meat Proxy"（肉体代理）** 来回复制粘贴传话！正确架构：把 Agent 直接接入 **Slack / Discord** 团队频道，Grilling 遇到产品问题直接 `@tag` PO 进帖与 Agent 对话；同时把用户访谈的**会议纪要与逐字稿**灌入 Home Repo Wiki，让 Agent 自动拥有一手产品上下文。

### 最容易漏掉的隐形细节 / 金句
- **Claude Code 并发手动 `/compact` 技巧（`04:10`）**：当后台 subagent 或整个 `implement-spec` 正在跑时，你可以在主会话直接执行 `/compact` 清理上下文而不会打断后台任务或丢失结果状态——这是长程 `ea`（原 `chief-of-staff`）模式运转丝滑的关键隐藏机制。
- **官方仓重大演进**：课后 `chief-of-staff` 已被正式重命名为 **`/ea`（Executive Assistant）**，并固化了极硬核的 Wiki 纪年铁律——**"Write history, not the present"**（每条事实必须带日期、每条代码断言必须绑 repo + commit SHA，严禁裸写 "currently/now/is"）。

---

## 🧠 核心脉络与深度拆解

### 1. 收官暖场与投票板概览（`00:00–02:34`）
- Cohort 005 最后一场答疑（第 5 期训练营，确认后续还会开第 6 期）；Matt 距离宝宝预产期仅剩一周多（“进入 ±2 周危险区”）。
- 屏幕展示本地问答投票应用 `#cohort-005-office-hours`（`127.0.0.1:4747`），已累计解答 **78** 个社区高票问题，沿用 `15 / 15 / 15` 节奏。

### 2. 前半段高票 Q&A（`02:34–16:33`）

#### Q1：`chief-of-staff` 技能如何运作？长运行 Agent 上下文怎么管？（`02:34–04:45`，`garoman`，14 票）
- 截至录播时，Matt 已对该实验技能试跑约 1 个月（藏于 `mattpocock/skills`，心态务实：喜欢部分机制、仍在评估短板）。
- **多领域专职助理模式**：按生活与工作域维持约 **15 个**独立长程 Agent（如 AI Coding 速成课助理、Cohort 005 助理、Sandcastle 助理、个人事务助理，以及效果出奇好的健身助理）。
- **彻底的委托架构**：`chief-of-staff` 把几乎全部文件修改与执行杂活外包给 **Sub-agents**，主会话只保留人类决策、Grilling 追问与任务编排。
- **上下文管理实操**：主回合极短因此天然拥有大量安全压缩窗口；Matt 偏好**手动 `/compact`**（甚至可在后台 Sub-agent 或 `implement-spec` 正在跑时安全触发，不丢状态），而非依赖低阈值自动压缩（虽然调低自动阈值也是一种可行思路）。

#### Q2：如何教 Agent 保持务实、不把 2 行幂等检查做成过度工程系统？（`04:46–07:42`，`seafarer`，14–15 票）
- **背景痛点**：Grilling 里刚达成“写防御性代码”的共识，Agent 转头就建了创建记录表和复杂并发校验，而不是 2 行务实的数据库幂等检查。
- **深度解析**：
  1. 接受软件本质：代码不像受限于钢梁与混凝土的物理桥梁，它“无限可塑”，永远存在另一种切分或抽象方式；
  2. 戒掉完美主义与前 AI 时代的 API 嘴仗（Bike-shedding），目标锁定在**有效、够用、易导航**；
  3. **确定性硬抓手**：引入**代码复杂度度量与红线**（呼应前序答疑引述的 Adam Tornhill 演讲），特别是**环路复杂度（Cyclomatic Complexity）**上限，用工具倒逼函数保持扁平简洁，同时直接造福后续阅读代码的 Agent。

#### Q3：小团队单兵偷跑（`.gitignore` 藏掉术语表）如何推动全员采用？（`07:43–08:36`，`Kieran`，14 票）
- **本质定性**：团队落地是**政治与社会化抉择**，绝不是技术开关。
- **切忌**：把整套 20 个技能打包向团队强行布道。
- **正道**：与队友结对编程，从极小无痛切片切入试点（例如：“这次对齐需求我们先试试 `/grill-me` 替代原来的 plan mode”），让团队在共同试错中长出信任。

#### Q4：如何用状态机或 Lint 规则自动化约束 UI 质量？（`08:37–10:31`，`Ben L`，13 票）
- **痛点**：Playwright 与截图能验通功能，但 LLM 经常对糟糕的 UI 状态模式一路绿灯，逼得人类反复手调交互状态。
- **根因**：Agent 本能地选择最小局部修改——到处塞 `useState`，一旦多个 `useState` 互相牵扯状态逻辑立刻崩坏。
- **Matt 的双保险方案**：
  1. **代码护栏**：在绝大多数仓库直接**封禁 `useState`**，强制采用 **`useReducer`**（复杂多态流上 **XState**）——把全部状态跃迁收敛到单一 Reducer/状态机中，让 Agent 推理变得透明且**状态逻辑可彻底脱离 UI 跑单元测试**；
  2. **视觉验收护栏**：强制要求 Agent 在 PR 里直接贴上视觉证据（截图，有条件甚至贴录屏）。

#### Q5：架构/接口设计应该放在 Grilling 里，还是交给后续编码规范与 TDD？（`10:32–12:16`，`Batdorj`）
- 引述 Zach Lloyd 的 Software Factory 分享（实施前先敲定接口与文件路径）。
- **现状与开关**：`/to-spec` 已内置一半设计校验——在落笔 Spec 前会与人确认在哪几道 **Seam（接缝）/模块** 下做测试及位置；如果希望把架构设计进一步前移到烤问阶段，在跑 `/grill-with-docs` 时显式加载 `codebase-design`，或直接在 `AGENTS.md` 写明 *"When grilling, use the codebase-design skill."*
- **为何不设为 `grill-me` 默认行为**：大量用户拿 `grill-me` 做一次性验证原型，强绑长期代码库架构只会凭空加戏。

#### Q6：学课前用 Claude Code 狂飙出“胶带黏合代码”、团队彻底失去掌控感（Lost Our Tether）如何自救？（`12:17–14:55`）
- Matt 直接举起 Michael Feathers 经典名著 *Working Effectively with Legacy Code*：别再叫它“AI 代码”，**你手里的就是标准遗留代码库**。
- **双轨拯救策略**：
  1. **深模块 + 边界测试封装**：把一团乱麻按子系统重构成**深模块（Deep Modules）**，在模块边界包上扎实的行为测试，使之变成类似 **`JSON.parse`** 的可靠黑盒（接口稳、测试硬、内部不必天天掀盖检查——如 Matt 自家 Sandcastle 编排器）；
  2. **用 `GLOSSARY.md` 重建人类锚点（Tether）**：“失去掌控感”的本质症状就是 Agent 给同一个业务概念造了 5 个词、逻辑被拆碎塞进一堆靠孤立单测维持的浅文件里；先把通用语言钉死，人和代码库的牵引绳就回来了。

#### Q7：如何设计人机双友好且不撑爆上下文的 Coding Standards？（`14:56–16:33`）
- 运用**渐进式披露**，把文档按清晰、可导航的网站信息架构组织。
- **反直觉结论**：**人类才是更苛刻的读者约束，而非 Agent**。Matt 拥有约 `170 万字` 的 Wiki，Agent 照样导航自如；只要你把目录层级写到让人类工程师一眼能找对地方，Agent 检索起来只会更轻松。

---

### 3. 压轴现场 Demo："Comments Considered Harmful" 400k LOC 生产仓审计与试点（`16:50–31:35`）

- **背景与起点（`16:50–19:00`）**：展示 Matt 2026-11-20 的 X 帖（*"Prompt of the day"*）及 VS Code + Claude Code 在独立 git worktree 中打开的 ~40 万行 TS 仓库 `course-video-manager`。核心主张与上午场一脉相承：Agent 时代绝大多数代码注释弊大于利——每次改代码都要烧 Token 维护废话注释，更糟的是注释会掩盖糟糕 Hack 或把领域知识锁死在 ADR/`GLOSSARY.md` 之外。
- **四分类审计标准与棘轮落地**：
  1. **Tautology（同义反复）**：复述代码 → 直接删；
  2. **Stale（过时/会话残留）**：描述旧逻辑或模型（如 Gemini）把聊天里的临时 Prompt 抄进注释 → 直接删；
  3. **Excuse（借口型补丁）**：给 Hack 实现或 Lint 压制写免罪金牌，且容易被后续 Agent 复制扩散 → 删注释 + 建 Issue 彻底修复根因；
  4. **Decision Record（真实决策）**：非显而易见的架构/设计权衡 → 先查已有 `docs/adr/` 避免重复，再迁入正式 ADR；
  - 落地策略：**禁注释 Lint 规则 + Ratchet（棘轮机制）**（参考 [093](./093-the-ratchet-棘轮机制消除历史技术债.md)，绝不在一个 PR 里改全仓），并产出 `/delete-comment` 复用流程及预估删减行数。
- **生产仓实测战果（`21:40`, `25:55`, `29:00`）**：
  - **全仓基线**：~`49k` 行注释（约占 TS 总量 `13%`：源码 `42k` + 测试 `7k`），现实可删减预估 **`35–40k` 行**（`15–25%` 转化为 ADR 或保留为 JSDoc）；仓库既有 `63` 份 ADR 与 `208` 处引用 ADR/Issue 的注释。
  - **试点目录**：`packages/core/features/`（`40` 个文件，约 `1,500` 行注释），逐类抓出教科书级实例：
    - *Tautology / Stale*：`CHANNEL_NAME`、单行 `jobsError`；以及一条声称保留 *"today and later slots"* 但实际代码只留首个 slot 的过期 `utcInstance` 注释。
    - *Excuse 头号案例（`24:25`）*：`useBrowserLinkCapture` 里挂着一条 `eslint-disable` 压制 React `exhaustive-deps`，配文辩称 `dispatch`/`browserFocus` 引用稳定——经 Agent 顺藤摸瓜核对，**底下藏着一个真实的过期闭包（Stale Closure）Bug**！改用 `ref` 或 `useEffectEvent` 后，Lint 压制与借口注释一并彻底消失。
    - *Excuse 二号案例*：`apps/local/app/cli/helpers.ts:58-72` 里的 `displayName` 兼容函数，用注释掩盖 CVM 多张表混用 `name` 与 `title` 列名的底层历史债，且已被复制粘贴扩散到 **8 个 CLI 文件**。
    - *隐藏 Decision Record 与术语表缺口（`27:27–29:35`）*：`packages/core/features/videos/overlay-transform.ts` 顶着一大段长 JSDoc，详细解释与分辨率无关的 `offsetX` 裁剪/缩放数学逻辑 → 从源码删除、迁入正式 **`ADR 0061`**，同时顺手比对 `GLOSSARY.md` 并揪出缺失领域词 **`overlayTransform`**，跑完 `pnpm run check` 全绿进入开 PR 环节。
- **Demo 期间穿插的 6 个实战微问答**：
  1. **接口注释 / JSDoc 怎么办？（`20:09–21:05`, `27:02–27:23`）**：Matt 坦承对编辑器悬浮提示用的 `/** */` JSDoc 尚未彻底站队，Lint 规则可能需要开 JSDoc 白名单；但理想态仍是用代码自身清晰度取代解释性注释、把非显而易见的决定搬进 ADR。
  2. **放 Claude `Write` Hook 还是 Git `pre-commit` Hook？（`21:07–21:33`, `23:15`）**：`Write` 工具级钩子触发过密、噪音极大，而且 Agent 随时可以走 Bash/其他工具绕过写入；**`pre-commit` Hook + 棘轮规则**是远更务实的折中（与 [061](./061-our-first-automated-checks-第一批自动化检查.md) 完全一致）。
  3. **能不能用便宜单轮模型（如 "Jev"）做注释分诊？（`22:07–22:32`）**：**不行**——判断是否过时、是否掩盖真实 Bug 需要 Agent 多轮翻看调用方与实现细节，必须用高智商多轮模型。
  4. **“多 Agent 系统”里注释规则有区别吗？（`23:18`）**：直言“multi-agent system”只是营销热词，同一套规则完全适用。
  5. **会合进 `mattpocock/skills` 吗？（`30:00–31:15`）**：Matt 对主仓库收新技能的门槛很高；这类一次性/周期性清扫更适合放进 **Prompt 库**，或做成 **Sandcastle 定时后台任务**（用简单的 `delete-comments` 壳子把长 Prompt 封装起来定期吞噬注释债）。
  6. **插播营期杂项**：重申 Cohort 005 仓库与视频终身访问（`23:29`, `28:55`）；请勿外传答疑录屏（`26:37`）；`vector` 技能见上午场与 Discord Gist（`26:50`）；2 月伦敦 AI Engineer 大会因陪产假缺席（`28:03`）。

---

### 4. 后半段高票 Q&A 与结营告别（`31:38–48:37`）

#### Q8：15 人团队（含 3 名管理者/非编码成员）同步跟课，后面模块体量会越来越重吗？（`31:38–32:45`）
- 各模块按工程逻辑自然分段，大小仅大致均衡。幽默自曝因为忘了做第 2 周分批解锁，结果第 1 周直接放出了全套课程——反响反而出奇好，未来训练营大概率沿用一次性全放。终身访问，团队按自己步调推进即可。

#### Q9：在 Wayfinder 里梳理模糊想法画出了 12 份 Spec，应该画完再切曳光弹，还是尽早拆新地图？（`32:47–35:44`，`Nguyen Vo`，10 票）
- **坦承短板**：Wayfinder 目前在面对超宏大、无边界目的地（如 *"make me \$1M"* 或 *"clone Facebook"*）时表现偏弱。
- **推荐解法——Milestones / Outposts（里程碑 / 前哨站）**：不要对着漫天战争迷雾一口气规划出 12 份 Spec；在整条长路的 **1/10 处立起首个 Milestone / MVP**，先用小地图交付可运行的真实原型、收集一手市场/用户反馈，再以这个站稳的落脚点为起点，开启第二张相互链接的 Wayfinder 地图。

#### Q10：Monorepo 团队里每人工具各异，如何单跑只服务自己任务的个人软件工厂？（`35:45–37:10`，`Noobard`）
- 完全合理，不必硬撞团队政治高墙。
- 唯一需要审慎设计的架构点是**编排器的状态与基础设施部署边界（本地机 vs 云端）**，确保其监听与触发规则严格隔离在只认领、处理你自己名下的工单与分支，不打扰同仓其他工程师。

#### Q11：公司级唯一 Home Repo vs 每个团队一个 Home Repo？（`37:12–39:26`，`.js`，10 票）
- 首次给出 **Home Repo** 完整定义（该概念在训练营期间随实战演化成型，位于主课大纲之外）：一个集中托管跨仓 Skills、工作流、软件工厂、Wiki 与自研工具的总控仓库，用于统一操作多个目标业务仓库。
- **权衡分析**：全组织共用 1 个 Home Repo 能共享维护复利，但岗位与技术栈差异太大时会撑坏顶层技能（不得不按前端/后端拆出复杂的渐进式披露）。Matt 甩出经典比喻：
  > *"Sometimes house parties get crowded and you prefer a dinner party."*（有时轰趴太挤，你更想要一场精致的晚宴。）
- **甜点建议**：**按团队（或业务域）建少量定制化 Home Repos**——既保持小团体的高信噪比，又比把技能与工具散装复制到几十个业务仓里强出几个数量级。

#### Q12：真正的产品发现来自与用户对话，Product Owner 如何融入软件工厂？（`39:28–41:44`，`David Wilde`，9 票）
- **核心痛点批判**：如果 Agent 被锁在工程师个人电脑的终端里，PO 问一句、工程师复制给终端、终端反问、工程师再贴回 Slack——工程师就沦为了低效失真的 **"Meat Proxy"（肉体代理）**。
- **破局双招**：
  1. **把 Agent 搬进团队聊天频道（Slack / Discord）**：Grilling 过程中一旦冒出产品定义问题，直接在线程里 **`@tag` PO** 亲自下场回答 Agent，彻底绕开人工传话；
  2. **把用户访谈资产灌入 Home Repo Wiki**：将产品探索会议的纪要与逐字稿持续导入共享 Wiki，让 Agent 在动手前自动加载丰富的一手用户上下文。

#### Q13：面对低覆盖率、乱命名、缠绕边界且零 ADR 的遗留老仓，第一刀切哪里？（`41:45–43:52`，`torfel.`，9 票）
- **正向飞轮**：命名一致性与模块边界互为因果——先把混乱命名收口到 `GLOSSARY.md`，自然会浮现出清晰的模块聚落（如 `auth`），进而解锁边界测试。
- **头号安全杠杆——先立 *Why*（ADRs），敬畏 Chesterton's Fence（切斯特顿的栅栏）**：
  - *“在你弄明白当初为什么要竖起这道栅栏之前，永远不要拆掉它。”*
  - 面对高风险核心老系统，动手重构前甚至应当去找到仍在职或已离职的原作者做口述访谈，把隐性历史约束落成 ADR，再放 Agent 进场重构。

#### Q14：跨多个订阅、模型和 Harness 人工盯盘快烧干了，软件工厂真能统筹异构模型并行吗？（`43:55–45:55`，`Dan`，9 票）
- **肯定回答**：**Yes——这正是 Sandcastle 等软件工厂诞生的核心使命**。
- 通过编排层按任务难度自动路由到 Sonnet、Opus 或不同推理深度（Effort）与不同 Harness 并行推进，把人从逐轮催促、切窗口盯盘的消耗中彻底解放出来，抹平一整类认知过载。

#### 结营收官（`45:56–48:37`）
- 再次确认 Cohort 005 视频、GitHub 仓库与 14,000 人 Discord 社区的终身访问权限；诚恳征集负面/尖锐邮件反馈用于打磨下一期训练营，微笑告别至 2027。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. "Comments Considered Harmful" 四分类生产审计对照表（`course-video-manager` 试点实录）

| 注释分类 | 识别特征 | `course-video-manager` 试点真实案例 | 处置方式与工程收益 |
| :--- | :--- | :--- | :--- |
| **1. Tautology（同义反复）** | 用英文把下面一行代码复述一遍 | `CHANNEL_NAME`、单行 `jobsError` 冗余注释 | 直接删除，立减无效上下文 Token |
| **2. Stale（过时/残留）** | 断言与现行代码矛盾，或夹带旧会话 Prompt 碎屑 | `utcInstance` 注释写着保留 *"today and later slots"*，源码实际仅留首个 slot | 直接删除，阻止误导后续 Agent 做出错误修改 |
| **3. Excuse（借口型补丁）** | 用“解释”掩盖脆弱 Hack 或 Lint 压制，且易被复制扩散 | ① `useBrowserLinkCapture` 压制 `exhaustive-deps` 藏匿真实**过期闭包 Bug**；② `cli/helpers.ts:58-72` `displayName` 补丁掩盖表字段 `name`/`title` 混用并扩散至 8 处 | 删除注释 + 建 Issue 治本（① 改用 `ref`/`useEffectEvent` 消除 Bug 与压制；② 暴露统一 Schema 债） |
| **4. Decision Record（真实决策）** | 承载非显而易见的算法/业务/架构取舍 | `overlay-transform.ts` 长 JSDoc 记录分辨率无关的 `offsetX` 裁剪缩放数学 | 查重后迁入 **`ADR 0061`**，顺手核验 `GLOSSARY.md` 补齐缺失词 `overlayTransform` |

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新 `main` 分支源码，本场多个前瞻探讨已出现重要后续演进：

- **重大演进：`chief-of-staff` 已正式更名并重构为 `/ea`（`skills/in-progress/ea/SKILL.md`）**：
  - `.changeset/rename-chief-of-staff-to-ea.md` 明确记录：Matt 将 Q1 中仍在试跑的 `chief-of-staff` 重命名为 **`ea`（Executive Assistant，执行助理）**，核心心智从“幕僚长”聚焦为用户收益——*"hand it anything, it remembers what it learns, and you never manage its context."*
  - 最新 `ea/SKILL.md` 沉淀出极具启发性的三大支柱：
    1. **Delegate**：所有实际工作派给独立上下文后台子 Agent，仅用 **Context Pointers** 简报，回报精简至 `2–4` 行；大块任务按相对路径读取并串联 `../to-spec/SKILL.md` → `../to-tickets/SKILL.md` → `../implement-spec/SKILL.md`；
    2. **Remember（共享 Wiki + 纪年铁律）**：优先复用团队/个人共享 Wiki（`index.md` + `Ingest / Query / Lint` 三操作），并立下极具工程洞察的 **"Write history, not the present"** 规则——每条记录必须带日期（*"On 2026-10-13, Matt decided..."*），每条代码断言必须绑定仓库与 Commit（*"As of `mattpocock/skills@abc1234`..."*），严禁裸写 `currently` / `now` / `is`，过期记录不删改而标 `superseded`；
    3. **After friction & 抽样自动复盘**：遇到摩擦主动提议改良环境（更窄的接口、数据源、治本非绕路），并对约 **五分之一**（优先选踩坑的）子 Agent 会话自动运行 `../retro/SKILL.md` 并亲自落地改进！
- **Q5 `to-spec` 内置接缝确认（`skills/engineering/to-spec/SKILL.md`）**：
  - 官方 `to-spec/SKILL.md` 第 2 步明文要求：*"Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible... the ideal number is one. Check with the user that these seams match their expectations."* 同时 `skills/engineering/ask-matt/SKILL.md` 将 `codebase-design` 与 `domain-modeling` 归为底层词汇参考（*"Vocabulary underneath"*），印证 Q5 回答。
- **Q9 `wayfinder` 巨型地图局限确认（`docs/engineering/wayfinder.md`）**：
  - 官方文档目前仍以单一目的地地图为核心范式，尚未在 `SKILL.md` 中把多地图接力的 "Milestones / Outposts" 写成自动原语——因此面对 10+ Spec 的巨型项目，务必主动应用本课 Q9 提出的 `1/10` 里程碑手动分段策略。
- **"Comments Considered Harmful" 未入官方 Skills 仓**：
  - 主仓库未收编 `delete-comments` 技能，完全延续 Matt 在 `30:00–31:15` 的判断：作为独立 Prompt 模板或挂在自家 Sandcastle 定时后台任务里按棘轮静默清理更合适。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Comment Audit Taxonomy（注释四分类审计法）** | 清理 AI 代码库注释的四元判别模型：**Tautology**（复述→删）、**Stale**（过时→删）、**Excuse**（借口型 Hack→删并建单治本）、**Decision Record**（真实决策→迁入 ADR），配合棘轮 Lint 渐进清零。 | 一把梭盲删所有注释（丢掉真实 ADR 与隐藏 Bug 线索） |
| **Meat Proxy（肉体代理）** | 工程师把 Coding Agent 锁在本地终端里，在 Product Owner（Slack）与 Agent（CLI）之间充当人工复制粘贴传话筒的低效失真协作反模式；解法是将 Agent 接入团队聊天频道直接 `@tag` PO。 | `Human-in-the-Loop`（有价值的决策拍板，而非机械传话） |
| **Chesterton's Fence（切斯特顿的栅栏）** | 遗留代码库抢救第一安全法则：“在弄清楚当初为什么立起这道栅栏之前，绝不拆掉它”；重构高风险老系统前必须通过代码考古或访谈原作者补齐 *Why*（ADRs）。 | 看不懂老代码就让 Agent 直接重写推平 |
| **Milestone / Outpost Wayfinding（里程碑式分段探路）** | 弥补 `Wayfinder` 面对超大开放式目标易膨胀出十余份 Spec 的分段策略：先在全路程约 `1/10` 处设定首个可交付 MVP 里程碑获取真实反馈，再从此落脚点链式开启下一张地图。 | 对着漫天迷雾一次性画完 12+ 份 Spec 的巨型瀑布图 |
| **Executive Assistant（`/ea`，原 `chief-of-staff`）** | `mattpocock/skills` 中用于跨领域长程协助的编排型实验技能：主会话通过全面委派 Subagent 保持极简上下文、将带日期/Commit 的历史沉淀进共享 Wiki，并按 1/5 抽样自动执行 `/retro`。 | 把所有编码读写塞进同一个永不清理的巨型长会话 |
| **Reducer-Only UI Rule（禁 `useState` 强制状态机规则）** | 为阻止 Agent 在前端堆砌难以协调的零散 `useState` 而引入的硬性编码护栏：强制用 `useReducer` 或 XState 统一管理 UI 状态跃迁，使交互状态可脱离浏览器独立单元测试。 | 放任 Agent 靠多个 `useState` + `useEffect` 打补丁 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **清理注释的真正收益不在“少写几行字”，而在把藏在 `Excuse` 注释下的真实 Bug 和藏在长 JSDoc 里的架构决策翻出来**：借口型注释是 Agent 给坏代码开的免罪证明，用强推理多轮 Agent 做四分类审计 + 棘轮 Lint 封堵，能同时完成代码减脂、排雷与 ADR/`GLOSSARY.md` 补账。
2. **让工具承担机械纪律，让人承担边界与 *Why***：用环路复杂度上限治过度工程、用禁 `useState` 逼出可测状态机、用 Chesterton's Fence 守住老系统历史意图、用 `JSON.parse` 式深模块把失控老码重新收回掌控。
3. **协同规模化靠的是“去掉肉体中转”与“晚宴级 Home Repo 粒度”**：Agent 进 Slack/Discord 直接 `@tag` PO 消灭 Meat Proxy，会议纪要喂进 Wiki；公司大了别强撑一个臃肿全员 Home Repo，按团队切出少量高信噪比 Home Repo。
4. **长程编排的秘诀是不让主上下文干脏活**：参考最新 `/ea` 架构，把文件修改全甩给后台子 Agent（顺带利用 Claude Code 后台运行期间主会话可安全 `/compact` 的技巧），再用“只写带日期和 Commit 的历史”的 Wiki 跨会话保鲜。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **在老项目/大功能交付后试跑一次“Comments Considered Harmful”试点审计**（切记先在单目录试点 + 棘轮推进，绝不单 PR 改全仓）：
  ```text
  Audit every code comment in `<target-directory>` (do NOT edit outside this directory yet).
  Classify each comment into one of four buckets:
  1. Tautology (repeats what the code already says) -> delete.
  2. Stale (outdated or contradicts current code / leftover prompt intent) -> delete.
  3. Excuse (justifies a hack, workaround, or lint suppression like eslint-disable) -> inspect callers/root cause, delete the excuse, and propose/file an issue to fix the underlying hack (or fix clean bugs directly if small and safe).
  4. Decision Record (non-obvious architectural or domain choice) -> check docs/adr/ for duplicates, migrate genuinely load-bearing decisions to a new ADR, and flag any missing domain terms for GLOSSARY.md.

  First report the breakdown and your top 3 highest-signal Excuse / Decision findings before applying edits.
  After cleanup, propose a ratcheted lint rule (pre-commit + CI) to prevent new inline comments without breaking untouched legacy files.
  ```
- [ ] **让 Grilling 默认纳入深模块架构视角**：如果所在项目已是长期维护仓（非抛弃式原型），在 `AGENTS.md` 追加一行导航指针：
  ```markdown
  - When running `/grill-with-docs` on production features, also load the `codebase-design` skill to surface seams and deep-module boundaries early.
  ```
- [ ] **抢救遗留代码库三步启动清单**：
  1. 访谈原作者或考古 Git/PR 历史，先把高危区域的 Chesterton's Fence 写成极简 `docs/adr/`；
  2. 校准核心业务名词入 `GLOSSARY.md`，让自然模块聚落浮出水面；
  3. 逐个抽出高变动子系统做成深模块 + 边界测试黑盒，再叠加上环路复杂度与依赖边界检查。
- [ ] **巨型需求防 Wayfinder 失控**：当发现初步探索已冒出 > 4–5 个潜在 Spec 时，果断停下，改把目的地收缩为原目标 `1/10` 处可上线验证的 Milestone 1，跑完拿反馈再开关联的 Map 2。

---

## 🔍 批判性思考 & 时效性提醒

- **“全局禁用 `useState`”在小型 UI 组件里的边际成本**：
  Q4 中 Matt 靠封禁 `useState` 治好了 Agent 在复杂交互页乱叠状态 hooks 的毛病，极具工程威力；但若一刀切连一个孤立的 `isTooltipOpen` 或单输入框草稿态也强制写 `useReducer` 样板，反而会制造另一种机械冗长。更稳妥的实践是：**对跨字段联动、异步状态机、多事件流页面（或自定义 Lint 检测到单组件 `useState` ≥ 2–3 个时）强制升级为 `useReducer` / XState**，简单原子展示态可按需留白。
- **环路复杂度（Cyclomatic Complexity）上限的“反向作弊”风险**：
  Q2 提议用环路复杂度倒逼 Agent 写出更简朴的代码，但无监督的 Agent 面对过严的 `complexity` Lint 时，常会通过把一个完整业务函数硬拆成 6 个毫无复用价值的私有浅函数（Shallow Helpers）来“刷绿检查”——恰好违背深模块原则。因此复杂度阈值必须配合 [053](./053-enforcing-module-boundaries-强制模块边界.md) 的深模块规范与 `/code-review` 人工/自动语义审查共同使用，避免机械拆碎。
- **让 Agent 进 Slack/Discord `@tag` PO 的权限与噪音治理**：
  Q12 消灭 "Meat Proxy" 的愿景极其诱人，但一旦多个后台 Agent 都在公共频道频繁 `@tag` 产品经理，很快会引发干系人告警疲劳（甚至泄露私有仓库源码片段进公共频道）。落地时务必结合 [OH-P08](./OH-P08-day3-morning-office-hours-第3天上午答疑实录.md) 的 **Turn-Based Batching** 思路：先让 Agent 内部自查 Wiki 与代码穷尽事实，把真正需要 PO 拍板的问题聚合成单条清晰结构化消息在专属频道发问。
- **从 `chief-of-staff` 到 `/ea` 的快速演化提醒**：
  本场录播时 `chief-of-staff` 还只是 1 个月龄的实验品，而短短数月内官方仓库已将其升级重命名为 `/ea` 并大幅精炼了“委托 + 纪年式共享 Wiki + 抽样自复盘”闭环——采用实验性 `skills/in-progress/` 目录下的技能时，务必关注 `.changeset/` 变动而非死记早期版本名称。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/ea/SKILL.md`（原 `chief-of-staff` 最新演进版）](https://github.com/mattpocock/skills/blob/main/skills/in-progress/ea/SKILL.md)
- [mattpocock/skills — `skills/engineering/to-spec/SKILL.md`（Step 2 接缝确认机制）](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`（Wayfinder 实践与已知边界）](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- [mattpocock/skills — `skills/engineering/ask-matt/SKILL.md`（全技能地图与底层词汇定位）](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- 延伸经典书籍：Michael Feathers — *Working Effectively with Legacy Code*；Adam Tornhill — *Your Code as a Crime Scene*
- 上一场答疑：[OH-P08 - Day 3, Morning: Office Hours（第3天上午答疑实录）](./OH-P08-day3-morning-office-hours-第3天上午答疑实录.md)
- 前日答疑：[OH-P07 - Day 2, Afternoon: Office Hours（第2天下午答疑实录）](./OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md)
- 相关主课：[046 拯救遗留代码库](./046-rescuing-a-legacy-codebase-拯救遗留代码库.md) · [093 棘轮机制消除历史技术债](./093-the-ratchet-棘轮机制消除历史技术债.md) · [103 全课程总结与结业寄语](./103-wrapping-up-全课程总结与结业寄语.md)
