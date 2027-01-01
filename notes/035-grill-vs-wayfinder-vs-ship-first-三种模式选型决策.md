# 035 - Grill vs Wayfinder vs Ship First（三种模式选型决策）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `035 Grill vs Wayfinder vs Ship First.mp4` |
| **视频时长** | `03:15` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `One-Shot (Ship First)`, `/grill-with-docs`, `/wayfinder`, `/handoff`, `/ask-matt` |
| **前置 / 关联课次** | 上一课：[034 Spec → Implement Solution](./034-spec-to-implement-solution-从Spec到实现实战解答.md) ｜ 下一课：036 The Three Kinds Of Review（待整理） |
| **一句话结论（TL;DR）** | 模块 2 的防过度工程化收官指南：开新会话时只需做一次**二选一**——极小 diff 直接 **One-Shot**（先产出代码、看 diff 再对齐），其余一律从 **`/grill-with-docs`** 起手；绝不把重型的 **`/wayfinder`** 当默认入口，只将它作为 Grilling 撞向“愚蠢区”或迷雾超预期时的**升级逃生舱**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节仅 `03:15` 的**纯概念方法论与选型决策树**讲解视频，画面全程只有一张 Wayfinder 回顾图和一张静态三分支决策树，没有任何代码操作、终端演示或人机交互。
- 视频中的全部核心观点、决策树逐节点原文、对比维度与具体反例均已在下方 100% 无损还原（附可视化流程图与决策矩阵）。
- **直接跳过原视频**，2 分钟读完本笔记即可彻底打通模块 2 的选型心智，直接进入模块 3（036 The Three Kinds Of Review）。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:42` | 回顾重型 Wayfinder 全流程，引出第三条路线 **One-Shot（Ship First）** | 三模式定义与对齐时机差异已在下方矩阵完整列出 |
| `00:43–01:57` | 第一判断门 *“Is the diff tiny?”* 与 One-Shot 实战场景（改样式、修红测、QA 微调） | 全部示例与“先写后对齐”原理已无损提炼 |
| `01:57–03:15` | 第二判断门 *“Is it bigger than you thought?”*：为何永远先 `/grill-with-docs`，仅在撞进 Dumb Zone 时把 `/wayfinder` 当逃生舱 | 决策树原文与“升级易、降级难”不对称分析已完整呈现 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走这 3 分钟视频的 100% 信息量。

- **背景与要解决的问题**：刚走完长达 15 课的 Wayfinder → Spec → Implement 重装流水线，工程师最容易陷入“手里有锤子，看啥都想先画张地图”的仪式感过载。本课回答开启任何新任务时的核心选型问题：到底该直接让 Agent 写、先 `/grill-with-docs`，还是上 `/wayfinder`？
- **核心观点与判断法则**：
  1. **三条路线的本质区别在于“对齐发生在什么时候”**：
     - **One-Shot（Ship First）**：零前置问答，**看到 diff 之后再对齐**；
     - **`/grill-with-docs`**：单会话内**动工之前先对齐**，顺手夯实领域语言；
     - **`/wayfinder`**：**跨多个会话**通过地图、调研、原型与决策票渐进对齐。
  2. **开局永远只是“二选一”，不是“三选一”**：只问第一道门——**“Is the diff tiny?（能否一眼快速审完，且就算做歪了推倒重来几乎不花时间？）”**。是就 **One-Shot**；否就一律进 **`/grill-with-docs`**。
  3. **多用 One-Shot，比你以为的要多得多**：改按钮颜色、让一条失败单测变绿、QA 时改图标/改文案/调元素尺寸/修过大边距等 UI 精修——哪怕 Agent 第一次猜错，重跑一次的成本也趋近于零，提前 Grilling 纯属负优化。
  4. **为什么绝不以 `/wayfinder` 开局，只把它当“逃生舱（Escape Hatch）”？** 因为**升级无痛，降级昂贵**：
     - **向上升级极廉价**：从 `/grill-with-docs` 聊着聊着发现问题比想的庞大、上下文滑向 **Dumb Zone（愚蠢区）**、眼前迷雾重重，随时一句 *"Okay, let's turn this into a Wayfinder map"* 即可无缝毕业到 `/wayfinder`；
     - **向下撤退极昂贵**：如果对一个其实很简单的需求直接开了 `/wayfinder`，你已经白白付出了多轮重仪式成本，还生成了一堆多余的工单与重资产（*"crazy assets"*），极难收拾。
- **最容易漏掉的隐形细节**：Matt 亲口强调自己**“越来越频繁地使用 One-Shot（more and more）”**，并以一句极接地气的反教条总结收尾——*Don't grill everything, don't Wayfinder everything; one-shot more than you think, and keep `/wayfinder` as your escape hatch.*

---

## 🧠 核心脉络与深度拆解

### 1. 先给 Wayfinder 降温：它是重武器，不是日常锤子（`00:00–00:42`）
视频开篇先亮出此前完整的 Wayfinder 演进图（`#2 Grilling` + `#3 Research ✓` → `#4 Prototype` → `#5 Grilling` → `#6 Task` → `⚑ Destination`），随即主动泼冷水：
- 哪怕剥离录课讲解的耗时，跑完一整套 Wayfinder 也意味着**多轮 Grilling、独立原型、后台调研、任务清单、Spec 编写与多工单实现**——这是整套方法论里仪式感最重、前期思考密度最高的一条路线。
- 因此在 `/grill-with-docs` 和 `/wayfinder` 之外，必须把第三条极轻量路线摆回桌面：**One-Shot（Ship First）**——不做任何前置拷问，直接让 Agent 写代码。

### 2. 两道判断门：把三选一压缩成清晰的决策树（`00:43–02:35`）

```mermaid
flowchart TD
    Start["A New Session\n(开启新任务，不确定选哪种模式)"] --> Q1{"Is the diff tiny?\n(能否快速审完？重来是否几乎零成本？)"}
    Q1 -->|Yes| OneShot["One-Shot (Ship First)\n无需前置对齐，看到 diff 后再对齐"]
    Q1 -->|No| Grill["/grill-with-docs\n动工前单会话对齐，并夯实领域语言"]
    Grill --> Q2{"Is it bigger than you thought?\n(会话逼近 Dumb Zone？迷雾超预期？)"}
    Q2 -->|Yes| Wayfinder["/wayfinder\n将当前 Grilling 会话升级为 Wayfinder 地图"]
    Q2 -->|No| KeepGoing["Keep going\n继续 Grill, grill, grill!"]
```

- **第一门：`Is the diff tiny?` —— 用“错位试错成本”决定是否前置对齐（`00:43–01:57`）**
  - **为什么需要 `/grill-with-docs`？** 因为在中大型改动上，一旦 Agent 理解偏了，产出一份几百上千行的**巨型无用 diff（huge worthless diff）**，既浪费大量 token，又耗费宝贵的审查与返工时间。
  - **为什么极小 diff 反而该 One-Shot？** 当改动体量极小（如改按钮颜色、让一条红测变绿、QA 阶段的换图标/改文案/调尺寸/收边距）时，**对齐发生的时间点可以从“编码前”后移到“看 diff 后”**——哪怕生成歪了，直接扔掉让 Agent 重来也不过几秒钟。
- **第二门：`Is it bigger than you thought?` —— 用“Dumb Zone + 迷雾感”触发动态升级（`01:57–02:35`）**
  - 凡是跨过第一门的非微型改动，**无条件默认进入 `/grill-with-docs`**。
  - 在问答推进中持续观察两个信号：**① 对话长度是否正在滑向 Dumb Zone（上下文臃肿导致推理退化）；② 暴露出的未知迷雾（Fog）是否远超最初预期**。
  - 若否，就在当前会话里安心 *"Grill, grill, grill!"*；若是，立刻触发升级。

### 3. 不对称风险：为什么 `/wayfinder` 只能做“逃生舱”（`02:11–03:15`）
Matt 给出了极漂亮的经济学论证——**选错起点的代价高度不对称**：
- **低估复杂度（该 Wayfinder 却选了 `/grill-with-docs`）→ 几乎零损失**：你前期聊出的术语、约束与发现的迷雾没有一丝浪费，直接对 Agent 说 *"Turn this into a Wayfinder map"*，就能顺滑升级并把已有认知转成地图起点。
- **高估复杂度（该 Grill 却直接开了 `/wayfinder`）→ 沉没成本惨重**：当你画完地图、建了一堆子票和重型文档（*"crazy assets"*），才发现这需求其实 10 分钟就能聊透——此时已经被重型流程绑架，降级退出的心理与清理成本都很高。
- **结论**：把 `/wayfinder` 从“默认入口”降格为“**逃生舱（Escape Hatch）**”，你的开局决策瞬间简化为只看一眼 diff 大小的二元选择。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 屏幕决策树原话完整还原

```text
A New Session
"You want to create a new piece of work and you don't know what to choose."
│
▼
◆ Is the diff tiny?
  "Can you review the agent's diff quickly? Does it cost almost no time to try again?"
  ├── Yes ──▶ [One Shot]
  │           "No need to align before you begin. Align AFTER you see the diff."
  └── No  ──▶ [/grill-with-docs]
              "Align before you build, and firm up your domain language."
              │
              ▼
              ◆ Is it bigger than you thought?
                "Is the grilling session going into the dumb zone? Is there more fog than expected?"
                ├── Yes ──▶ [/wayfinder]
                │           "Turn your initial grilling session into a Wayfinder map, and go from there."
                └── No  ──▶ [Keep going]
                            "Grill, grill, grill!"
```

### 2. 三种工作流模式终极对比矩阵

| 对比维度 | One-Shot（Ship First） | `/grill-with-docs` | `/wayfinder` |
| :--- | :--- | :--- | :--- |
| **触发条件** | Diff 极小；可一眼审完；推倒重来几乎零成本 | 除极小改动外的所有常规/中型任务 | Grilling 中滑向 Dumb Zone，或迷雾/规模远超预期 |
| **对齐时机** | **编码后**（看 diff 对齐） | **编码前**（单会话内对齐） | **跨多会话迭代对齐**（地图/调研/原型/决策票） |
| **错位/误判代价** | 极低——丢掉重跑仅需几秒 | 前置消除——避免产生巨型废 diff | 误用于小任务时极高——白交仪式税与冗余重资产 |
| **能否作默认入口？** | ✅ 是（仅限极小改动） | ✅ **是（所有非极小任务的默认入口）** | ❌ **否**——仅作 `/grill-with-docs` 聊爆后的升级逃生舱 |
| **典型示例** | 改按钮颜色、修红测、QA 调图标/文案/尺寸/边距 | 中型功能开发、需敲定领域词与边界的非平凡改动 | 跨会话绿地建设、多未知技术选型 + UI 原型验证大需求 |

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新 `docs/engineering/wayfinder.md`、`docs/engineering/grill-with-docs.md`、`skills/engineering/ask-matt/SKILL.md` 与 `skills/productivity/handoff/SKILL.md`：

1. **官方把 `/grill-with-docs` vs `/wayfinder` 的分界线量化为“会话数（Session Count）”**：
   - 最新 `docs/engineering/wayfinder.md` 明确写明：*"Session count, not project size."* 只要能在单个 Smart Zone（约 `150k` tokens）内聊透，就无脑选 `/grill-with-docs`；只有装不进单个会话且路径在迷雾里时，才走 `/wayfinder`。
2. **官方在源码层面补齐了双向防呆机制**：
   - **防误入重仪式（自动熔断）**：最新 `wayfinder` 规范要求，如果开场广度优先 Grilling 后发现根本没有迷雾，Agent 必须主动停下来告诉用户“不需要画地图”，避免产生无意义的 *"crazy assets"*。
   - **支持中途平滑升级**：最新 `docs/engineering/wayfinder.md` 明确给出从失控单会话升级的口令——直接说 **`"hand off to /wayfinder"`**（可借 `/handoff` 将当前进展无损移交到地图）。
3. **官方路由总控 `/ask-matt` 补全了全流程地图**：
   - 除了本课的三大模式，最新仓库还引入了路由 Skill **`/ask-matt`**，将整个工具箱归纳为「一条主链（`grill-with-docs → to-spec → to-tickets → implement / implement-spec → code-review → retro`）+ 三条入口匝道（`/triage` 外部工单、`/diagnosing-bugs` 疑难故障、`/wayfinder` 超大迷雾任务）」，不知该用哪个时直接问 `/ask-matt`。
4. **选 `/grill-with-docs` 时的隐藏注意事项（来自最新 `grill-with-docs.md`）**：
   - 官方文档特别提醒：`/grill-with-docs` 只把新术语写入 `GLOSSARY.md`、把极少数三门槛决策写入 ADR，**其余绝大部分产品决定只存在当前会话上下文里**。因此聊完后千万别顺手 `/clear`——单会话能干完就直接当前窗口 `/implement`，需要跨会话就立刻当前窗口 `/to-spec`！

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **One-Shot / Ship First（一杆交付 / 先写再对齐）** | 面向极小 diff（审查快、重来成本趋近于零）的零前置对齐模式：跳过 Grilling，直接让 Agent 产出代码，看到 diff 后再校准。 | `Vibe Coding`, `Grilling Tiny Diffs` |
| **Escape Hatch（逃生舱机制）** | `/wayfinder` 在日常工作流中的正确定位——不作为默认起点，而是单会话 `/grill-with-docs` 撞向 Dumb Zone 或迷雾失控时的平滑升级通道。 | `Default Entry Point` |
| **Cost of Misalignment（错位试错成本）** | Agent 理解偏差导致废弃 diff 并返工的总成本；它是决定“编码前对齐（Grill）”还是“编码后对齐（One-Shot）”的核心量化标尺。 | 只看代码行数（LOC） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **成熟工程师的标志不是“逢事必走重流程”，而是匹配对齐成本与返工成本**：能 10 秒看 diff 验完的小改就果断 One-Shot，别用大炮打蚊子。
2. **用“升级无痛、降级昂贵”指导起手选择**：凡是拿不准该不该上 `/wayfinder` 的需求，**一律先开 `/grill-with-docs`**——真装不下了再一句切过去，稳赚不赔。
3. **警惕流程教条主义**：无论是 `/grill-with-docs` 还是 `/wayfinder`，本质都是服务于交付正确代码的工具；当 Agent 已经能直接把小改动一次做好时，最快的流程就是没有流程。

### 可直接复用的操作清单
- [ ] 开新会话前花 5 秒过一遍两道门：
  1. **Diff 极小、一眼审完、重做几乎零成本吗？** → 是：直接 **One-Shot**，看 diff 再微调。
  2. **否则** → 一律敲 **`/grill-with-docs`** 开始单会话对齐。
- [ ] 在 `/grill-with-docs` 推进中一旦嗅到“上下文快撞上 150k / 迷雾越挖越大 / 需要独立原型或调研”，立刻输入升级指令：
  ```text
  This is turning out bigger and foggier than expected, and we're heading toward the dumb zone. Let's turn our current grilling session into a /wayfinder map and continue from there.
  ```
- [ ] 如果 `/grill-with-docs` 在单会话内顺利收口：改动装得进当前窗口就直接 `/implement`；装不下就在**同一窗口**接 `/to-spec` → `/to-tickets`（切勿提前 `/clear`）。

---

## 🔍 批判性思考 & 时效性提醒

- **“Tiny Diff” 的隐蔽陷阱——行数少 ≠ 试错成本低**：
  实战中最容易误用 One-Shot 的场景，是**行数极短但爆炸半径（Blast Radius）极大**的改动——例如修改一行数据库迁移、改动一条核心鉴权条件、删改公共 Type/Schema 契约或线上定时任务参数。这类改动虽然只有 3 行，但一旦理解错位，后果极难回滚。务必牢记 Matt 决策树里的双条件检验：**不仅要“看得快”，更要“试错重来几乎零成本”**。
- **随模型能力跃升，三模式边界正在持续向右漂移**：
  随着前沿模型的有效 Smart Zone 不断拉宽、工具自检能力增强，过去必须上 `/wayfinder` 的中等需求现在往往能在一次 `/grill-with-docs` 里拿下；过去需要 Grilling 的常规小功能，现在配合现有单测套件往往也能 **One-Shot + 审查 diff** 直接搞定。应当定期复盘自己的切换阈值，而不是死守半年前的体感。
- **团队协作维度对“会话数判据”的补充**：
  本课和官方文档的选型框架默认以“单人 + Agent 的上下文上限”为标尺；但在多人协作团队里，如果某个中等需求虽然一次会话聊得完，却需要拉 PM、设计师或其他后端同学异步评审签字，那么显式走一遍 `/to-spec` 落盘文档依然具备组织对齐价值。

---

## 🔗 延伸参考

- [mattpocock/skills — `docs/engineering/grill-with-docs.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/grill-with-docs.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- [mattpocock/skills — `skills/engineering/ask-matt/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)
- [mattpocock/skills — `skills/productivity/handoff/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/handoff/SKILL.md)
- 上一课：[034 - Spec → Implement Solution（从 Spec 到实现实战解答）](./034-spec-to-implement-solution-从Spec到实现实战解答.md)
- 下一课：036 The Three Kinds Of Review（模块 3 开启，待整理）
