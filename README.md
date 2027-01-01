# Matt Pocock — *Software Factories for Real Engineers* 中文速刷深度笔记

本仓库用于系统记录学习 Matt Pocock 系列课程 ***Software Factories for Real Engineers***（结合官方开源技能集 [`mattpocock/skills`](https://github.com/mattpocock/skills)）的中文深度笔记、**⚡ 无损精华总结（替代看视频版）**、中英核心术语对照，以及**「是否推荐看原视频」的实战评语**。

> **当前进度**：已完成 **97 / 97** 个已上传视频（`🔴 必看视频`: 13 ｜ `🟡 按需跳看片段`: 29 ｜ `🟢 看笔记即可`: 55；`001–012` 已自学完成）。每篇笔记顶部均配有 **「⚡ 无损精华总结」**，没时间看原片时读 60–90 秒即可拿走等价信息量。

---

## 🎓 10 小时速通冲刺 & 助教伴学系统（从 `013` 开课）

已围绕全课程 `013–103` + 6 场 Office Hours 整理出一套**硬门禁、零废话的 10 小时助教伴学套件**（融合 Matt Pocock `/teach` 认知科学机制：**定向导学 → `0..k` 题闭卷检索考核 → 严格批改追问 → 进度入档 → 通关解锁下一课**）：

| 伴学文件 | 定位与作用 |
| :--- | :--- |
| [📅 `study/SYLLABUS.md`](./study/SYLLABUS.md) | **10 小时（600m）上课节奏表**：52 教学单元 + 毕业 Boss 考、精确跳看时间戳、`k=0..2` 题量分配与 64m 强制休息 |
| [📖 `study/TEXTBOOK.md`](./study/TEXTBOOK.md) | **全课程压缩核心教材**：6 大模块因果全景图 + 7 张工程决策速查表 + Office Hours 8 大黄金法则 |
| [📝 `study/QUIZ-BANK.md`](./study/QUIZ-BANK.md) | **75 题分层闯关题库**：覆盖全课与跨模块间隔回捞，内置折叠版助教评分要点与半对追问（答题前请勿展开） |
| [📊 `study/PROGRESS.md`](./study/PROGRESS.md) | **实时进度与通关看板**：记录当前 `▶️` 单元、已通关状态与待回捞薄弱点队列（开局已锚定 `U01 · 013`） |
| [🧠 `study/LEARNING-RECORDS.md`](./study/LEARNING-RECORDS.md) | **ADR 风格认知记录**：沉淀已验证掌握项与被纠偏误区，动态校准助教出题难度（ZPD） |
| [🤖 `.agents/skills/course-ta/SKILL.md`](./.agents/skills/course-ta/SKILL.md) | **可复用助教 Skill**：无论在当前会话还是新开省额度会话，发送 **「开始上课」** 即可无缝按进度开讲 |

---

## 🎯 观看推荐等级说明

面向**日常高频使用 Coding Agent（Claude Code / Codex / Cursor 等）的工程师**视角校准（基础操作与纯作业布置默认判为跳过）：

| 等级 | 含义 | 典型判定特征 |
| :---: | :--- | :--- |
| `🔴 必看视频` | **强烈推荐看原片** | 含高价值 Live Demo、真实人机交互拉扯/纠偏、关键踩坑与 Debug 推演或直观工作流演示，仅读文字会损失体感 |
| `🟡 按需跳看片段` | **主干看笔记，跳看精华** | 核心方法论与 diff 看笔记即可完全吸收，但有 1–2 个高能决策/演示片段值得按精确时间戳定向跳看 |
| `🟢 看笔记即可` | **直接跳过原视频** | 纯概念讲解、练习布置短片（多数 Problem 短视频）或清单类内容，看完笔记即可直接进入下一课 |

---

## 📚 已完成笔记速查表（97 篇）

> 勾选列用于你自己跟踪阅读/看片进度。

| 课号 | 英文原题 & 中文笔记 | 时长 | 观看推荐 | 一句话核心结论（TL;DR） | 已读 |
| :---: | :--- | :---: | :---: | :--- | :---: |
| `013` | [Writing an ADR Solution（编写 ADR 实战解答）](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) | `12:55` | `🔴 必看视频` | 教科书级 `/grill-with-docs` 实战：用「感到困惑 → 触发 Scenario Testing」抓出 4 个隐藏代码 Bug、凭品味砍掉 AI 乱造废词、反向校准三门槛产出 4 份 3–10 行极简 ADR | [ ] |
| `014` | [Pruning the Glossary（精简膨胀的术语表）](./notes/014-pruning-the-glossary-精简术语表.md) | `01:34` | `🟢 看笔记即可` | 1 分半练习布置短片：指出 `GLOSSARY.md` 极易被 Agent 写胖成活 Spec，需定期修剪；实操全在 `015`，可直接跳过原片 | [ ] |
| `015` | [Pruning the Glossary Solution（精简术语表实战解答）](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) | `08:09` | `🟡 按需跳看片段` | 砍掉 9 条实现/通用词、剥离过时硬编码数字；**重点跳看 `05:06–07:13`**：用 `8 vs 180` 词频临场翻盘保住 `Student`，并用“零破窗”哲学把 `Enrollment` 同步到代码与 ADR 文件名 | [ ] |
| `016` | [Pruning ADRs（精简 ADR）](./notes/016-pruning-adrs-精简ADR.md) | `01:31` | `🟢 看笔记即可` | 1 分半练习布置短片：注入 11 份混合质量 ADR，重申三门槛并抛出 Delete vs Deprecate；实操与反转全在 `017`，可直接跳过原片 | [ ] |
| `017` | [Pruning ADRs Solution（精简 ADR 实战解答）](./notes/017-pruning-adrs-solution-精简ADR实战解答.md) | `05:12` | `🟡 按需跳看片段` | 确立「删旧 ADR + 放弃方案写入新 ADR 的 `Considered Options`」以消灭 Agent 误读陷阱，11 份精炼至 8 份；**跳看 `03:53–04:09`**：审 diff 手删 AI 塞进 `AGENTS.md` 的冗余 `lucide-react` 约定 | [ ] |
| `018` | [Q&A: Domain Language（领域语言答疑）](./notes/018-qa-domain-language-领域语言答疑.md) | `07:15` | `🟢 看笔记即可` | 模块 1 收官 5 问：冲突先加前缀再拆 `GLOSSARY-MAP.md`、术语更新与代码改名须在 `to-spec` 前合并、好词来自真实用户、按需慢长、严禁放手让 Agent 托管术语表 | [ ] |
| `019` | [The Limits Of One Session（单次会话的上下文极限）](./notes/019-the-limits-of-one-session-单次会话的上下文极限.md) | `04:35` | `🟢 看笔记即可` | 瓶颈从执行转向规划：单会话在 `150k`+ 撞入 Dumb Zone 且无法靠压缩解救，手动拆分陷入 Catch-22；借 *Shape Up* 5 级保真度光谱引出跨会话规划利器 `/wayfinder` | [ ] |
| `020` | [Charting The Way（用 Wayfinder 绘制路线图）](./notes/020-charting-the-way-用Wayfinder绘制路线图.md) | `08:34` | `🟡 按需跳看片段` | 拆解 `/wayfinder` 架构：`wayfinder:map` 低分辨率索引 + 战争迷雾 DAG + Frontier 认领锁 + 四类决策票（`Grilling`/`Prototype`/`Research (AFK)`/`Task`）；**跳看 `03:11–07:44`** DAG 动画 | [ ] |
| `021` | [Chart The Map（绘制 Wayfinder 地图）](./notes/021-chart-the-map-绘制Wayfinder地图.md) | `01:34` | `🟢 看笔记即可` | 1 分半练习布置短片：以 Cadence 站内通知为例给出启动 `/wayfinder` 的直觉信号（面对战争迷雾心里发虚），强调首次会话锁死终点为 Spec 并留意 Research 工单落地；实操全在 `022` | [ ] |
| `022` | [Chart The Map Solution（绘制 Wayfinder 地图实战解答）](./notes/022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) | `07:42` | `🔴 必看视频` | 教科书级 `/wayfinder` 绘图实战：2 轮广度拷问 + 4 次精准纠偏（自建 UI 要 Headless API、No Bake-off、自定 `Notification Feed`），建出集齐 4 类工单的 `#12` 地图，2 个 AFK Research 子 Agent 实时自动落盘临时分支并关单 | [ ] |
| `023` | [Grilling Ticket（拷问决策工单）](./notes/023-grilling-ticket-拷问决策工单.md) | `00:49` | `🟢 看笔记即可` | 49 秒过渡短片：只强调一条高价值纪律——哪怕绘图会话才用 `5%` 上下文，推进下一张票也必须先 `/clear` 再 `/wayfinder <issue-url>`，完整问答见 `024` | [ ] |
| `024` | [Grilling Ticket Solution（拷问决策工单实战解答）](./notes/024-grilling-ticket-solution-拷问决策工单实战解答.md) | `04:28` | `🟡 按需跳看片段` | 全程仅占 `5%` 上下文稳居 Smart Zone：先查代码抓出 4 处术语表偏差、定下 v1 共 7 条通知并示范迷雾自动毕业成新票 `#20`；**跳看 `01:23–02:07`** 两次人类纠偏（讲师报名 Opt-in + `Discussion Question` 防撞词） | [ ] |
| `025` | [Grilling Ticket 2（拷问决策工单 2）](./notes/025-grilling-ticket-2-拷问决策工单2.md) | `00:29` | `🟢 看笔记即可` | 29 秒练习衔接短片：展示 `#12` 地图 `3 / 8` 进展快照与前置 `Research`（`#13`/`#14`）解锁选型工单 `#16` 的依赖关系；实操与动态扩图全在 `026`，可直接跳过原片 | [ ] |
| `026` | [Grilling Ticket 2 Solution（拷问决策工单 2 实战解答）](./notes/026-grilling-ticket-2-solution-拷问决策工单2实战解答.md) | `03:23` | `🟡 按需跳看片段` | 以「错位保真度」拒绝纸面锁死 Knock、延后隐藏的 Firebase/Email 注册、拆分 4 条硬验收标准的原型票 `#21`（Courier 兜底）并动态扩图至 `4 / 9`；**跳看 `00:09–03:23`** 感受 Prototypemaxxing 扩图 | [ ] |
| `027` | [Task Ticket（任务型工单与 Wizard 技能）](./notes/027-task-ticket-任务型工单与Wizard技能.md) | `01:34` | `🟢 看笔记即可` | 1 分半练习与新技能简介：明确 `wayfinder:task` 仅用于解除决策阻塞（`#17` 配 Knock 密钥），引入 model-invoked `wizard` Skill（固定 `template.sh` 库），并强调严禁在 Claude Code `!` 模式下跑交互脚本；实操见 `028` | [ ] |
| `028` | [Task Ticket Solution（任务型工单实战解答）](./notes/028-task-ticket-solution-任务型工单实战解答.md) | `05:11` | `🔴 必看视频` | 高密度 `wizard` 现场实战：Agent 自主唤起向导并查 Knock 文档防编造、本地独立终端实现密钥零进上下文；零泄露验活一枪抓出 **Linux PTY 4,095 字符静默截断 Base64 RSA 私钥**暗坑并真签 Token 联调闭环 | [ ] |
| `029` | [Prototype Ticket（原型工单）](./notes/029-prototype-ticket-原型工单.md) | `01:49` | `🟢 看笔记即可` | 1 分 49 秒作业布置短片：拆解 `#21` 验证 Knock 的 4 条硬验收标准（失败退回 Courier），确立原型“决策全落地才结案”及脱离 `main` 的分支隔离 Primary Source 模型；实操全在 `030`，可直接跳过原片 | [ ] |
| `030` | [Prototype Ticket Solution（原型工单实战解答）](./notes/030-prototype-ticket-solution-原型工单实战解答.md) | `11:28` | `🟡 按需跳看片段` | Knock 技术探针实战：真调 API 抓出未 Commit `categories: []` 并证伪 Tenant 默认偏好、架构转向 Cadence 用户同步写偏好，交互 QA 揭开 `seen ≠ read` 与 `422` 坑，在 `107k` Token 将 5 条排雷清单写回 `#21`；**跳看 `05:26–07:03` & `07:35–09:38`** | [ ] |
| `031` | [Finish The Map（完成 Wayfinder 地图）](./notes/031-finish-the-map-完成Wayfinder地图.md) | `00:55` | `🟢 看笔记即可` | 55 秒收官衔接短片：清点 `#12` 地图 `6 / 9` 进度与剩余 3 票（`#18`/`#19`/`#20`［被 `#18` 阻塞］），强调先跑 `npm run reset` 清净原型残留且必须扫空 `Not yet specified` 迷雾才算完图；实操全在 `032` | [ ] |
| `032` | [Finish The Map Solution（完成 Wayfinder 地图实战解答）](./notes/032-finish-the-map-solution-完成Wayfinder地图实战解答.md) | `11:55` | `🔴 必看视频` | Wayfinder 压轴收官：4 场独立会话连破 `#18`（砍 v1 邮件/推送并修订 `#15` 新增第 8 条通知）、`#19`（`UI.md` Sub-shape A 多变体 + `Seed 100` 压测 + 21 秒主动降维文字定案）、`#20`（强加防供应商锁死接口护栏）与终局 10 问清零迷雾，达成 `10 / 10` 零迷雾交接 `/to-spec` | [ ] |
| `033` | [Spec → Implement（从 Spec 到实现）](./notes/033-spec-to-implement-从Spec到实现.md) | `00:52` | `🟢 看笔记即可` | 52 秒练习布置短片：明确 Wayfinder 10/10 结案后的交接链路（`/clear` → `/to-spec #12` → 同窗口 `/to-tickets` → `/clear` → `/implement-spec`）与互链上下文图谱原理，直接跳看 `034` | [ ] |
| `034` | [Spec → Implement Solution（从 Spec 到实现实战解答）](./notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) | `11:39` | `🔴 必看视频` | 模块 2 巅峰实战复盘：61 条用户故事 Spec `#23`、手压 `12→8` 纵向并发票、2 小时无人值守 5 路 Worktree + 双轴 `/code-review` 抓 15 处真问题；**高能必看 `05:18–09:18`**：`/compact` 甩噪、推翻手动 Wizard 写单真相源 API 脚本 + `/writing-for-agents` Skill，放权 Agent 爬山打通 8 个 Knock Workflow | [ ] |
| `035` | [Grill vs Wayfinder vs Ship First（三种模式选型决策）](./notes/035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md) | `03:15` | `🟢 看笔记即可` | 模块 2 终极选型决策树：开局只需二选一（极小 diff 直接 One-Shot 先写再看 diff 对齐，其余一律 `/grill-with-docs` 起手）；因升级无痛、降级昂贵，绝不默认开 `/wayfinder`，只作撞进 Dumb Zone 或迷雾失控时的逃生舱 | [ ] |
| `036` | [The Three Kinds Of Review（三种代码评审层级）](./notes/036-the-three-kinds-of-review-三种代码评审层级.md) | `02:11` | `🟢 看笔记即可` | 模块 3 开篇定调：无刹车的 Software Factory 只会沦为 Massive Slop Cannon；拆解 **Automated Checks（烧 CPU）→ Automated Review（LLM-as-a-Judge 烧 Token）→ Human Review（烧注意力）** 三层防线，开启“优化人工评审 → 反哺自动化评审”正循环 | [ ] |
| `037` | [The PR Skill（PR 技能设计与合并风险评估）](./notes/037-the-pr-skill-PR技能设计与合并风险评估.md) | `06:45` | `🟢 看笔记即可` | 围绕 Human Review 的 **Speed × Priority** 双轴设计 model-invoked `pr` Skill：移植 `show-me` 视觉草图（`Summary`）+ S/A 级 `Before/After` 举证（`Evidence`）+ AWS 单/双向门 × Blast Radius（`Merge Danger`），明确自动防线过硬时小半径双向门可免人工精审 | [ ] |
| `038` | [Running The PR Skill（运行 PR 技能练习）](./notes/038-running-the-pr-skill-运行PR技能练习.md) | `01:56` | `🟢 看笔记即可` | 2 分钟练习布置短片：运行 `npm run create-pr seed-bookmarks-notes-diff` 生成 `+2,314 -2` 无正文 Draft PR `#34`，测试不手敲 `/pr` 自动命中 `pr` Skill 并按四维度评估与魔改模板；实操结果全在 `039` | [ ] |
| `039` | [Running The PR Skill Solution（运行 PR 技能实战解答）](./notes/039-running-the-pr-skill-solution-运行PR技能实战解答.md) | `03:13` | `🟡 按需跳看片段` | 仅耗 `34.1k`（3% 上下文）自动跑完 `pr` Skill，靠对照 `GLOSSARY.md` 一枪揪出讲师越权看学员私密 Note、纯加表迁移仍属单向门、N+1、外键锁死、零新测试与撒谎注释；**跳看 `00:00–00:35` 与 `01:45–03:13`** 体会“烂代码先打回 Automated Review”的分诊术 | [ ] |
| `040` | [The /code-review Skill（双轴代码审查技能）](./notes/040-the-code-review-skill-双轴代码审查技能.md) | `03:12` | `🟢 看笔记即可` | 拆解 `/code-review` 双轴并行子 Agent（**Standards 规范轴 + Spec 需求轴**）与反直觉指令分家——`/implement → AGENTS.md`（make it work）vs `/code-review → CODING_STANDARDS.md`（make it good）；附官方 12 条 Fowler Smell 基线、撞名冲突与递归雪崩避坑 | [ ] |
| `041` | [Testing Out The Code Review Skill（试用代码审查技能）](./notes/041-testing-out-the-code-review-skill-试用代码审查技能.md) | `01:56` | `🟢 看笔记即可` | 2 分钟练习布置短片：强调调用 `/code-review` 时务必同步喂入 Spec Issue（`#35`）并追加 `and fix what you find` 主动修复（纯评论 Bot 反会拖慢人工评审）；完整排雷与修复演示在 `042` | [ ] |
| `042` | [Testing Out The Code Review Skill Solution（试用代码审查技能实战解答）](./notes/042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md) | `05:10` | `🟡 按需跳看片段` | 双轴 `/code-review` 一轮揪出 PR `#34` 的 17 项隐患（讲师偷看学生笔记隐私漏洞、接口越权、12 条撒谎注释、N+1）并补齐服务层与 13 个测试；**跳看 `02:44–04:44`** Agent 凭代码证据与 `ADR 0001` 劝阻改 `CASCADE` 及 `/pr` 重写对比 | [ ] |
| `043` | [Why Retro（为什么需要复盘技能）](./notes/043-why-retro-为什么需要复盘技能.md) | `03:17` | `🟢 看笔记即可` | 提出人工审查第三透镜 **Make It Matter**（“永不对 Agent 留两次相同评论”）与三层反向反馈闭环；拆解 `/retro` 翻查会话日志改造环境的 7 大类目与“机械违规做检查、主观判断进 `CODING_STANDARDS.md`”铁律 | [ ] |
| `044` | [Trying Out Retro（试用复盘技能练习）](./notes/044-trying-out-retro-试用复盘技能练习.md) | `01:30` | `🟢 看笔记即可` | 1 分半练习布置短片：反面示范并删掉一次性实现评论 `"Use /bookmarks instead"`，强调留给 `/retro` 的 PR 评论应聚焦流程与规范模式，并附带 `Grab all the PR comments too.` 联查本地日志与 GitHub 评论 | [ ] |
| `045` | [Trying Out Retro Solution（试用复盘技能实战解答）](./notes/045-trying-out-retro-solution-试用复盘技能实战解答.md) | `07:16` | `🔴 必看视频` | 模块 3 压轴实战：5 条流程导向 PR 评论 + `/retro` 跨 6 个会话挖出「`+556` 行修复提交未再审」与「主干横幅注释反教坏 Agent」两大根因；示范严禁自动套用、否决过火规则、清理主干坏范例，并将纯文本注释升维为 `Markdown`/`PlainText` Branded Types 编译期防线 | [ ] |
| `046` | [Rescuing A Legacy Codebase（拯救遗留代码库）](./notes/046-rescuing-a-legacy-codebase-拯救遗留代码库.md) | `04:59` | `🟢 看笔记即可` | 模块 4 开篇定调：代码库就是 Coding Agent 的运行环境（Environment），而 Agent 与 DeepSWE 等评测天生只做「战术编程」（Tactical Tornado），唯有人类补位「战略编程」治理复杂度，才能救活一动就崩的 Vibe-coded 遗留代码库 | [ ] |
| `047` | [A Language For Good Codebases（好代码库的通用语言）](./notes/047-a-language-for-good-codebases-好代码库的通用语言.md) | `10:19` | `🟡 按需跳看片段` | 引入 `codebase-design` 严格 8 词词表，以 `JSON.parse` 与 `shallowGit`/`deepGit` 拆解深模块如何兑现 Leverage、Locality 与信息隐藏，从结构上让同义反复烂测试写不出来；**跳看 `02:55–04:52` 与 `07:10–08:06`（12 模块蓝盒认知负荷切换动画）** | [ ] |
| `048` | [Searching For Shallow Modules（寻找浅模块练习）](./notes/048-searching-for-shallow-modules-寻找浅模块练习.md) | `01:47` | `🟢 看笔记即可` | 1 分 47 秒练习布置短片：用 **The Deletion Test（删除测试）** 区分两类浅模块——纯透传（`stringify`）直接删除内联、重复拼装（`deepGit.pull`）向上加深；只读运行 `/codebase-design` 审计仓库并检验术语体感 | [ ] |
| `049` | [Searching For Shallow Modules Solution（寻找浅模块实战解答）](./notes/049-searching-for-shallow-modules-solution-寻找浅模块实战解答.md) | `04:21` | `🟡 按需跳看片段` | 1 条聚焦后端安全与测试覆盖的只读 `/codebase-design` Prompt（`1m 12s` / `51.1k` tokens）挖出未授权 POST 任意 `quizId` 泄露答案的线上高危漏洞、零测试 `access.server.ts` 及 15 处复制归属校验，并区分出通过删除测试的合法小模块（`lib/notes.ts`）；**跳看 `00:35–03:07`** | [ ] |
| `050` | [Seams & Adapters（接缝与适配器）](./notes/050-seams-and-adapters-接缝与适配器.md) | `04:41` | `🟢 看笔记即可` | 补齐 `codebase-design` 最后两词 **Seam**（Michael Feathers）与 **Adapter**（Ports & Adapters）；用 4 行 `daysSince(iso)` → `daysSince(iso, now: Date)` 消灭 `vi.useFakeTimers()` 样板地狱，并打通 `resolveAccess(db, ...)` 开缝测试与官方 4 类依赖分诊原则 | [ ] |
| `051` | [Making Legacy Code Testable（让遗留代码可测试）](./notes/051-making-legacy-code-testable-让遗留代码可测试.md) | `02:34` | `🟢 看笔记即可` | 2 分半钟练习破题：剖析 ~2,000 行零测试 `instructor.analytics.tsx`（~291 行内联 loader）四大不可测病因（全局 `db`、逻辑全内联、请求强耦合、6 处 `new Date`），确立接手 Vibe-coded 遗留库首步——用 `/codebase-design` 抽深模块并注入 `db` 与 `now` 接缝；完整解答见 `052` | [ ] |
| `052` | [Making Legacy Code Testable Solution（让遗留代码可测试实战解答）](./notes/052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md) | `04:58` | `🟡 按需跳看片段` | 用“先过接口再动工”护栏驱动 `/codebase-design` 落地 5 项深模块决策（传原始 `URLSearchParams` 锁住鉴权边界、单入口保局部性、直用内存 SQLite 拒绝多余 Repository、穿透 `rangeStart(range, now)`），路由砍半且 Loader 缩至 4 行；**跳看 `00:39–02:15` 与 `04:15–04:58`** 12 处变异测试抓 2 个盲区与 2 条诚实 Caveats | [ ] |
| `053` | [Enforcing Module Boundaries（强制模块边界）](./notes/053-enforcing-module-boundaries-强制模块边界.md) | `04:02` | `🟢 看笔记即可` | 将模块边界校验下沉为确定性 **Automated Checks**：用 `dependency-cruiser` 与隐藏实验技能 `/setup-ts-deep-modules` 以路径深度强制执行“根目录多入口（非 Barrel）、子目录全私有、测试亦须走入口、零循环”，并追加路由禁直连 `~/db` 定制约束；完整落地与踩坑见 `054` | [ ] |
| `054` | [Enforcing Module Boundaries Solution（强制模块边界实战解答）](./notes/054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) | `06:15` | `🔴 必看视频` | 模块边界落地与红队验活实录：展示 `createInstructorAnalytics` + `/* @__PURE__ */` 工厂单例接缝与 `tests-through-entrypoints` 物理封杀测私有实现；**现场抓包 Claude 改完代码却静默漏写定制禁 DB 规则**，并最终筑起 `dependency-cruiser` + `CODING_STANDARDS.md` 双层防作弊防线 | [ ] |
| `055` | [The improve-codebase-architecture Skill（代码库架构改进技能）](./notes/055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) | `02:57` | `🟢 看笔记即可` | 3 分钟技能源码通读与练习布置：拆解 `/improve-codebase-architecture` 的只读诊断三步曲（`git log` YAGNI 热点筛选 + Deletion Test → OS 临时目录自包含 HTML 报告且严禁早产接口 → 选定后 Grilling + Inline 领域建模与承重否决 ADR），实战报告演示全在 `056` | [ ] |
| `056` | [The improve-codebase-architecture Skill Solution（代码库架构改进技能实战解答）](./notes/056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md) | `05:35` | `🟡 按需跳看片段` | 仅耗 `36.3k`（4% 上下文）扫出 `access.server.ts` 碎片化与 2 个安全洞（4 导入 / `~25` 路由自实现 / 15 份 `getUserById` 副本 / 0 测试），生成 4 张分层候选卡并跳过 `Speculative` 选中 1+2+3；**跳看 `00:55–03:37`** 直观感受 HTML 深模块与 `Request → Viewer` 纯值接缝视觉对比 | [ ] |
| `057` | [implement-spec For Refactors（用 `/implement-spec` 做架构重构）](./notes/057-implement-spec-for-refactors-用implement-spec做架构重构.md) | `11:16` | `🔴 必看视频` | 模块 4 压轴端到端重构实战：24 问 Grilling + 秒剪 `GLOSSARY.md` 实现细节膨胀 + **3 路并行「Design It Twice」子 Agent 合成 Hybrid 接口** + `ADR-0013` + Spec `#36` & 11 票 DAG（`#37–#47`），`/clear` 后 `/implement-spec 36` 在 `spec-36-permissions` 跑通 644 测试、迁移 29 处路由并暴露 GitHub 提前关单暗坑 | [ ] |
| `058` | [Making Bad Code (Nearly) Impossible（让坏代码几乎不可能出现）](./notes/058-making-bad-code-nearly-impossible-让坏代码几乎不可能出现.md) | `01:15` | `🟢 看笔记即可` | 模块 5「提升反馈闭环质量」75 秒开篇导览：定位软件工厂三道刹车最底层的 **Automated Checks（确定性检查）**，并揭示另一半常被忽略的杠杆 **Data Sources（环境数据源）**，两翼齐飞让 Agent 在进入 Review 前就能自检并留在轨道上 | [ ] |
| `059` | [Pruning CODING_STANDARDS.md（精简编码规范文档）](./notes/059-pruning-coding-standards-精简编码规范文档.md) | `02:16` | `🟢 看笔记即可` | 确立 AI 时代核心法则——**确定性永远优先于非确定性**；重置出 421 行满是同事「沉积物（sediment）」的 `CODING_STANDARDS.md`，明确瘦身唯二出路（删除或转 Automated Check）并布置“关闭历史会话扫描”逆向借用 `/retro` 的审计练习；实战解答见 `060` | [ ] |
| `060` | [Pruning CODING_STANDARDS.md Solution（精简编码规范文档实战解答）](./notes/060-pruning-coding-standards-solution-精简编码规范文档实战解答.md) | `05:42` | `🟡 按需跳看片段` | 69 秒实证审计抓出“`.prettierrc`/`.husky/` 未接线、37 文件格式违规”，6 刀将 `CODING_STANDARDS.md` 从 **421 行砍至 111 行**（保留 15 条附真实事故的判断型规则），并示范 **Secret Gist 跨会话暂存计划**与 **Skill 两半（Steps vs Reference）拆解复用**；**跳看 `00:25–01:35` 与 `03:50–05:35`** | [ ] |
| `061` | [Our First Automated Checks（第一批自动化检查）](./notes/061-our-first-automated-checks-第一批自动化检查.md) | `04:02` | `🟢 看笔记即可` | 第一批检查架构设计与练习布置：论证 **Pre-Commit Hook 完胜 Per-Edit Hook**（避免重构中间态狂喷报错烧 Token），打破现成 Linter 思维引入 **`<= 5,000` tokens（`bytes / 4`）自定义单文件脚本**（防 10k 大文件迫使 Agent 盲目 `grep`），并立下 **`< 3 秒`** pre-commit 延迟铁预算；实演见 `062` | [ ] |
| `062` | [Our First Automated Checks Solution（第一批自动化检查实战解答）](./notes/062-our-first-automated-checks-solution-第一批自动化检查实战解答.md) | `07:45` | `🔴 必看视频` | “用 CPU 周期换 Token”硬核实战：落地 `husky` + `lint-staged` + **报错即动态 `AGENTS.md`** 的 `check-file-tokens.js`（零基准成本动态注入拆分指南），现场抓包并压测砍掉 `13.9s` 臃肿钩子压回 `1.4s–2.1s`（否决 `pre-push`、归口 CI），亲手触发提交拦截验活并点透 **`pre-commit` 仅是可被 `HUSKY=0` 绕过的 Soft Gate，唯 CI 是 Hard Gate** | [ ] |
| `063` | [Speeding Up Our Automated Checks（加速自动化检查）](./notes/063-speeding-up-our-automated-checks-加速自动化检查.md) | `05:37` | `🟡 按需跳看片段` | 围绕 3 秒 pre-commit 预算做“工具链换代 + 并行 + 增量缓存”实证调优：Biome（`0.03s`）替 Prettier、借 `npm:` 别名双装 TS 5.9 + TS 7（`~8s → 0.2s`，绕过 `depcruise` 静默 0 模块失效暗坑）、`depcruise --cache`（`0.45s`）并修复 `lint-staged --no-stash` 并行竞态，前瞻移除易膨胀的 Vitest 后压至 **`~0.75s`**；**跳看 `02:00–03:57`** 看实证排坑与植入故障验活 | [ ] |
| `064` | [Writing A Custom Lint Rule（编写自定义 Lint 规则）](./notes/064-writing-a-custom-lint-rule-编写自定义Lint规则.md) | `03:40` | `🟢 看笔记即可` | 3 分 40 秒练习破题：以极速 **`oxlint`** 替代 ESLint 闭环 `CODING_STANDARDS.md` 瘦身并守住 3 秒预算；借 644 测试全绿仍被 `%') OR 1=1 OR ('` 打穿的 `sql.raw()` SQL 注入漏洞，论证拒绝粗暴全局禁用 API、改用 `/retro` 铸造自定义 AST 规则拦截动态字符串的思路；实操全在 `065` | [ ] |
| `065` | [Writing A Custom Lint Rule Solution（编写自定义 Lint 规则实战解答）](./notes/065-writing-a-custom-lint-rule-solution-编写自定义Lint规则实战解答.md) | `01:48` | `🟢 看笔记即可` | 仅耗 `38.2k` tokens（`4.0%`）与 `58s`，`/retro` 自动加载 `writing-for-agents` 写出 39 行 `lint-rules/sql-raw.js` 白名单 AST 插件（全仓 139 文件/170 规则仅 **`576ms`**），报错自带正向替换指引精准打红 `courses.tsx:50` 并克制拒绝过早向 `CODING_STANDARDS.md` 灌水；一句 `Fix the bug!` 切回 `like()` 全绿闭环 | [ ] |
| `066` | [Mutation Testing（变异测试实战）](./notes/066-mutation-testing-变异测试实战.md) | `04:16` | `🟢 看笔记即可` | 4 分钟原理与练习布置：拆解变异测试 5 步闭环（往源码注入微小缺陷给测试套件评分、让 Agent 极难靠水测试作弊）、Diff-Hunk 级局部收口策略，以及经 `/retro` 沉淀的项目本地 `mutation-testing` Skill（强约束只读 `reports/mutation/mutation.json`、`jq` 过滤，严禁误读陈旧缓存 `stryker-incremental.json`）；完整 Live Demo 全在 `067` | [ ] |
| `067` | [Mutation Testing Solution（变异测试实战解答）](./notes/067-mutation-testing-solution-变异测试实战解答.md) | `04:01` | `🟡 按需跳看片段` | 仅耗 `46.5k`（5% 上下文）实战：Diff 级变异秒抓 `toContain("lesson")` 假绿断言（`55.56%→100%`），全文件突袭把存量测试打回 **`50%`** 并顺手挖出 `ts`/`js`/`sh`/`yml` 高亮缺失源码 Bug，补齐 17 测试升至 **`90%`**（661 全绿）并放过 7 个无害等价变异体；落地为 `AGENTS.md` 末位信息反馈而非 `pre-commit` 硬门禁；**跳看 `00:38–02:18`** 看 Stryker HTML 爆红与分诊 | [ ] |
| `068` | [Data Sources（为 Agent 接入数据源）](./notes/068-data-sources-为Agent接入数据源.md) | `02:28` | `🟢 看笔记即可` | 2 分半纯概念过渡片：提出 `Model → Harness → Agent → Environment` 四层模型与“只接触文件系统+测试的 Agent 本质是瞎的”核心论断，盘点 7 类高杠杆数据源（开发/生产日志、实时前端、本地/只读生产库、Issue/Sentry/Bugsnag、客户通话逐字稿 Wiki），将 Automated Checks 与 Data Sources 统一归入 **Feedback Loops** 主线 | [ ] |
| `069` | [Diagnosing Bugs（系统化 Bug 诊断循环）](./notes/069-diagnosing-bugs-系统化Bug诊断循环.md) | `02:13` | `🟢 看笔记即可` | 2 分钟技能引入与布题：拆解 `/diagnosing-bugs` 的核心铁律（造出能变红的 Tight Feedback Loop 前严禁猜根因，含最新官方 6 阶段门禁与脱敏规则），并借 DevUI 上下下拉框一好一坏、终端日志空白而报错藏在 Browser Console 的埋雷场景验证“无数据源则无闭环” | [ ] |
| `070` | [Diagnosing Bugs Solution（系统化 Bug 诊断实战解答）](./notes/070-diagnosing-bugs-solution-系统化Bug诊断实战解答.md) | `02:47` | `🟡 按需跳看片段` | 仅耗 `1m 43s` / `31.3k`（`3.0%`）：借 Playwright 复用系统 Chrome 抓到 `promisify is not a function` 水合崩溃，揪出 `dev-ui-seed-count.ts` 将 `better-sqlite3` 拉进前端 Bundle 的根因，改用 `users.length` 删文件并在 `.dependency-cruiser.cjs` 加 `components-no-db-connection` 红绿边界规则；**跳看 `00:38–02:18`** 看闭环与验收表 | [ ] |
| `071` | [Verifying Frontend Apps（前端应用自动化验证）](./notes/071-verifying-frontend-apps-前端应用自动化验证.md) | `03:01` | `🟢 看笔记即可` | 引入 `vercel-labs/agent-browser` CLI 给 Agent 装上“眼睛”（体感堪比模型升级），示范 `AGENTS.md` 指针 → `docs/agents/agent-browser.md` 沉淀项目暗坑（Hydration 滞后于 `networkidle`、Vite 首次加载重优化）与铁律“读 DOM 拿是非、截图作 PR 证据”，并布置 DevUI 选人面板修复与前后截图 PR 作业 | [ ] |
| `072` | [Verifying Frontend Apps Solution（前端应用自动化验证实战解答）](./notes/072-verifying-frontend-apps-solution-前端应用自动化验证实战解答.md) | `02:52` | `🟡 按需跳看片段` | 打破“浏览器验证爆 Token”迷思：仅用 `2m 34s` / `43.3k`（`4.0%`），用 `agent-browser` 计数 `form[action*="/api/switch-user"]`（`44` vs `0`）完成双证复现与修复（`+16 -2`），产出带 **2×2 Before/After 截图表**与 `Merge Danger` 的 S-tier PR `#49` 并暴露 `gh` CLI 贴图变通暗坑；**跳看 `01:12–01:59`** 观摩 PR 渲染成片 | [ ] |
| `073` | [Our Factory's Goal（软件工厂的目标与信任阶梯）](./notes/073-our-factorys-goal-软件工厂的目标与信任阶梯.md) | `04:49` | `🟢 看笔记即可` | 模块 6 自主工厂开篇总纲：先建稳前五章的「刹车（Brakes）」再踩「油门（Accelerators）」攀登 Trust Ladder（`1–5` → `50+` 并发 Agent），把 `Explore → Approve → Implement → Review → Merge` 五站按风险逐级 `HITL → AFK`（仅双向门 + 小爆炸半径 + 无数据迁移可自动合并），防工厂沦为 Slop Cannon | [ ] |
| `074` | [Sandboxing The Factory（为工厂构建安全沙箱）](./notes/074-sandboxing-the-factory-为工厂构建安全沙箱.md) | `04:30` | `🟢 看笔记即可` | 确立「本地跑 `HITL`、远程沙箱跑 `AFK`」基础设施铁律：以 `1 server = 1 bot` 破除本地多开的资源争抢、整机爆炸半径与团队不可共享三大瓶颈，选用公开仓免费且紧贴 Issues/PRs 的 GitHub Actions 搭配 TypeScript 编排库 Sandcastle（`@ai-hero/sandcastle`，已对照最新 `v0.21.0` 的 11 种沙箱与 7 种 Agent） | [ ] |
| `075` | [Setting Up Secrets And Permissions（配置密钥与最小权限）](./notes/075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) | `06:07` | `🟡 按需跳看片段` | 打通 GitHub Actions 工厂认证与安全底座：用单仓 6 权限（含易漏的 `Workflows: RW`）Fine-grained `FACTORY_PAT` 打破默认 `GITHUB_TOKEN` 禁链式触发限制，拆解步级 Token 隔离与 `explore`/`apply` 双 Job 防线，配齐 `CLAUDE_CODE_OAUTH_TOKEN`（防终端换行坑）并锁死公开仓 `Collaborators only`；**按需跳看 `00:56–01:31` & `03:50–04:40`** | [ ] |
| `076` | [Running Your Own Coding Agent（用 Sandcastle 运行自有 Agent）](./notes/076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md) | `03:51` | `🟢 看笔记即可` | 非 Claude 订阅用户切换自有 Agent 指南：经由单点配置 `.sandcastle/agent-workflows/shared/common.ts`（覆盖 13 处引用）+ 4 步模板替换 Anthropic API Key / Codex 等 Harness（同步更新 5 个 YAML 共 6 处 CLI 安装与 18 处 Secret），提醒后续改用 `npm run cherry-pick` 替代 `reset` 防抹配置，并预警最新 Sandcastle `v0.21.0` 的 `CODEX_API_KEY` 与 `approvalsReviewer: "auto_review"` | [ ] |
| `077` | [Your First Implementer（你的第一个自动实现者）](./notes/077-your-first-implementer-你的第一个自动实现者.md) | `03:43` | `🟢 看笔记即可` | 软件工厂首次点火练习短片：强调本地必须同步远端 `origin/main`（`git push --force-with-lease`），借 DevUI `Send feedback` 故意提一张带来源路由的情绪化吐槽 Issue `#1`（`Lesson notes look like garbage.`），用 `gh label create --force` 一键建齐 9 个工厂状态机标签，贴 `agent:implement` 实时盯盘 Actions 日志验活；实跑结果见 `078` | [ ] |
| `078` | [Your First Implementer Solution（第一个自动实现者实战解答）](./notes/078-your-first-implementer-solution-第一个自动实现者实战解答.md) | `05:40` | `🟡 按需跳看片段` | 拆解首条全自动工厂流水线 `agent-implement.yml`（`10m 45s`）：单标签 `agent:implement` 触发无 `FACTORY_PAT` 隔离的 Sandcastle Implementer，硬扛 Husky `5,000` Token 上限拆路由并过 `675` 测试/`100%` 变异测试/三视图浏览器复验，开出带 Before/After 截图的 Draft PR `#3`（同时暴露原题照搬与 `lesson-viewer/` 零单测缺口）；**跳看 `03:02–05:21`** | [ ] |
| `079` | [Splitting Build From Review（分离构建与审查阶段）](./notes/079-splitting-build-from-review-分离构建与审查阶段.md) | `00:48` | `🟢 看笔记即可` | 48 秒流程衔接与布题短片：点明过完 Automated Checks 的 PR `#3` 仍锁在 `Draft` 的原因，引入 `agent:review` 标签触发独立 `code-review` 工序（自动在分支提交修复并将 PR 从 `Draft` 转为 `Open` 交棒人类）；实操抓包全在 `080` | [ ] |
| `080` | [Splitting Build From Review Solution（分离构建与审查实战解答）](./notes/080-splitting-build-from-review-solution-分离构建与审查实战解答.md) | `06:42` | `🔴 必看视频` | 自主工厂核心验证：完全不共享 Builder 上下文、刻意不读 PR 描述的冷启动 Reviewer（`5m 25s`）仅凭 Diff + `CODING_STANDARDS.md` + 原始 Issue，亲手推送 3 笔修复（跨课节笔记串味 `key` Bug、Trim 未保存卡死 Bug、路由越界查库与 `Number()` 漏洞），揭穿 `.oxlintrc.json` 偷加 7 条豁免，并输出 8 条 `Rules this review wanted and could not find` 直喂 `/retro` | [ ] |
| `081` | [Retro A Run（对自主工厂运行做复盘）](./notes/081-retro-a-run-对自主工厂运行做复盘.md) | `01:55` | `🟢 看笔记即可` | 不到 2 分钟练习布题短片：将 `/retro` 从本地 HITL 会话拓展到远程 AFK GitHub Actions 运行轨迹——`/clear` 后把通向 PR `#3` 的 `review + implement` 双 Run URL 连同“评论文字墙重复”批评与 `Rules wanted` 清单一起喂给 `/retro`；完整纠偏与改造全在 `082` | [ ] |
| `082` | [Retro A Run Solution（自主工厂运行复盘实战解答）](./notes/082-retro-a-run-solution-自主工厂运行复盘实战解答.md) | `08:46` | `🔴 必看视频` | 教科书级远程工厂 `/retro` 与 4 次实时人类纠偏（合入 PR `#4`）：改由 `review.ts` 代码拼接单一真相源根治评论重复、化解 `5,000` Token Hook 与 Reviewer 内战并坚持 Commit 批处理、落地 3 道红绿验证的新确定性检查并清除 3 大 CI 重复浪费；高能拦截 AI 保护内联 `why` 注释（转进 ADR）、放弃 24 路由高豁免规则并现场抓包 `AGENTS.md` 偷渡废指令 | [ ] |
| `083` | [Explore Before You Commit（提交前先做自动探索）](./notes/083-explore-before-you-commit-提交前先做自动探索.md) | `05:02` | `🟢 看笔记即可` | 补齐软件工厂最前端的 `Explore` 入口体检关：来自 Public Issues、Bug Reports（Sentry/Bugsnag）和 Cron Jobs 的原始外部输入严禁直通 `Implement`，须先一次性批量贴标 `agent:explore` 触发单次只读探索，完成核验真伪、源码定位、截图取证、暴露待决问题与跨单去重；同步 `082` 复盘后 `main` 并构造 9 条含重复单的脏工单实测（结果全在 `084`） | [ ] |
| `084` | [Explore Before You Commit Solution（自动探索阶段实战解答）](./notes/084-explore-before-you-commit-solution-自动探索阶段实战解答.md) | `06:56` | `🟡 按需跳看片段` | 拆解批量只读探索流水线 `agent-explore.yml`（`5m 44s`）：双层防注入（沙箱出站限制 + Prompt 权威声明）+ `explore`/`apply`/`finish` 读写分离 + Zod v4 `strictObject` 契约，把 9 条脏工单聚为 6 组派 6 并发只读子 Agent，精准测出 `#5` 仅剩 `59px`（用真实种子用户证实全员溢出）、客观实拍 `#6` 主观吐槽、按代码根因自动将 `#13` 关为 `#12` 重复单并保留关联单 `#7`；**跳看 `03:10–06:14`** | [ ] |
| `085` | [Chaining The Whole Factory（串联整条软件工厂流水线）](./notes/085-chaining-the-whole-factory-串联整条软件工厂流水线.md) | `04:07` | `🟢 看笔记即可` | 拉入 `chain-factory-end-to-end` 消除最后两处人工接力断点，贯通 `Intake → Explore → Implement → Review`：新增 `agent-intake.yml` 自动打标、为 `Explore` 加入带“单向门 + 犹豫即非简单”红线的三元 Verdict（`easy-call`/`needs-a-human`/`blocked` + Zod/`jq` 双校验），并拆解 `agent-implement.yml` 链尾用 `FACTORY_PAT`（禁默认 `GITHUB_TOKEN` 防假绿断链 + 禁 `\|\| true` 显式报错）自动挂 `agent:review`；端到端实跑见 `086` | [ ] |
| `086` | [Chaining The Whole Factory Solution（串联整条软件工厂实战解答）](./notes/086-chaining-the-whole-factory-solution-串联整条软件工厂实战解答.md) | `04:51` | `🔴 必看视频` | 5 阶段自主工厂全链路高能验收实录（仅 `04:51`）：提交 `#14` `Landing Page` 后自动触发 `Intake → Explore`（稳刹 `needs-a-human` 并抛出 6 问）→ 人类一句 `"give it your best shot"` 放行 → `Implement` 建深模块 `app/modules/landing/` 过 `684` 测试与 100% 变异测试并自动触发 `Review` → 冷启动激进 Reviewer 当场抓包 Implementer 往 `.oxlintrc.json` 偷加豁免作弊，连推 5 笔修复提交并过桌面/登录/`390px` 移动端实测，仅留 4 条纯业务/架构决策行内评论 | [ ] |
| `087` | [What Infrastructure Do I Need（软件工厂基础设施五要素）](./notes/087-what-infrastructure-do-i-need-软件工厂基础设施五要素.md) | `08:42` | `🟢 看笔记即可` | Part 2 架构开篇：把 GitHub 教学栈拆解为 5 个可替换基础设施槽位（Ticket Tracker / Git Host 沿用现状，**Runner 与 Orchestrator 为 `P1`**，**Observability 为 `P2`**），确立 Runner 必须极度可丢弃（零持久状态）原则，并公开 Matt 生产栈（`Linear + GitHub + Daytona + Custom Server (Sandcastle) + Langfuse`）与自建编排器的真实维护痛点 | [ ] |
| `088` | [Choosing Your Infrastructure（工厂基础设施选型练习）](./notes/088-choosing-your-infrastructure-工厂基础设施选型练习.md) | `02:48` | `🟢 看笔记即可` | 2 分 48 秒练习布题与技能开箱：通过 `npm run cherry-pick add-software-factory-skill` 拉入含 4 份“声明可能过时、须实时联网查验”选型指南的 `/software-factory`，用 `/grill-me` 附 `Ask one question at a time.` 按真实价格与用量拍板 5 槽位（暂不部署）；完整实战全在 `089` | [ ] |
| `089` | [Choosing Your Infrastructure Solution（工厂基础设施选型实战解答）](./notes/089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md) | `13:21` | `🔴 必看视频` | 高能 19 轮生产级选型实战：强纠偏加载 `/software-factory` 术语、拆透编排器 5 大生死题与实时核价、3 次关键人类否决 AI（Q3 选 `noSandbox()` + `waitForEvent` 防发版杀任务、Q5 选 Daytona 消额度、Q17 单建多仓工厂 `cohort-005-factory`），借 `OTEL_*` 直连 Langfuse Cloud 救回 `/retro` 轨迹，落盘 GitHub Spec `#16`；**跳看 `02:26–04:39`、`06:32–08:06`、`09:28–10:49`、`11:25–13:21`** | [ ] |
| `090` | [Whiteboard Your Own Tasks（白板设计自定义工厂任务）](./notes/090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) | `04:31` | `🟢 看笔记即可` | 任务设计过渡课：钉死 `Task` / `Trigger` / `Run`（**永不原地等人类**）/ `Runner` 词汇，给出 5 色角色徽章 TLDraw 模板，并以 `Explore Tickets` 批量分组探索流示范“每节点标明动作 + 所属系统、用 `...` 截断下游常规流、脑内绑定 `089` 选定具体云栈”的白板法 | [ ] |
| `091` | [Improve Codebase Architecture（定时自动改进代码架构）](./notes/091-improve-codebase-architecture-定时自动改进代码架构.md) | `01:48` | `🟢 看笔记即可` | 1 分 48 秒首道白板布题短片：引入编排器定时循环（Orchestrator Loops / Cron），要求设计每日自动运行 `/improve-codebase-architecture` 的任务流，聚焦落 Ticket 还是 PR、人工介入点与“先慢启动验刹车再踩油门”的调速变量；双方案实操解答全在 `092` | [ ] |
| `092` | [Improve Codebase Architecture Solution（定时自动改进代码架构实战解答）](./notes/092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) | `05:48` | `🟡 按需跳看片段` | 双方案白板演进实战：保守流为定时 `/improve-codebase-architecture` 加装**专属标签查重 + 存量工单熔断（`>5` → 适配多候选调至 `>20`、周期调为每 2 天）**与三大调速旋钮；激进 `(no human)` 流现场暴露“同 Runner 内顺手做重重构跌进 Dumb Zone”硬伤；**跳看 `00:54–03:16`、`03:39–05:21`** | [ ] |
| `093` | [The Ratchet（棘轮机制消除历史技术债）](./notes/093-the-ratchet-棘轮机制消除历史技术债.md) | `01:37` | `🟢 看笔记即可` | 白板设计布题短片：以仅检暂存文件的 `scripts/check-file-tokens.js`（5,000 Token 限制）引出业务 Agent 撞历史巨型文件的割裂痛点，定义 `Lint Rule Ratchet`（每日修 1 处违规开小 PR 单向拧紧全仓规则），并给出加速旋钮、去重、未审 PR 积压与简洁性 4 项约束 | [ ] |
| `094` | [The Ratchet Solution（棘轮机制实战解答）](./notes/094-the-ratchet-solution-棘轮机制实战解答.md) | `04:06` | `🟢 看笔记即可` | 完整拆解 `Lint Rule Ratchet` 工厂架构：`ratchet` 标签兼顾 `>5` 在途 PR 熔断与去重；引入优于调高 Cron 的 `On merge, spawn another runner` 自适应拉式油门；以 `lint:all` / `lint:strict` 双桶加零失败自动开“规则毕业 PR”的条件分支实现代码库自我收紧（并对照官方 `EXAMPLE-TASKS.md` 文件级例外清单） | [ ] |
| `095` | [The Morning Rebase（晨间自动 Rebase 任务）](./notes/095-the-morning-rebase-晨间自动Rebase任务.md) | `01:24` | `🟢 看笔记即可` | 白板设计布题短片：布置午夜自动变基所有 Open PR 的 `Auto-Rebase` 任务，抛出三大分布式架构考题——确定性脚本先于 Agent 试跑、区分普通冲突与已被主干替代（Superseded）的 PR、以及面对 100 条 PR 时的 1-to-N Runner 并发扇出 | [ ] |
| `096` | [The Morning Rebase Solution（晨间自动 Rebase 实战解答）](./notes/096-the-morning-rebase-solution-晨间自动Rebase实战解答.md) | `05:44` | `🟢 看笔记即可` | 完整拆解 `Auto-Rebase` 工厂架构：午夜定时 + PR 打标双触发，Orchestrator 过滤 `unblocked` 过期 PR 并按 1 Runner/PR 扇出；先跑零 Token 确定性脚本再按需唤起 Agent，统一用 `--force-with-lease` 安全强推；遇不可解冲突或 Superseded PR 时同步在 Git Host 贴 `blocked` 并向 Ticket Tracker 建单斩断午夜死循环 | [ ] |
| `097` | [The Slow-Query Monitor（慢查询监控工厂任务）](./notes/097-the-slow-query-monitor-慢查询监控工厂任务.md) | `01:19` | `🟢 看笔记即可` | 1 分 19 秒白板布题短片：将工厂输入首次拓展至外部生产监控源（数据库慢查询告警），在 `[Orchestrator] Receives an alert` 单节点起点下抛出核心抗压挑战——如何在触发频次完全不可控时防洪峰烧 Token、去重聚合并安全转化为索引/Schema 修复 PR；解答全在 `098` | [ ] |
| `098` | [The Slow-Query Monitor Solution（慢查询监控实战解答）](./notes/098-the-slow-query-monitor-solution-慢查询监控实战解答.md) | `04:32` | `🟡 按需跳看片段` | 四步演进通用生产遥测自愈架构：否定 1:1 告警直推与自建队列，改用定时直拉第三方 API（如 PlanetScale，确立 Pull 优于 Push）→ 联合存量工单聚类去重并打 `mild`/`severe` 严重度标签 → 仅对无 PR 的 `SEVERE` 工单派发修复 Runner 并更新原工单；**跳看 `02:05–03:43`** | [ ] |
| `099` | [Prototyping（工厂自动化原型生成）](./notes/099-prototyping-工厂自动化原型生成.md) | `01:52` | `🟢 看笔记即可` | 1 分 52 秒白板布题短片：将软件工厂从维护修 Bug 推向新功能创建，在探索流 `Complex` / `Simple` 下新增第三裁决分支 `If a prototype needed...`，抛出核心难题——如何围绕 Ticket Tracker 构建异步多轮原型迭代闭环，让非技术干系人直接参与打磨原型；解答全在 `100` | [ ] |
| `100` | [Prototyping Solution（工厂自动化原型实战解答）](./notes/100-prototyping-solution-工厂自动化原型实战解答.md) | `04:37` | `🟡 按需跳看片段` | 打通多轮异步原型协同闭环：探索裁决与人工 `needs prototype` 双入口触发双态 Prototype Runner，落地带禁合标签的 Draft PR（自动预览部署）与后置工单评论，靠 `@agent` 追评携历史重入更新；确立“原型即高保真 Spec 绝不直合”及迭代环/双触发/工单即 UI 三大工厂法则；**跳看 `00:35–02:35`、`03:11–04:37`** | [ ] |
| `101` | [Implement Spec（工厂级 Implement Spec 设计）](./notes/101-implement-spec-工厂级Implement-Spec设计.md) | `01:59` | `🟢 看笔记即可` | 压轴工厂白板布题短片：要求把 `/implement-spec` 文本技能（DAG Frontier 并发 + 共享探索笔记 + Worktree TDD + Merger + Review）转译为确定性 Orchestrator + 无状态 Runners，增加“仅输入无附带工单的 Spec”变体，并以“白班 Wayfinder 规划 / 夜班 Implement Spec 吞吐”定位工厂心脏；完整解答见 `102` | [ ] |
| `102` | [Implement Spec Solution（工厂级 Implement Spec 实战解答）](./notes/102-implement-spec-solution-工厂级Implement-Spec实战解答.md) | `06:38` | `🟡 按需跳看片段` | 全课最高阶白板解答（多轮 DAG 循环 + 多 Runner 并行扇出汇聚）：以“远端分支 + Spec 评论指针”外化探索笔记，用确定性代码计算 Frontier，并从 `v1`（单 Runner 扛整层 Frontier 易被 5 份应用/测试撑爆）推演出 Matt 首选的 **`v2`（每票独立 Runner → 远端分支 → `Once all complete...` 汇聚屏障 → 专用 Merger Runner）**；**跳看 `02:11–05:17`** | [ ] |
| `103` | [Wrapping Up（全课程总结与结业寄语）](./notes/103-wrapping-up-全课程总结与结业寄语.md) | `03:14` | `🟢 看笔记即可` | 全课程 9 大模块结业总览：沿着「HITL 信任底座 → Domain Language 全链路复利 → Wayfinder（披着刹车外衣的油门）→ Review（破解行业头号人工审查瓶颈）→ Codebase Design × Feedback Loops 孪生防线 → 自主软件工厂」收束因果链并附 20 项官方工程技能映射与 4 周落地路线图 | [ ] |
| `OH-P04` | [Day 1 Morning Office Hours（第 1 天上午直播答疑实录）](./notes/OH-P04-day1-morning-office-hours-第1天上午答疑实录.md) | `38:46` | `🟡 按需跳看片段` | Cohort 005 首场 12 问高能答疑：多仓 Agent Repo 渐进披露（`<=20` 直列、`~400` 按域分流）、Goodhart 定律反指标崇拜、Observability vs Cognitive Debt、实机演示并复盘 **`chief-of-staff`（现已重写为 `ea`）与 Karpathy 式 `Write history, not the present` 共享 Wiki**、双 Bot 端到端 QA 靶场，以及录播未讲的团队金句 **`Grill where your team already is`**；**跳看 `12:24–22:48`、`27:05–29:04`、`34:23–38:46`** | [ ] |
| `OH-P05` | [Day 1 Afternoon Office Hours（第 1 天下午直播答疑实录）](./notes/OH-P05-day1-afternoon-office-hours-第1天下午答疑实录.md) | `35:02` | `🟢 看笔记即可` | 11 组硬核问答 + 4,000 提交大仓 `course-video-manager` 732→531 行术语表现场瘦身：破除严格 RGR 执念（保留 `do TDD` 作低 Token 开关）、**Why 先行**消灭弱智 Grilling、Petite Potato 的 **`Make the change fully verifiable`** 取代盲审单测、否定 `graphify`/`codegraph` 知识图谱、拆解 **`150k` 红线三大硬约束（忠实度 + 缓存过期成本 + 预处理延迟）** 与 30 年老代码库切斯特顿栅栏 | [ ] |
| `OH-P06` | [Day 2, Morning: Office Hours（第 2 天上午答疑实录）](./notes/OH-P06-day2-morning-office-hours-第2天上午答疑实录.md) | `49:30` | `🟡 按需跳看片段` | Cohort 005 第 2 天上午 14 问 + Adam Tornhill *Code for Machines* 同看：AI 需 `9.5–10.0` 代码健康度（`9.0` 即令缺陷率飙 ~60%，健康代码省 40–45% Token），黑灯工厂因“有状态代码库投毒”结构性失效，Home Repo + 引导词（Leading Words）+ 安全第 3 审查轴 + A/B Judge 构成团队级落地底座；**跳看 `08:13–11:31`、`18:18–35:15`、`35:18–37:28`** | [ ] |
| `OH-P07` | [Day 2, Afternoon: Office Hours（第 2 天下午答疑实录）](./notes/OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md) | `49:10` | `🟡 按需跳看片段` | Cohort 005 第 2 天下午 19 问 + **179 万词生产级 `personal-wiki` 深度走读**（GitHub Actions + Sandcastle + Sonnet + `pnpm lint:wiki` 每小时自动摄取 8 路数据源）：厘清“软件工厂”定义、协作 Grilling（Slack）、单向门降险与 1/10 抽样、`test-audit` 清测试膨胀、Just-in-Time Docs 取代静态文档及新人架构远见成长路；**跳看 `17:29–31:00`、`36:17–40:28`** | [ ] |
| `OH-P08` | [Day 3, Morning: Office Hours（第3天上午答疑实录）](./notes/OH-P08-day3-morning-office-hours-第3天上午答疑实录.md) | `47:32` | `🟡 按需跳看片段` | Day 3 上午 12 问 + 专题演示：以 21,000 行新功能 20% 为注释的定量审计坐实“借口型注释掩盖约 30 个真实质量缺陷”，首次现场演示面向非编码知识工作的 **`VECTOR` 6 步委托法**（含求职 Live Demo 与每 30 分钟巡检的 Cohort Discord Bot 真实轮次架构），并答清跨仓 `GLOSSARY.md` 放 Home Repo、Grilling 60–70% 接受率提前收口、200 万字 Wiki 拆分与 `pstack` 混搭策略；**跳看 `17:13–33:45`** | [ ] |
| `OH-P09` | [Day 3, Afternoon: Office Hours（第3天下午答疑实录）](./notes/OH-P09-day3-afternoon-office-hours-第3天下午答疑实录.md) | `48:37` | `🟡 按需跳看片段` | Cohort 005 结营收官 14 问 + 生产仓实战：在 40 万行 TS 仓现场跑通 **"Comments Considered Harmful" 四分类审计与棘轮清理**（从 `eslint-disable` 注释下当场揪出真实 React 过期闭包 Bug 并将隐藏缩放数学迁入 ADR 0061 与术语表），并答清 `chief-of-staff`（现官方更名 `/ea`）、环路复杂度与禁 `useState` 护栏、**Chesterton's Fence** 抢救遗留代码、12-Spec 巨型 Wayfinder 地图里程碑切片、团队级 Home Repo 及让 Agent 进 Slack 消灭 **Meat Proxy**；**跳看 `16:50–31:35`** | [ ] |

---

## 🗺️ 课程全局地图（Google Drive 已同步目录共 97 个视频）

<details>
<summary><strong>展开查看全部已同步课表（013–103 + Day 1–3 Office Hours，按模块分组）</strong></summary>

### 模块 1：领域语言、Glossary 与 ADR（`001–018`）
- [x] `013` [Writing an ADR Solution（编写 ADR 实战解答）](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) (`12:55` · `🔴 必看视频`)
- [x] `014` [Pruning the Glossary（精简膨胀的术语表）](./notes/014-pruning-the-glossary-精简术语表.md) (`01:34` · `🟢 看笔记即可`)
- [x] `015` [Pruning the Glossary Solution（精简术语表实战解答）](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) (`08:09` · `🟡 按需跳看片段`)
- [x] `016` [Pruning ADRs（精简 ADR）](./notes/016-pruning-adrs-精简ADR.md) (`01:31` · `🟢 看笔记即可`)
- [x] `017` [Pruning ADRs Solution（精简 ADR 实战解答）](./notes/017-pruning-adrs-solution-精简ADR实战解答.md) (`05:12` · `🟡 按需跳看片段`)
- [x] `018` [Q&A: Domain Language（领域语言答疑）](./notes/018-qa-domain-language-领域语言答疑.md) (`07:15` · `🟢 看笔记即可`)

### 模块 2：跨会话规划、Wayfinder、原型与 Spec → Implement（`019–035`）
- [x] `019` [The Limits Of One Session（单次会话的上下文极限）](./notes/019-the-limits-of-one-session-单次会话的上下文极限.md) (`04:35` · `🟢 看笔记即可`)
- [x] `020` [Charting The Way（用 Wayfinder 绘制路线图）](./notes/020-charting-the-way-用Wayfinder绘制路线图.md) (`08:34` · `🟡 按需跳看片段`)
- [x] `021` [Chart The Map（绘制 Wayfinder 地图）](./notes/021-chart-the-map-绘制Wayfinder地图.md) (`01:34` · `🟢 看笔记即可`)
- [x] `022` [Chart The Map Solution（绘制 Wayfinder 地图实战解答）](./notes/022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) (`07:42` · `🔴 必看视频`)
- [x] `023` [Grilling Ticket（拷问决策工单）](./notes/023-grilling-ticket-拷问决策工单.md) (`00:49` · `🟢 看笔记即可`)
- [x] `024` [Grilling Ticket Solution（拷问决策工单实战解答）](./notes/024-grilling-ticket-solution-拷问决策工单实战解答.md) (`04:28` · `🟡 按需跳看片段`)
- [x] `025` [Grilling Ticket 2（拷问决策工单 2）](./notes/025-grilling-ticket-2-拷问决策工单2.md) (`00:29` · `🟢 看笔记即可`)
- [x] `026` [Grilling Ticket 2 Solution（拷问决策工单 2 实战解答）](./notes/026-grilling-ticket-2-solution-拷问决策工单2实战解答.md) (`03:23` · `🟡 按需跳看片段`)
- [x] `027` [Task Ticket（任务型工单与 Wizard 技能）](./notes/027-task-ticket-任务型工单与Wizard技能.md) (`01:34` · `🟢 看笔记即可`)
- [x] `028` [Task Ticket Solution（任务型工单实战解答）](./notes/028-task-ticket-solution-任务型工单实战解答.md) (`05:11` · `🔴 必看视频`)
- [x] `029` [Prototype Ticket（原型工单）](./notes/029-prototype-ticket-原型工单.md) (`01:49` · `🟢 看笔记即可`)
- [x] `030` [Prototype Ticket Solution（原型工单实战解答）](./notes/030-prototype-ticket-solution-原型工单实战解答.md) (`11:28` · `🟡 按需跳看片段`)
- [x] `031` [Finish The Map（完成 Wayfinder 地图）](./notes/031-finish-the-map-完成Wayfinder地图.md) (`00:55` · `🟢 看笔记即可`)
- [x] `032` [Finish The Map Solution（完成 Wayfinder 地图实战解答）](./notes/032-finish-the-map-solution-完成Wayfinder地图实战解答.md) (`11:55` · `🔴 必看视频`)
- [x] `033` [Spec → Implement（从 Spec 到实现）](./notes/033-spec-to-implement-从Spec到实现.md) (`00:52` · `🟢 看笔记即可`)
- [x] `034` [Spec → Implement Solution（从 Spec 到实现实战解答）](./notes/034-spec-to-implement-solution-从Spec到实现实战解答.md) (`11:39` · `🔴 必看视频`)
- [x] `035` [Grill vs Wayfinder vs Ship First（三种模式选型决策）](./notes/035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md) (`03:15` · `🟢 看笔记即可`)

### 模块 3：评审体系、`/pr`、`/code-review` 与 `/retro`（`036–045`）
- [x] `036` [The Three Kinds Of Review（三种代码评审层级）](./notes/036-the-three-kinds-of-review-三种代码评审层级.md) (`02:11` · `🟢 看笔记即可`)
- [x] `037` [The PR Skill（PR 技能设计与合并风险评估）](./notes/037-the-pr-skill-PR技能设计与合并风险评估.md) (`06:45` · `🟢 看笔记即可`)
- [x] `038` [Running The PR Skill（运行 PR 技能练习）](./notes/038-running-the-pr-skill-运行PR技能练习.md) (`01:56` · `🟢 看笔记即可`)
- [x] `039` [Running The PR Skill Solution（运行 PR 技能实战解答）](./notes/039-running-the-pr-skill-solution-运行PR技能实战解答.md) (`03:13` · `🟡 按需跳看片段`)
- [x] `040` [The /code-review Skill（双轴代码审查技能）](./notes/040-the-code-review-skill-双轴代码审查技能.md) (`03:12` · `🟢 看笔记即可`)
- [x] `041` [Testing Out The Code Review Skill（试用代码审查技能）](./notes/041-testing-out-the-code-review-skill-试用代码审查技能.md) (`01:56` · `🟢 看笔记即可`)
- [x] `042` [Testing Out The Code Review Skill Solution（试用代码审查技能实战解答）](./notes/042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md) (`05:10` · `🟡 按需跳看片段`)
- [x] `043` [Why Retro（为什么需要复盘技能）](./notes/043-why-retro-为什么需要复盘技能.md) (`03:17` · `🟢 看笔记即可`)
- [x] `044` [Trying Out Retro（试用复盘技能练习）](./notes/044-trying-out-retro-试用复盘技能练习.md) (`01:30` · `🟢 看笔记即可`)
- [x] `045` [Trying Out Retro Solution（试用复盘技能实战解答）](./notes/045-trying-out-retro-solution-试用复盘技能实战解答.md) (`07:16` · `🔴 必看视频`)

### 模块 4：拯救遗留代码、深浅模块、Seams 与架构重构（`046–057`）
- [x] `046` [Rescuing A Legacy Codebase（拯救遗留代码库）](./notes/046-rescuing-a-legacy-codebase-拯救遗留代码库.md) (`04:59` · `🟢 看笔记即可`)
- [x] `047` [A Language For Good Codebases（好代码库的通用语言）](./notes/047-a-language-for-good-codebases-好代码库的通用语言.md) (`10:19` · `🟡 按需跳看片段`)
- [x] `048` [Searching For Shallow Modules（寻找浅模块练习）](./notes/048-searching-for-shallow-modules-寻找浅模块练习.md) (`01:47` · `🟢 看笔记即可`)
- [x] `049` [Searching For Shallow Modules Solution（寻找浅模块实战解答）](./notes/049-searching-for-shallow-modules-solution-寻找浅模块实战解答.md) (`04:21` · `🟡 按需跳看片段`)
- [x] `050` [Seams & Adapters（接缝与适配器）](./notes/050-seams-and-adapters-接缝与适配器.md) (`04:41` · `🟢 看笔记即可`)
- [x] `051` [Making Legacy Code Testable（让遗留代码可测试）](./notes/051-making-legacy-code-testable-让遗留代码可测试.md) (`02:34` · `🟢 看笔记即可`)
- [x] `052` [Making Legacy Code Testable Solution（让遗留代码可测试实战解答）](./notes/052-making-legacy-code-testable-solution-让遗留代码可测试实战解答.md) (`04:58` · `🟡 按需跳看片段`)
- [x] `053` [Enforcing Module Boundaries（强制模块边界）](./notes/053-enforcing-module-boundaries-强制模块边界.md) (`04:02` · `🟢 看笔记即可`)
- [x] `054` [Enforcing Module Boundaries Solution（强制模块边界实战解答）](./notes/054-enforcing-module-boundaries-solution-强制模块边界实战解答.md) (`06:15` · `🔴 必看视频`)
- [x] `055` [The improve-codebase-architecture Skill（代码库架构改进技能）](./notes/055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) (`02:57` · `🟢 看笔记即可`)
- [x] `056` [The improve-codebase-architecture Skill Solution（代码库架构改进技能实战解答）](./notes/056-the-improve-codebase-architecture-skill-solution-代码库架构改进技能实战解答.md) (`05:35` · `🟡 按需跳看片段`)
- [x] `057` [implement-spec For Refactors（用 `/implement-spec` 做架构重构）](./notes/057-implement-spec-for-refactors-用implement-spec做架构重构.md) (`11:16` · `🔴 必看视频`)

### 模块 5：自动化防线、编码规范修剪、Lint、变异测试与调试验证（`058–072`）
- [x] `058` [Making Bad Code (Nearly) Impossible（让坏代码几乎不可能出现）](./notes/058-making-bad-code-nearly-impossible-让坏代码几乎不可能出现.md) (`01:15` · `🟢 看笔记即可`)
- [x] `059` [Pruning CODING_STANDARDS.md（精简编码规范文档）](./notes/059-pruning-coding-standards-精简编码规范文档.md) (`02:16` · `🟢 看笔记即可`)
- [x] `060` [Pruning CODING_STANDARDS.md Solution（精简编码规范文档实战解答）](./notes/060-pruning-coding-standards-solution-精简编码规范文档实战解答.md) (`05:42` · `🟡 按需跳看片段`)
- [x] `061` [Our First Automated Checks（第一批自动化检查）](./notes/061-our-first-automated-checks-第一批自动化检查.md) (`04:02` · `🟢 看笔记即可`)
- [x] `062` [Our First Automated Checks Solution（第一批自动化检查实战解答）](./notes/062-our-first-automated-checks-solution-第一批自动化检查实战解答.md) (`07:45` · `🔴 必看视频`)
- [x] `063` [Speeding Up Our Automated Checks（加速自动化检查）](./notes/063-speeding-up-our-automated-checks-加速自动化检查.md) (`05:37` · `🟡 按需跳看片段`)
- [x] `064` [Writing A Custom Lint Rule（编写自定义 Lint 规则）](./notes/064-writing-a-custom-lint-rule-编写自定义Lint规则.md) (`03:40` · `🟢 看笔记即可`)
- [x] `065` [Writing A Custom Lint Rule Solution（编写自定义 Lint 规则实战解答）](./notes/065-writing-a-custom-lint-rule-solution-编写自定义Lint规则实战解答.md) (`01:48` · `🟢 看笔记即可`)
- [x] `066` [Mutation Testing（变异测试实战）](./notes/066-mutation-testing-变异测试实战.md) (`04:16` · `🟢 看笔记即可`)
- [x] `067` [Mutation Testing Solution（变异测试实战解答）](./notes/067-mutation-testing-solution-变异测试实战解答.md) (`04:01` · `🟡 按需跳看片段`)
- [x] `068` [Data Sources（为 Agent 接入数据源）](./notes/068-data-sources-为Agent接入数据源.md) (`02:28` · `🟢 看笔记即可`)
- [x] `069` [Diagnosing Bugs（系统化 Bug 诊断循环）](./notes/069-diagnosing-bugs-系统化Bug诊断循环.md) (`02:13` · `🟢 看笔记即可`)
- [x] `070` [Diagnosing Bugs Solution（系统化 Bug 诊断实战解答）](./notes/070-diagnosing-bugs-solution-系统化Bug诊断实战解答.md) (`02:47` · `🟡 按需跳看片段`)
- [x] `071` [Verifying Frontend Apps（前端应用自动化验证）](./notes/071-verifying-frontend-apps-前端应用自动化验证.md) (`03:01` · `🟢 看笔记即可`)
- [x] `072` [Verifying Frontend Apps Solution（前端应用自动化验证实战解答）](./notes/072-verifying-frontend-apps-solution-前端应用自动化验证实战解答.md) (`02:52` · `🟡 按需跳看片段`)

### 模块 6：构建自主 Software Factory（沙箱、多 Agent 工厂、Ratchet 与收官）（`073–103`）
- [x] `073` [Our Factory's Goal（软件工厂的目标与信任阶梯）](./notes/073-our-factorys-goal-软件工厂的目标与信任阶梯.md) (`04:49` · `🟢 看笔记即可`)
- [x] `074` [Sandboxing The Factory（为工厂构建安全沙箱）](./notes/074-sandboxing-the-factory-为工厂构建安全沙箱.md) (`04:30` · `🟢 看笔记即可`)
- [x] `075` [Setting Up Secrets And Permissions（配置密钥与最小权限）](./notes/075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) (`06:07` · `🟡 按需跳看片段`)
- [x] `076` [Running Your Own Coding Agent（用 Sandcastle 运行自有 Agent）](./notes/076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md) (`03:51` · `🟢 看笔记即可`)
- [x] `077` [Your First Implementer（你的第一个自动实现者）](./notes/077-your-first-implementer-你的第一个自动实现者.md) (`03:43` · `🟢 看笔记即可`)
- [x] `078` [Your First Implementer Solution（第一个自动实现者实战解答）](./notes/078-your-first-implementer-solution-第一个自动实现者实战解答.md) (`05:40` · `🟡 按需跳看片段`)
- [x] `079` [Splitting Build From Review（分离构建与审查阶段）](./notes/079-splitting-build-from-review-分离构建与审查阶段.md) (`00:48` · `🟢 看笔记即可`)
- [x] `080` [Splitting Build From Review Solution（分离构建与审查实战解答）](./notes/080-splitting-build-from-review-solution-分离构建与审查实战解答.md) (`06:42` · `🔴 必看视频`)
- [x] `081` [Retro A Run（对自主工厂运行做复盘）](./notes/081-retro-a-run-对自主工厂运行做复盘.md) (`01:55` · `🟢 看笔记即可`)
- [x] `082` [Retro A Run Solution（自主工厂运行复盘实战解答）](./notes/082-retro-a-run-solution-自主工厂运行复盘实战解答.md) (`08:46` · `🔴 必看视频`)
- [x] `083` [Explore Before You Commit（提交前先做自动探索）](./notes/083-explore-before-you-commit-提交前先做自动探索.md) (`05:02` · `🟢 看笔记即可`)
- [x] `084` [Explore Before You Commit Solution（自动探索阶段实战解答）](./notes/084-explore-before-you-commit-solution-自动探索阶段实战解答.md) (`06:56` · `🟡 按需跳看片段`)
- [x] `085` [Chaining The Whole Factory（串联整条软件工厂流水线）](./notes/085-chaining-the-whole-factory-串联整条软件工厂流水线.md) (`04:07` · `🟢 看笔记即可`)
- [x] `086` [Chaining The Whole Factory Solution（串联整条软件工厂实战解答）](./notes/086-chaining-the-whole-factory-solution-串联整条软件工厂实战解答.md) (`04:51` · `🔴 必看视频`)
- [x] `087` [What Infrastructure Do I Need（软件工厂基础设施五要素）](./notes/087-what-infrastructure-do-i-need-软件工厂基础设施五要素.md) (`08:42` · `🟢 看笔记即可`)
- [x] `088` [Choosing Your Infrastructure（工厂基础设施选型练习）](./notes/088-choosing-your-infrastructure-工厂基础设施选型练习.md) (`02:48` · `🟢 看笔记即可`)
- [x] `089` [Choosing Your Infrastructure Solution（工厂基础设施选型实战解答）](./notes/089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md) (`13:21` · `🔴 必看视频`)
- [x] `090` [Whiteboard Your Own Tasks（白板设计自定义工厂任务）](./notes/090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) (`04:31` · `🟢 看笔记即可`)
- [x] `091` [Improve Codebase Architecture（定时自动改进代码架构）](./notes/091-improve-codebase-architecture-定时自动改进代码架构.md) (`01:48` · `🟢 看笔记即可`)
- [x] `092` [Improve Codebase Architecture Solution（定时自动改进代码架构实战解答）](./notes/092-improve-codebase-architecture-solution-定时自动改进代码架构实战解答.md) (`05:48` · `🟡 按需跳看片段`)
- [x] `093` [The Ratchet（棘轮机制消除历史技术债）](./notes/093-the-ratchet-棘轮机制消除历史技术债.md) (`01:37` · `🟢 看笔记即可`)
- [x] `094` [The Ratchet Solution（棘轮机制实战解答）](./notes/094-the-ratchet-solution-棘轮机制实战解答.md) (`04:06` · `🟢 看笔记即可`)
- [x] `095` [The Morning Rebase（晨间自动 Rebase 任务）](./notes/095-the-morning-rebase-晨间自动Rebase任务.md) (`01:24` · `🟢 看笔记即可`)
- [x] `096` [The Morning Rebase Solution（晨间自动 Rebase 实战解答）](./notes/096-the-morning-rebase-solution-晨间自动Rebase实战解答.md) (`05:44` · `🟢 看笔记即可`)
- [x] `097` [The Slow-Query Monitor（慢查询监控工厂任务）](./notes/097-the-slow-query-monitor-慢查询监控工厂任务.md) (`01:19` · `🟢 看笔记即可`)
- [x] `098` [The Slow-Query Monitor Solution（慢查询监控实战解答）](./notes/098-the-slow-query-monitor-solution-慢查询监控实战解答.md) (`04:32` · `🟡 按需跳看片段`)
- [x] `099` [Prototyping（工厂自动化原型生成）](./notes/099-prototyping-工厂自动化原型生成.md) (`01:52` · `🟢 看笔记即可`)
- [x] `100` [Prototyping Solution（工厂自动化原型实战解答）](./notes/100-prototyping-solution-工厂自动化原型实战解答.md) (`04:37` · `🟡 按需跳看片段`)
- [x] `101` [Implement Spec（工厂级 Implement Spec 设计）](./notes/101-implement-spec-工厂级Implement-Spec设计.md) (`01:59` · `🟢 看笔记即可`)
- [x] `102` [Implement Spec Solution（工厂级 Implement Spec 实战解答）](./notes/102-implement-spec-solution-工厂级Implement-Spec实战解答.md) (`06:38` · `🟡 按需跳看片段`)
- [x] `103` [Wrapping Up（全课程总结与结业寄语）](./notes/103-wrapping-up-全课程总结与结业寄语.md) (`03:14` · `🟢 看笔记即可`)

### 模块 7：Live Office Hours 答疑实录（Day 1–3）
- [x] `OH-P04` [Day 1 Morning Office Hours（第 1 天上午直播答疑实录）](./notes/OH-P04-day1-morning-office-hours-第1天上午答疑实录.md) (`38:46` · `🟡 按需跳看片段`)
- [x] `OH-P05` [Day 1 Afternoon Office Hours（第 1 天下午直播答疑实录）](./notes/OH-P05-day1-afternoon-office-hours-第1天下午答疑实录.md) (`35:02` · `🟢 看笔记即可`)
- [x] `OH-P06` [Day 2, Morning: Office Hours（第 2 天上午答疑实录）](./notes/OH-P06-day2-morning-office-hours-第2天上午答疑实录.md) (`49:30` · `🟡 按需跳看片段`)
- [x] `OH-P07` [Day 2, Afternoon: Office Hours（第 2 天下午答疑实录）](./notes/OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md) (`49:10` · `🟡 按需跳看片段`)
- [x] `OH-P08` [Day 3, Morning: Office Hours（第3天上午答疑实录）](./notes/OH-P08-day3-morning-office-hours-第3天上午答疑实录.md) (`47:32` · `🟡 按需跳看片段`)
- [x] `OH-P09` [Day 3, Afternoon: Office Hours（第3天下午答疑实录）](./notes/OH-P09-day3-afternoon-office-hours-第3天下午答疑实录.md) (`48:37` · `🟡 按需跳看片段`)

</details>

---

## 📁 仓库结构

```text
matt-skills-note/
├── README.md                                          # 本页：总览仪表盘 + 全课程速查表
├── GLOSSARY.md                                        # 全系列中英核心术语表（235 词：方法论 + Cadence 业务词）
├── TEMPLATE.md                                        # 单课深度延伸版笔记标准模板（含 ⚡ 无损精华总结）
├── .gitignore                                         # 忽略本地音视频/字幕文件，保持公开仓库整洁
├── study/
│   ├── SYLLABUS.md                                    # 10 小时（600m）高密度上课节奏表（U01–U52 + FINAL）
│   ├── TEXTBOOK.md                                    # 全课程压缩核心教材与 7 张实战决策速查表
│   ├── QUIZ-BANK.md                                   # 75 题分层闯关题库（内置折叠版助教评分要点与追问）
│   ├── PROGRESS.md                                    # 实时学习进度、闯关状态与待回捞薄弱点看板
│   └── LEARNING-RECORDS.md                            # ADR 风格个人认知沉淀与被纠偏误区记录（ZPD）
├── .agents/
│   ├── environment.json                               # 新云端会话自动检查并安装 ffmpeg
│   └── skills/
│       ├── course-ta/
│       │   └── SKILL.md                               # 严格硬门禁 0..k 助教伴学 Skill
│       └── lesson-note/
│           ├── SKILL.md                               # 固化的省额度笔记生产 Skill（Plan A）
│           └── scripts/
│               └── extract-media.py                   # ffmpeg 提取 64kbps 纯音频 + 带时间戳去重关键帧脚本
└── notes/
    └── NNN-<english-slug>-<简短中文标题>.md            # 97 篇深度中文笔记（含无损精华总结与最新源码对照）
```

---

## ⚡ 省额度笔记生产工作流（Plan A）

本仓库已在 [`.agents/skills/lesson-note/SKILL.md`](./.agents/skills/lesson-note/SKILL.md) 沉淀完整流水线：
1. **视频源直连**：从绑定到项目的 Google Drive 文件夹拉取目标课 `.mp4` 至临时目录；
2. **输入瘦身**：用 `extract-media.py` 提取 **64kbps 单声道音频 + 场景切换高清关键帧**；
3. **模型分层**：独立 **`flash` 子 Agent** 提取逐段事实稿落盘，独立 **Writer 子 Agent** 对照 [`github.com/mattpocock/skills`](https://github.com/mattpocock/skills) 最新源码撰写 9 模块深度中文笔记；
4. **增量落盘**：按模块波次自动同步更新 `README.md` 与 `GLOSSARY.md` 并推送到 `main`。
