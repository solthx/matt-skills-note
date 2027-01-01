# 019 - The Limits Of One Session（单次会话的上下文极限）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `019 The Limits Of One Session.mp4` |
| **视频时长** | `04:35` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/wayfinder`、`/grill-with-docs`、`/prototype`（以及官方配套 `/handoff`） |
| **前置 / 关联课次** | 上一课：[018 Q&A: Domain Language](./018-qa-domain-language-领域语言答疑.md) ｜ 下一课：[020 Charting The Way](./020-charting-the-way-用Wayfinder绘制路线图.md) |
| **一句话结论（TL;DR）** | 模块 2 开篇架构立论：当 Agent 把编码执行自动化后，研发瓶颈从“写代码”转移到了“做规划”；单会话 `/grill-with-docs` 在 `150k`+ 撞入 **Dumb Zone** 且无法靠压缩解救（压缩会丢失决策细节），手动拆会话又陷入“先知道形状才能拆分”的死循环——借 *Shape Up* 的「保真度光谱」思路，正式引出跨会话、动态匹配保真度的规划利器 **`/wayfinder`**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节极其凝练的 **4 分半纯概念 + Excalidraw 白板讲解课**，用于交代为什么仅有 `/grill-with-docs` 还不够、为什么课程需要引入 `/wayfinder`。
- 全片没有 Live Demo，也没有任何代码实操；白板上的四张示意图（`150k` / `Dumb Zone` 进度条、`/grill-with-docs` 与 `/prototype` 跨会话来回搬运、*Shape Up* 塑形图、5 级保真度光谱）已全部无损还原在本笔记的结构图与精炼总结中。
- **直接跳过原视频**，90 秒读完下方核心框架，即可直奔 [020 Charting The Way](./020-charting-the-way-用Wayfinder绘制路线图.md) 看 `/wayfinder` 的具体架构拆解。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–02:08` | 瓶颈转移 + `150k` Dumb Zone + 压缩失效 + 手动拆会话与原型切换三重痛点 | 逻辑极其线性，下方已保留全部精确阈值（`150k`、`200k–300k`）与图示 |
| `02:09–03:56` | *Shape Up*（Ryan Singer）与 5 级保真度光谱（Fidelity Spectrum）经济学 | 五级阶梯与 Agent 改写原型成本曲线的结论已完整呈现 |
| `03:57–04:35` | 正式亮出 `/wayfinder` 定位与适用场景 | 具体机制全在下一课 `020` 展开 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可完整拿走模块 2 的底层设计动机与第一性原理。

- **背景与要解决的问题**：当 Software Factory 让编码执行高度自动化后，工程瓶颈已经彻底从**「需要被完成的工作（work needing to be done）」**转移到**「需要被规划的工作（work needing to be planned）」**——我们要有能力规划足够大块的工作，去喂饱手里并发运行的 Coding Agents。而单会话的 `/grill-with-docs` 一旦面对超大规模需求就会崩盘。
- **核心观点与判断法则**：
  1. **单会话撞入「Dumb Zone（愚蠢区）」且不能靠 Compaction 自救**：上下文跨过 **`150k` tokens** 阈值即进入模型智力退化的 `Dumb Zone`；大型 `/grill-with-docs` 动辄飙到 **`200k–300k` tokens**。之所以不能像写代码会话那样靠压缩（Compaction）续命，是因为**规划会话的历史里全是人类拍板的关键决策与细微取舍，一压缩就会永久丢失高密度信息**。
  2. **手动拆多会话的三大死穴**：① 跨会话耦合（Session 1 的决策牵动 Session 2 的前提，人工同步极痛）；② 原型切换放大摩擦（`/grill-with-docs` 中途切去新会话跑 `/prototype`，做完再手动搬运结论回原会话）；③ **最致命的 Catch-22（先有鸡还是先有蛋）**：要手动把大需求合理拆进多个会话，你必须**提前知道最终方案长什么样**——可如果你早就知道形状，根本就不需要规划！
  3. **从 *Shape Up* 借来的「保真度光谱（Fidelity Spectrum）」**：面对 Agent 工作流卡壳时，Matt 习惯回溯 pre-AI 时代经典（Ryan Singer 的 *Shape Up*）。规划从低保真到高保真分为 5 个阶梯：**`Discussion`（纯讨论，0 token 写代码）→ `Breadboards`（方框+箭头动作流）→ `Wireframes`（页面布局与跳转）→ `Prototyping`（半可运行代码）→ `Working Code`（生产代码）**。
  4. **Agent 彻底改写了保真度经济学**：低保真承诺低但模糊，高保真确定性强但过去成本太高。**在 Coding Agent 时代，写一个粗糙原型的成本暴跌**，让我们在规划阶段可以把大量原本靠嘴聊不透的环节，果断推向**更高保真度（Prototyping）**来验证！
  5. **双问题合解 → `/wayfinder`**：*"A planning skill that lets you plan work of any size, at the right fidelity."* 专为充满 **unknown unknowns（未知的未知）**、大量假设待验证、单会话绝对装不下的超难/超大需求而生。
- **最容易漏掉的隐形细节**：之所以执行会话可以放心 `/compact`，而规划会话不行，根本区别在于**信息熵结构不同**——执行会话 80% 是可丢弃的中间工具噪音（grep 输出、测试报错），规划会话 80% 是不可替代的人类意图锚点。

---

## 🧠 核心脉络与深度拆解

### 1. 范式转移：瓶颈从「执行」全面转向「规划」（`00:00–00:39`）
- 课程后半段会演示如何搭建自主运行的 Software Factory——把一个成熟想法交给多个 Agent 并发编码实现。
- 一旦执行带宽不再稀缺，新的系统瓶颈立刻浮现：
  - **过去**：瓶颈在 *the work needing to be done*（写代码的人手不够）；
  - **现在**：瓶颈在 *the work needing to be planned*（拿不出足够清晰、足够大块的高质量规划，去打满手里并发的 Coding Agents）。

### 2. 单会话规划的崩盘解剖：Dumb Zone 与手工拆分的 Catch-22（`00:40–02:08`）
用单会话 `/grill-with-docs` 硬扛超大需求，会连续撞上四堵墙：

```mermaid
flowchart LR
    A["单会话 /grill-with-docs<br/>持续问答积累"] -->|"突破 150k tokens 警戒线"| B["进入 Dumb Zone<br/>(200k–300k tokens)"]
    B -->|"尝试 Compaction 压缩"| C["❌ 丢失珍贵的决策上下文<br/>与历史权衡细节"]
    A -->|"尝试手动拆成 Session 1 & 2"| D["跨会话依赖失联 +<br/>/prototype 频繁人工搬运"]
    D --> E["❌ Catch-22 死循环：<br/>必须先知道终局形状，才能决定怎么拆会话"]
```

1. **跨越 `150k` 进入 Dumb Zone**：Matt 在 Excalidraw 里专门在上下文进度条 **`150k`** 处画了一条红色虚线，右边标注 **`Dumb Zone`**。学员最常问的问题就是：“`/grill-with-docs` 已经涨到 `200,000`–`300,000` tokens 了怎么办？”
2. **Compaction 不是解法**：不同于执行期会话（可以压缩掉冗长日志和试错），规划期会话的每一轮问答都沉淀着决策分支与边界条件，压缩等价于“主动失忆”。
3. **原型验证把手工切换痛感放大十倍**：聊 `/grill-with-docs` 聊到一半发现“光靠嘴说不清楚交互”，于是另开一个 `/prototype` 会话吭哧做完半可运行原型，再手工把结论总结搬回 `/grill-with-docs` 会话——人彻底沦为“人肉上下文总线”。
4. **最绝望的 Catch-22**：如果连你要造的东西长什么样都还在迷雾里，你根本无从判断应该把规划拆成几个会话、边界切在哪里。

### 3. 向 pre-AI 经典取经：*Shape Up* 与 5 级保真度光谱（`02:09–03:56`）
Matt 分享了一个极有价值的元方法论：**每当 AI Agent 工作流让你觉得别扭时，去 pre-AI 时代的软件工程经典里找答案**。针对“大需求怎么塑形”，他的“圣经”是 Basecamp 前战略负责人 **Ryan Singer** 的 ***Shape Up: Stop Running in Circles and Ship Work that Matters***——核心在于找到工作的正确**形状（Shape）**，并在恰当的**保真度（Fidelity）**上推进讨论。

| 保真度层级 | 形式 | 核心作用 | 承诺成本 & 确定性 |
| :---: | :--- | :--- | :--- |
| **5（最高）** | **`Working Code`** | 真正上线运行的生产级代码 | 投入最高、最慢，但终局形态 100% 明确 |
| **4** | **`Prototyping`** *(口播补充)* | **"Half-working code"**（半可运行原型代码） | **Agent 时代成本暴跌的甜点区**——极低代价暴露真实交互与技术坑 |
| **3** | **`Wireframes`** | 线框图：元素在页面上的排布与多页跳转关系 | 适合对齐页面结构与导航心智 |
| **2** | **`Breadboards`** | 面包板图：仅用**方框与箭头**画出动作流，刻意去掉视觉排版 | 防止过早陷入像素级 UI 细节争论 |
| **1（最低）** | **`Discussion`** | 对话、Grilling、打磨领域语言 | **0 token 投入写代码**，调头最廉价，但对复杂交互盲区大 |

- **Agent 改写曲线的关键结论**：在人工时代，写原型很贵，所以团队被迫在低保真区（纯讨论 / 画图）苦熬很久；**但 Coding Agent 让原型变得极便宜**，我们理应在保留低保真讨论（定义语言与边界）的同时，**一旦遇到“光说不练想不明白”的问题，果断跃升到高保真（Prototype）来以战代练**。

### 4. 破局者登场：`/wayfinder`（`03:57–04:35`）
总结待解决的两大核心问题——① 彻底消灭糟糕的手工多会话上下文管理；② 随时随地动态工作在**最恰当的保真度**——Matt 正式亮出模块 2 的主角：

> **`/wayfinder`** — *"A planning skill that lets you plan work of any size, at the right fidelity."*

- **什么时候最该掏出 `/wayfinder`？**
  - 充满 **unknown unknowns（未知的未知）** 的难题；
  - 有大量技术或产品假设需要**逐一验证**（例如完全不知道某个新机制怎么集成进现有系统）；
  - 单会话装不下的超大规模需求（*"If you don't know how you're going to get there, you can use Wayfinder to find your way."*）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 单会话 vs 跨会话规划选型矩阵（结合本课与 `mattpocock/skills` 官方文档）

| 场景特征 | 推荐工具 | 原因 |
| :--- | :--- | :--- |
| 单次会话（`<150k` tokens）就能聊透的清晰需求 | `/grill-with-docs`（无代码库用 `/grill-me`） | 成本更低、节奏更快，切忌杀鸡用牛刀 |
| 充满 unknown unknowns、跨多会话才能摸清的大需求或绿地/大型棕地改造 | **`/wayfinder`** | 按 Ticket 拆分单会话边界，动态调度 Grilling / Prototype / Research / Task |
| 原本跑 `/grill-with-docs`，聊着聊着发现快撞 `150k` 装不下了 | **`hand off to /wayfinder`**（借助 `/handoff` Skill 桥接） | 无痛把膨胀中的单会话转成多会话地图，不必硬扛进 Dumb Zone |
| 决策已经全部拍板，不再有未知数 | 直接跳去 `/to-spec` | 无需走 Wayfinder 兜圈子 |

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版 `docs/engineering/wayfinder.md`：
- **最常被问的边界问题被一语道破**：`/grill-with-docs` 与 `/wayfinder` 的分界线是**「会话数（Session count）」，而不是「项目大小（Project size）」**——哪怕在一个百万行大仓库里改一个单会话能聊透的功能，依然用 `/grill-with-docs`；反之，一个小仓库里如果涉及大量未知集成验证，就该用 `/wayfinder`。
- **官方神总结呼应本课保真度经济学**：`docs/engineering/wayfinder.md` 里有一句直击灵魂的话——**`Wayfinder is "prototypemaxxing", not "planmaxxing".`** 彻底点破 Wayfinder 的精髓绝不是写 50 页瀑布计划，而是利用便宜的原型不断拉高局部保真度、把未知数提前消灭在编码之前。
- **直接回答本课提到的 200k 学员痛点**：最新文档补充了 `/handoff` 逃生舱——当一个普通 Grilling 会话意外膨胀失控时，无需手工复制粘贴，直接说 `hand off to /wayfinder` 即可平滑升级为地图规划。
- **不限于绿地项目**：官方文档特别澄清，`/wayfinder` 在**遗留代码库或半成品项目**中甚至比绿地更有威力——因为此时最大的迷雾往往不是“我们要做什么”，而是“代码里现在到底发生了什么”。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Dumb Zone（愚蠢区）** | 单次会话上下文膨胀超过经验阈值（课程图示为 `150k` tokens）后，模型推理精度、遵循约束能力显著退化的区域。 | 仅看官方标称上下文上限（如 1M 窗口 ≠ 1M 高智商区） |
| **Fidelity Spectrum（保真度光谱）** | 借鉴 *Shape Up* 的 5 级规划投入阶梯：`Discussion` → `Breadboards` → `Wireframes` → `Prototyping` → `Working Code`，用于在低承诺与高确定性间动态选点。 | 只画原型图或全靠纯文字聊 |
| **Breadboards（面包板图）** | *Shape Up* 中的低保真交互草图：仅用方框与箭头刻画功能节点与操作流向，刻意剥离视觉布局，避免过早陷入 UI 细节。 | `Wireframes`, `Mockups` |
| **Unknown Unknowns（未知的未知）** | 规划启动前连“该问什么问题”都看不清的深层不确定性，需要靠原型探索或外部调研逐步揭开迷雾。 | 已知的待办清单（Backlog） |
| **Prototypemaxxing** | 官方文档对 `/wayfinder` 哲学的精辟概括：借 Agent 让原型极廉价的红利，积极用半可运行原型验证高风险假设，而非堆砌纸面瀑布文档（`planmaxxing`）。 | `Planmaxxing`（过度纸上规划） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **给规划会话设一条硬红线：`150k` tokens**：不要迷信模型标称的 200k/1M 上下文窗口，规划密集型对话一旦临近 `150k` 就要警惕退化，绝不要指望靠 `/compact` 压缩掉宝贵的决策细节来硬撑。
2. **瓶颈在哪里，杠杆就在哪里**：既然 Agent 让“执行”变便宜了，工程师最值钱的时间应该投入在**把大问题高质量地规划清楚**，从而稳定喂饱并发执行链路。
3. **动态调节保真度，别用嘴硬聊该写原型验证的问题**：定义术语和业务规则留在 `Discussion`（0 token 写代码）；一旦讨论卡在“交互顺不顺手”“某 API 到底能不能跑通”，立刻升档到 `Prototyping`。

### 可直接复用的操作清单
- [ ] **开工前 10 秒路由自检**：问自己“这个需求一次干净会话（`<150k` tokens）能把所有关键决策聊透吗？”
  - 能 → 直接 `/grill-with-docs`；
  - 不能 / 充满 unknown unknowns → 上 `/wayfinder`。
- [ ] **会话中途膨胀止损**：如果原本以为很小的需求在 `/grill-with-docs` 里越聊越深、上下文逼近 `100k–150k` 且仍看不到底，果断停止硬撑，触发 `hand off to /wayfinder` 切入多会话规划。
- [ ] **遇到“抽象讨论打转”时主动升保真**：在任何规划环节，如果同一交互细节来回讨论超过 3 轮仍觉得模糊，停下纯文字讨论，用 `Breadboard`（纯节点+流向）或粗糙 `Prototype` 验证后再定案。

---

## 🔍 批判性思考 & 时效性提醒

- **关于 `150k` Dumb Zone 阈值的时效性视角**：
  随着新一代前沿模型（如 1M 上下文窗口模型）长上下文检索与推理能力持续改善，绝对的“智力悬崖”可能从早期的 `100k–150k` 逐步右移。**但单会话规划失效的本质并不会随窗口变大而消失**：一方面，超长规划对话里的**早期被推翻假设**与**最新定案**共存于同一上下文，仍会严重干扰注意力（Context Rot / 噪声稀释）；另一方面，**人类自己的认知带宽**在 50 轮对话后早就崩溃了，且你无法并行推进多个子方向的探索与调研。因此，把大规划拆成多个小而干净的决策单元（下一课 `/wayfinder`）是跨越模型代际的长期结构性解法。
- **警惕“为了用 Wayfinder 而用 Wayfinder”**：
  正如官方文档反复警告的，`/wayfinder` 是整套 Skill 里**最重的工作流**。90% 的日常迭代功能其实根本用不到它；只有在单会话确实兜不住、且充满未知数时才启动它，否则就会滑向自己最讨厌的官僚流程。

---

## 🔗 延伸参考

- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 延伸原著：[Ryan Singer — *Shape Up: Stop Running in Circles and Ship Work that Matters*（Basecamp 免费在线版）](https://basecamp.com/shapeup)
- 上一课：[018 - Q&A: Domain Language（领域语言答疑）](./018-qa-domain-language-领域语言答疑.md)
- 下一课：[020 - Charting The Way（用 Wayfinder 绘制路线图）](./020-charting-the-way-用Wayfinder绘制路线图.md)
