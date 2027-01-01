# 018 - Q&A: Domain Language（领域语言答疑）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `018 Q&A _ Domain Language.mp4` |
| **视频时长** | `07:15` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `domain-modeling`、`/grill-with-docs`、`GLOSSARY.md`、`GLOSSARY-MAP.md` |
| **前置 / 关联课次** | 上一课：[017 Pruning ADRs Solution](./017-pruning-adrs-solution-精简ADR实战解答.md) ｜ 下一课：[019 The Limits Of One Session](./019-the-limits-of-one-session-单次会话的上下文极限.md) ｜ 前置汇总：[013](./013-writing-an-adr-solution-编写ADR实战解答.md) · [014](./014-pruning-the-glossary-精简术语表.md) · [015](./015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **一句话结论（TL;DR）** | 模块 1 收官答疑，一次性答清 5 个高频实战疑问：命名冲突先加前缀、前缀泛滥再用 `GLOSSARY-MAP.md` 拆限界上下文；术语更新与代码改名**必须在写 Spec 之前就合入**；好词来自真实用户、不必前期写全；而把术语表完全甩给 Agent 托管是“最快把它变成垃圾场火灾的方法”。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是标准的 **口播 + 幻灯片 Q&A 总结课**，全长 `07:15`，没有 Live Coding、没有终端演示，也没有人机互动拉扯。
- 5 个问题的全部核心案例（`Quiz Question` vs `Discussion Question`、`Product` vs `Finance` 对 `Refund`/`Chargeback` 的语义分叉、`GLOSSARY-MAP.md` 目录树、5 步研发闭环图、Eric Evans 与 Vaughn Vernon 书单）均可 **100% 无损转化为文字与结构化表格**。
- **直接跳过原视频**，花 90 秒读完下方精华总结与 5 问拆解，即可顺利结束模块 1，进入模块 2（跨会话规划与 `/wayfinder`）。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:17–03:26` | Q1：一份术语表够吗？前缀限定 → Bounded Contexts → `GLOSSARY-MAP.md` | 全部表格、目录树与判断法则已完整还原在下方 |
| `03:26–04:21` | Q2：什么时候合并术语表更新与相关代码改名？ | 结论极其明确（在 `to-spec` 之前合并），看图文更直观 |
| `04:21–07:15` | Q3–Q5（怎么挑词 / 要不要先写 / 能否让 Agent 全权托管）+ DDD 延伸书单 | 纯观点问答，文字版信息密度更高 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这 5 组问答，已 100% 拿走整节答疑课的全部核心洞察。

- **背景与要解决的问题**：学完 `013`–`017` 的 ADR 与术语表修剪后，工程师在真实项目落地时最常遇到 5 个边界问题：大项目多域怎么拆？改完术语什么时候合 PR？去哪找好词？要不要前期一口气写完？能不能全丢给 Agent 管？
- **核心观点与 5 大判断法则**：
  1. **Q1 一份 Glossary 够吗？→ 两级防线：先加前缀，再拆 `GLOSSARY-MAP.md`**：
     - 第一道防线：**Always prefix the entity**。比如 Cadence 里 `Question` 同时出现在测验和讨论区，就强制叫 **`Quiz Question`** 与 **`Discussion Question`**，绝不裸用 `Question`（同 `Platform Admin` vs `Team Admin`）。
     - 第二道防线：**Bounded Contexts（限界上下文）**。当前缀多到别扭、且同一词在两个团队确有不同合法含义时（如 `Product` 眼的 `Refund` = 申请+结果，且禁用 `Chargeback`；`Finance` 眼的 `Refund` = 走卡组织的退款，且 `Chargeback` = 银行拒付争议），在根目录建 `GLOSSARY-MAP.md`，各子域维护独立 `src/<context>/GLOSSARY.md` 与 `docs/adr/`，根目录 `docs/adr/` 仅放全局决策。
  2. **Q2 什么时候合入术语表更新？→ 一拍板就立刻合，务必赶在 `to-spec` 之前**：在 `grill-with-docs` → `to-spec` → `to-tickets` → `implement` → `code-review` 闭环中，术语定案与**配套的代码/文件改名**都应在生成 Spec 之前合并落地，这样后续 Spec 和 Tickets 引用的全是对齐后的干净名称与路径。
  3. **Q3 怎么挑出好词？→ "Listen to your users"**：直接从真实用户描述问题的自然语言中挖掘术语（尤其项目早期多与用户对话）。产品词汇与用户心智对齐，软件自然既好用又好改。
  4. **Q4 跑 `grill-with-docs` 前必须先有 Glossary 吗？→ 不需要，按需慢长**：完全可以从零开始、边做边沉淀（术语表永远不会“彻底写完”）。打磨术语是高脑力产品澄清工作，前期贪快硬凑只会造出垃圾词回头还得修剪——**只建当前正在做的需求真正需要的词条**。
  5. **Q5 能让 Agent 全权接管 Glossary 吗？→ 绝不行，那是“最快把它变成垃圾场火灾的方法”**：Ubiquitous Language 锚定 **`Code` + `Team` + `Product`** 三支柱，而今天的 **`Team` = 人类 + Agents**。放任 Agent 闭门造词会导致人机语言彻底分叉；**参与打磨术语表，是人类工程师对代码库健康度杠杆最高的贡献之一**。
- **最容易漏掉的隐形细节 / 书单**：Matt 推荐的两本 DDD 基石读物——**Eric Evans** 蓝皮书（*Domain-Driven Design*，本课引用 *"Multiple models are in play on any large project"*）与 **Vaughn Vernon** 红皮书（*Implementing Domain-Driven Design*）。

---

## 🧠 核心脉络与深度拆解

### 1. Q1：一份术语表够用吗？从“加前缀”到“拆限界上下文”（`00:17–03:26`）
当项目体量变大时，单份 `GLOSSARY.md` 必然会撞上**同名异义碰撞**。Matt 以 Cadence 尚未录入术语表的 `Question` / `Answer` 为例：
- **Quizzes 模块**：测验里向学员出的**题目（Question）**以及学员提交的**作答（Answer）**，在数据库里各自成表；
- **Discussions 模块**：课节下方讨论区里学员提出的**提问（Question）**以及讲师回复的**解答（Answer）**。

面对碰撞，按严重程度依次启用两道防线：
1. **第一道防线——显式实体前缀（Prefixing）**：彻底封杀裸词 `Question`，强制区分 **`Quiz Question`** 与 **`Discussion Question`**，如同 Cadence 已经在 `GLOSSARY.md` 里把 `Admin` 拆成 `Platform Admin` / `Team Admin` 并在 `_Avoid_` 禁用 `Admin (on its own)`。
2. **第二道防线——限界上下文（Bounded Contexts）**：
   - **触发信号**：当你发现自己到处都在疯狂加前缀，且隐约感到“这其实是两群人在用不同语言聊两件不同的事”时，说明撞上了 DDD 经典规律——Eric Evans 所言 ***"Multiple models are in play on any large project."***
   - **真实企业案例（同一家公司，两个团队共用一个代码库）**：

| 词汇 | Product 视角（产品域） | Finance 视角（财务域） |
| :--- | :--- | :--- |
| **`Refund`** | 一次退款申请及其处理结果（A request + its outcome） | 通过发卡通道退回的资金流（Money back through the card processor） |
| **`Chargeback`** | `_Avoid_`（产品侧不需区分） | 银行侧发起的拒付争议（A bank dispute） |

   - **核心认知**：Product 和 Finance **两边都完全正确**！不存在“谁把概念搞错了”，而是同一公司里天然并存两套通用语言。当两个团队向同一个 Git 仓库提交代码时，必须用 `GLOSSARY-MAP.md` 把上下文边界显式立起来（配合全局 `docs/adr/` + 上下文专属 `src/<context>/docs/adr/`），并全部坚持**懒创建（Create files lazily）**。

### 2. Q2：什么时候把术语更新合进代码库？（`03:26–04:21`）
Matt 画出课程核心研发闭环：
```text
grill-with-docs  ──▶  [ 在此处合入 GLOSSARY 更新 + 相关代码改名！ ]  ──▶  to-spec  ──▶  to-tickets  ──▶  implement  ──▶  code-review
```
- **核心理由**：
  1. **早合早对齐**：团队就某个新术语拍板后，立刻合入 `GLOSSARY.md`（你可以先人工微调措辞确认满意），不等到功能做完才顺带提交；
  2. **连同现有代码/文件改名一并前置**：如果你在 `grill-with-docs` 中决定把旧文件或旧符号改名（就像 `015` 里清零 `learner` / `place on a course`），**务必在运行 `to-spec` 之前先把改名做完合并**——这样后续生成的 Spec 和 Tickets 直接指向最终文件名与符号，彻底避免 Spec 与代码“指鹿为马”。

### 3. Q3：好术语从哪来？（`04:21–05:10`）
- 答案只有四个词：**"Listen to your users"**（倾听真实用户）。
- 绝大多数软件服务于真实世界里解决问题的人。最经得起考验的领域词汇，不是工程师关起门拍脑袋造出来的抽象名词，而是直接**从用户嘴里“开采（mine）”出来的自然表达**。
- 当代码词汇、UI 文案和用户脑中的概念一一对应时，会同时收获双重红利：产品对用户**极易上手**，代码对开发者与 Agent **极易维护**。在项目早期，多花时间和真实用户对话，是性价比最高的领域建模投资。

### 4. Q4：跑 `grill-with-docs` 前必须先写好术语表吗？（`05:10–06:03`）
- **完全不需要**：从零开始、在一次次功能迭代中逐步长出 `GLOSSARY.md` 是最自然的路径，而且术语表**永远处于演进边缘、没有“彻底完工”的一天**。
- **反急躁警告**：打磨术语表是非常耗费心力的工作——因为你本质上是在**实时厘清产品定义**。如果试图前期一口气把所有词条写满，极易塞入大量未经验证的低质量词条，最后还得花时间做 Pruning。**黄金节奏：慢下来，只记录当前正在构建的功能真正需要的词条**。

### 5. Q5：能不能让 Agent 全权接管 Glossary？（`06:03–06:48`）
- Matt 给出了全片最不留情面的否定：**No — 那是 *"the fastest way to turn your glossary into an absolute dumpster fire."*（最快把术语表变成彻头彻尾垃圾场火灾的方法）**。
- 背后是 Ubiquitous Language 的**三支柱模型**：
  - `</> Code`（代码）
  - `Team`（团队 = **人类 + Coding Agents**）
  - `Product`（产品）
- 术语表的全部意义在于让这三者说同一种语言。如果 Agent 脱离人类闭门自创词汇，人类看不懂或不用这套词，人机沟通的根基立刻崩塌。因此 Matt 总结：**深度参与并把关 `GLOSSARY.md`，是人类工程师为代码库长期健康度做出最高杠杆贡献的方式之一**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 多限界上下文目录结构（课中展示的 `domain-modeling/SKILL.md` 规范）

```text
/
├── GLOSSARY-MAP.md               # 根索引：声明各 Bounded Context 位置与彼此关系
├── docs/
│   └── adr/                      # 全局/跨系统级架构决策
└── src/
    ├── ordering/
    │   ├── GLOSSARY.md           # Ordering 专属通用语言
    │   └── docs/adr/             # Ordering 上下文内决策
    └── billing/
        ├── GLOSSARY.md           # Billing 专属通用语言
        └── docs/adr/             # Billing 上下文内决策
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版 `skills/engineering/domain-modeling/GLOSSARY-FORMAT.md` 与 `docs/engineering/domain-modeling.md`：
- **`GLOSSARY-MAP.md` 完整格式规范**：官方 `GLOSSARY-FORMAT.md` 给出了明确的双段模板——`## Contexts`（列出子域链接与一句话职责）+ `## Relationships`（标明上下文之间如何通过事件或共享类型交互，如 `Ordering → Fulfillment`、`Ordering ↔ Billing`）。
- **按“限界上下文”拆，绝不按“Package / 文件夹”拆**：`docs/engineering/domain-modeling.md` 特别补充了一句极容易踩坑的忠告——*"Count bounded contexts, not packages: a monorepo with twenty packages can share one language."* 真正需要拆分时，直接运行：
  ```text
  /domain-modeling split GLOSSARY.md by bounded context
  ```
- **绿地 vs 棕地（Brownfield）的节奏差异（官方重要补充！）**：本课 Q4 强调可以从零慢慢长出术语表，但这主要适用于**新建或小步迭代项目**；最新 `docs/engineering/domain-modeling.md` 明确指出，对于**已有存量代码的棕地仓库**，靠日常顺带积累实在太慢，官方推荐显式启动一次冷启动脚手架（做好回答 50+ 个深度追问的心理准备）：
  ```text
  /grill-with-docs help me scaffold my existing repo with a GLOSSARY.md
  ```
- **模型自动加载失灵的已知坑**：`docs/engineering/domain-modeling.md` 坦承，`domain-modeling` 最薄弱的环节是自动触发——当 `/grill-with-docs` 或 `/wayfinder` 要求加载它时，模型经常只加载了 `grilling` 却漏掉 `domain-modeling`。**验证标准**：如果一场 Grilling 聊完 `GLOSSARY.md` 一字未改，多半就是漏加载了，下次直接显式同时调用 `/domain-modeling`。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **`GLOSSARY-MAP.md`** | 多限界上下文仓库根目录下的导航索引文件，指向各子域独立的 `GLOSSARY.md` 并声明上下文间的集成关系。 | `CONTEXT-MAP.md`（v1.3.0 前旧名） |
| **Context-Specific ADR** | 存放在 `src/<context>/docs/adr/` 中、仅对单一限界上下文生效的局部架构决策，与根目录全局 `docs/adr/` 区分。 | 全部堆在根目录 `docs/adr/` |
| **Entity Prefixing（实体前缀限定）** | 同一上下文内名词碰撞时的第一道防线（如 `Quiz Question` vs `Discussion Question`），比拆分限界上下文更轻量。 | 裸用 `Question`, `Admin` |
| **Human-Owned Glossary（人类主导术语表）** | `GLOSSARY.md` 必须由人类与 Agent 共建、人类最终拍板；因通用语言服务于 `Code + Team (Humans + Agents) + Product` 三方对齐。 | Agent 自动无人值守维护 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **解决词汇冲突的升级路径**：先做 `Prefixing`（如 `Quiz Question` / `Discussion Question`）→ 只有当前缀泛滥且两个子域对同一词各有合法定义时，才升级到 `GLOSSARY-MAP.md` + 子域 `GLOSSARY.md` + 子域 `docs/adr/`。
2. **术语更新与代码改名永远抢在 `to-spec` 前合入**：不要把命名重构塞进新功能的大 PR 里，先独立合入干净的术语和重命名，让下游 Spec、Tickets 和实现全部站在统一地基上。
3. **术语表是“人类高杠杆工位”**：写 CRUD 代码可以放心外包给 Agent，但审定 `GLOSSARY.md` 的每个核心词绝不能外包——失守了通用语言，整个 Software Factory 就会高速生产南辕北辙的代码。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **每次 `/grill-with-docs` 结束、准备跑 `/to-spec` 之前**：先把本轮定案的 `GLOSSARY.md` 更新及配套旧符号改名单独提交合并。
- [ ] **接手存量老项目（Brownfield）冷启动术语表**：
  ```text
  /grill-with-docs /domain-modeling help me scaffold my existing repo with a GLOSSARY.md
  ```
- [ ] **确认术语表已经精简干净、且确有多上下文冲突时执行拆分**：
  ```text
  /domain-modeling split GLOSSARY.md by bounded context
  ```
- [ ] **检查 `domain-modeling` 是否真的生效**：对话中如果 Agent 从未打断你追问词义、且 `GLOSSARY.md` 全程未改动，立即手动点名 `/domain-modeling` 接管。

---

## 🔍 批判性思考 & 时效性提醒

- **“不要把 DDD 当成代码分层仪式”**：
  Matt 在本课结尾搬出 Eric Evans 蓝皮书和 Vaughn Vernon 红皮书，但在官方最新文档里他极其清醒地划清了边界——**DDD 越靠近上游命名边界（模块名、表名、状态枚举、Issue 标题、CLI 命令）ROI 越高，越往底层实现走（各种僵化的 Aggregate / Factory / ValueObject 样板仪式）收益越低**。学本模块要吸收的是“通用语言与限界上下文”，而不是把一个简单 CRUD 应用套上十层 Java 式 DDD 模板。
- **关于“先合改名再写 Spec”在多人团队中的摩擦**：
  在个人或小团队仓库，先提一个纯改名 PR 秒合并再写 Spec 极其丝滑；但在大团队高压并行分支下，全局改名 PR 容易引发他人大面积 rebase 冲突。折中策略是：**`GLOSSARY.md` 务必立刻先合入**，大面积源码重命名可在代码冻结窗口或按模块边界渐进收口，同时用 `_Avoid_` 在术语表里先把旧词钉死，防止新代码继续扩散旧名。

---

## 🔗 延伸参考

- [mattpocock/skills — `docs/engineering/domain-modeling.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/domain-modeling.md)
- [mattpocock/skills — `skills/engineering/domain-modeling/GLOSSARY-FORMAT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/GLOSSARY-FORMAT.md)
- 延伸书单：Eric Evans — *Domain-Driven Design: Tackling Complexity in the Heart of Software*；Vaughn Vernon — *Implementing Domain-Driven Design*
- 上一课：[017 - Pruning ADRs Solution（精简 ADR 实战解答）](./017-pruning-adrs-solution-精简ADR实战解答.md)
- 下一课：[019 - The Limits Of One Session（单次会话的上下文极限）](./019-the-limits-of-one-session-单次会话的上下文极限.md)
