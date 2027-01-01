# 038 - Running The PR Skill（运行 PR 技能练习）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `038 Running The PR Skill.mp4` |
| **视频时长** | `01:56` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/pr`（model-invoked）、`npm run create-pr seed-bookmarks-notes-diff` |
| **前置 / 关联课次** | 上一课：[037 The PR Skill](./037-the-pr-skill-PR技能设计与合并风险评估.md) ｜ 下一课：[039 Running The PR Skill Solution](./039-running-the-pr-skill-solution-运行PR技能实战解答.md) |
| **一句话结论（TL;DR）** | 一节不到 2 分钟的纯练习布置短片：用课程脚本 `npm run create-pr seed-bookmarks-notes-diff` 一键生成含 `11` 个文件、`+2,314 -2` 行却无正文描述的 Draft PR `#34`，要求在不显式输入 `/pr` 的前提下让 Agent 自动命中 `pr` Skill 补写 PR 正文，并带着批判眼光评估产出与按需魔改模板。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是典型的 **Exercise Brief（练习布置）** 短片，全长仅 `01:56`，没有实际运行 Agent、没有真实产出，也没有任何踩坑演示。
- 视频全部内容只有两件事：① 演示课程仓库专用脚手架 `npm run create-pr seed-bookmarks-notes-diff` 在 GitHub 上创建空正文 Draft PR `#34`；② 布置作业——让 Agent 自动读取 `.agents/skills/pr/SKILL.md` 为该 PR 撰写正文，并检查 `Summary`、`Evidence`、`Merge Danger` 三个板块，顺便思考如何按自己团队习惯定制该 Skill。
- **直接跳过本视频**，扫完下方练习清单后直奔 [039 Running The PR Skill Solution](./039-running-the-pr-skill-solution-运行PR技能实战解答.md) 看真正高能的生成结果与暗雷曝光。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:53` | 运行 `npm run create-pr seed-bookmarks-notes-diff` 并在 GitHub 打开空正文 Draft PR `#34` | 纯课程辅助脚本环境搭建演示，核心参数已记于下方 |
| `00:54–01:56` | 切回 Claude Code 展示 `.agents/skills/pr/SKILL.md` 并交代 4 项验收维度 | 验收要点与核心提醒已完整汇总，实战结果全在 `039` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——本课仅 1 分 56 秒，花 45 秒读完下方要点即完全等价于看完原片。

- **背景与要解决的问题**：上一课刚往仓库里装好了 `.agents/skills/pr/SKILL.md`，本课准备一个真实的“大块头无描述 PR”当靶子，让你亲手测试 `pr` Skill 在真实 Diff 上的表现。
- **核心操作与练习目标**：
  1. **一键造出模拟靶子 PR**：在课程仓库执行 `npm run create-pr seed-bookmarks-notes-diff`（底层调用 `ai-hero-cli create-pr` 基于提交 `0058009 Add bookmarks and notes in one diff` 推送 `pr-base/` 与 `pr/` 分支），生成 Draft PR `#34`（标题 *Add bookmarks and notes in one diff*，共 `11` 个文件、`+2,314 -2` 行，正文为 `No description provided.`）。
  2. **刻意验证 Model-Invoked 自动触发**：不要显式敲 `/pr`——只要确保 `.agents/skills/pr/SKILL.md` 在 Agent 可见路径下，直接告诉 Agent PR 编号并请它根据 Diff 补写 PR 正文，检验它是否会自动加载 `pr` Skill。
  3. **四维度验收产出**：
     - **`Summary`**：伪代码 / Diff 草图是否真的让你一眼看懂这 `2,314` 行改动干了什么？
     - **`Evidence`**：它到底找出了什么实质证据证明功能真的能跑？
     - **`Merge Danger`**：它把这次变更判定为 One-Way 还是 Two-Way Door，判断站得住脚吗？
     - **个性化魔改（Tinkering）**：挑出你喜欢和不喜欢的部分，思考怎么把 Matt 的起始模板改造成适合自己团队的专属版本。
- **最容易漏掉的隐形细节**：Matt 明确强调，`.agents/skills/pr/SKILL.md` **并不是不可修改的行业标准，而只是他的个人起始模板**——团队应该把它当成乐高底座，根据自己的评审文化持续删改。

---

## 🧠 核心脉络与深度拆解

### 1. 用脚手架生成逼真的“空正文大 PR”靶子（`00:00–00:53`）
- Matt 在 `~/repos/ai/cohort-005-project` 终端运行课程辅助命令 `npm run create-pr seed-bookmarks-notes-diff`（底层拉取上游 `live-run-through` 分支上的 `0058009 Add bookmarks and notes in one diff`，若本地/远端已有同名分支 `pr/seed-bookmarks-notes-diff` 则确认覆盖）。
- 脚本自动推送两条分支并开出 Draft PR `#34`：
  - Base 分支：`pr-base/seed-bookmarks-notes-diff`
  - PR 分支：`pr/seed-bookmarks-notes-diff`
  - 变更规模：`1` 个 Commit、`0` 个 Checks、**`11` 个修改文件、`+2,314 -2` 行**，正文为空（`No description provided.`）。
- 这完美复现了日常工作中最让人头疼的真实场景：**一个 2,300+ 行的新功能 PR 拍到你脸上，却连一句说明都没有**。

### 2. 练习指令与“不显式调用 Skill”的刻意设计（`00:54–01:15`）
- 切到 Claude Code（`v2.1.295`，Opus 5.5，`auto mode on`）后，Matt 给学员布置的步骤非常简洁：
  1. 记下刚生成的 PR 编号（演示中为 `#34`）；
  2. 确认 Agent 能访问 `.agents/skills/pr/SKILL.md`；
  3. 用自然语言让 Agent 读取该 PR 的 Diff 并重写 PR 正文（**无需手敲 `/pr`**，检验 `description: "Use when writing a PR body."` 的自动路由是否生效）。

### 3. 验收框架与“把 Skill 当起点去魔改”（`01:15–01:56`）
- 跑完之后不要只扫一眼就完事，Matt 要求学员按 4 个问题做反思：
  1. `Summary` 的伪代码与 Diff-sketch 有没有真正实现 **Speed（加速理解）**？
  2. `Evidence` 里给出的验证依据够不够硬？
  3. `Merge Danger` 的单/双向门与影响面判断，有没有帮你决定**要不要以及花多少时间做 Human Review**？
  4. **你会怎么改写这个 Skill？**（Matt 反复强调：*"this skill is just his own starting template meant for tinkering"*）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中练习触发命令

```bash
# 课程仓库内一键创建靶子 Draft PR
npm run create-pr seed-bookmarks-notes-diff

# 底层实际执行的 CLI 命令
ai-hero-cli create-pr \
  --branch=live-run-through \
  --upstream=https://github.com/ai-hero-dev/cohort-005-project.git \
  seed-bookmarks-notes-diff
```

### 在自己项目里复现同类实验的 Prompt

如果你没有跟着课程仓库做，可以直接在自己仓库里找一个最近合并的大 PR（例如 `#128`），在干净会话中用自然语言测试 `pr` Skill 的自动命中效果：

```text
请读取 PR #128 的 diff，帮我起草一份新的 PR body（先在终端展示给我看，确认后再更新到 GitHub）。
```

### 与 `mattpocock/skills` 最新官方源码对照

- 课中 `01:21` 与 `01:43` 展示的 `.agents/skills/pr/SKILL.md` 与 `github.com/mattpocock/skills` 最新版本完全一致（`name: pr`、`description: "Use when writing a PR body."`、三段式模板、未设置 `disable-model-invocation`）。
- 值得补充的是 `docs/engineering/pr.md` 中的一条实操经验：如果你希望 Agent 写出准确的 `Merge Danger`，最好在上下文里同时有对应的 **Issue / Spec**（而不仅仅只有纯 Diff），因为纯 Diff 往往看不出隐藏的业务承诺或不可逆外部副作用。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。本课无全新概念引入，核心复现术语如下：

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Model-Invoked Skill** | 不设置 `disable-model-invocation: true` 的技能，Agent 在自然语言意图匹配其 `description`（如“写 PR 正文”）时自动加载，无需用户显式输入 `/pr`。 | 仅限 Slash 手动触发的命令 |
| **Draft PR（草稿 PR）** | 尚未准备合入、用于承载代码 Diff 供自动化工具或评审预检的 Pull Request（本课靶子 PR `#34` 即为 Draft PR）。 | Ready-for-merge PR |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **用真实大 Diff 测试 Skill，别用 Hello World 测试**：一个 `+2,314 -2`、横跨 11 个文件的 PR 才能真正检验 `Summary` 到底够不够凝练、`Merge Danger` 能不能抓出真风险。
2. **Skill 是活的起点，不是供起来的圣经**：装上社区 Skill 后的第一件事，就是在真实 PR 上试跑一次，挑出冗长或缺失的字段并按团队习惯改掉。

### 动手测试清单
- [ ] 在自己项目挑一个 `>500` 行改动的真实 PR，确保 `.agents/skills/pr/SKILL.md` 已就位。
- [ ] **不显式输入 `/pr`**，用自然语言请 Agent 为该 PR 生成正文，确认 Model-Invoked 自动加载成功。
- [ ] 逐项打分：`Summary` 30 秒能看懂吗？`Evidence` 有没有偷懒只写“测试通过”？`Merge Danger` 漏没漏掉数据/权限/兼容性风险？
- [ ] 根据打分结果，把至少 1 条团队专属规则补充进你自己的 `pr/SKILL.md` 或 `AGENTS.md`。

---

## 🔍 批判性思考 & 时效性提醒

- **关于自动触发（Model-Invoked）在不同 Harness 下的稳定性**：
  Claude Code 对短而精准的 `description`（`"Use when writing a PR body."`）自动命中率较高，但在部分其他 Coding Agent Harness（或当项目同时装了十几个 Skill 时），自动路由偶尔会失手退化回默认的长篇 PR 描述。如果在日常使用中发现模型连续两次没自动触发，可以在工作流文档或个人习惯里显式附带 `/pr`（或把它直接写进开 PR 的指令模板里）做双保险。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/pr/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md)
- [mattpocock/skills — `docs/engineering/pr.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/pr.md)
- 上一课：[037 - The PR Skill（PR 技能设计与合并风险评估）](./037-the-pr-skill-PR技能设计与合并风险评估.md)
- 下一课：[039 - Running The PR Skill Solution（运行 PR 技能实战解答）](./039-running-the-pr-skill-solution-运行PR技能实战解答.md)
