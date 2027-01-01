# 014 - Pruning the Glossary（精简膨胀的术语表）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `014 Pruning the Glossary.mp4` |
| **视频时长** | `01:34` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/grill-with-docs`, `/domain-modeling`, `npm run reset`（`seed-bloated-glossary`） |
| **前置 / 关联课次** | 上一课：[013 Writing an ADR Solution](./013-writing-an-adr-solution-编写ADR实战解答.md) ｜ 下一课：[015 Pruning the Glossary Solution](./015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **一句话结论（TL;DR）** | 这是一节仅 1 分半钟的**练习布置短片**：核心提醒是 `GLOSSARY.md` 极易被 Agent 悄悄塞成“活 Spec + 实现细节垃圾场”，必须定期主动修剪（Pruning），真正有信息量的实操演示全部在下一课 `015`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课属于典型的 **Problem / Exercise Brief（练习布置）** 短片，全长仅 `01:34`，没有展开人机交互拉扯、没有真实 diff 对比，也没有踩坑实录。
- 视频做的全部事情只有三件：① 说明现实项目中 `GLOSSARY.md` 会不可避免地膨胀；② 演示用 `npm run reset` 切换到预埋的膨胀示例分支（`seed-bloated-glossary`）；③ 布置任务——用 `/grill-with-docs` 等方式把臃肿的 `GLOSSARY.md` 裁剪回精干状态。
- **直接跳过本视频**，读完本笔记的诊断框架后，重点看 [015 Pruning the Glossary Solution](./015-pruning-the-glossary-solution-精简术语表实战解答.md) 即可。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:35` | 介绍练习背景与 `npm run reset` 加载膨胀版 `GLOSSARY.md` | 纯课程仓库环境切换演示，无通用技术增量 |
| `00:35–01:34` | 指出膨胀术语表的典型症状并布置修剪任务 | 核心要点已完整提炼在下方，实操解法见 `015` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——本课本身仅 1 分半，读完下面 4 点已完全等价于看完原片。

- **背景与要解决的问题**：现实项目中你不会总是从零建 `GLOSSARY.md`——跨模型最常见的失败模式是 LLM 把 `update GLOSSARY.md inline` 当成“把每条对话细节都记下来”，几次会话就能把 40 行术语表写胖成 500–3000 行的腐烂文档。
- **核心观点与判断法则**：
  1. **四类内容绝对不能进 Glossary**：实现细节（表名/字段/路由/组件）、伪装成词条的 Spec 状态机、通用编程概念（`Timeout`/`Button`/`Loader`）、以及无压缩价值的重叠废词。
  2. **先修剪、后拆域**：文档膨胀时严禁直接拆 `GLOSSARY-MAP.md`（“把一份臃肿文档拆分，只会得到好几份臃肿文档”）。
  3. **健康红线**：一个维护得当的 `GLOSSARY.md`，**变短的频率应该和变长的频率一样高**。
- **本课练习任务**：在课程仓库运行 `npm run reset` 选 `seed-bloated-glossary` 载入一份故意注水的术语表，然后用 `/grill-with-docs` 对其做瘦身审计（同时保留工程师自己的品味裁决权），完整解法演示在下一课 `015`。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么现实中一定会出现「Glossary 膨胀」？（`00:00–00:35`）
在真实工程中，你很少永远是从零写一份干净的 `GLOSSARY.md`：
- **接手历史/棕地项目（Brownfield）**：别人（或早期会话）留下的文档早已把业务概念、架构决策和实现细节揉成一团。
- **LLM 的“过度勤奋”天性**：在 `mattpocock/skills` 官方反馈中，**跨多个前沿模型最常被报告的失败模式**就是——模型把 `update GLOSSARY.md inline` 当成了「把本次对话里的每个决定和实现细节都记进 `GLOSSARY.md`」的许可证。几次会话之后，原本 40 行的术语表就会悄悄膨胀到 500 甚至上千行，彻底异化成一份会腐烂的 Running Spec。

### 2. 膨胀版 `GLOSSARY.md` 的四大毒瘤（`00:35–01:10`）
课程通过 `seed-bloated-glossary` 预埋了一张典型的反面教材，核心问题集中在四类“不该出现在术语表里的东西”：
1. **实现细节（Implementation Details）**：把数据库表名、路由路径、HTTP 状态码、具体字段类型或函数实现逻辑写进定义里——**代码才是“怎么做”的唯一真相来源**，把实现写进 Glossary 只会导致文档迅速与代码脱节，误导后续 Agent。
2. **伪装成术语的 Spec / 流程规则**：把一整段业务状态机或功能需求塞进某条术语的解释里（这类决策要么留在代码/测试，要么满足三门槛的才进 ADR）。
3. **通用编程概念（General Programming Concepts）**：如 Timeout、Error、Middleware、Cache、Repository、Session 等全行业通用的词——它们并不属于“本项目独有的领域语言”，写进去只会白烧上下文 token。
4. **语义重叠/无承载力的废词（Overlapping / Non-load-bearing Terms）**：把本就显而易见的日常词汇或同义词各自造一个词条，反而破坏了 Ubiquitous Language 压缩沟通的初衷。

### 3. 修剪（Pruning）的正确姿势（`01:10–01:34`）
- **不要等膨胀到无法维护才重构，也不要急着拆分文件**：先砍干净，再谈架构。
- **借助 Agent 做审计，但保留人的“品味否决权”**：直接让 `/grill-with-docs`（底层调用 `domain-modeling`）帮你审视每一条词条是否“承重（load-bearing）”、是否夹杂实现细节；对于可留可不留的词，工程师要基于真实代码沟通频率拍板删减。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中练习触发方式 vs 推荐实操 Prompt

课程演示仓库触发练习命令：
```bash
npm run reset
# 选择练习模板：seed-bloated-glossary
```

如果你要在**自己的真实项目**中直接执行一次 Glossary 体检与修剪，官方 `docs/engineering/domain-modeling.md` 给出了最直接的一行 Prompt：

```text
/grill-with-docs make my GLOSSARY.md more concise and remove any implementation details from it
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `skills/engineering/domain-modeling/SKILL.md`、`GLOSSARY-FORMAT.md` 与 `docs/engineering/domain-modeling.md`：

1. **命名已正式统一为 `GLOSSARY.md`**（课程与最新仓库一致）：
   - `v1.3.0` 之前曾叫 `CONTEXT.md` / `CONTEXT-MAP.md`；官方解释非常精辟——*"with AI agents everything is context"*，叫 `CONTEXT.md` 反而诱使模型往里面倒各种杂项上下文，改名 `GLOSSARY.md` 就是为了从名字上钉死边界：**It is a glossary and nothing else.**
2. **官方新增了极明确的「先修剪、后拆分」红线**：
   - 面对 500–3000 行的膨胀 `GLOSSARY.md`，**严禁直接拆成 `GLOSSARY-MAP.md` 多上下文文件**——官方文档原话：*"Splitting a bloated file gives you several bloated files."* 必须先通过 Pruning 瘦身，只有当文件已经足够精干、且同一词在两个子域里确有不同合法含义时，才执行 `/domain-modeling split GLOSSARY.md by bounded context`。
3. **官方坦诚的现状（重要！）**：
   - `docs/engineering/domain-modeling.md` 明确指出：目前 Skill 自身的提示词约束**仍不足以从源头完全阻止模型把 `GLOSSARY.md` 写胖**（相关改进 issue 仍处于 open 状态），因此把 **定期 Pruning 当成工程日常习惯** 是当前必不可少的防线。
   - 官方给出的健康指标之一非常值得记住：**“`GLOSSARY.md` 变短的频率，应该和它变长的频率一样高。”**（*`GLOSSARY.md` gets shorter as often as it gets longer.*）

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Glossary Pruning** | 定期审视并删减 `GLOSSARY.md` 中混入的实现细节、通用编程词、冗余同义词与非承重词条，使其保持精干与高信噪比。 | `Doc Cleanup`, `Refactoring Docs`（范围过泛） |
| **Load-bearing Term** | 真正承担领域沟通压缩作用的“承重术语”——删掉它后，团队或 Agent 不得不用一整段话绕着解释同一概念。 | `Buzzword`, `Keyword` |
| **Bounded Context** | DDD 中的限界上下文：一套共享同一领域语言的语义边界；只有当同一词在不同边界内有不同合法含义时，才需要用 `GLOSSARY-MAP.md` 拆分。 | `Package`, `Folder`, `Microservice`（按包拆分 ≠ 按上下文拆分） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **`GLOSSARY.md` 只回答“是什么（What it is）”，绝不回答“怎么做（How it's implemented）”**：每条定义严格控制在 1–2 句话 + `_Avoid_` 禁用同义词。
2. **膨胀是默认熵增，不是偶然事故**：LLM 天生倾向于把上下文写进持久化文档，未经过人审核的 Agent 自动产出 Glossary 比没有 Glossary 更危险（后续会话会把里面的过时/臆断内容当成金科玉律）。
3. **先裁剪，后拆域**：千万不要用拆分成多个文档来掩盖文档注水的问题。

### 可直接复用的 Glossary 体检清单（建议每 1–2 周或大需求合并后跑一次）
- [ ] **实现细节审查**：是否出现了数据库表名、文件名、API 路径、状态码、特定库名？→ 一律删掉（真正在代码中）。
- [ ] **通用词审查**：是否混入了非本项目专属的通用编程词（如 `Timeout`、`Retry`、`Webhook`、`Middleware`）？→ 一律删掉。
- [ ] **长度审查**：是否存在超过 2 句话、看起来像需求文档或状态机说明的词条？→ 拆出必要决策到 ADR，或直接删除由代码承载。
- [ ] **承重测试**：如果删掉这个词，我和 Agent 对话会不会变啰嗦或产生歧义？如果不会（例如显而易见的日常词）→ 果断删掉。
- [ ] **一键修剪命令**：
  ```text
  /grill-with-docs 审视当前的 GLOSSARY.md：删除所有实现细节、通用编程术语和没有真正降低沟通歧义的词条，把每条定义压缩到 1–2 句话，并逐项问我确认后再修改。
  ```

---

## 🔍 批判性思考 & 时效性提醒

- **什么时候根本不该写 `GLOSSARY.md`？**
  Matt 在官方最新文档里其实给出了非常克制的自省：**对于一次性脚本、一天能写完的小原型，直接跳过 Glossary**。DDD 的收益主要在**上游命名边界**（模块名、数据库表名、状态枚举、Issue 标题、CLI 命令），越靠近底层实现细节收益越低。
- **反模式警惕——“用领域黑话掩盖糟糕建模”**：
  如果团队本身对业务边界没想清楚，硬造一堆看似高大上的术语放进 `GLOSSARY.md`，Agent 会用极其专业的口吻写出南辕北辙的代码（*The right nouns on top of the wrong concepts produce output that reads as correct and is not*）。
- **与 `CLAUDE.md` / `AGENTS.md` 治理的相通性**：
  本课的 Pruning 思维其实不仅适用于 `GLOSSARY.md`——在高频使用 Claude Code / Codex / Cursor 时，**`AGENTS.md`、`CODING_STANDARDS.md`（课程后半段 `059` 专门讲了 Pruning `CODING_STANDARDS.md`！）以及自定义 Rules** 都会面临一模一样的“上下文膨胀腐烂”问题，必须建立定期做减法的机制。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/domain-modeling/GLOSSARY-FORMAT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/GLOSSARY-FORMAT.md)
- [mattpocock/skills — `docs/engineering/domain-modeling.md`（含 500–3000 行膨胀 Glossary 修复指南）](https://github.com/mattpocock/skills/blob/main/docs/engineering/domain-modeling.md)
- 上一课：[013 - Writing an ADR Solution（编写 ADR 实战解答）](./013-writing-an-adr-solution-编写ADR实战解答.md)
- 下一课：[015 - Pruning the Glossary Solution（精简术语表实战解答）](./015-pruning-the-glossary-solution-精简术语表实战解答.md)
