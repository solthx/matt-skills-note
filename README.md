# Matt Pocock — *Software Factories for Real Engineers* 中文速刷深度笔记

本仓库用于系统记录学习 Matt Pocock 系列课程 ***Software Factories for Real Engineers***（结合官方开源技能集 [`mattpocock/skills`](https://github.com/mattpocock/skills)）的中文深度笔记、中英核心术语对照，以及**「是否推荐看原视频」的实战评语**，方便先通过文本速刷全局，再把有限时间精准花在最值得看的高能演示课上。

---

## 🎯 观看推荐等级说明

面向**日常高频使用 Coding Agent（Claude Code / Codex / Cursor 等）的工程师**视角校准（基础操作与纯作业布置默认判为跳过）：

| 等级 | 含义 | 典型判定特征 |
| :---: | :--- | :--- |
| `🔴 必看视频` | **强烈推荐看原片** | 含高价值 Live Demo、真实人机交互拉扯/纠偏、关键踩坑与 Debug 推演或直观工作流演示，仅读文字会损失体感 |
| `🟡 按需跳看片段` | **主干看笔记，跳看精华** | 核心方法论与 diff 看笔记即可完全吸收，但有 1–2 个高能决策/演示片段值得按精确时间戳定向跳看 |
| `🟢 看笔记即可` | **直接跳过原视频** | 纯概念讲解、练习布置短片（多数 Problem 短视频）或清单类内容，看完笔记即可直接进入下一课 |

---

## 📚 已完成笔记速查表

> 勾选列用于你自己跟踪阅读/看片进度。

| 课号 | 英文原题 & 中文笔记 | 时长 | 观看推荐 | 一句话核心结论（TL;DR） | 已读 |
| :---: | :--- | :---: | :---: | :--- | :---: |
| `013` | [Writing an ADR Solution（编写 ADR 实战解答）](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) | `12:55` | `🔴 必看视频` | 教科书级 `/grill-with-docs` 实战：用「感到困惑 → 触发 Scenario Testing」抓出 4 个隐藏代码 Bug、凭品味砍掉 AI 乱造废词、反向校准三门槛产出 4 份 3–10 行极简 ADR | [ ] |
| `014` | [Pruning the Glossary（精简膨胀的术语表）](./notes/014-pruning-the-glossary-精简术语表.md) | `01:34` | `🟢 看笔记即可` | 1 分半练习布置短片：指出 `GLOSSARY.md` 极易被 Agent 写胖成活 Spec，需定期修剪；实操全在 `015`，可直接跳过原片 | [ ] |
| `015` | [Pruning the Glossary Solution（精简术语表实战解答）](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) | `08:09` | `🟡 按需跳看片段` | 砍掉 9 条实现/通用词、剥离过时硬编码数字；**重点跳看 `05:06–07:13`**：用 `8 vs 180` 词频临场翻盘保住 `Student`，并用“零破窗”哲学把 `Enrollment` 同步到代码与 ADR 文件名 | [ ] |

---

## 🗺️ 课程全局地图（Google Drive 已同步目录 `013–092`）

方便按兴趣跳选后续要优先总结的课次（`001–012` 及个别缺号课次待上传补齐）：

<details>
<summary><strong>展开查看全部已同步课表（013–092，按主题模块分组）</strong></summary>

### 模块 1：领域语言、Glossary 与 ADR（`013–018`）
- [x] `013` [Writing an ADR Solution](./notes/013-writing-an-adr-solution-编写ADR实战解答.md) (`12:55` · `🔴 必看视频`)
- [x] `014` [Pruning the Glossary](./notes/014-pruning-the-glossary-精简术语表.md) (`01:34` · `🟢 看笔记即可`)
- [x] `015` [Pruning the Glossary Solution](./notes/015-pruning-the-glossary-solution-精简术语表实战解答.md) (`08:09` · `🟡 按需跳看片段`)
- [ ] `016` Pruning ADRs
- [ ] `017` Pruning ADRs Solution
- [ ] `018` Q&A _ Domain Language

### 模块 2：跨会话规划、Wayfinder、原型与 Spec → Implement（`019–035`）
- [ ] `019` The Limits Of One Session
- [ ] `020` Charting The Way
- [ ] `021` Chart The Map / `022` Solution
- [ ] `023` Grilling Ticket / `024` Solution
- [ ] `025` Grilling Ticket 2 / `026` Solution
- [ ] `027` Task Ticket / `028` Solution
- [ ] `029` Prototype Ticket / `030` Solution
- [ ] `031` Finish The Map / `032` Solution
- [ ] `033` Spec → Implement / `034` Solution
- [ ] `035` Grill vs Wayfinder vs Ship First

### 模块 3：评审体系、`/pr`、`/code-review` 与 `/retro`（`036–045`）
- [ ] `036` The Three Kinds Of Review
- [ ] `037` The PR Skill / `038` Running The PR Skill / `039` Solution
- [ ] `040` The `_code-review` Skill / `041` Testing Out / `042` Solution
- [ ] `043` Why Retro / `044` Trying Out Retro / `045` Solution

### 模块 4：拯救遗留代码、深浅模块、Seams 与架构重构（`046–057`）
- [ ] `046` Rescuing A Legacy Codebase
- [ ] `047` A Language For Good Codebases
- [ ] `048` Searching For Shallow Modules / `049` Solution
- [ ] `050` Seams & Adapters
- [ ] `051` Making Legacy Code Testable / `052` Solution
- [ ] `053` Enforcing Module Boundaries / `054` Solution
- [ ] `055` The `improve-codebase-architecture` Skill / `056` Solution
- [ ] `057` `implement-spec` For Refactors

### 模块 5：自动化防线、编码规范修剪、Lint、变异测试与调试验证（`058–072`）
- [ ] `058` Making Bad Code (Nearly) Impossible
- [ ] `059` Pruning `CODING_STANDARDS.md` / `060` Solution
- [ ] `061` Our First Automated Checks / `062` Solution
- [ ] `063` Speeding Up Our Automated Checks
- [ ] `064` Writing A Custom Lint Rule / `065` Solution
- [ ] `066` Mutation Testing / `067` Solution
- [ ] `068` Data Sources
- [ ] `069` Diagnosing Bugs / `070` Solution
- [ ] `071` Verifying Frontend Apps / `072` Solution

### 模块 6：构建自主 Software Factory（沙箱、权限、多 Agent 串联）（`073–092`）
- [ ] `073` Our Factory's Goal
- [ ] `074` Sandboxing The Factory
- [ ] `075` Setting Up Secrets And Permissions
- [ ] `076` Running Your Own Coding Agent
- [ ] `077` Your First Implementer / `078` Solution
- [ ] `079` Splitting Build From Review / `080` Solution
- [ ] `081` Retro A Run / `082` Solution
- [ ] `083` Explore Before You Commit
- [ ] `085` Chaining The Whole Factory
- [ ] `088` Choosing Your Infrastructure
- [ ] `090` Whiteboard Your Own Tasks
- [ ] `091` Improve Codebase Architecture / `092` Solution

</details>

---

## 📁 仓库结构

```text
matt-skills-note/
├── README.md                                          # 本页：总览仪表盘 + 全课程速查表
├── GLOSSARY.md                                        # 全系列中英核心术语表（方法论 + Cadence 业务词）
├── TEMPLATE.md                                        # 单课深度延伸版笔记标准模板
├── .gitignore                                         # 忽略本地音视频/字幕文件，保持公开仓库整洁
├── .agents/
│   ├── environment.json                               # 新云端会话自动检查并安装 ffmpeg
│   └── skills/
│       └── lesson-note/
│           ├── SKILL.md                               # 固化的省额度笔记生产 Skill（Plan A）
│           └── scripts/
│               └── extract-media.py                   # ffmpeg 提取 64kbps 纯音频 + 带时间戳去重关键帧脚本
└── notes/
    ├── 013-writing-an-adr-solution-编写ADR实战解答.md
    ├── 014-pruning-the-glossary-精简术语表.md
    └── 015-pruning-the-glossary-solution-精简术语表实战解答.md
```

---

## ⚡ 后续继续刷课的省额度工作流

本仓库已在 [`.agents/skills/lesson-note/SKILL.md`](./.agents/skills/lesson-note/SKILL.md) 沉淀了 **Plan A（保质量 + 省额度）** 标准流水线：
1. **视频源直连**：从已绑定到项目的 Google Drive 文件夹拉取目标课 `.mp4` 至临时目录；
2. **输入瘦身**：用 `extract-media.py` 将视频转为 **64kbps 单声道音频 + 场景切换高清关键帧**（砍掉 ~85% 冗余重复帧）；
3. **模型分层**：派发独立上下文的 **`flash`（轻量层）子 Agent** 提取含精确时间戳与原文代码的结构化事实稿（遇滚动截断自动定点补帧），避免大体积多模态文件污染主会话历史；
4. **深度成稿**：主模型对照 [`github.com/mattpocock/skills`](https://github.com/mattpocock/skills) 最新源码，按 [`TEMPLATE.md`](./TEMPLATE.md) 撰写深度笔记并同步更新 `README.md` 与 `GLOSSARY.md`；
5. **建议节奏**：每连续整理 **3–5 课** 新开一个干净会话，防止长上下文滚雪球消耗配额。
