# GLOSSARY — 全系列中英核心术语表

本文件沉淀 Matt Pocock — *Software Factories for Real Engineers* 全系列笔记中反复出现的核心工程术语与课程示例项目（Cadence）领域词汇。遵循课程本身的 `GLOSSARY-FORMAT.md` 原则：**只保留真正压缩沟通、消除歧义的承重术语，绝不堆砌实现细节与通用编程常识**。每完成新课笔记时同步增量维护。

---

## 一、AI Coding 工程方法论与工作流术语

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） | 首次出现 |
| :--- | :--- | :--- | :--- |
| **ADR (Architecture Decision Record)** | 极简决策记录（通常 1–3 句话），仅记录同时满足「难逆转 + 无上下文会令人困惑 + 存在真实权衡」的决定及其 *Why*，放在 `docs/adr/NNNN-slug.md`。 | `Spec`, `Session Diary`, `Meeting Notes` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Bounded Context** | DDD 限界上下文：共享同一套领域语言的语义边界；只有同一词在两个子域里确有不同合法含义时，才用 `GLOSSARY-MAP.md` 拆分。 | `Package`, `Folder`, `Microservice` | [014](./notes/014-pruning-the-glossary-精简术语表.md) |
| **Broken Windows（破窗效应）** | 代码注释、测试名、UI 文案或 ADR 中残留的旧术语与不一致命名；在 Agent 时代修复极廉价，应顺手清零以防污染后续会话上下文。 | `Tech Debt`（范围过泛） | [015](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **Cross-referencing（代码交叉核对）** | `domain-modeling` 在问答过程中主动对照源码、既有 `GLOSSARY.md` 与 ADR，当场指出“你说规则是 X，但代码实现是 Y”的冲突。 | — | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Glossary Pruning（术语表修剪）** | 定期审视并删减 `GLOSSARY.md` 中混入的实现细节、硬编码常量、通用编程词与非承重词条，使术语表变短的频率与变长一样高。 | `Doc Cleanup` | [014](./notes/014-pruning-the-glossary-精简术语表.md) |
| **Grilling（深度拷问对齐）** | 动工前由 Agent 沿着设计树逐层追问边界与取舍，直到人机达成共享理解（Shared Understanding）的交互式澄清流程。 | `Brainstorming`, `Chatting` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Load-bearing Term（承重术语）** | 真正承担领域沟通压缩作用的词汇——删掉后人机沟通会变啰嗦或出现歧义；不承重的词（如 `Void Seat`、`Access`）应果断剔除。 | `Buzzword`, `Keyword` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) / [014](./notes/014-pruning-the-glossary-精简术语表.md) |
| **Qualifying Generic Nouns（泛化名词限定）** | 同一上下文内通用名词（如 `Admin`）指代多种角色时，为全部变体显式加限定前缀（`Platform Admin` vs `Team Admin`），并在 `_Avoid_` 中封杀裸词。 | 裸用 `Admin`, `User`, `Status` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Scenario Testing（具名场景测试）** | 当人机沟通发涩（Crunchy）时，立即暂停抽象讨论，构造 4–6 个带具名角色（如 Priya / Liam / Ben）的具体边界情节压测规则，逼出概念缺口与代码 Bug。 | 泛泛举例 | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Ubiquitous Language（通用语言）** | 开发者、领域专家、代码符号、测试与 Coding Agent 共同遵守的唯一精确词汇表（承载文件为 `GLOSSARY.md`）。 | `CONTEXT.md`（v1.3.0 前旧名） | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |

| **ADR Pruning（ADR 修剪）** | 定期对照真实代码与三门槛审计 `docs/adr/`，直接删除不达标或已过时文件；被推翻的真实决策写入新 ADR 的 `Considered Options` 后删旧文件，避免 `Deprecated` 文件误导 Agent。 | `Status: Deprecated` 留档堆砌 | [016](./notes/016-pruning-adrs-精简ADR.md) |
| **GLOSSARY-MAP.md** | 多限界上下文仓库根目录的导航索引文件，声明各子域独立 `GLOSSARY.md` 路径与上下文交互关系，仅在单表修剪干净后仍有合法同名异义时启用。 | `CONTEXT-MAP.md`（v1.3.0 前旧名） | [018](./notes/018-qa-domain-language-领域语言答疑.md) |
| **Dumb Zone（愚蠢区）** | 单次会话上下文膨胀越过经验阈值（课程图示 `150k` tokens）后模型推理显著退化的区域；规划会话因每轮皆含高价值决策，无法靠 Compaction 压缩自救。 | 盲信标称最大上下文窗口 | [019](./notes/019-the-limits-of-one-session-单次会话的上下文极限.md) |
| **Fidelity Spectrum（保真度光谱）** | 源自 *Shape Up* 的 5 级规划投入阶梯：`Discussion` → `Breadboards` → `Wireframes` → `Prototyping` → `Working Code`；Agent 让原型廉价化，推动规划向 `Prototyping` 跃升。 | `Planmaxxing`（纯纸面过度规划） | [019](./notes/019-the-limits-of-one-session-单次会话的上下文极限.md) |
| **Wayfinder Map** | 挂在 Issue Tracker 上带 `wayfinder:map` 标签的单一父 Issue，作为跨会话规划的低分辨率索引（Index, not a store），只存目的地、一句话决策摘要与迷雾区，不堆砌正文详情。 | `Decision Map`（v1.1 前旧名）, `Store` | [020](./notes/020-charting-the-way-用Wayfinder绘制路线图.md) |
| **Decision Ticket** | Wayfinder Map 的子 Issue（体量匹配单个 `100K` token 会话），提出待解问题并以决策结案（分 `Grilling`/`Prototype`/`Research`/`Task` 四类），绝非产品施工切片。 | `Implementation Ticket`, `ready-for-agent` | [020](./notes/020-charting-the-way-用Wayfinder绘制路线图.md) |
| **Fog of War（战争迷雾）** | Map `Not yet specified` 区中记录的范围内、但尚无法清晰表述成票的未知区域；随上游决策落地逐步“毕业”转化为新 Ticket，直至通向 Destination。 | `Backlog`, `Out of scope` | [020](./notes/020-charting-the-way-用Wayfinder绘制路线图.md) |
| **Frontier（前沿）** | Wayfinder Map 中处于 Open + Unblocked + Unclaimed 状态的子票集合，代表当前“已知世界的边缘”，会话动手前须先 Assign 认领作为并发锁。 | 全部 Open Issues | [020](./notes/020-charting-the-way-用Wayfinder绘制路线图.md) |
| **HITL / AFK** | 区分必须人类实时对话拍板（Human-in-the-Loop：`Grilling`、`Prototype`，严禁 Agent 自问自答）与 Agent 独立后台推进（Away From Keyboard：`Research` 子 Agent、自动 `Task`）的调度模式。 | 让 Agent 替人类回答 HITL 票 | [020](./notes/020-charting-the-way-用Wayfinder绘制路线图.md) |
| **Context Pointer（上下文指针）** | 在 Map `Decisions so far` 或调研工单评论中只保留一行精炼结论并附链接指向详细工单或临时分支文档的低分辨率引用机制，避免下游会话全量装载历史文本。 | 整段粘贴调研报告进 Issue/Map | [022](./notes/022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) |
| **Throwaway Research Branch（临时调研分支）** | 命名如 `research/<name>`、专用于存放带原始出处的完整 Markdown 调研报告的远端分支，推送但不开 PR、永不合并进主干，以防短保质期文档污染仓库。 | `Feature Branch`, `Docs Branch` | [022](./notes/022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) |
| **Fog Graduation（迷雾毕业）** | 当某张工单的决议让 `Not yet specified` 中的模糊区域变得可精准表述时，将其从迷雾区移除并自动孵化为正式子工单（附阻塞依赖）的地图动态演化机制。 | 提前预切全部模糊待办 | [024](./notes/024-grilling-ticket-solution-拷问决策工单实战解答.md) |
| **Smart Zone（聪明区）** | Coding Agent 上下文占用处于低水位、注意力聚焦且推理质量最优的工作区间（与 `Dumb Zone` 相对）；单会话只解一票再 `/clear` 是常驻 Smart Zone 的核心纪律。 | 塞满上下文再 `/compact` | [024](./notes/024-grilling-ticket-solution-拷问决策工单实战解答.md) |
| **Wrong Fidelity（错位保真度决策）** | 在仅有纸面调研、缺乏真实动手或原型反馈的低保真阶段，过早对高不确定性外部选型做出永久性承诺的决策失误；应降级为「暂定试跑 + 设客观原型门槛 + 预设兜底方案」。 | 纸面锁死供应商 | [026](./notes/026-grilling-ticket-2-solution-拷问决策工单2实战解答.md) |
| **Prototypemaxxing（原型驱动探路）** | Wayfinder 官方核心策略（与 `Planmaxxing` 相对）：不在纸面上一次性画死庞大瀑布计划，而是用低成本、目标单一且带明确通过标准的微型原型工单尽早暴露真实约束，动态驱动地图生长。 | `Planmaxxing`, `Waterfall Planning` | [026](./notes/026-grilling-ticket-2-solution-拷问决策工单2实战解答.md) |
| **Wizard（交互式配置向导）** | 由 model-invoked `wizard` Skill 基于固定只读库 `template.sh` 生成的交互式 Bash 脚本（默认阅后即焚），在本地独立终端打开浏览器 URL、指引点击、盲输入采集凭据并幂等写入 `.env` 或 GitHub Secrets，实现密钥不进 LLM 上下文。 | `Setup Doc`, 在聊天框倒操作清单 | [027](./notes/027-task-ticket-任务型工单与Wizard技能.md) |
| **Model-Invoked Skill（模型自主调用技能）** | 未设置 `disable-model-invocation: true` 的 Skill（如 `wizard`），既可用户显式调用，也能由 Agent 根据 `description` 触发词与负面边界约束（`Don't invoke this for ...`）在合适时机自主唤起。 | `Slash-only Command` | [027](./notes/027-task-ticket-任务型工单与Wizard技能.md) |
| **Secret-Free Verification（零泄露配置验活）** | 人工配完 `.env` 后，由 Agent 不读取/不打印明文进上下文，通过本地脚本实际解析密钥格式、真实请求外部 API 并配假 Key 负对照（`200` vs `401`）验活，专抓如 PTY `4,095` 字符静默截断等隐蔽配置缺陷。 | `cat .env` 直接打印核对 | [028](./notes/028-task-ticket-solution-任务型工单实战解答.md) |
---

## 二、课程实战项目（Cadence）领域词汇速查

> 课程贯穿一个名为 **Cadence** 的视频课程平台实战仓库（`cohort-005-project`），下表汇总截至当前笔记沉淀的 Cadence 最终校准词汇，便于阅读后续课次时快速对照。

| 英文术语 | 中文释义（Cadence 业务语境） | 应避免混用（`_Avoid_`） | 出现 / 校准课次 |
| :--- | :--- | :--- | :--- |
| **Student** | 在 Cadence 平台上学习课程的人（因代码存量 180 vs 8 击败 `Learner`）。 | `Learner`, `User` | [015](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **Instructor** | 创建并拥有课程、可查看已注册学员花名册的讲师。 | `Teacher`, `Author`, `Creator` | [015](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **Platform Admin** | 运营 Cadence 平台的内部员工，唯一有权审批 `Refund Request` 的角色。 | `Admin (on its own)`, `the team`, `Staff` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Team Admin** | 购买并管理 `Team Licence` 的学员，对 `Refund Request` 无审批权。 | `Admin (on its own)` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Enrollment** | 学员在某门课程上的学习资格（每名学员每门课至多一个，不论来自自购还是团队 Seat）。 | `Place on a course`, `Access` | [015](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **Lapsed** | 曾因退款失去课程 `Enrollment`、但仍保留学习进度记录的学员（讲师花名册徽章）。 | `Inactive Enrollment` | [015](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **Watched** | 学员在一门课程中实际播放过的视频总秒数（各课最远播放进度之和），而非点开的课节数。 | `Viewed`, `Progress` | [015](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **Purchase** | 针对一门课程的单次付款，分为 `Individual Purchase` 与 `Team Licence` 两类。 | `Order`, `Transaction` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Individual Purchase** | 学员为自己购买的 `Purchase`，直接授予买方 `Enrollment`。 | — | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) / [015](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **Team Licence** | `Team Admin` 为他人购买的 `Purchase`，授予若干 `Seats` 而非买方本人的 `Enrollment`。 | `Team purchase`, `Bulk purchase` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) / [015](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **Seat** | `Team Licence` 上的单个名额，学员认领后可获得课程 `Enrollment`。 | `Coupon`, `Code`, `Voucher` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Unclaimed Seat** | 尚未被任何学员认领的 `Seat`（`Open Refund Request` 期间会被冻结不可认领）。 | `Void Seat`（已否决） | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Claimed Seat** | 已被某学员认领的 `Seat`，归属该学员；含任一 `Claimed Seat` 的 `Team Licence` 不可退款。 | — | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Refund Request** | 买方针对某笔具体 `Purchase` 提交的退款申请（含原因），状态分为 `Open` / `Approved` / `Declined`。 | `Refund`（指款项本身）, `Cancellation`, `Reversal`, `Chargeback` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Refund** | `Refund Request` 获批后实际退回买方的全额款项，状态分为 `Pending` / `Issued` / `Failed`。 | `Reversal`, `Chargeback`, `Cancellation` | [013](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) |
| **Watch Limit** | 超过该 `Watched` 时长后即不再允许申请退款的阈值概念（不把具体小时数写死在文档中）。 | `Watch cap`, `Viewing threshold` | [015](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **Notification** | Cadence 发送给某人的消息，用于告知对方“某件与他相关的事情已经发生”（v1 仅限他人或系统触发的事件）。 | `Alert`, `Message`, `Activity` | [022](./notes/022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) |
| **Notification Feed** | 用户在 Cadence 应用内部查看所有 `Notification` 的入口与界面区域。 | `Inbox`, `Activity feed` | [022](./notes/022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) |
| **Discussion Question** | 除该课程所属 `Instructor` 之外的任何人在某课节下发表的顶层评论（加前缀限定以防与未来 Quiz Question 撞词）。 | `Question`（裸词）, `Comment` | [024](./notes/024-grilling-ticket-solution-拷问决策工单实战解答.md) |
| **Discussion Reply** | 对某条 `Discussion Question` 发表的回复（当前代码架构仅支持一层深度）。 | `Reply`（裸词）, `Answer` | [024](./notes/024-grilling-ticket-solution-拷问决策工单实战解答.md) |
