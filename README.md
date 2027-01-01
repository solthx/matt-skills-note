# Matt Pocock — *Software Factories for Real Engineers* 中文速刷深度笔记

本仓库用于系统记录学习 Matt Pocock 系列课程 ***Software Factories for Real Engineers***（结合官方开源技能集 [`mattpocock/skills`](https://github.com/mattpocock/skills)）的中文深度笔记、**⚡ 无损精华总结（替代看视频版）**、中英核心术语对照，以及**「是否推荐看原视频」的实战评语**。

> **当前进度**：已完成 **8 / 97** 个已上传视频（`🔴 必看视频`: 1 ｜ `🟡 按需跳看片段`: 3 ｜ `🟢 看笔记即可`: 4；`001–012` 待上传补齐）。每篇笔记顶部均配有 **「⚡ 无损精华总结」**，没时间看原片时读 60–90 秒即可拿走等价信息量。

---

## 🎯 观看推荐等级说明

面向**日常高频使用 Coding Agent（Claude Code / Codex / Cursor 等）的工程师**视角校准（基础操作与纯作业布置默认判为跳过）：

| 等级 | 含义 | 典型判定特征 |
| :---: | :--- | :--- |
| `🔴 必看视频` | **强烈推荐看原片** | 含高价值 Live Demo、真实人机交互拉扯/纠偏、关键踩坑与 Debug 推演或直观工作流演示，仅读文字会损失体感 |
| `🟡 按需跳看片段` | **主干看笔记，跳看精华** | 核心方法论与 diff 看笔记即可完全吸收，但有 1–2 个高能决策/演示片段值得按精确时间戳定向跳看 |
| `🟢 看笔记即可` | **直接跳过原视频** | 纯概念讲解、练习布置短片（多数 Problem 短视频）或清单类内容，看完笔记即可直接进入下一课 |

---

## 📚 已完成笔记速查表（8 篇）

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
- [ ] `021` Chart The Map
- [ ] `022` Chart The Map Solution
- [ ] `023` Grilling Ticket
- [ ] `024` Grilling Ticket Solution
- [ ] `025` Grilling Ticket 2
- [ ] `026` Grilling Ticket 2 Solution
- [ ] `027` Task Ticket
- [ ] `028` Task Ticket Solution
- [ ] `029` Prototype Ticket
- [ ] `030` Prototype Ticket Solution
- [ ] `031` Finish The Map
- [ ] `032` Finish The Map Solution
- [ ] `033` Spec → Implement
- [ ] `034` Spec → Implement Solution
- [ ] `035` Grill vs Wayfinder vs Ship First

### 模块 3：评审体系、`/pr`、`/code-review` 与 `/retro`（`036–045`）
- [ ] `036` The Three Kinds Of Review
- [ ] `037` The PR Skill
- [ ] `038` Running The PR Skill
- [ ] `039` Running The PR Skill Solution
- [ ] `040` The _code-review Skill
- [ ] `041` Testing Out The Code Review Skill
- [ ] `042` Testing Out The Code Review Skill Solution
- [ ] `043` Why Retro
- [ ] `044` Trying Out Retro
- [ ] `045` Trying Out Retro Solution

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
