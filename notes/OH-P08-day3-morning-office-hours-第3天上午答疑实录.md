# OH-P08 - Day 3, Morning: Office Hours（第3天上午答疑实录）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `P08 Day 3, Morning _ Office Hours.mp4` |
| **视频时长** | `47:32` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `vector`（本地实验技能）、`grilling`、`domain-modeling`、`GLOSSARY-MAP.md`、`pr`（内置 `show-me`）、`writing-for-agents`、`wayfinder`、`setup-matt-pocock-skills`、`ask-matt` |
| **前置 / 关联课次** | 上一场答疑：[OH-P07 Day 2 Afternoon Office Hours](./OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md) ｜ 下一场答疑：[OH-P09 Day 3 Afternoon Office Hours](./OH-P09-day3-afternoon-office-hours-第3天下午答疑实录.md) ｜ 关联主课：[018 领域语言答疑](./018-qa-domain-language-领域语言答疑.md) · [037 PR 技能与 Diff-Sketch](./037-the-pr-skill-PR技能设计与合并风险评估.md) · [059 精简编码规范](./059-pruning-coding-standards-精简编码规范文档.md) · [073 信任阶梯](./073-our-factorys-goal-软件工厂的目标与信任阶梯.md) |
| **一句话结论（TL;DR）** | Cohort 005 最后一天上午答疑：以 `21,000` 行新功能中 `20%` 为注释的定量审计坐实**“代码注释是 Agent 合理化坏捷径的遮羞布”**，首次公开并现场演示面向非编码知识工作的 **`VECTOR` 6 步委托法**（含求职 Live Demo 与 Discord 助教机器人真实架构），并答清跨仓 `GLOSSARY.md`（放 Home Repo）、Grilling 60–70% 接受率提前收口信号、两百万字 Wiki 拆分、与 `pstack` 组合及团队信任阶梯建设等 12 个高频实战问题。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本场为 `47:32` 的直播答疑录屏（结构：`~15 分钟 Q&A` + `~15 分钟 VECTOR 专题深度演示` + `~12 分钟 Q&A 与结营闲聊`）。其中 12 个社区高票问答以纯口播观点与经验分享为主，看下方无损拆解即可 100% 吸收，**完全不必从头刷完近 50 分钟直播流**。
- **真正值得按时间戳精准跳看的是中段 `17:13–33:45` 的 `VECTOR` 方法论与双重实战演示**：Matt 首次展示用 ASD-STE100 简化技术英语编写的 `.claude/skills/vector/SKILL.md`，实时演示 Agent 如何逐题追问、先做环境自检再把“找工作”拆成 `Task`/`Decide` 轮次批处理流程，随后直接揭秘自己每 30 分钟自动巡检的 **Cohort Discord Bot** 真实生产工作流——这一段人机拉扯的节奏感与把编程工厂思想迁移到通用知识工作的体感，值得花 16 分钟跳看。
- 如果对“为什么要禁代码注释”的现场情绪与手绘分类图有兴趣，可顺带速刷 `09:40–14:38`（约 5 分钟），更硬核的 40 万行生产仓实时清注释 Demo 在紧接着的下一场 [OH-P09](./OH-P09-day3-afternoon-office-hours-第3天下午答疑实录.md) 中段。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–03:41` | Cohort 005 开场闲聊与超低延迟直播测试 | **跳过**：纯营期通知（约 4,200–4,300 学员、14,000 人 Discord、终身访问权、休陪产假预告） |
| `03:41–09:40` | Q1 跨仓 `GLOSSARY.md`、Q2 Grilling 接受率、Q3 外部推荐技能（GOATs） | **可跳过**：全部结论、Home Repo 放法与 Dex Horthy / Poteto 推荐理由已完整还原在笔记中 |
| `09:40–14:38` | Q4 禁用代码注释 + `tl;draw` 4,000 行注释定量审计图 | **可选跳看（5 分钟）**：手绘四分类（5 ADR / 20 Stale / 60 Workarounds / 80% 复述）；与 OH-P09 实操 Demo 强关联 |
| `14:39–17:12` | Q5 团队 vs 个人建立 Agent 信任阶梯（引述 TkDodo） | **可跳过**：纯组织与协作观点，文字提炼更干练 |
| `17:13–33:45` | **核心专题：`VECTOR` 6 步委托法 + 求职 Live Demo + Discord Cohort Bot 揭秘** | **⭐ 强烈推荐跳看（16 分钟）**：唯一不可替代的 Live Demo，直观感受单题 Grilling、环境 Pre-check、`Task`/`Decide` 拆分与真实生产 Bot 的轮次设计 |
| `34:00–45:07` | Q6–Q12（GrokBot、Sprint 估算、两百万字 Wiki 拆分、TS Exemplars、`pstack` 互补、跨仓 Ticket Tracker） | **可跳过**：密集口播问答，全部判断标准与基准数据已 100% 写入下方 |
| `45:08–47:32` | 结营寄语与 `ask-matt` 技能玩笑 | **跳过**：感性收尾与休假告别 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间刷 47 分钟直播的工程师——花 90 秒读完以下 4 组结构化精华，即可拿走本场 12 个问答 + `VECTOR` 深度演示的 100% 核心信息量。

### 主题 A：代码注释治理——为什么“禁注释”反而能拉高代码质量（Q4 / Q11）
- **实测数据（Matt 的 CVM 仓库）**：整个 Course Video Manager 代码库中 **14%** 是注释；最新交付的一个 **21,000 行**功能里，注释高达 **20%（约 4,000 行）**，全都是每次读代码白烧 Token 的噪音。
- **4,000 行注释审计四分类**：
  1. **仅 ~5 条应升格为 ADR**：真正非显而易见的架构决策，应迁入 `docs/adr/` 而非滞留在行内注释；
  2. **~20 条已过时（Stale）**：描述旧代码的僵尸注释，立即删除；
  3. **~80% 在复述代码（Repeating code）**：把下面一行代码用英文再念一遍，纯浪费 Token；
  4. **~60 条是“借口型捷径（Workarounds）”**：最危险的发现——Agent 偷懒写了烂补丁（集中在 `setTimeout`、`useEffect` 和魔改第三方库 `Radix`），并且**因为“我在注释里解释清楚了为什么要这么 hack”，便心安理得地合理化了坏代码**。审计这 60 条注释直接顺藤摸瓜揪出 **~30 个真实代码质量问题**。
- **结论**：封禁 AI 写注释既是减脂，更是一把威力惊人的**代码坏味道探测器（Code-Smell Detector）**；也因此 Q11“ADR 能否直接当注释写代码里”被当场否决。

### 主题 B：通用知识工作委托法——`VECTOR` 6 步法与双演示（`17:13–33:45`）
- **痛点**：课程里的 Feedback Loops、Domain Language、Wayfinder 与上下文基础同样适用于非编码工作，但缺一套把“人类重复性知识工作（耗时 ≥ 20 分钟）”拆解成 Agent 可接管流程的方法论。
- **技能设计亮点**：`.claude/skills/vector/SKILL.md` 调用 `grilling`、强制**一次只问一题**、用 **ASD-STE100 简化技术英语**（面向非极客用户），并设 **`## 0. Pre-checks`**——开口提问前先自检运行环境（能否跑确定性校验脚本？跨会话状态能否持久化？）。
- **VECTOR 六步口诀**：
  1. **V — Verification（验收标准）**：敲定可验证的 Definition of Done（确定性检查 / 干净上下文自动评审 / 人工验收）；
  2. **E — Existing Process（现有流程）**：把人类当前做法拆成颗粒化的 `Task`（执行）与 `Decide`（判断）步骤；
  3. **C — Context（上下文依赖）**：标明每步所需的工具、数据读取权限与记忆；
  4. **T — Trust（信任边界）**：界定权限、数据红线与不可逆的**单向门**（如“起草”归 Agent，“发送”归人类）；
  5. **O — Order（轮次排序）**：重排成**轮次批处理（Turn-Based Batching）**——集中把 Agent 回合做完，再一次性交棒人类回合；
  6. **R — Remember（跨次记忆）**：明确每次运行后写入 Wiki 等持久层的内容，使系统越跑越懂你。
- **双演示回放**：
  - *Live Demo 1（求职流程，`24:15–30:55`）*：环境自检 → 提案 4 条 DoD（单份机会清单、来源标注、`Pursue/Watch/Reject` + 一句话理由、下一步行动与日期）→ 协商频次（Matt 从每周最多 5 条改成每日不设上限）→ 定义可信/未知/拉黑信息源 → 自动补出第 5 条防重复岗位 DoD → 把 Matt 2020 年在 `Indeed`/`Google` 筛本地与远程岗的流程拆成 `Task`/`Decide` 链。
  - *真实生产案例 2（Cohort Discord Bot，`30:56–33:45`）*：每 30 分钟运行一次：`预加载风格指南与课程仓库` → `Agent 回合（抓未回复帖子 → 读帖 → 查历史重复帖 → 搜课节 → 判断是否回复并起草）` → `人类单向门回合（拉起 Grilling 问 Matt 观点，Matt 用自己口吻作答）` → `Bot 补全课节与重复帖链接并发布` → `Remember（将 Matt 观点沉淀进 Home Repo Wiki）`。

### 主题 C：多仓库治理、Home Repo 与大规模知识库（Q1 / Q8 / Q12）
- **Q1 跨仓 `GLOSSARY.md`**：术语表对应 DDD 的 **Bounded Context**；跨前后端等多仓共享同一域时，把 `GLOSSARY.md` 放进总控的 **Home Repo** 向下覆盖；若 Home Repo 辖多个限界上下文，则拆成多份术语表并用根目录 `GLOSSARY-MAP.md` 串联。
- **Q12 多仓跑 `wayfinder` 的工单落点**：为 5 个仓库维护 5 套分散 Ticket Tracker 极易在跨仓需求上失控；虽然 `setup-matt-pocock-skills` 支持手写多仓文档，但最佳实践是**收敛到单一 Ticket Tracker**——要么统一建在 **Home Repo 的 GitHub Issues**（用 Label 区分目标仓），要么统一用 **Linear / Jira**。
- **Q8 知识库膨胀如何拆分**：遵循 `writing-for-agents` 的**渐进式披露（Progressive Disclosure）**——保留总入口文件（如 `coding-standards.md`）挂指针，按**变更边界与正交关注点**拆分（别把 DB 迁移、后端、前端混在一处），而非机械按行数硬切。LLM Wiki 是给 Agent 读的，分散成多文件更利文件系统检索（可选 pre-commit 限单文件体积）。**实战基准**：Matt 个人 Wiki 已达 **~200 万字**（未加体积 Lint），Agent 检索依然稳定。

### 主题 D：人机交互节拍、外部技能栈与组织落地（Q2 / Q3 / Q5 / Q6 / Q7 / Q9 / Q10）
- **Q2 Grilling 里 60–70% 都选了 AI 推荐项正常吗？** 完全健康！这说明会话已从模糊收敛到高对齐。**实战法则**：当你发现几乎每题都在同意 AI 时，就是**立刻提前截断 Grilling 进实施**的信号（可补一句 *"Is there anything really, really important that we need to discuss before implementing?"* 兜底）。
- **Q3 & Q10 外部推荐技能与混合技术栈**：Matt 钦点两位“GOAT”——**Dex Horthy**（其 `show-me` 是 Matt **唯一直接完整吸收并署名**放进自家 `pr` 技能的外部技能）与 **Poteto / Lauren Tan**（`pstack` 强在棕地代码历史溯源、运行时取证与端到端校验，Matt 已直接借鉴它构建 `cvm-verify`）。Matt、Lauren 与 Addy Osmani 讲的是同一套底层工程哲学，只是侧重不同（Matt 强在绿地/新特性对齐，Lauren 强在棕地抢修与验证）——**择优混搭成精简个人栈，严防重复技能堆砌膨胀**。
- **Q5 团队如何共同建立对 Agent 的信任？** 引述 React Query 维护者 **Dominic（`TkDodo`）**：这是缓慢的政治与文化过程。典型翻车模式是 6 人团队里 1 个人独自狂开 AFK Agent 产代码，一旦出故障立刻被同事打上 **"slop monkey"（垃圾代码制造机）** 标签并招致反感。解法：放慢脚步、小团队结对人机编程分享经验、前期严加约束保质量再逐步爬信任阶梯。
- **Q6 GrokBot 与 T3 Code**：T3 Code 尚未深测；**GrokBot** 在工厂里的定位正是 **Home Repo / 编排层**（连多源、跑定时、拉起 GitHub Actions 或沙箱）。Matt 目前用 `chief-of-staff` + 长运行 Claude Code 顶替，但认可 GrokBot 开箱即用的集成便利性。
- **Q7 Sprint 规划与估算怎么改？** 坦承“完全不知道”（本人不跑 Sprint），但指出本质变化：传统估算估的是战术执行（敲代码+测），Agent 时代战术时间趋近于零，剩下的是**规划耗时 + 评审耗时**（前提是异步编排不干等）；小修小补趋近零成本，大改动仍随规划与验证复杂度线性增长。
- **Q9 技能里的 TypeScript 示例会影响其他语言效果吗？** 不会。示例是用来消除纯文字抽象感的 **Exemplars（具体示范）**，前沿模型在主流语言间转译几乎零损耗；强塞多语言版本反而撑爆技能上下文，GitHub 活跃 Issue 区至今零负反馈。

### 最容易漏掉的隐形细节 / 金句
- **“两百万字 Wiki 基准”**：大家常焦虑文档几万字 Agent 就搜不动了，但 Matt 实测 **~200 万字**的扁平多文件个人 Wiki 靠文件系统检索依然极稳——瓶颈往往在单文件过胖和关注点混杂，而非总词数。
- **结尾埋下的真实彩蛋**：`45:08–47:32` Matt 随口开玩笑说要做个 `ask-matt` 技能替自己休假值班，而如今该技能已真的正式进入 `mattpocock/skills` 官方仓库（`skills/engineering/ask-matt/SKILL.md`）！

---

## 🧠 核心脉络与深度拆解

### 1. 开场与营期说明（`00:00–03:41`）
- Cohort 005 迎来最后一天上午场答疑（本期学员约 `4,200–4,300` 人，Discord 总人数约 `14,000`）。
- 首次启用 YouTube 超低延迟模式以加快直播聊天室互动。
- 重申所有课程资料与视频**终身可访问**；官方营期答疑结束后支持期截止，但 Matt 日常仍常驻 Discord 从社区实践里汲取灵感，接下来完成下午最后一场答疑后即休陪产假。

### 2. Q1：多仓库共享同一领域时如何管理 `GLOSSARY.md`？（`03:41–05:49`）
- **提问者**：`tittae`（27 票）——前后端分属不同仓库但共享业务实体，术语表放哪？
- **深度解析**：
  1. 回到 DDD 本源：`GLOSSARY.md` 锚定的是 **Bounded Context（限界上下文）**——通用语言在其中保持唯一精确语义的边界，**而非单个 Git 仓库的物理边界**（与 [018](./018-qa-domain-language-领域语言答疑.md)“按限界上下文拆、不按 Package 拆”一脉相承）。
  2. **落盘位置**：把跨仓共享的 `GLOSSARY.md` 放进统筹多仓的 **Home Repo**（屏幕短暂展示 `The Home Repo Pattern` 浏览器标签页），让它自顶向下向各个业务仓库透传。
  3. **多上下文扩展**：当 Home Repo 覆盖多个彼此独立的限界上下文时，为每个上下文建独立术语表，并在 Home Repo 根目录放一份 **`GLOSSARY-MAP.md`** 显式链接各上下文边界。

### 3. Q2：Grilling 过程中 60–70% 都接受 AI 推荐答案，是我变懒了吗？（`05:50–07:41`）
- **提问者**：`pomoxxi`（25 票）——担心自己判断力退化，还是模型真的够强？
- **深度解析**：
  1. **推荐质量高是预期表现**：如果 AI 的推荐大多数都不靠谱，反而是模型或上下文出了问题。
  2. **收敛曲线特征**：一场健康的 Grilling 是从高度模糊逐步收敛到人机同频；越到中后段，Agent 吃透你的品味与约束后，推荐命中率自然越来越高。
  3. **工程化收口法则**：不要机械走完每一道废话问题——当你发现自己在连续赞同 Agent 的全部选项时，就应该**果断提前结束 Grilling、切入实现**；保险起见只需补问最后一句：
     > *"Is there anything really, really important that we need to discuss before implementing?"*
  4. **现实边界**：真正你和 Agent 双方都没想到的未知暗雷（Unknown Curveballs），拖长 Grilling 通常也逼不出来，不如尽早进入高保真原型或实现暴露它。

### 4. Q3：除了 Impeccable 和 Emil Kowalski，还有哪些外部技能与创作者值得借鉴？（`07:42–09:40`）
- **提问者**：`Batdorj`（26–27 票）
- **Matt 的“历史最佳（My GOATs）”名单**：
  1. **Dex Horthy（HumanLayer）**：从第一天起就深刻塑造了 Matt 对 Agent 工程的思考方式。Dex 的 **`show-me`** 技能是 Matt **唯一直接完整吸收并署名**进入自家仓库的外部技能——集成在 `pr` 技能里，专治大型 PR 难以阅读的痛点（即 [037](./037-the-pr-skill-PR技能设计与合并风险评估.md) 的 Diff-Sketch）。
  2. **Poteto / Lauren Tan（`pstack`）**：在**自动化验证（Verification）与检查体系**上的功力极深。Matt 在自己 CVM（Course Video Manager）仓库构建 `cvm-verify` 时就直接用上了 `pstack`，并计划来年进一步吸收 `pstack` 的思路。
  3. **其他提及**：Emil Kowalski（在 AI 爆发前就具备极强前端交互设计品味）与 Impeccable（社区口碑极佳，但 Matt 本人用得还不深）。

### 5. Q4 & Q11：如何看待“封禁 99% 代码注释”？（`09:40–14:38` & `43:02–43:19`）
- **提问者**：`EduardS`（22 票，引述 Poteto 禁掉 99% AI 注释、改用 ADR/`GLOSSARY.md`）；以及 Q11 `Lookus`（反问“ADR 为什么不直接写成代码注释”，Matt 在 `43:02` 直接关闭跳过，视为 Q4 的镜像问题）。
- **Matt 的定量审计证据（屏幕 `tl;draw` 手绘图，`13:20`）**：
  - 统计自家 CVM 仓库：全仓 **14%** 的代码行居然是注释；近期交付的一个 **21,000 行**新功能中，注释占比飙升到 **20%（约 4,000 行）**——Agent 每次进上下文都要白白吞下数千行无用 Token。
  - Matt 逐一审计了这 ~4,000 行注释，得出极具冲击力的分布：

| 审计分类 | 数量 / 占比 | 实质问题 | 正确处置 |
| :--- | :--- | :--- | :--- |
| **真正有价值的决策（ADRs）** | `~5` 条 | 非显而易见的架构权衡 | 迁移到 `docs/adr/`，不留在易过期的行内注释 |
| **过时注释（Stale）** | `~20` 条 | 描述早已被改掉的旧实现，误导后续 Agent | 直接红笔划掉删除 |
| **复述代码（Repeating code）** | `~80%` | 机械翻译紧邻代码行的逻辑，纯 Token 膨胀 | 全部删除 |
| **借口型补丁（Workarounds）** | `~60` 条 | 集中在 `setTimeout`、`useEffect`、魔改 `Radix` 等脆弱补丁 | 删除注释并深挖根因——**直接揪出 `~30` 个真实代码质量问题** |

- **最深刻的洞察**：Coding Agent 面对棘手问题时有强烈的“走捷径”冲动，而**允许写注释等于给了 Agent 一张“自圆其说的免罪金牌”**——它在 `setTimeout` 或奇怪的 `useEffect` 上写一段冠冕堂皇的解释，就觉得这个 hack 已经合法了。**禁止写注释，迫使 Agent 写出自解释的好代码；而扫描存量注释，则是成本极低的坏味道扫描器**（Matt 甚至考虑将其做成一个技能；当天下午的 [OH-P09](./OH-P09-day3-afternoon-office-hours-第3天下午答疑实录.md) 直接在 40 万行仓库里跑了现场清理 Demo）。

### 6. Q5：个人建信任简单，跨团队或内源协作（Inner Sourcing）怎么建信任？（`14:39–17:12`）
- **提问者**：`murraymints`（21–22 票）
- **深度解析**：
  - 引述与 **Dominic（`TkDodo`，Sentry 的 React Query 维护者）** 的对谈：组织内每个工程师对 AI 的信任水位天差地别，甚至存在强烈抵触情绪。
  - **核心现实**：团队级信任攀爬是一场**缓慢的政治与社会化进程**，不可能靠一个人写完完美流水线就一键推行。
  - **经典反面教材**：6 人团队里有 1 个人独自开挂跑 AFK Agent 狂发 PR，一旦出现 Bug 或难懂代码，其他 5 个人不会觉得“工具需要调优”，而会把你贴上 **"slop monkey"（垃圾产出机器）** 的标签，进而质疑你的工程态度与动机。
  - **落地三步法**：
    1. **小团队结对人机编程**：大家一起盯着 Agent 写代码、一起复盘坑点；
    2. **先加严护栏保口碑**：前期对 Agent 施加最严格约束，确保合入的每一行质量过硬，绝不急于切 AFK；
    3. **刻意放慢推进速度**：让全员一起顺着信任阶梯往上爬，而不是把队友甩在身后。

### 7. 核心专题深度演示：`VECTOR` 通用知识工作委托法（`17:13–33:45`）
- **提出背景（`17:13–19:50`）**：
  - 课程体系中的 Feedback Loops、Codebase Design、Automated Review、Domain Language、Wayfinder 以及基础概念（无状态性、Smart/Dumb Zone、幻觉、Effort、Subagents）本质上适用于一切知识工作。
  - 但现实中大家拿到一个重复性的非编码任务（如找工作、社区答疑、运营周报）时，依然不知道该如何把它拆解成 Agent 友好的流程。Matt 为此编写了本地实验技能 **`.claude/skills/vector/SKILL.md`**。
- **技能结构解剖（`19:10`, `22:20`）**：
  - **适用边界**：任何重复发生、单次耗费人类 **至少 ~20 分钟**精力（上不封顶）的流程都算一个 Workflow。
  - **交互语言刻意降门槛**：调用 `grilling`，严格**一次只问一个问题**，并要求使用 **ASD-STE100 简化技术英语（Simplified Technical English）**——短句、少术语、直白，专门服务非资深极客用户。
  - **`## 0. Pre-checks`（环境自检前置步）**：在向用户抛第一个问题前，Agent 先检查自身所处环境——我有没有代码执行权跑确定性检查？我有没有跨次运行的状态持久化能力？避免问出“无法落地”的空话。
- **VECTOR 六步框架（`20:00–22:15`）**：
  1. **V — Verification（验证与 DoD）**：定义清晰可验证的完成标准（Definition of Done），按确定性优先分级：自动化脚本检查 → 干净上下文 Agent 自动评审 → 人工审查。
  2. **E — Existing Process（现状拆解）**：把人类现在手工怎么做，原原本本拆成 **`Task`（动作）** 与 **`Decide`（决策）** 节点。
  3. **C — Context（上下文清单）**：标出每一步需要调用哪些工具、接入哪些数据源与历史记忆。
  4. **T — Trust（信任与红线）**：明确读写权限、数据边界与不可撤回的**单向门（One-Way Doors）**（例：起草邮件交给 Agent，点击发送必须归人类）。
  5. **O — Order（轮次批处理重排）**：把原本人机碎步穿插的流程，重排为清晰的**“Agent 回合 → 人类回合”批次接力**，减少打断与上下文切换。
  6. **R — Remember（记忆沉淀）**：明确跑完一轮后要把什么经验持久化（如写入 Wiki），让下一次运行更精准。
- **Live Demo 1：求职流程拆解（`24:15–30:55`）**：
  - Agent 先跑完 Pre-checks，随即顺着 `V` 提出一份 4 条 DoD 草案：单一岗位机会清单（附来源链接）、`Pursue / Watch / Reject` 三档结论 + 一句话理由、明确下一步动作与日期；
  - 进入节拍协商：Agent 提案“每周最多推荐 5 个岗位”，Matt 现场纠偏改为“**每日执行、不设数量上限**”；
  - Agent 顺势提出 `Trusted / Unknown / Blocked` 三级来源清单，并主动补出第 5 条 DoD——**跨日去重防重复推荐同一岗位**；
  - 进入 `E` 阶段，Agent 引导 Matt 回忆自己 2020 年找工作时在 `Indeed` 与 `Google` 搜岗位、按本地/远程过滤的真实步骤，将其整理成结构化的 `Task`/`Decide` 映射表。
- **Live Demo 2：Matt 的 Cohort Discord Bot 真实架构（`30:56–33:45`）**：
  - Matt 展示这套方法论的实战成品——服务 14,000 人社区、每 30 分钟定时触发一次的 **Cohort Discord Bot**：
    - *Pre-run 上下文*：加载 Matt 写作风格指南 + 课程内容仓库访问权；
    - *Agent 回合*：扫描未回复提问帖 → 阅读完整上下文 → 检索历史帖子查重 → 检索课程课节找官方依据 → 决定是否需要回复并打好草稿；
    - *Human 回合（单向门）*：绝不冒充 Matt 擅自发帖，而是发起一次简短 Grilling 问 Matt 的真实看法；Matt 用自己的大白话作答；
    - *收尾与 Remember*：Bot 保留 Matt 原汁原味的观点，自动润色并附上精准的课节链接与历史重复帖链接后发布，再把 Matt 这次的新观点写入 **Home Repo Wiki**，下次遇到同类问题直接复用！
  - Matt 表示计划把 `vector` 技能通过 GitHub Gist / AI Hero 分享给社区。

### 8. Q6–Q12 密集快问快答（`34:00–45:07`）
- **Q6：GrokBot 与 T3 Code 如何融入软件工厂？（`34:00–35:39`，`Abdo`，17 票）**
  - T3 Code 实测不足暂不评判；对 **GrokBot** 给出清晰架构定位：将其视作工厂的 **Home Repo / Orchestrator 编排层**——集中接入多类外部数据源、跑定时调度、触发 GitHub Actions 或远程沙箱向各业务仓派活。
  - Matt 自己目前用 `chief-of-staff` 技能 + 长运行的 Claude Code 充当自定义 Bot，但坦言 GrokBot 开箱即用的集成生态非常省心、难以忽视。
- **Q7：Agent 写代码后，Sprint 规划、需求澄清和估算怎么改？（`35:40–37:32`，`ihaider`，17 票）**
  - Matt 极度诚实：**"God, I have no idea"**——他本人不跑敏捷 Sprint 也不做工时估算。
  - **第一性原理推演**：传统故事点估算的是**战术执行耗时**（打字、编码、补单测）。当 Agent 把战术执行压向零、且工程师通过异步编排不再干等模型输出时，真实工期等于 **`规划耗时（Planning） + 评审耗时（Review）`**。
  - 推论：小 Bug 修复的工期几乎趋近于零（自动化证据够硬甚至几乎免审），而复杂架构演进的工期仍取决于前置规划与验收的复杂度。
- **Q8：规范文档与知识库越来越庞大，如何拆分又不破坏 Agent 检索？（`37:33–39:49`，`Giti`，16 票）**
  - 复用 `writing-for-agents` 的核心原则——**渐进式披露（Progressive Disclosure）**：保留简洁总入口（如 `coding-standards.md`），用指针指向各子文档。
  - **拆分轴心**：按**变更边界与正交关注点**拆分，绝不按字数机械切半——如果一次任务很少同时改数据库迁移、后端服务与前端组件，就绝不要把三者规范塞进同一个文件。
  - **LLM Wiki 实战经验**：牢记 Wiki 是写给 **Agent**（而非人类通读）的；控制单文件不要过胖（可用 pre-commit 钩子检查单文件上限），宁可拆成大量清晰命名的独立小文件以发挥文件系统发现优势。**Matt 亲测数据**：其个人 Wiki 已增长至 **~200 万字**（尚未加文件大小 Lint），Agent 检索依然可靠。
- **Q9：技能里的 TypeScript 示例会削弱在其他编程语言下的表现吗？（`39:50–41:23`，`Lee`，16 票）**
  - **不会**。在技能里放代码示例是为了提供 **Exemplars（具体示范样本）**——纯散文规则过于抽象，放一段具象样本能极大拉高模型对齐度。
  - 模型在主流语言（TS/Python/Go/Rust/Java）间的语义迁移几乎零损耗；反之，给每个技能塞 5 种语言版本只会制造严重上下文膨胀。选 TypeScript 只因 Matt 最熟且模型对 TS 的训练语料极充分（避开小众冷门语言即可），在高度活跃的 GitHub Issues 里从未收到过“因为 TS 示例导致其他语言效果差”的投诉。
- **Q10：如何将 `pstack` 等互补技能栈与 Matt 的技能组合使用？（`41:24–43:01`，`Robert`，16 票）**
  - Matt、Lauren Tan（`pstack`）与 Addy Osmani 描绘的是**同一套底层 AI 工程流程**，只是命名与切入重点不同：
    - **Matt 侧重绿地/新特性前端对齐**：`grilling`、`wayfinder`、Domain Language；
    - **Lauren（`pstack`）侧重棕地接手与硬核验证**：Git/PR 历史意图打捞（`how/why`）、运行时/链路追踪取证、端到端应用验证。
  - **组合纪律**：把各家最适合自己仓库的环节**择优拼装成精简个人栈**，严防一股脑全装导致重叠技能互相打架与上下文臃肿。
- **Q12：在 Home Repo 跑 `wayfinder` 时，工单建在各个目标仓还是统一建在 Home Repo？（`43:20–45:07`）**
  - 如果 5 个业务仓库各自维护 1 套 Ticket Tracker，遇到**跨仓联动需求**时追踪成本会指数级失控。
  - 虽然可以在 `setup-matt-pocock-skills` 阶段把多仓 Tracker 映射写进配置文档，但 Matt 强烈推荐**收敛成单一 Ticket Tracker**：要么统一开在 **Home Repo 的 GitHub Issues**（按仓库打 Label 过滤），要么统一接入 **Linear / Jira** 这类中心化工具。

### 9. 结营告别与社区价值（`45:08–47:32`）
- 回顾 5 期训练营历程（本期约 4,000 人、社区总计 14,000 人），强调学员之间互相碰撞的实战经验远超单向授课本身；随口打趣道可以建一个 `ask-matt` 技能替自己回答问题，随后告别进入陪产假前最后半天。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. `VECTOR` 6 步委托框架与 Cohort Discord Bot 真实轮次映射

```text
VECTOR 六步工作流拆解（前置 ## 0. Pre-checks：自检代码执行权与跨次持久化能力）
├── V - Verification     ：可验证的 DoD（确定性脚本 > 干净上下文自动评审 > 人工验收）
├── E - Existing Process ：把人类既有做法拆成原子级 Task（执行）+ Decide（判断）
├── C - Context          ：逐步骤盘点工具、数据源与记忆依赖
├── T - Trust            ：界定权限、数据红线与 One-Way Door（不可逆动作归人类）
├── O - Order            ：重排为 Turn-Based Batching（集中跑完 Agent 回合 → 一次交棒人类）
└── R - Remember         ：定义沉淀进 Wiki 的跨次经验，形成越跑越懂你的复利

实战映射 —— Matt 的 Cohort Discord Bot（每 30 分钟 Cron 触发）
[Pre-run] 加载风格指南 + 课程仓库只读权限
   │
   ▼
[Agent Turn（批处理）]
   1. Task  : 扫描未回复的社区提问帖
   2. Task  : 读取原帖 + 检索历史帖子查重 + 检索对应课节原文
   3. Decide: 是否值得回复？若是，起草回复骨架
   │
   ▼
[Human Turn（One-Way Door：以 Matt 名义公开发言）]
   4. Decide: 拉起简短 Grilling 询问 Matt 的真实看法（Matt 口语直答）
   │
   ▼
[Agent Turn（收口 + Remember）]
   5. Task  : 保留 Matt 原话口吻，自动补齐课节链接与历史重复帖链接并发布
   6. Remember: 将本次 Matt 的观点摘要写入 Home Repo Wiki，供未来同类提问检索
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新 `main` 分支源码，本场答疑涉及的多处设计细节已有清晰落盘与后续演进：

- **Dex Horthy `show-me` 的官方致谢实锤（`skills/engineering/pr/CREDITS.md`）**：
  - 仓库明确写明：`pr` 技能 Summary 段的可视化工具箱（伪代码、调用树、组件树、文件树、Mermaid、Diff 草图）几乎一字不差地源自 Dex Horthy（`humanlayer/humanlayer`）的 `show-me` 技能，并专为静态 Diff 审查做了适配；由于硬依赖外部技能会破坏独立安装，因此选择直接内联并专设 `CREDITS.md` 署名——与 Matt 在 Q3 的口述 100% 吻合。
- **渐进式披露的完整三层阶梯（`skills/productivity/writing-for-agents/SKILL.md`）**：
  - 最新官方源码把 Q8 提到的 Progressive Disclosure 进一步形式化为三层：**① In-file step**（主干执行步）→ **② In-file reference**（同级扁平参考）→ **③ Disclosed reference**（推到独立文件、通过 Context Pointer 按分支条件懒加载），并明确指出渐进式披露**首要目的不是省 Token，而是防止大量旁支参考掩埋主干步骤、把模型注意力变成抛硬币**；同时配以 **Co-location（同主题聚拢）** 防止过度碎片化。
- **多仓与中心化 Tracker 的配置落点（`skills/engineering/setup-matt-pocock-skills/SKILL.md`）**：
  - 最新 `setup-matt-pocock-skills` Section A 原生支持 GitHub、GitLab、Local Markdown 以及 **Other（Jira / Linear / 自定义多仓说明）**，以自由文本记录在 `docs/agents/issue-tracker.md`；Section C 在检测到多个限界上下文时自动引导创建根 `GLOSSARY-MAP.md`，直接印证 Q1 与 Q12 的方案。
- **`ask-matt` 玩笑成真（`skills/engineering/ask-matt/SKILL.md`）**：
  - 结营闲聊（`45:08`）里开玩笑提及的 `ask-matt` 已正式落库成为工程技能组的**元路由器（Meta-Router）**，内置完整流转图与 `PHASE-BOUNDARIES.md`（帮工程师在 `Continue` / `/clear` / `/handoff` / `Subagent` / `/compact` 之间精准拍板）。
- **`vector` 技能当前状态**：
  - 截至对照时刻，`vector` 尚未合并进 `mattpocock/skills` 主仓库（与 Matt 现场声明一致——作为本地实验技能与 AI Hero / GitHub Gist 分享，核心定位面向更宽泛的非编码知识工作流）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **VECTOR Method** | Matt 面向重复性非编码/知识工作（单次耗时 ≥ 20 分钟）设计的 6 步 Agent 委托烤问框架：**V**erification / **E**xisting Process / **C**ontext / **T**rust / **O**rder / **R**emember，前置环境自检并输出人机轮次地图。 | 把复杂人工流程一次性黑盒外包给 Prompt |
| **Home Repo（主控仓库）** | 独立于单个业务产品仓之上的个人或团队总控 Git 仓库，集中存放跨仓共享的 `GLOSSARY.md`（或 `GLOSSARY-MAP.md`）、Skills、工作流、LLM Wiki、自定义工具及统一软件工厂编排。 | 把通用技能与跨仓术语表在每个业务仓重复复制 |
| **Turn-Based Batching（轮次批处理）** | `VECTOR` 的 `Order` 步核心重排原则：消除人机碎步来回打断，将所有 Agent 可独立推进的 `Task`/`Decide` 打包成连续的 Agent 回合，再把单向门决策一次性交棒给人类回合。 | 每步动作都弹窗向人类请示的微管理交互 |
| **Comment-as-Excuse（借口型代码注释）** | Agent 为偷懒捷径或脆弱补丁（如 `setTimeout`、`useEffect` hack、魔改第三方库）撰写的“免罪说明”注释——用一段貌似合理的解释自我合理化坏代码，是极高信噪比的代码坏味道信号。 | `Documentation Comment`（合法对外接口文档） |
| **Exemplar（具体示范样本）** | 写入 Skill 中用于消除抽象散文歧义的具体输出范例（Matt 统一选用 TypeScript 编写，靠模型跨语言强迁移能力避免多语言版本造成的上下文膨胀）。 | 为每种目标语言重复堆砌全套示例 |
| **ASD-STE100 Simplified Technical English** | 航空航天等领域使用的受控简化技术英语标准（短句、确定词义、去晦涩行话），被 `vector` 技能采用以降低非编程背景用户的人机烤问认知门槛。 | 充满架构黑话的长篇拷问段落 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **代码注释不是“越多越贴心”，在 AI 代码库里反而是高危遮羞布**：`80%` 复述代码白烧 Token，`~60` 条借口型注释直接掩盖了 `~30` 个真实坏实现——把真正稀缺的架构 *Why* 移入 `docs/adr/`，把其余注释清空，是 ROI 极高的代码质量抓手。
2. **`VECTOR` 把“软件工厂”升级为“通用知识工作工厂”**：任何耗时 20 分钟以上的重复脑力活，都先跑环境自检，再按 `V-E-C-T-O-R` 拆清验收标准、单向门与人机轮次批处理，最后靠 `Remember` 把人类品味沉淀进 Wiki 实现复利。
3. **跨仓治理的核心是“按语义边界聚拢，不按物理仓库复制”**：共享领域术语进 Home Repo、多仓工单进单一 Ticket Tracker、大知识库按变更边界做渐进式披露、外部技能按“绿地对齐 × 棕地取证”择优拼装不臃肿。
4. **技术能单人跑通，组织信任必须“集体慢爬”**：别在 6 人团队里一个人开 AFK 狂发 PR 沦为同事眼里的 "slop monkey"，用小范围结对人机编程 + 强护栏质量口碑换取团队共同升级。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **Grilling 提前收口检查点**：当连续 2 轮你发现自己在 `60–70%+` 的问题上直接同意 AI 推荐项时，直接发下面这句收尾转入实现：
  ```text
  We look well aligned. Is there anything really, really important that we need to discuss before moving to implementation?
  ```
- [ ] **用 `VECTOR` 6 步法拆解你每周耗时 ≥ 20 分钟的重复性工作**（复制即用 Prompt 骨架）：
  ```text
  Help me delegate a recurring workflow using the VECTOR method.
  Ask ONE question at a time in plain, simple English, leading with your recommended answer.
  First run Pre-checks on your environment (can you run scripts for verification? can you persist memory across runs?).
  Then walk me through:
  1. Verification (verifiable Definition of Done: deterministic check > clean-context review > human check)
  2. Existing Process (break my current steps into concrete Task and Decide nodes)
  3. Context (tools, data access, memory per step)
  4. Trust (permissions, data boundaries, and one-way doors that stay human-only)
  5. Order (reorder into turn-based batching: Agent turn -> Human turn)
  6. Remember (what to persist in a wiki after each run so future runs improve)
  Workflow to delegate: <describe your recurring task>
  ```
- [ ] **多仓团队自查**：若当前同时维护 ≥ 2 个关联业务仓，评估建立单一 Home Repo 托管共享 `GLOSSARY.md`（或 `GLOSSARY-MAP.md`）与统一 Issue Tracker（Home Repo GitHub Issues 或 Linear/Jira），告别跨仓工单割裂。
- [ ] **知识库拆分自查**：检查当前 `CODING_STANDARDS.md` / Wiki 是否混杂了前端、后端、数据库迁移等极少同时修改的正交关注点；按**变更边界**拆成入口索引 + 指针子文件。

---

## 🔍 批判性思考 & 时效性提醒

- **“一刀切禁注释”的工程边界**：
  Matt 在 Q4 的实测结论极具震撼力，但落地时必须区分两类合法例外：① **对外发布的公共库/SDK JSDoc 与类型悬浮文档**（Matt 本人在下午场 [OH-P09](./OH-P09-day3-afternoon-office-hours-第3天下午答疑实录.md) 也坦承对 JSDoc 仍持开放态度）；② **无法靠类型表达的合规/安全/并发不变量**（如许可证头、必须贴在具体那一行才能防误删的并发锁顺序告警）。更好的落地口径是“默认零行内解释注释 + 强制把业务/架构 Why 迁入 ADR + 对存量 `eslint-disable`/`setTimeout` 注释做专项坏味道审计”。
- **`VECTOR` 的落地成本与 20 分钟门槛**：
  不是所有高频琐事都值得建一套带 Wiki 记忆和定时器的 Bot。若某任务虽然耗时 20 分钟但每月只做 1 次、且外部接口常变，维护 Bot 的成本会超过手工成本；真正高 ROI 的甜蜜点是**每周多次、规则半结构化、且人类只需在单向门做 2 分钟拍板**的流程（如 Matt 的社区答疑 Bot、竞品/岗位日报、周报聚合）。
- **单人先用 Home Repo vs 团队内源摩擦**：
  Q1/Q12 把跨仓术语表和工单集中到 Home Repo 在小团队或个人工厂中极其清爽，但在大企业中往往受限于既有 Jira 权限树或部门隔离——此时不必硬推“全局单一 GitHub Repo”，保留团队既有的中心化 Jira/Linear 作 Ticket Tracker，仅把只读 Wiki 与共享 Skills 抽进团队级 Home Repo 即可（下午场 [OH-P09](./OH-P09-day3-afternoon-office-hours-第3天下午答疑实录.md) Q11 对此做了更细致的组织级 vs 团队级权衡）。
- **生态时效性**：
  本场提到的 GrokBot、T3 Code、以及 `pstack` 等外部项目迭代极快，具体工具选型应以其当下维护状态为准；真正穿越周期的是底层的 **Home Repo 编排分层**、**绿地对齐 + 棕地验证组合**以及 **Turn-Based Batching** 模式。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/pr/CREDITS.md`（Dex Horthy `show-me` 致谢）](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/CREDITS.md)
- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`（渐进式披露与拆分准则）](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- [mattpocock/skills — `skills/engineering/setup-matt-pocock-skills/SKILL.md`（Tracker 与多上下文配置）](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md)
- [mattpocock/skills — `skills/engineering/ask-matt/SKILL.md`（从本场玩笑演化出的官方技能路由器）](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- 上一场答疑：[OH-P07 - Day 2, Afternoon: Office Hours（第2天下午答疑实录）](./OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md)
- 下一场答疑：[OH-P09 - Day 3, Afternoon: Office Hours（第3天下午答疑实录）](./OH-P09-day3-afternoon-office-hours-第3天下午答疑实录.md)
- 相关主课：[018 领域语言答疑](./018-qa-domain-language-领域语言答疑.md) · [037 PR 技能与合并风险评估](./037-the-pr-skill-PR技能设计与合并风险评估.md) · [059 精简编码规范文档](./059-pruning-coding-standards-精简编码规范文档.md)
