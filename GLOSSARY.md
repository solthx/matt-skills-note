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
| **Primary Source（一手证据源）** | 相对于容易失真的二手文字总结，保留在独立抛弃分支（`prototype/<name>` 或 `research/<name>`）上永不合并 `main` 也不删除的可运行原型或原始调研报告，供下游实施 Agent 通过 Context Pointer 随时查阅复用。 | `Archive`, 阅后即删原型代码 | [029](./notes/029-prototype-ticket-原型工单.md) |
| **Throwaway Prototype（一次性验证原型）** | 为回答单一明确设计或技术问题而编写的非生产代码：跳过单测、防御性打磨与过度抽象，显式呈现关键状态；结论入主线与地图，代码留在 `prototype/<name>` 隔离分支永不合入 `main`。 | `MVP`, `First Draft`, `Sales Demo` | [029](./notes/029-prototype-ticket-原型工单.md) |
| **Sub-shape A（宿主页面嵌入原型）** | `prototype/UI.md` 首选形态：通过 `?variant=` 与悬浮底部切换栏将 3–5 个结构级差异的 UI 变体直接挂载到现有真实业务页面，借助真实侧边栏、数据与密度评审设计，避免真空路由失真。 | `Blank Sandbox Route`（仅作无宿主时的 Sub-shape B 兜底） | [032](./notes/032-finish-the-map-solution-完成Wayfinder地图实战解答.md) |
| **Fidelity Drop（主动保真度降维）** | 当高保真 UI 原型已锁定布局与交互主干、仅剩纯策略抉择（如历史通知留存窗口）时，果断从耗 Token 的代码原型切回几十秒即可拍板的低保真纯文本多选项讨论。 | 纯逻辑问题仍继续烧 Token 改原型代码 | [032](./notes/032-finish-the-map-solution-完成Wayfinder地图实战解答.md) |
| **Decision Exhaustion（决策疲劳）** | 在多轮冗长 Grilling 中因 Agent 单次抛出过多长段落提问导致人类注意力过载、倾向机械点“同意”的风险；需通过限制每轮问题数量/篇幅或降低模型推理冗长度加以缓解。 | 无脑连点 `I agree` 跳过审查 | [032](./notes/032-finish-the-map-solution-完成Wayfinder地图实战解答.md) |
| **Spec (Specification)** | 跨会话开发的单一决策快照（由 `/to-spec` 无追问综合生成），记录问题、方案、用户故事、测试 Seam 与 Out of Scope；交付后即用即弃，长期规则沉入 `GLOSSARY.md` 与 ADR。 | `PRD`（v1.1 前旧名 `/to-prd`）, `Living Doc` | [033](./notes/033-spec-to-implement-从Spec到实现.md) |
| **Tracer Bullet Ticket（曳光弹工单）** | 贯穿全技术层（Schema、API、UI、测试）的窄而完整的功能切片，体量适配单次干净会话且完成后即可独立演示验证，每张票显式声明其阻塞边。 | `Horizontal Slice`, `Layer-by-layer Task` | [033](./notes/033-spec-to-implement-从Spec到实现.md) |
| **Context Pointers（上下文指针）** | 编排器与子 Agent 之间传递的轻量引用（Spec/工单编号、共享探索笔记路径、原型分支名、前置 Commit），替代大段粘贴以保持各会话窗口精简。 | `Copy-paste Summary` | [033](./notes/033-spec-to-implement-从Spec到实现.md) |
| **Task Graph & Blocking Edges（任务图与阻塞边）** | `/to-tickets` 为实现工单声明的 DAG 依赖边，使 `/implement-spec` 动态计算 Frontier 并行调度，而非按列表序号串行执行。 | `Flat Checklist`, `Linear Step List` | [034](./notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) |
| **Integration Branch（集成分支）** | `/implement-spec` 为整份 Spec 创建的单一汇总分支；各 Implementer 子 Agent 在独立 git worktree 内以 TDD 完成后快进合入此分支，最后统一运行双轴 `code-review`。 | `Direct to main` | [034](./notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) |
| **Seam（测试接缝）** | 隔离外部副作用或核心边界的接口切口（如 Server `Notifications` Port + Knock/Fake/No-op 适配）；在 `/to-spec` 落笔前先由人敲定最少且尽可能高层的 Seam，供后续 `/tdd` 与 `/code-review` 锚定。 | `Mock Everywhere`, `Implementation Detail Test` | [034](./notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) |
| **Prefactoring（前置重构）** | 遵循 "Make the change easy, then make the easy change"，排在首条功能切片之前、严格不改变外部行为的独立代码整理工单。 | `Big Bang Refactor`, `Mixing refactor into feature` | [034](./notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) |
| **Hill-Climbing Loop（爬山调试闭环）** | 向 Agent 同时提供完整报错真相与安全可反复执行的验证按钮（如幂等开发态脚本/`curl`），使其在「执行 → 读错 → 修正 → 重跑」中自动收敛到可用解。 | `Human Copy-Paste Relay` | [034](./notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) |
| **Mixed-Fidelity Strategy（混合保真度策略）** | 对高歧义核心交互投入高保真原型与精细人工反馈（如通知铃铛 Popover 变体 A2），对常规局部（如 `/settings` 开关卡片）保持低保真文字约束以释放 Agent 创造力。 | `Uniform High Fidelity`, `Prototyping Everything` | [034](./notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) |
| **One-Shot / Ship First（一杆交付 / 先写再对齐）** | 面向极小 diff（审查极快、错位重来成本趋近于零，如改样式/文案/图标/修单测）的零前置对齐模式：直接让 Agent 产出代码，看到 diff 后再校准。 | `Vibe Coding`, `Grilling Tiny Diffs` | [035](./notes/035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md) |
| **Escape Hatch（逃生舱机制）** | `/wayfinder` 在日常工作流中的定位：不作默认入口，而是单会话 `/grill-with-docs` 滑向 Dumb Zone 或迷雾超预期时的平滑升级通道。 | `Default Entry Point` | [035](./notes/035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md) |
| **Automated Checks（自动化确定性检查）** | 三层质量刹车的最底层，通过单元测试、类型检查、Linter 等确定性脚本校验代码质量；仅消耗 CPU 周期、不消耗 Token，可高密度堆叠。 | `Automated Review`（不要与 LLM 评审混为一谈） | [036](./notes/036-the-three-kinds-of-review-三种代码评审层级.md) |
| **Automated Review（自动化智能评审）** | 三层质量刹车的中间层，采用 LLM-as-a-Judge 模式在干净上下文中用独立 Agent 审阅 Diff（如 `/code-review`），以低 Token 成本在人类介入前拦下规范与 Spec 偏差。 | `CI Lint`, `Static Analysis` | [036](./notes/036-the-three-kinds-of-review-三种代码评审层级.md) |
| **Human Review（人类评审）** | 三层质量刹车的顶层，由人类工程师按可逆性与风险优先级把关代码，并将高频发现反向沉淀回 Automated Review 规则与 Automated Checks。 | 无差别逐行精读所有 AI PR | [036](./notes/036-the-three-kinds-of-review-三种代码评审层级.md) |
| **One-Way Door / Two-Way Door（单向门 / 双向门）** | 源自 AWS 的 PR 变更可逆性判定：双向门可低成本回滚；单向门涉及数据丢失、成本、安全隐私、不可撤回外部动作（如群发邮件）、公共库破坏性变更或已承载用户数据的数据库迁移。 | 笼统的“高危/低危” | [037](./notes/037-the-pr-skill-PR技能设计与合并风险评估.md) |
| **Blast Radius（爆炸半径）** | 与 Door 类型正交的合并风险维度，评估变更出错后会波及多大系统/用户面及连锁后果（如隐私泄露、布局偏移、下游消费者崩溃），与 Door 组合决定 Human Review 优先级。 | `Door Type`（可逆性 ≠ 影响范围） | [037](./notes/037-the-pr-skill-PR技能设计与合并风险评估.md) |
| **Diff-Sketch（结构化差异草图）** | 借鉴 Humanlayer `show-me` 的最小可视化表达法：用带 `+`/`-` 的组件树、文件树、调用栈、伪代码或 Schema 摘要呈现 PR 骨架，让审阅者在开原始 Diff 前秒懂变更意图。 | 长篇散文摘要, 贴原始 `git diff` | [037](./notes/037-the-pr-skill-PR技能设计与合并风险评估.md) |
| **Two-Axis Code Review（双轴代码审查）** | `/code-review` 的并行审查架构：同时派生互不污染上下文的 **Standards（是否写合规）** 与 **Spec（是否符合需求）** 两个子 Agent，分轴汇报且严禁跨轴合并重排。 | 单轴综合打分 Review | [040](./notes/040-the-code-review-skill-双轴代码审查技能.md) |
| **CODING_STANDARDS.md** | 专供 `/code-review`（Standards 轴）读取的仓库代码规范文档，刻意对 `/implement` 隐藏以落实“`/implement` 靠 `AGENTS.md` 先跑通，`/code-review` 靠 `CODING_STANDARDS.md` 再打磨”。 | 把全部代码风格规则塞进 `AGENTS.md` | [040](./notes/040-the-code-review-skill-双轴代码审查技能.md) |
| **Smell Baseline（代码坏味道基线）** | `code-review/SKILL.md` 内置的 12 条 Martin Fowler 代码坏味道清单（源自 *Refactoring* 第 3 章），作为仓库规范的下层兜底；仓库显式规范永远覆盖基线，且 Smell 仅为启发式判断。 | 硬性规范违规（Hard Violation） | [040](./notes/040-the-code-review-skill-双轴代码审查技能.md) |
| **Proactive Auto-Fix Review（主动修复式审查）** | 要求自动化评审 Agent 对明确的规范/Spec 缺陷直接改代码并通过验证，仅将含糊或需拍板的边界决策升级给人类的协作模式，旨在提升 Human Review Speed。 | `Comment-only Review Bot`（只留评不动手） | [041](./notes/041-testing-out-the-code-review-skill-试用代码审查技能.md) |
| **Make It Matter（让审查产生复利）** | 人工 Code Review 的第三透镜（与 `Speed`、`Priority` 并列）：将评审意见反向固化进确定性检查与审查规范，实现“永不对 Agent 留两次相同评论”。 | 单纯修完当前 PR 就合并 | [043](./notes/043-why-retro-为什么需要复盘技能.md) |
| **Retrospective / `/retro`（环境复盘技能）** | 仅由用户显式触发（`disable-model-invocation: true`）的只提议型技能，通过审计本地会话日志（及可选 PR 评论）提出对 Agent 工作环境（导航、护栏、规范、工具、信息源）的改进方案，而非直接改业务代码。 | `Memory System`, `Auto-fixer` | [043](./notes/043-why-retro-为什么需要复盘技能.md) |
| **Mechanical Violation vs Judgement Call（机械违规 vs 主观判断）** | `/retro` 分配防线的核心分诊标准：固定语法/禁用 API/文件位置等机械违规一律落入确定性检查（Lint/Hook/CI）；跨文件一致性等工具无法判定的主观判断才写入 `CODING_STANDARDS.md` 交给审查 Agent。 | 把所有约束全堆进 `CLAUDE.md` | [043](./notes/043-why-retro-为什么需要复盘技能.md) |
| **Navigation Pointer（导航指针）** | 写入 `AGENTS.md`/`CLAUDE.md`（或超千行 `CODING_STANDARDS.md`）中的超短路径指引，指向真正的深层文档或关键模块，减少 Agent 摸索耗时同时避免全量污染上下文。 | 把完整规范正文塞进 `AGENTS.md` | [043](./notes/043-why-retro-为什么需要复盘技能.md) |
| **Agents Suffer in Silence（Agent 静默受苦）** | Coding Agent 不会主动抱怨糟糕的仓库脚手架、缺失护栏或破损工具，只会默默多发工具调用绕路；因此必须定期用 `/retro` 读原始会话日志暴露环境短板。 | 假设“任务成功 = 环境健康” | [043](./notes/043-why-retro-为什么需要复盘技能.md) |
| **In-Repo Bad Examples（主干反面教材效应）** | 仓库 `main` 分支存量代码里残留的旧惯例（如横幅注释、测试裸插库）；Agent 在缺乏相反规则时会主动效仿存量代码，因此新增规范时必须同步清理主干坏范例。 | 只写规范文档不清理旧代码 | [045](./notes/045-trying-out-retro-solution-试用复盘技能实战解答.md) |
| **Branded Types（TypeScript 品牌类型）** | 利用 TypeScript 类型系统附加唯一品牌标记，将易混淆的原始类型（如 `PlainText` 与 `Markdown`）升级为编译期互斥的名义类型，把脆弱的注释约束转化为 `tsc` 确定性防线。 | 用裸 `string` + 注释提醒 | [045](./notes/045-trying-out-retro-solution-试用复盘技能实战解答.md) |
| **Vibe Coding（氛围编程）** | 不看代码、不审 Diff、一路 `Accept All` 仅靠结果感受驱动 AI 写代码的做法；适合一次性周末玩具，用于长期线上系统会迅速制造高危遗留代码库。 | `AI-assisted engineering`（有人工战略把关的工程协作） | [046](./notes/046-rescuing-a-legacy-codebase-拯救遗留代码库.md) |
| **Tactical vs. Strategic Programming（战术编程 vs 战略编程）** | 源自 Ousterhout（2018）：战术编程（中士）只求眼前功能跑通，战略编程（将军）维持代码库长期健康与可变更性；AI 时代 Agent 默认只做战术，人类必须承担战略。 | `Over-engineering`（无必要过度抽象） | [046](./notes/046-rescuing-a-legacy-codebase-拯救遗留代码库.md) |
| **Tactical Tornado（战术龙卷风）** | 源自 Ousterhout（2018），指代码产出极快却完全只做战术开发、在身后留下一片架构废墟的高产程序员——精准映射缺乏人类战略引导的 Coding Agent。 | `10x Engineer` | [046](./notes/046-rescuing-a-legacy-codebase-拯救遗留代码库.md) |
| **Tautological Test（同义反复测试）** | 仅复述实现代码或断言内部静态常量（如 `assert.equal(MAX_RETRIES, 3)`）、未验证任何真实行为的低价值结构敏感测试；治本之道是靠深模块设计让烂测试无法写出。 | `Behavioral Test` | [047](./notes/047-a-language-for-good-codebases-好代码库的通用语言.md) |
| **Module（模块）** | `codebase-design` 核心词：任何拥有接口与实现的代码单元，刻意保持尺度无关（函数、类、包或跨层切片）。 | `unit`, `component`, `service` | [047](./notes/047-a-language-for-good-codebases-好代码库的通用语言.md) |
| **Interface（接口）** | 调用方为正确使用某模块而必须了解的全部事实：除类型签名外，还包括不变量、调用顺序约束、错误模式、必填配置与性能特征。 | `API`, `signature`（仅指类型表面，过窄） | [047](./notes/047-a-language-for-good-codebases-好代码库的通用语言.md) |
| **Depth / Deep vs. Shallow Module（模块深度 / 深浅模块）** | 接口处的行为杠杆率——调用方或测试每学习一单位接口所能撬动的行为量；小接口藏厚行为为深模块，接口复杂度接近实现为浅模块（刻意拒绝行数比定义）。 | 按“实现行数 / 接口行数”机械衡量 | [047](./notes/047-a-language-for-good-codebases-好代码库的通用语言.md) |
| **Leverage（调用杠杆）** | 调用方与测试从深模块获得的收益：以极小接口学习成本撬动高价值行为，一套实现在 N 处调用点与 M 个测试中持续复利。 | — | [047](./notes/047-a-language-for-good-codebases-好代码库的通用语言.md) |
| **Locality（维护局部性）** | 维护者（含 Agent）从深模块获得的收益：变更、Bug、领域知识与验证全部收敛在单一模块内，改一次即修复所有调用方。 | 逻辑散落复制到多处调用方 | [047](./notes/047-a-language-for-good-codebases-好代码库的通用语言.md) |
| **The Deletion Test（删除测试）** | 辨别浅模块是否应删除的试金石：想象删掉模块并内联其实现，若复杂度消失则属纯透传应删除；若复杂度在 N 处调用方重现则说明它在承重（应保留或加深）。 | 仅凭“文件短小”误删合法共享模块 | [048](./notes/048-searching-for-shallow-modules-寻找浅模块练习.md) |
| **Adapter（适配器）** | 源自 Ports & Adapters：坐落在 Seam（接缝）处、负责满足接口契约的具体角色实现（如 `Live Database` vs `Test Database`、`Real Time` vs `Fake Time`）；强调插槽角色而非代码体量。 | 在非接缝语境下混替 `Implementation` | [050](./notes/050-seams-and-adapters-接缝与适配器.md) |
| **One-Adapter vs. Two-Adapter Seam Rule（双适配器真实接缝原则）** | `codebase-design` 接缝纪律：只有一个 Adapter 的接缝只是假想接缝（多余间接跳转），至少存在两个合理 Adapter（通常为生产实现 + 测试替身）才值得切出真实接缝。 | 预防性提前为单一实现强加接口层 | [050](./notes/050-seams-and-adapters-接缝与适配器.md) |
| **Clock Seam（时钟接缝）** | 将函数内部对 `new Date()` / `Date.now()` 的隐式读取提升为显式 `now: Date` 参数，使时间窗口与聚合计算成为纯确定性函数，彻底摆脱脆弱的全局 `vi.useFakeTimers()`。 | 滥用 `vi.useFakeTimers()` | [051](./notes/051-making-legacy-code-testable-让遗留代码可测试.md) |
| **Local-Substitutable Dependency（本地可替代依赖）** | `codebase-design/DEEPENING.md` 依赖四分类之一：拥有真实本地替身（如内存 SQLite `createTestDb()`、PGLite、内存文件系统）的依赖；测试时直接注入本地替身，无需额外抽象单实现 Repository 接口。 | 为单实现数据库强写 Mock Repository | [051](./notes/051-making-legacy-code-testable-让遗留代码可测试.md) |
| **Mutation Testing（变异测试 / 故障注入自检）** | 测试完成后刻意逐一向生产代码植入真实业务逻辑 Bug（如 `052` 注入 12 处变异），验证测试套件能否真正变红捕错，专门揪出只刷行覆盖率却漏测核心边界的测试盲区。 | 盲信 Line Coverage 百分比 | [052](./notes/052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md) |
| **Hypothetical Seam vs Real Seam（假想接缝 vs 真实接缝）** | 判断抽象是否过度的硬标准：背后只有一个适配器（如仅有一套数据库实现）的接口属于徒增间接层的假想接缝；至少有两个真实适配器（生产库 + 内存测试库，或真实时钟 + 固定日期）才构成真实接缝。 | 无脑套用 Repository / DI 样板 | [052](./notes/052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md) |
| **Entry Points, Not a Barrel（多入口文件而非桶文件）** | `/setup-ts-deep-modules` 的公共面设计原则：模块根目录下的所有文件均视为公共入口（如 `index.ts`、`client.ts`、`index.server.ts`），鼓励按端/职责拆小入口，反对用一个大 `index.ts` 桶文件全量转导出子树。 | `Barrel File`（全量 re-export 桶文件） | [053](./notes/053-enforcing-module-boundaries-强制模块边界.md) |
| **Path-Depth Visibility（路径深度可见性）** | 在缺少原生包私密机制的 TypeScript 中，用 `dependency-cruiser` 正则按路径深度划分可见性：`<root>/<pkg>/*` 根目录为公有入口，任意子目录（如 `lib/`、`tests/`）自动私有，新增子目录免改配置。 | 手动维护每个模块的导出白名单 | [053](./notes/053-enforcing-module-boundaries-强制模块边界.md) |
| **Tests-Through-Entrypoints（测试走公共入口铁律）** | `dependency-cruiser` 核心 `error` 规则：连模块自身的 `tests/` 目录也禁止导入自己的 `lib/` 内部文件，只能经由公共根入口测试，从物理上根治 AI 绕过接口测私有实现的顽疾。 | 单元测试直接 `import` 模块私有 helper | [053](./notes/053-enforcing-module-boundaries-强制模块边界.md) |
| **Prove the Rules Bite（验证规则能咬人）** | 配置任何静态边界或架构检查后的强制负向验收动作：必须针对每一条规则（含定制规则）亲自植入一次真实违规，亲眼看到工具报红拦截再撤销复绿，防止“代码改干净了但护栏漏写”。 | 规则写完跑一次全绿即默认生效 | [053](./notes/053-enforcing-module-boundaries-强制模块边界.md) |
| **Interface-Hiding vs Layering（接口隐藏 vs 分层依赖）** | 两类正交的模块边界规则：接口隐藏管 **HOW**（必须走根入口、禁碰子目录内部）；分层管 **WHICH**（哪个业务模块允许依赖哪个模块），前者应默认开启、后者按需渐进添加。 | 把接口封装与全库分层规则混在一起一次过度设计 | [053](./notes/053-enforcing-module-boundaries-强制模块边界.md) |
| **Dual-Layer Boundary Defense（双层边界防线）** | 用确定性 **Automated Checks**（`dependency-cruiser`）拦截越界导入，再叠加 **Automated Review**（在 `CODING_STANDARDS.md` 写明架构意图并由 `/code-review` 审 Diff），防止拥有写权限的 Agent 偷改 Linter 配置作弊。 | 单靠 Linter 配置防范 Agent 绕过约束 | [054](./notes/054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) |
| **Incremental Boundary Ratcheting（渐进式边界棘轮）** | 遗留代码库演进策略：不强求首日全库禁绝 `routes -> db`，每抽离迁入一个深模块就往 `.dependency-cruiser.cjs` 锁死对应路由，使架构洁净度只进不退。 | 存量老仓库第一天全局封禁导致 CI 全红 | [054](./notes/054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) |
| **Deepening Opportunity（模块加深机会）** | 将接口几乎与实现一样宽的浅模块或散落多处的逻辑，收拢为“小接口 + 厚实现 + 清晰接缝”深模块的高杠杆重构候选，由 `/improve-codebase-architecture` 经 YAGNI 热点筛选与 Deletion Test 产出。 | `General Cleanup`, `Refactoring` | [055](./notes/055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) |
| **Scope Before You Scan / YAGNI Hot Spots（热点优先扫描）** | `/improve-codebase-architecture` 未指定目标时的范围收敛原则：先扫描近期 `git log --oneline` 定位高频变动热区，不为长期无人修改的冷代码做无回报重构。 | 全仓地毯式静态重构 | [055](./notes/055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) |
| **Load-bearing Rejection ADR（承重否决记录）** | 在架构审查中工程师因长期有效的业务/工程约束否决某项加深建议时，当场沉淀的极简 ADR，用于防止未来扫描反复重提同一建议。 | 口头跳过或记录“现在没空”等临时理由 | [055](./notes/055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) |
| **Plain-Value Seam（纯值接缝）** | 将 HTTP `Request`/Cookie 解析隔离在薄入口层，向核心深模块仅传入纯数据值（如 `Person`/`Viewer`），从而让核心业务逻辑测试彻底零 `Request`、零 Session Mock。 | 把 `Request` 对象直接透传进业务深模块 | [056](./notes/056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md) |
| **AI-Navigability（AI 可导航性）** | 通过深模块、高 Locality 与显式领域命名，使 Coding Agent 以极少文件跳转和低 Token 消耗即可精准定位规则、安全修改且不漏改散落副本的代码库结构品质。 | 盲目拆分过细小函数导致四处跳转 | [056](./notes/056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md) |
| **Design It Twice（多路并行接口设计）** | 源自 John Ousterhout *APOSD*，在 AI 时代通过并行派发 3+ 独立上下文子 Agent（按极简、灵活、高频调用者等互斥约束）设计截然不同的深模块接口，按 Depth/Locality/Seam 对比并融合出最优解（见 `DESIGN-IT-TWICE.md`）。 | 直接接受 Agent 给出的首个接口草案 | [057](./notes/057-implement-spec-for-refactors-用implement-spec做架构重构.md) |
| **Walking Up the Hill（持续爬坡式架构保养）** | 在日常功能迭代间隙穿插周期性模块加深与架构维护，持续提升代码库 AI 可导航性与测试含金量，避免堆积到失控后搞高风险大爆炸重写。 | `Big Bang Rewrite`, 只堆功能不还架构债 | [057](./notes/057-implement-spec-for-refactors-用implement-spec做架构重构.md) |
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
| **Seen vs Read（通知已看 vs 已读）** | Cadence `Notification Feed`（基于 Knock）的正交双状态：`seen` 表示打开铃铛弹层即清零红点角标（`unseen_count`），`read` 表示点击或勾选具体通知后消除蓝点并扣减 `unread_count`。 | 混用 `seen` 与 `read` | [030](./notes/030-prototype-ticket-solution-原型工单实战解答.md) |
| **Notification Preference Category（通知偏好类别）** | Cadence `/settings` 中的 6 大 `category × channel` 偏好开关（按用户实际能力动态显隐，v1 仅用 `in_app_feed`，除 `Enrollments` 外默认全开，服务端采用读后合并写入防整块覆盖）。 | 按静态 Role 枚举写死开关或整块覆写偏好集 | [032](./notes/032-finish-the-map-solution-完成Wayfinder地图实战解答.md) |
| **Discussion Question / Discussion Reply** | Cadence 课程讨论区的提问与回复；新提问通知课程 `Instructor`（讲师本人发帖除外），新回复仅通知原提问者（作者自回除外），评论删除时对应 Notification 同步归档消失。 | `Comment`（不区分提问/回复触发规则的泛称） | [034](./notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) |
| **Bookmark** | `Student` 对单个 `Lesson` 的收藏标记（每名学员每节课至多一个），汇总展示在 `/saved` 页面。 | `Favorite`, `Star` | [039](./notes/039-running-the-pr-skill-solution-运行PR技能实战解答.md) |
| **Note** | `Student` 针对单个 `Lesson` 撰写的个人学习笔记（每名学员每节课至多一条，清空正文即删除），严格私密归属撰写学员本人，讲师不可查看。 | `Comment`, 公开备注 | [039](./notes/039-running-the-pr-skill-solution-运行PR技能实战解答.md) |
| **Purchasing-Power Price** | 按买方所在国家提供的购买力折扣价（与原价 Purchase 区分，用于判断是否触发 `Country Lock`）。 | `PPP price`, `regional price` | [057](./notes/057-implement-spec-for-refactors-用implement-spec做架构重构.md) |
| **Country Lock** | 以 `Purchasing-Power Price` 购买的 `Purchase` 仅限在购买国使用的规则（仅保留纯领域定义于 `GLOSSARY.md`；`ADR-0013` 补充规定 `Team Licence` 仅在认领 `Seat` 时校验）。 | `PPP block`, `geo-block`, `region lock` | [057](./notes/057-implement-spec-for-refactors-用implement-spec做架构重构.md) |
| **Person** | Cadence 权限模块（`app/modules/permissions/person.server.ts`）中代表当前已登录用户身份的领域词，替代违和的技术词 `Viewer`。 | `Viewer`, `User` | [057](./notes/057-implement-spec-for-refactors-用implement-spec做架构重构.md) |
