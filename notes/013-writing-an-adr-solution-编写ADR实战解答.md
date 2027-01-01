# 013 - Writing an ADR Solution（编写 ADR 实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `013 Writing an ADR Solution.mp4` |
| **视频时长** | `12:55` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/grill-with-docs`（内部组合调用 `grilling` + `domain-modeling`）、`ADR-FORMAT.md`、`GLOSSARY.md` |
| **前置 / 关联课次** | 下一课：[014 Pruning the Glossary](./014-pruning-the-glossary-精简术语表.md) ｜ [015 Pruning the Glossary Solution](./015-pruning-the-glossary-solution-精简术语表实战解答.md) |
| **一句话结论（TL;DR）** | 一场教科书级的 `/grill-with-docs` 端到端实战：展示如何用「感到困惑 → 触发 Scenario Testing」逼出隐藏代码 Bug 与清晰领域词、用工程师品味否决 AI 乱造废词，以及在 AI 过于保守不写 ADR 时反向校准，最终产出 4 份仅 3–10 行却刀刀见血的微缩 ADR。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节**含金量极高、体感不可完全被文字替代的 Live Demo**。如果你只看 `domain-modeling` 的文档规则，很容易把它当成“写文档的繁文缛节”；但看完这 13 分钟的真实人机拉扯，你会直观感受到这套工作流的四大杀招：
  1. **Grill 过程直接扫出生产级 Bug**：还没写一行代码，Agent 通过对照 `GLOSSARY.md` 与源码，直接揪出“前端拦了 50% 退款但后端 `courses.$slug.refund.ts` 没校验（可 `curl` 绕过）”、“按最新购买记录退款导致退错 Team Licence”以及代码里 `coupon` / `seat` / `team licence` 三词混用。
  2. **“沟通发涩（Crunchy）”的黄金触发器**：当 Q1 读起来别扭时，Matt 立刻叫停常规问答，发起 **Scenario Testing（具名角色场景测试）**，直接把模糊概念压成清晰的数据层级。
  3. **对 AI 的“双向校准”**：前半段 AI 乱造 `Void Seat` 和 `Access` 两个废词，Matt 毫不手软当场砍掉；后半段 AI 太听话、认为“没有决策值得写 ADR”，Matt 又反手把它拉回来重审三门槛。
  4. **打破对 ADR 的刻板印象**：真正的 ADR 不是 3 页纸的架构官僚模板，而是 **3 行到 10 行就能写完** 的高密度上下文锚点。
- 如果时间很紧，可以跳过 `02:40–04:20`（常规 Q2–Q8 快速点同意），直接按下方时间戳跳看核心 7 分钟。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `01:10–02:40` | `/grill-with-docs` 首轮读代码反查出 4 个冲突与安全漏洞 + `Admin` 歧义拆解白板 | 看 Agent 如何交叉核对代码与术语表，顺手抓出 `curl` 绕过漏洞与 `Platform Admin` vs `Team Admin` 命名博弈 |
| `04:54–06:18` | Q1 沟通发涩 → 主动打断要求 **Scenario Testing** → 挖出 4 个隐藏代码/命名 Bug | **全片最核心技巧**：把“自己读 AI 回复觉得别扭”当成领域语言缺失的信号 |
| `06:48–08:37` | 具名场景 S1–S6（Priya / Liam / Ben）+ 4 步递进手绘实体层级图 | 直观理解 `Refund Request → Purchase → Individual Purchase / Team Licence → Claimed / Unclaimed Seat` 的推演 |
| `08:44–10:15` | 审查膨胀的 `GLOSSARY.md` 并当场否决 `Void Seat` 和 `Access` | 体会工程师品味（Taste）：不承重、读着难受的词直接毙掉 |
| `10:15–12:05` | 反驳 AI “不需要 ADR” 的保守判断 → 审阅最终产出的 4 份极简 ADR（`0001`–`0004`） | 看懂 ADR 三门槛在真实金融/退款场景下的取舍边界，以及哪些细节故意不进 ADR |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 13 分钟视频的全部核心信息量。

- **背景与要解决的问题**：在 Cadence 课程平台里新增「管理员审批 `Open Refund Request`」后台页面，且必须敲定何时回收课程访问权、是否删进度、团队购票退款怎么处理，并把关键决策沉淀为 `GLOSSARY.md` 与 `docs/adr/`。
- **核心观点与判断法则**：
  1. **用 `GLOSSARY.md` + 代码交叉核对，在写代码前先抓 Bug**：Claude 仅靠读代码和术语表，当场挖出 4 个隐蔽坑——服务端 `courses.$slug.refund.ts` 漏了 50% 进度校验（可 `curl` 绕过）、`Admin` 一词在 `UserRole.Admin` 与 `TeamMemberRole.Admin` 上冲突、代码里把同一概念混叫 `coupon`/`seat`/`team licence`、以及退款默认挂在“最新一笔购买”导致先自购后团购的人会退错单。
  2. **泛化名词双边限定**：遇到 `Admin` 歧义，不要保留裸词 `Admin` 配 `Team Admin`，而要双边加前缀变成 `Platform Admin` 与 `Team Admin`，并在 `_Avoid_` 里显式封杀裸词 `Admin` 和 `the team`。
  3. **“沟通发涩 = 立即触发 Scenario Testing”**：当 Agent 提问读着绕口（如 Q1 团购退款时有人领 Seat），别硬答，直接叫停让 Agent 用具名角色（Priya / Liam / Ben）跑 6 个边界场景（S1–S6），自然逼出清晰实体层级：`Purchase` → `Individual Purchase` / `Team Licence` → `Seat`（`Claimed` / `Unclaimed`）。
  4. **人对 AI 要双向校准**：AI 一口气往 Glossary 塞了 `Void Seat`（拗口不承重）和 `Access`（过于显而易见），Matt 凭品味当场砍掉；随后 AI 又过于保守宣称“零个决策配写 ADR”，Matt 反向提醒“涉及真金白银和密集约束”，逼出二次过筛。
  5. **ADR 极简三门槛（3–10 行足够）**：只有同时满足「难逆转 + 无上下文会困惑 + 真实权衡」才进 `docs/adr/`（如保留退款后进度行、审批瞬间收回权限、Team Licence 全额退且 Open 期冻结未领 Seat、访问权不绑定单笔购买）；易改的权限开关/提示文案/UI 字段全部留在 PRD。
- **关键实战回放**：`/clear` + `/grill-with-docs`（明确划出 Out of Scope）→ 首轮反查代码抓漏洞并确立 `Platform Admin`/`Team Admin` → 第二轮 Q1 发涩喊停切入 S1–S6 场景测试并画 4 层实体图 → 砍掉 AI 乱造的 `Void Seat`/`Access` → 推翻 AI“不写 ADR”结论，二次筛选落盘 4 份极简 ADR（`0001`–`0004`）。
- **最容易漏掉的隐形细节**：`0001` ADR 末尾点睛一句 *"Rows for a learner with no place on the course are expected, not orphans to clean up"*——ADR 最大的实战价值，是防止半年后失忆的新 Agent 把刻意留存的数据当“脏数据/孤儿记录”写脚本清掉。

---

## 🧠 核心脉络与深度拆解

### 1. 带着 `GLOSSARY.md` 发起 `/grill-with-docs`（`00:00–02:40`）
- **起手式**：Matt 先 `/clear` 清空上下文，在 Claude Code（Opus 5.5）里输入 `/grill-with-docs` 并刻意复用已有 `GLOSSARY.md` 的术语描述需求（做一个给管理员审批 `Open Refund Request` 的后台界面），同时明确划定 **Out of Scope**（退款批准后的打款流转暂不管），但锁定必须决定的边界：**何时收回课程访问权、是否保留学习进度**。
- **底层机制**：`/grill-with-docs` 本质上只是依次加载两个 model-invoked skill：`grilling` + `domain-modeling`。
- **交叉核对代码（Cross-referencing）的威力**（`01:12–02:15`）：Agent 读完 `GLOSSARY.md` 和退款相关代码后，在提 Q1 之前先抛出 4 条硬核发现：
  1. 课程访问权挂在 `Enrollment` 而非 `Purchase` 上，且购买逻辑会阻止已 enroll 的学员再次购买；若批准退款不删 enrollment，学员既白嫖课程又永远无法复购。
  2. 学习进度（`lesson progress`、`watch history`、`quiz attempts`）按 `(learner, lesson)` 独立存储，不在 `Enrollment` 上——因此「收回访问权」和「删除进度」是两个正交决策。
  3. **术语碰撞**：Schema 里同时存在 `UserRole.Admin`（平台管理员）和 `TeamMemberRole.Admin`（团队管理员）；同时旧 `GLOSSARY.md` 写了 `"the team approves or declines"`，但 `"team"` 在应用别处指代的是 `Team Licence`！
  4. **顺手抓出安全漏洞**：前端课程页在进度超过 50% 后隐藏了退款按钮，但服务端 `courses.$slug.refund.ts` 的 action **根本没做 50% 校验**，学员可直接 `curl` POST 绕过。
- **修饰泛化名词（Qualifying Generic Nouns）**（`02:20–02:40`）：面对 `Admin / Team Admin` vs `Platform Admin / Team Admin`，Matt 选择把两者都加上限定词（`Platform Admin` 与 `Team Admin`），并在 `_Avoid_` 里显式封杀裸词 `Admin (on its own)`、`the team`、`Staff`。

### 2. 第一轮快速收敛 + 术语自动传播效应（`02:40–04:40`）
- Matt 快速拍板 Q1–Q8 的产品决策（包含 Decline、审批通过时立即回收访问权、保留学习进度、允许退款后重新购买、后台展示实时进度与 50% 违规标记、把 50% 服务端校验拆成独立小 Issue）。
- **关键观察（`04:21–04:40`）**：Claude Code 不仅在 `GLOSSARY.md` 新增了 `### People`（`Platform Admin`、`Team Admin`），还**自动把整个文档里原本模糊的 `the team` 全部替换成了精确的 `Platform Admin`**。好的领域词一落地，整份文档的清晰度立刻联动提升。

### 3. 核心元技巧：用「沟通发涩」触发 Scenario Testing（`04:40–08:37`）
- 第二轮问答里，Q1 抛出一个复杂案例：Team Admin 买了 10 个 seats，没人领，申请退款，第 3 天 Open 期间突然有人领了一个 seat；Agent 建议“Approval voids every unclaimed seat code”。
- Matt 立刻察觉不对劲——读起来很绕（*"really woolly"* / *"agent-human communication is getting a little bit crunchy here"*）：到底什么是 `seat`？`team licence purchase` 和普通 `purchase` 有啥区别？为什么突然冒出 `voids`？
- **实战心法**：**不要硬着头皮回答让你觉得别扭的问题！** 困惑本身就是信号，说明 `GLOSSARY.md` 存在概念缺口。Matt 直接忽略 Q2–Q8，只针对 Q1 喊停：要求做 **Scenario Testing**。
- **代码再查又炸出 4 个雷（`05:49–06:18`）**：
  1. **一物三名**：代码库叫 `"coupon"`，退款代码叫 `"seat"`，Matt 口头叫 `"team licence"`。
  2. **权限不对称**：买 Team Licence 的 Team Admin 自己并没有课程访问权，所以“批准后剥夺买方访问权”在这里不成立。
  3. **Enrollment 未关联 Purchase**：数据库里 `Enrollment` 只记录 `(learner, course)`，不知道访问权来自个人购买还是团队 Seat。
  4. **错退 Bug**：现有退款逻辑永远挂在用户对该课程的**最新一笔购买记录**上——若用户先自购又替团队买了 5 个 Seat，从课程页点退款竟然会退掉 Team Licence！
- **6 个具名场景（S1–S6）一口气理清领域模型（`06:19–08:37`）**：
  - **S1（Priya 买 10 个 Seat vs Liam 自购）**：分化出父类 `Purchase` 下的两个子类——`Individual Purchase`（自购得访问权）和 `Team Licence`（替他人买得 `Seats`），同时用 `Seat` 统一替代误导性的 `Coupon`（Coupon 暗示打折）。
  - **S2（Priya 无 Seat 被领时获批退款）**：确立“审批通过终结该 Purchase 所授予的一切”。
  - **S3（Open 期间同事 Ben 来领 Seat）**：确立 **Open 期间冻结未领 Seat**（若被拒则恢复可用），同时守住“退款永远全额，且存在已领 Seat 的 Team Licence 不可退”两条铁律——由此自然催生 `Claimed Seat` 与 `Unclaimed Seat` 两个承重术语。
  - **S4（Liam 先自购又买 5 个团队 Seat）**：确立 `Refund Request` 必须绑定到**具体的某笔 `Purchase`**（个人购在课程页退，Team Licence 在团队页退），彻底修复“默认取最新购买”的 Bug。
  - **S5（Ben 领了 Priya 的 Seat 后想退款）**：不能。只有 `Purchase` 的买方能提 `Refund Request`。
  - **S6（Liam 退完自购后，一周后 Priya 给了他一个 Seat）**：领了之后恢复访问权**并接续历史学习进度**；且若 Liam 同时拥有自购和团队 Seat，退自购时只移除自购权限，不能误杀他的团队 Seat。

### 4. 守住人的“品味”：当场剪掉 AI 乱造的废词（`08:39–10:15`）
- Claude Code 在 S1–S6 后往 `GLOSSARY.md` 一口气塞了一大堆词。Matt 敏锐提醒：**AI 往 Glossary 塞东西时必须仔细审查**。
- 他立刻挑出两个刺眼的词当场砍掉：
  - **`Void Seat`**：既拗口（*"horrible collection of words"*），又不承重——直接用平实英文说“an Unclaimed Seat that can never be claimed”就行，没必要硬造专有名词。
  - **`Access`**：语义过于宽泛显而易见，没必要专门铸造成领域术语。
- **体验检验（`09:30–10:05`）**：回头看下一轮 Q1–Q8（如 *"Where does a Team Admin raise a Refund Request on a Team Licence?"*、*"What if two Platform Admins decide the same request at once?"*），Matt 感叹读起来行云流水——**当你觉得和 Agent 沟通突然变轻松了，就是领域语言在发挥杠杆效应**。

### 5. 反向校准 ADR 三门槛 & 审阅 4 份极简 ADR（`10:15–12:55`）
- **AI 过度保守的时刻（`10:15–10:35`）**：达成共识后，Claude Code 主动说明：“我没建议写 ADR，因为这些决策没有同时满足『难逆转 + 真实权衡』。”
- **Matt 的工程直觉纠偏**：这里涉及**真金白银（退款）**和密集的底层约束（数据不删、冻结策略、访问权解耦），将来新工程师或新 Agent 看到代码一定会满头问号（为什么退款了数据库里还留着进度行？为什么不让部分退未领 Seat？）。于是 Matt 明确要求：“再重过一遍 ADR 候选，我不想丢失这些高密度决策。”
- **重审结果（`10:40–12:00`）**：Claude Code 逐项拿 **三门槛（Hard to reverse + Surprising without context + Real trade-off）** 过筛：
  - **4 项通过** → 写入 `docs/adr/0001`–`0004`；
  - **4 项被明确淘汰（留在 PRD 即可）**：
    1. 仅 Platform Admin 可审批（改权限很廉价 → 不满足难逆转）；
    2. 资格规则只是提示标记而非硬拦截（易改 → 不满足难逆转）；
    3. 决策不可撤销（以后想加撤销并不破坏既有数据 → 不满足难逆转）；
    4. 拒绝需填备注、发邮件通知、Settings 展示已决定请求（纯产品交互细节 → 属于 PRD 而非 ADR）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中三段极具复用价值的 Steering Prompts

**① 沟通发涩时立刻切入场景测试（`05:33`）：**
```text
For question one, that all feels a little bit gnarly, and it feels like there are gaps in the glossary that are making communication confusing. Can we do some scenario testing?
```

**② 凭品味当场毙掉 AI 过度铸造的术语（`09:15`）：**
```text
I don't like that you've added the word access, and I also don't think we need a term for void seat. And void seat is a horrible collection of words anyway. I agree with all of your recommendations above.
```

**③ 当 AI 对 ADR 过于保守时要求二次过筛（`10:35`）：**
```text
I think I'd like you to take a second pass at the ADRs for what we could potentially pull out of this because it does feel like there's a lot of dense decision making that's been done, and I don't want to lose any of it going forward.
```

### 2. 课中产出的 4 份真实极简 ADR（完整原文还原）

注意看它们的体量——**核心正文全部只有 3–4 行**，只在必要时才附带 `Considered Options` 或 `Consequences`：

**`docs/adr/0001-approving-a-refund-request-keeps-progress.md`**（仅 1 段，无可选章节！）
```markdown
# Approving a Refund Request keeps the learner's progress

When a Platform Admin approves a Refund Request on an Individual Purchase, the buyer loses their place on the course but keeps their lesson progress, watch history, quiz attempts, comments and rating. Deleting it can't be undone, the watch history is the evidence the approval was decided on, and a learner who buys again or claims a Seat later should pick up where they left off. Rows for a learner with no place on the course are expected, not orphans to clean up.
```
> 亮点在最后一句：**"Rows for a learner with no place on the course are expected, not orphans to clean up."** — 这句话能救命，直接防止未来某个 Agent 或工程师把“无权限学员的进度行”当成脏数据写脚本清库！

**`docs/adr/0002-a-place-on-a-course-ends-at-approval.md`**（附 `Considered Options`）
```markdown
# A place on a course ends when the Refund Request is approved

The buyer keeps the course while their Refund Request is Open and loses it the moment a Platform Admin approves it, not when the Refund is issued.

## Considered Options

- **When the request is raised**: rejected, because a buyer whose request is declined would have been locked out for nothing.
- **When the Refund is issued**: rejected, because a Failed Refund would leave the buyer holding both the course and an approved Refund Request, and it would tie the course to money movement that is handled separately.
```

**`docs/adr/0003-team-licence-refunds-are-all-or-nothing.md`**（附 `Considered Options`）
```markdown
# Team Licence refunds are all-or-nothing, and Seats freeze while one is Open

A Refund is always the full amount paid, so a Team Licence with any Claimed Seat can't be refunded and there are no partial refunds for its Unclaimed Seats. To stop a Seat being claimed between the request and the decision, a Team Licence's Unclaimed Seats can't be claimed while it has an Open Refund Request. If the request is declined they work again. If it's approved they can never be claimed.

## Considered Options

- **Let Seats be claimed while Open, and only allow Decline afterwards**: rejected, because the Team Admin's request would be quietly defeated by a colleague.
- **Refund part of the money for the Unclaimed Seats**: rejected, because it breaks "a Refund is always the full amount" and needs a per-Seat price.
```

**`docs/adr/0004-a-place-on-a-course-is-not-tied-to-a-purchase.md`**（附 `Consequences`）
```markdown
# A learner's place on a course is not tied to the Purchase that granted it

A learner has one place per course, whether it came from an Individual Purchase or a Claimed Seat, and the place doesn't record which. A Refund Request, by contrast, belongs to one specific Purchase. So approving a refund on an Individual Purchase must check whether the learner also holds a Claimed Seat for that course, and leave their place alone if they do.

## Consequences

The code used to attach a Refund Request to the buyer's newest Purchase of the course. A learner who bought for themselves and then bought a Team Licence would have refunded the wrong one. The buyer now chooses the Purchase: Individual Purchases from the course page, Team Licences from the team page.
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库最新的 `skills/engineering/domain-modeling/SKILL.md` 与 `ADR-FORMAT.md`：
- **极简模板高度一致**：最新 `ADR-FORMAT.md` 依然主张**单段 1–3 句话即可**，`Considered Options` 和 `Consequences` 属于严格可选章节（这正是 `0001` 没有任何二级标题、`0002/0003` 只带 `Considered Options`、`0004` 只带 `Consequences` 的出处）。
- **过时 ADR 的生命周期规则（课中未展开，官方源码有明确约定）**：最新 `ADR-FORMAT.md` 补充了 **When a decision changes**——代码本身是 *what* 的真相来源，ADR 只补充 *why*；当决定变更时，**不要把旧 ADR 标成 `Deprecated` 留在目录里污染上下文**，而是写新 ADR（把旧方案放进 `Considered Options`），然后**直接 `git rm` 删掉旧 ADR**（Git 历史会保留它）。
- **已知局限（官方已建 Issue）**：`domain-modeling` 目前**不会自动搜索 Issue Tracker**（[issue #717](https://github.com/mattpocock/skills/issues/717)），且 Glossary 与 ADR 规则耦合在同一个 Skill 里，如果团队已有现成的 ADR 模板/目录规范，目前需要靠 `docs/agents/domain.md` 覆盖或本地改写 Skill（[issue #557](https://github.com/mattpocock/skills/issues/557)）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **ADR (Architecture Decision Record)** | 轻量级架构/领域决策记录，仅记录同时满足「难逆转 + 无上下文会令人困惑 + 存在真实权衡」的决策及其 *Why*，通常 1–3 句话即可。 | `Spec`, `Session Diary`, `Meeting Notes` |
| **Scenario Testing（场景测试）** | 在 Grilling 过程中当沟通发涩时，引入具体具名角色与边界情节（如 Priya / Liam / Ben）压测领域规则，倒逼隐藏概念和代码 Bug 浮出水面的技巧。 | 泛泛的抽象讨论 |
| **Qualifying Generic Nouns（泛化名词限定）** | 当同一上下文中某个通用名词（如 `Admin`）指代两种不同实体时，给所有分支加上归属前缀（`Platform Admin` vs `Team Admin`），消灭裸词歧义。 | 裸用 `Admin`, `User`, `Status` |
| **Purchase / Individual Purchase / Team Licence** | 课程示例中的购买分层模型：`Purchase`（单次付款）拆分为自购得课程资格的 `Individual Purchase` 与替他人购得席位的 `Team Licence`。 | `Order`, `Transaction`, `Team purchase`, `Bulk purchase` |
| **Seat / Unclaimed Seat / Claimed Seat** | `Team Licence` 上的单个学习名额；区分未认领（Open 期间冻结）与已认领（归属学员，导致整笔 Team Licence 不可退）。 | `Coupon`, `Code`, `Voucher`, `Void Seat`（被否决） |
| **Platform Admin / Team Admin** | 区分运营平台、唯一有权审批 `Refund Request` 的内部人员，与购买并管理 `Team Licence` 但无退款审批权的客户管理员。 | `Admin (on its own)`, `the team`, `Staff` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **你的“困惑感”就是最好的领域建模传感器**：只要读到 AI 生成的需求提问/方案觉得绕口、别扭，立刻喊停发起 **Scenario Testing**，90% 的时候背后藏着缺失的术语或既有代码 Bug。
2. **ADR 的核心价值是防止未来的人/Agent “好心办坏事”**：例如 `0001` 的“保留孤儿进度行”、`0004` 的“退自购前必须检查是否另有 Team Seat”——没有这些 3 行 ADR，半年后的 Agent 极易把刻意设计当 Bug “修复”掉。
3. **人对 Agent 的控制是双向的**：既要敢于用个人品味否决 AI 过度造词（砍掉 `Void Seat` / `Access`），也要敢于推翻 AI 过于死板的“不写 ADR”结论。
4. **严格区分「进 ADR」和「进 PRD」**：易改的权限开关、UI 展示字段、通知文案全部留在 PRD/代码里，绝不让 ADR 目录沦为“会话日记本”。

### 可直接复用的操作清单
- [ ] 在下次跑 `/grill-with-docs`（或任何需求澄清对话）前，先明确划清 **Out of Scope**，防止发散。
- [ ] 一旦对话里出现“同一个词在不同表/模块里意思打架”（如 `Admin`、`Account`、`Status`），立即要求 Agent 按 `GLOSSARY-FORMAT.md` 加上前缀限定词并在 `_Avoid_` 禁用裸词。
- [ ] 只要某条问题读起来超过 2 遍还觉得发涩，直接回复：
  ```text
  这部分读起来很绕，感觉术语表里有概念缺口。先暂停其他问题，针对这一点构造 4–6 个具体角色和边界场景做 Scenario Testing，并对照现有代码检查有没有冲突。
  ```
- [ ] 审查 Agent 自动新增的每个 Glossary 词条：问自己一句“删掉它换成大白话，会不会变啰嗦或出歧义？”不会就当场删掉。
- [ ] 讨论结束时，用**三门槛**审一遍核心决策（难逆转？无上下文会困惑？有真实权衡？），要求 Agent 产出 **3–10 行的微缩 ADR**，并写清不进 ADR 的决策被排除的原因。

---

## 🔍 批判性思考 & 时效性提醒

- **ADR 三门槛在实战中容易被 LLM 误判的“两极摇摆”**：
  本课恰好暴露了前沿模型在执行“Offer ADRs sparingly”指令时的典型毛病——**默认太保守（一个不写），被用户一催又容易反手写过头**（Matt 刚说完 second pass，AI 一口气连写了 4 个）。实操中更好的做法是：让 Agent **先列出候选清单 + 逐条说明三条门槛的命中情况，等你挑选后再落盘写文件**，避免来回删改。
- **业务规则型 ADR vs 传统架构型 ADR**：
  传统软件工程里 ADR 多记录技术选型（如选 Postgres 还是 MongoDB），而 Matt 在本课示范的 4 个 ADR 其实偏**“高成本领域不变量（Domain Invariants）”**（退款不删进度、全额退不可部分退等）。对于高频用 Coding Agent 维护业务代码的团队，这种**把反直觉业务不变量写成微型 ADR** 的做法收益极大——因为 Agent 每次开新会话都失忆，而这类隐性约束恰恰是最容易被 Agent 重构破坏的。
- **何时该跳过这套完整流程？**
  整场 Grilling + 场景测试 + ADR 跑了近 13 分钟、消耗 62k token 还没开始写业务代码。对于**明确的小改动、纯 UI 调整、或 100% 易回滚的实验功能**，完全没必要动用 `/grill-with-docs` 和 ADR；这套重武器应留给**涉及资金、权限、状态机、多实体交叉或跨多会话的大需求**。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/grill-with-docs/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md)
- [mattpocock/skills — `skills/engineering/domain-modeling/ADR-FORMAT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/ADR-FORMAT.md)
- [mattpocock/skills — `docs/engineering/domain-modeling.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/domain-modeling.md)
- 下一课：[014 - Pruning the Glossary（精简膨胀的术语表）](./014-pruning-the-glossary-精简术语表.md)
