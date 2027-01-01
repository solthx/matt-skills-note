# Matt Pocock — *Software Factories for Real Engineers* 中文速刷深度笔记

本仓库用于系统记录学习 Matt Pocock 系列课程 ***Software Factories for Real Engineers***（结合官方开源技能集 [`mattpocock/skills`](https://github.com/mattpocock/skills)）的中文深度笔记、**⚡ 无损精华总结（替代看视频版）**、中英核心术语对照，以及**「是否推荐看原视频」的实战评语**。

> **当前进度**：已完成 **33 / 97** 个已上传视频（`🔴 必看视频`: 6 ｜ `🟡 按需跳看片段`: 8 ｜ `🟢 看笔记即可`: 19；`001–012` 待上传补齐）。每篇笔记顶部均配有 **「⚡ 无损精华总结」**，没时间看原片时读 60–90 秒即可拿走等价信息量。

---

## 🎯 观看推荐等级说明

面向**日常高频使用 Coding Agent（Claude Code / Codex / Cursor 等）的工程师**视角校准（基础操作与纯作业布置默认判为跳过）：

| 等级 | 含义 | 典型判定特征 |
| :---: | :--- | :--- |
| `🔴 必看视频` | **强烈推荐看原片** | 含高价值 Live Demo、真实人机交互拉扯/纠偏、关键踩坑与 Debug 推演或直观工作流演示，仅读文字会损失体感 |
| `🟡 按需跳看片段` | **主干看笔记，跳看精华** | 核心方法论与 diff 看笔记即可完全吸收，但有 1–2 个高能决策/演示片段值得按精确时间戳定向跳看 |
| `🟢 看笔记即可` | **直接跳过原视频** | 纯概念讲解、练习布置短片（多数 Problem 短视频）或清单类内容，看完笔记即可直接进入下一课 |

---

## 📚 已完成笔记速查表（33 篇）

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
- [ ] `046` Rescuing A Legacy Codebase
- [ ] `047` A Language For Good Codebases
- [ ] `048` Searching For Shallow Modules
- [ ] `049` Searching For Shallow Modules Solution
- [ ] `050` Seams & Adapters
- [ ] `051` Making Legacy Code Testable
- [ ] `052` Making Legacy Code Testable Solution
- [ ] `053` Enforcing Module Boundaries
- [ ] `054` Enforcing Module Boundaries Solution
- [ ] `055` The improve-codebase-architecture Skill
- [ ] `056` The improve-codebase-architecture Skill Solution
- [ ] `057` implement-spec For Refactors

### 模块 5：自动化防线、编码规范修剪、Lint、变异测试与调试验证（`058–072`）
- [ ] `058` Making Bad Code (Nearly) Impossible
- [ ] `059` Pruning CODING_STANDARDS.md
- [ ] `060` Pruning CODING_STANDARDS.md Solution
- [ ] `061` Our First Automated Checks
- [ ] `062` Our First Automated Checks Solution
- [ ] `063` Speeding Up Our Automated Checks
- [ ] `064` Writing A Custom Lint Rule
- [ ] `065` Writing A Custom Lint Rule Solution
- [ ] `066` Mutation Testing
- [ ] `067` Mutation Testing Solution
- [ ] `068` Data Sources
- [ ] `069` Diagnosing Bugs
- [ ] `070` Diagnosing Bugs Solution
- [ ] `071` Verifying Frontend Apps
- [ ] `072` Verifying Frontend Apps Solution

### 模块 6：构建自主 Software Factory（沙箱、多 Agent 工厂、Ratchet 与收官）（`073–103`）
- [ ] `073` Our Factory's Goal
- [ ] `074` Sandboxing The Factory
- [ ] `075` Setting Up Secrets And Permissions
- [ ] `076` Running Your Own Coding Agent
- [ ] `077` Your First Implementer
- [ ] `078` Your First Implementer Solution
- [ ] `079` Splitting Build From Review
- [ ] `080` Splitting Build From Review Solution
- [ ] `081` Retro A Run
- [ ] `082` Retro A Run Solution
- [ ] `083` Explore Before You Commit
- [ ] `084` Explore Before You Commit Solution
- [ ] `085` Chaining The Whole Factory
- [ ] `086` Chaining The Whole Factory Solution
- [ ] `087` What Infrastructure Do I Need
- [ ] `088` Choosing Your Infrastructure
- [ ] `089` Choosing Your Infrastructure Solution
- [ ] `090` Whiteboard Your Own Tasks
- [ ] `091` Improve Codebase Architecture
- [ ] `092` Improve Codebase Architecture Solution
- [ ] `093` The Ratchet
- [ ] `094` The Ratchet Solution
- [ ] `095` The Morning Rebase
- [ ] `096` The Morning Rebase Solution
- [ ] `097` The Slow-Query Monitor
- [ ] `098` The Slow-Query Monitor Solution
- [ ] `099` Prototyping
- [ ] `100` Prototyping Solution
- [ ] `101` Implement Spec
- [ ] `102` Implement Spec Solution
- [ ] `103` Wrapping Up

### 模块 7：Live Office Hours 答疑实录（Day 1–3）
- [ ] `OH-P04` Day 1, Morning — Office Hours
- [ ] `OH-P05` Day 1, Afternoon — Office Hours
- [ ] `OH-P06` Day 2, Morning — Office Hours
- [ ] `OH-P07` Day 2, Afternoon — Office Hours
- [ ] `OH-P08` Day 3, Morning — Office Hours
- [ ] `OH-P09` Day 3, Afternoon — Office Hours

</details>

---

## 📁 仓库结构

```text
matt-skills-note/
├── README.md                                          # 本页：总览仪表盘 + 全课程速查表
├── GLOSSARY.md                                        # 全系列中英核心术语表（方法论 + Cadence 业务词）
├── TEMPLATE.md                                        # 单课深度延伸版笔记标准模板（含 ⚡ 无损精华总结）
├── .gitignore                                         # 忽略本地音视频/字幕文件，保持公开仓库整洁
├── .agents/
│   ├── environment.json                               # 新云端会话自动检查并安装 ffmpeg
│   └── skills/
│       └── lesson-note/
│           ├── SKILL.md                               # 固化的省额度笔记生产 Skill（Plan A）
│           └── scripts/
│               └── extract-media.py                   # ffmpeg 提取 64kbps 纯音频 + 带时间戳去重关键帧脚本
└── notes/
    └── NNN-<english-slug>-<简短中文标题>.md            # 各课深度中文笔记（含无损精华总结与最新源码对照）
```

---

## ⚡ 省额度笔记生产工作流（Plan A）

本仓库已在 [`.agents/skills/lesson-note/SKILL.md`](./.agents/skills/lesson-note/SKILL.md) 沉淀完整流水线：
1. **视频源直连**：从绑定到项目的 Google Drive 文件夹拉取目标课 `.mp4` 至临时目录；
2. **输入瘦身**：用 `extract-media.py` 提取 **64kbps 单声道音频 + 场景切换高清关键帧**；
3. **模型分层**：独立 **`flash` 子 Agent** 提取逐段事实稿落盘，独立 **Writer 子 Agent** 对照 [`github.com/mattpocock/skills`](https://github.com/mattpocock/skills) 最新源码撰写 9 模块深度中文笔记；
4. **增量落盘**：按模块波次自动同步更新 `README.md` 与 `GLOSSARY.md` 并推送到 `main`。
