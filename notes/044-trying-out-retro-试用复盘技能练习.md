# 044 - Trying Out Retro（试用复盘技能练习）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `044 Trying Out Retro.mp4` |
| **视频时长** | `01:30` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/retro`, `teach` |
| **前置 / 关联课次** | 上一课：[043 Why Retro（为什么需要复盘技能）](./043-why-retro-为什么需要复盘技能.md) ｜ 下一课：[045 Trying Out Retro Solution（试用复盘技能实战解答）](./045-trying-out-retro-solution-试用复盘技能实战解答.md) |
| **一句话结论（TL;DR）** | 一节仅 1 分半的练习布置短片：核心示范了**「写给 `/retro` 看的 PR 评论」该怎么写——删掉一次性实现挑刺（如 `"Use /bookmarks instead"`），只留能沉淀为 `CODING_STANDARDS.md` 的流程模式评论**，再以 `/retro all the sessions that went into creating #34. Grab all the PR comments too.` 一次性联查全部会话日志与 GitHub 评论。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长仅 `01:30`，是标准的 **Exercise Brief（练习布置）** 短片，不包含 `/retro` 的实际运行结果或报告拆解。
- 全片唯一的动作增量是 Matt 在 GitHub PR `#34` 里现场演示了一个**反面例子**：在 `sidebar.tsx` 留下 `"Use /bookmarks instead"` 后又亲手删掉，以此区分「一次性代码挑刺」与「面向流程/规范的模式评论」；此外顺带提醒非专职代码审查者可以用 `teach` 技能边审 PR 边读懂代码。
- 读完本笔记即可直接跳过原视频，进入下一课 [045 Trying Out Retro Solution](./045-trying-out-retro-solution-试用复盘技能实战解答.md) 看完整的 5 条高质量评论、6 个本地会话日志挖掘与系统升级实战。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:20` | 展示 PR `#34`（2 commits / 17 文件）与拼出完整 `/retro` Prompt | 完整 Prompt 原文已收录在下方 |
| `00:20–00:57` | 演示写下 `"Use /bookmarks instead"` 后立刻删除，强调聚焦流程而非一次性细节 | 这一正反对比与核心心法已 100% 提炼在下文 |
| `00:58–01:30` | 建议非专职工程师用 `teach` 辅助读 PR 并布置动手任务 | 纯收尾练习指引，完整实操在 `045` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 45 秒读完这一节，即可完全替代这 1 分半短片。

- **背景与要解决的问题**：经过 `042` 修复推送后，PR `#34`（2 commits，17 个改动文件，`+2,569 -2`）已经准备好进入人工审查 + 复盘闭环。本课布置任务：如何在 GitHub 上留下高杠杆评审评论，并把所有前置会话和 PR 评论一起喂给 `/retro`。
- **核心观点与判断法则**：
  1. **给 `/retro` 写 PR 评论的黄金区分——看“流程模式”，不看“一次性细节”**：Matt 故意在 `app/components/sidebar.tsx` 第 `R70` 行（`to: "/saved",`）留了一条 `"Use /bookmarks instead"`，随即当场删除——因为这只是一次性的局部实现偏好，没法泛化成规矩。你真正该留下的，是**可以抽象进 `CODING_STANDARDS.md` 或检查规则、防止 Agent 下次重犯的模式类评论**（例如：UI 命名违背 `GLOSSARY.md`、测试直接写裸库插入、到处写冗余注释等——详见 `045`）。
  2. **把 GitHub 评论也拉进 `/retro` 的一手上下文**：不要只写 `/retro all the sessions that went into creating #34`，务必补上 **`Grab all the PR comments too.`**——这样 Agent 就能把「本地会话日志里它自己踩过的坑」与「人类在 GitHub 网页端留下的评审意见」交叉合并分析。
  3. **非全职写代码的人也要坚持做 PR Review**：即便你不天天写代码，审 PR 也是理解系统如何演化的最佳入口；遇到看不懂的实现，直接调用此前 Crash Course 介绍过的 **`teach`** Skill 让 Agent 给你讲明白。
- **本课练习链路**：在 GitHub 打开 PR `#34` 的 `Files changed` → 留若干条面向流程/规范的逐行评论 → 切回终端执行 `/retro all the sessions that went into creating #34. Grab all the PR comments too.` → 检查 `/retro` 返回的改进清单。

---

## 🧠 核心脉络与深度拆解

### 1. 构造“跨会话 + 跨平台”的 `/retro` 输入（`00:00–00:19`）
- 此时 PR `#34`（`Add bookmarks and notes in one diff`，Draft）已包含 2 个 commit、改动 17 个文件（`+2,569 -2`），横跨多次 Claude Code 会话（最初开 PR、写 PR 描述、被打断的 `/code-review`、完整修复推送等）。
- Matt 在 Claude Code 终端起草 Prompt 时做了一个极关键的增量补充：
  - **初稿（`00:09`）**：`/retro all the sessions that went into creating #34`
  - **终稿（`00:15`）**：`/retro all the sessions that went into creating #34. Grab all the PR comments too.`
- **设计意图**：本地会话日志只记录了 **Agent 自己知道的坎坷**（找文件慢、工具报错），但往往遗漏 **Agent 自以为干得不错、但人类觉得很糟的坏习惯**；加上 `Grab all the PR comments too.` 之后，`/retro` 会通过 `gh` 把 GitHub 行级评论一并拉进上下文，打通“机器体感 + 人类品味”双视角。

### 2. 正反示范：什么样的 PR 评论才配喂给 `/retro`？（`00:20–00:57`）
- Matt 切到 GitHub `Files changed` 中的 `app/components/sidebar.tsx`，点开第 `R70` 行 `to: "/saved",`，输入：
  > `"Use /bookmarks instead"`
- 写完立刻反思并**删掉这条评论**，原因一针见血：
  - `"Use /bookmarks instead"` 太偏**单次代码实现细节（code- and implementation-focused）**；
  - 人工审 PR 给 `/retro` 提供弹药时，大脑必须切到 **Process-focused（流程导向）** 频道：盯住那些**反复会出现、能提炼成 `CODING_STANDARDS.md` 规则或确定性检查的结构性毛病**，确保以后再也不用留第二遍同样的评论。
  - （预告：在下一课 `045` 中，Matt 同样盯着 `sidebar.tsx` 的 `R69` 行 `label: "Saved"`，但把评论换成了面向规范的提问——*`"Saved here feels like it doesn't obey our glossary."`*——立刻就能看出两种评论层级的天壤之别！）

### 3. 给“非一线编码角色”的审 PR 建议（`00:58–01:30`）
- 面向不一定每天写代码的产品/技术负责人或跨栈工程师，Matt 给了一条务实建议：不要因为觉得自己“不是代码专家”就放弃 Human Review；**审查 PR 本身就是建立系统心智模型的最佳机会**。
- 碰到看不明白的代码段或架构决策时，可以随时启用 `mattpocock/skills` 中的 **`teach`** 技能辅助学习，再回到 PR 里发表流程层面的反馈。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中 Prompt 演进与评论写法正反对比

**① `/retro` Prompt 从单源升级为双源（`00:09` → `01:11`）：**
```text
# 初稿（仅看本地会话日志，容易漏掉 Agent 盲区）
/retro all the sessions that went into creating #34

# 终稿（本地多会话日志 + GitHub PR 行级评论双源联合复盘）
/retro all the sessions that went into creating #34. Grab all the PR comments too.
```

**② 写给 `/retro` 的 PR 评论：反例 vs 正例（结合 `044` 与 `045` 对照）：**
```markdown
# ❌ 反例（044 中被 Matt 当场删除 — 一次性局部指令，无法沉淀成规则）
> app/components/sidebar.tsx:R70 (`to: "/saved"`)
"Use /bookmarks instead"

# ✅ 正例（045 中实际留下的流程导向评论 — 直指系统性契约违背）
> app/components/sidebar.tsx:R69 (`label: "Saved"`)
"Saved here feels like it doesn't obey our glossary."
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/retro/SKILL.md` 与 `docs/engineering/retro.md`：
- **输入源的灵活扩展**：`retro/SKILL.md` 第 2 步写的是 *"Read the primary sources for the session the user specifies. This may mean searching through session logs on this machine. If the user doesn't specify a session, default to the current one."*——把 GitHub PR 评论作为补充 Primary Source 喂进去，是用户在 Prompt 层的自然扩展（依赖已配好的 `gh` / issue tracker 环境）。
- **为什么视频里特别强调要自己留 PR 评论再跑 `/retro`？**
  结合 `docs/engineering/retro.md` 的提醒：如果一个会话看起来“顺顺当当地通过了测试并推了 PR”，单看本地会话日志其实很少暴露“代码风格不合你胃口、违背团队隐性惯例”的问题。人类在 GitHub 留下的几条高信噪比 Process 评论，恰好充当了 `/retro` 反向追查“为什么 Agent 写出了这种代码”的精准线索（这在 `045` 里直接挖出了主干代码反面教材效应）。
- **`teach` 技能路径确认**：视频中提及的 `teach` 技能位于官方仓库 `skills/productivity/teach/SKILL.md`，可在不熟悉的 PR 审查中作为交互式讲解工具配合使用。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Process-Focused Review Comment（流程导向评审评论）** | 人工审 PR 时特意抽象到规则/规范/架构层面的评论（如“此处 UI 文案违背 Glossary”、“测试不应裸插数据库”），而非一次性局部改名指令，旨在让 `/retro` 直接转化为持久化环境升级。 | `One-off Nitpick`（一次性代码挑刺） |
| **Multi-Session PR Retro（跨会话 PR 复盘）** | 将围绕同一个 PR 产生的所有历史本地会话日志与 GitHub PR 行级评论打包交给 `/retro` 联合审计的复盘范式，覆盖从初版生成到代码审查修复的完整链路。 | 只复盘当前单轮对话 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **评论怎么写，决定了 `/retro` 能提炼出什么**：写“把这里改成 `/bookmarks`”，Agent 只会改这一行；写“这里的命名违背了 `GLOSSARY.md`”，Agent 才会去追查是 Spec 出了偏差、还是审查规则有漏洞。
2. **PR 评论 + 本地日志 = 完整真相**：本地日志揭示 Agent **哪里走得费劲（摩擦点）**，GitHub PR 评论揭示 Agent **哪里做偏了却不自知（盲区）**，两者合体才是完整的复盘输入。
3. **审查 PR 也是对自身工程心智的持续投资**：不要因为依赖 Coding Agent 就放弃读 diff；遇到盲区直接搭配 `teach` 搞懂它。

### 可直接复用的操作清单
- [ ] 在 GitHub 审完 PR 准备跑 `/retro` 前，把你的每条行级评论过一遍滤镜：**“这条意见能变成一条 `CODING_STANDARDS.md` 规则、一个类型约束或一条 Lint 检查吗？”** 不能的话就改写成模式级表述（或单纯当一次性修复处理，不必混入复盘目标）。
- [ ] 在干净会话中直接复用本课标准复盘指令：

```text
/retro all the sessions that went into creating #<PR编号>. Grab all the PR comments too.
```

---

## 🔍 批判性思考 & 时效性提醒

- **两种 PR 评论在现实工作中并不冲突，只是“去向不同”**：
  真实工程 PR 里你当然依然需要留一次性功能/文案评论（比如 `"Use /bookmarks instead"`）。关键不在于“严禁留实现评论”，而在于**脑子里要分清这两类评论的下游去向**：一次性修改意见直接让实现 Agent 改掉即可；模式级/原则级评论则喂给 `/retro` 去升级仓库环境。
- **隐私与团队协作边界**：
  在多人团队共享的 GitHub 仓库里，把 PR 评论直接喂给 `/retro` 效果极佳——甚至可以在每周五用 `/retro` 汇总**资深同事留在你 PR 上的全部 Review 评论**，一口气把团队隐性编码品位转译成你的 `CODING_STANDARDS.md` 与确定性检查，效率极高。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)
- [mattpocock/skills — `skills/productivity/teach/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/teach/SKILL.md)
- 上一课：[043 - Why Retro（为什么需要复盘技能）](./043-why-retro-为什么需要复盘技能.md)
- 下一课：[045 - Trying Out Retro Solution（试用复盘技能实战解答）](./045-trying-out-retro-solution-试用复盘技能实战解答.md)
