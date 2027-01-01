# 024 - Grilling Ticket Solution（拷问决策工单实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `024 Grilling Ticket Solution.mp4` |
| **视频时长** | `04:28` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/wayfinder <issue-url>`（自动加载 `grilling` + `domain-modeling`）、`GLOSSARY.md` |
| **前置 / 关联课次** | 上一课：[023 Grilling Ticket](./023-grilling-ticket-拷问决策工单.md) ｜ 下一课：[025 Grilling Ticket 2](./025-grilling-ticket-2-拷问决策工单2.md) |
| **一句话结论（TL;DR）** | 仅花 4 分半钟、消耗 `5%` 上下文（始终稳居 **Smart Zone**），通过先查代码真相（抓出 4 处术语表与代码现状偏差）+ 15 题两轮精准拷问，敲定 Cadence v1 的 7 条通知目录、将新术语限定为 `Discussion Question`/`Discussion Reply` 防撞词，并示范了**战争迷雾（User preferences）如何自动“毕业”成新工单 `#20`** 的完整闭环。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课节奏非常干脆（`04:28`），但 15 个问题里有多达 13 个是 Matt 快速点头同意 Agent 建议（*"agree with your recommendation"*），这部分**直接看下方完整对照表比看视频高效得多**。
- 真正值得花 2 分钟按时间戳定向跳看的，是以下 3 个极具工程含金量的高能切片：
  1. **代码事实先于问答（`00:10–00:35`）**：Agent 开口提 Q1 前先扫了一遍代码与 `GLOSSARY.md`，当场揭穿 4 处现状差异（如 Refund 付款态只在文档里、代码根本没追踪；Lesson 没有草稿/发布状态；`Questions` 只是非讲师发的一级评论），直接避免了大量脱离代码的空想需求。
  2. **两次漂亮的临场覆盖（`01:23–02:07`）**：Q6 否决“一刀切关掉讲师新报名通知”改为默认关闭+可选项（直接把「用户偏好」从迷雾逼成硬需求）；Q7 凭全局直觉预判未来“测验题（Quiz question）”命名撞车，当场将 `Question/Reply` 改为 `Discussion Question` / `Discussion Reply`。
  3. **Smart Zone 收尾与「迷雾毕业」现场（`03:33–04:28`）**：整场干完上下文才 `46.2k (5.0%)`，Matt 演示了「聊完一张票 → 关单 → 迷雾自动孵化出新票 `#20` → 新增打款通知进迷雾 → 潇洒离场」的零压力工作流。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:10–00:35` | 自动加载 `grilling` + `domain-modeling` 并先抛出 4 条代码真相核对 | **值得跳看**：看 Agent 如何用代码现状纠偏 `GLOSSARY.md` 与臆想事件 |
| `00:35–01:23` | Q1–Q5 顺风快速点同意（不通知本人操作、退款审批与 Open 预警、Claimed Seat） | **可跳过**：完整决议已整理在下方表格 |
| `01:23–02:07` | **Q6 推翻讲师报名通知建议 + Q7 预判 Quiz 撞词改名 `Discussion Question`/`Discussion Reply`** | **必看 45 秒**：全片两次最高价值的人类纠偏与领域防撞词示范 |
| `02:07–03:33` | Q8–Q15 快速收敛（排除评分/新课节/线程跟随、确立默认关闭与编辑删除规则） | **可跳过**：逐条决议看笔记更省时 |
| `03:33–04:28` | Smart Zone 心法点评 + 实时查看 `#15` 关闭、迷雾毕业成新票 `#20`、更新后的 `#12` 地图 | **值得跳看**：直观感受 Wayfinder 的动态生长机制（`2/7` → `3/8`） |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60–90 秒读完本节，即可完整掌握这 4 分半实战的全部决策、纠偏与地图演化细节。

- **背景与要解决的问题**：接续 `023` 清空上下文后的新会话，解决 Wayfinder 地图 `#12` 上的第一张 `wayfinder:grilling` 工单 `#15`（*Which Notifications does Cadence send, and to whom?*），为 `Student / Instructor / Platform Admin / Team Admin` 四类角色敲定 v1 通知目录。
- **核心观点与判断法则**：
  1. **发问前先跑代码侦察（Codebase Recon）**：Agent 交叉核对源码与 `GLOSSARY.md`，提前亮出 4 个硬事实——① `Pending/Issued/Failed Refund` 只写在术语表里、**代码压根没追踪打款**；② `Questions` 不是独立表，只是 `instructor.questions.tsx` 里非讲师发的一级课节评论（且回复仅限 1 层）；③ `Lessons` 插入即生效、**没有草稿/发布状态**；④ `Ratings` 为 1–5 星且可编辑。
  2. **确立 v1 通知总原则（Q1）**：只发“由他人或系统触发、且与收件人切身相关”的事件通知；**绝不通知用户刚刚自己做的动作**（砍掉摘要、促活催促、营销与自操作回执）。
  3. **两次关键人类纠偏**：
     - **Q6（产品同理心）**：AI 认为讲师收新 `Enrollment` 太吵且无操作建议砍掉；Matt 推翻——很多讲师需要这种正向反馈，改为**默认关闭、允许按讲师个人开启（Opt-in）**，并由此把“偏好设置”升级为硬依赖。
     - **Q7（前瞻性防撞词）**：AI 建议往术语表加裸词 `Question` / `Reply`；Matt 立刻想到平台还有 Quiz（测验题），强制双边加前缀为 **`Discussion Question`** 和 **`Discussion Reply`**。
  4. **三向分流的精准归类（本课教科书级示范）**：
     - **明确入 v1（7 条）**：退款审批通过/拒绝（含决策备注）→ 买方、新 Open 退款申请 → 全体 Platform Admin、Seat 被认领 → Team Admin、新 Enrollment → 讲师（默认关）、Discussion Question → 讲师、Discussion Reply → 提问者；
     - **打回迷雾 `Not yet specified`**：打款态通知（`Pending/Issued/Failed Refund`，因代码尚未建打款追踪，未来有了再做）；
     - **彻底踢进 `Out of scope`**：评分变更通知、新课节通知（无发布状态会误把草稿推送给全体学员）、讨论串全员跟随提醒、编辑/删除触发新通知。
  5. **Smart Zone（聪明区）工作流哲学**：整张票聊完只用了 **`46.2k (5.0%)` 上下文**，关单、把结论存回地图就立刻收工——不让规划会话滑坡成编码会话，心理负担几乎为零。
- **关键实战回放**：`Keep going` → 加载 `grilling` + `domain-modeling` → 扫代码揭穿 4 处文档与现实偏差 → Round 1（Q1–Q10，2 次纠偏）→ 写 `GLOSSARY.md` + Round 2（Q11–Q15 收尾边界）→ 确认关单 `#15` → **自动触发 4 项地图副作用**（写 `#15` 决议表并关闭、把 `"User preferences"` 从迷雾**毕业孵化为新工单 `#20`**（总票数 `2/7` → `3/8`）、把 `"Refund payout Notifications"` 补进迷雾、解除 `#15` 对 `#18`/`#19` 的阻塞）。
- **最容易漏掉的隐形细节**：① Q14 的**职责切分艺术**——“删除评论要不要撤回已发出的通知”不归本票管，干净地甩给 `#19`（Notification Feed 原型票）；② 会话结束时 `GLOSSARY.md` 的更新留在本地工作树**并未自动 `git commit`**，Matt 在最后几秒特意开始敲 `commit the glossary on this branch` 补上这一步！

---

## 🧠 核心脉络与深度拆解

### 1. 代码真相先于一切：4 条开场侦察直接省掉半小时废话（`00:00–00:28`）
在全新上下文（`27.5k / 3.0%`）下，Matt 只需敲两个词 `Keep going`，Agent 便按 `#12` 的 `Notes` 自动加载 `Skill(grilling)` + `Skill(domain-modeling)`，并在提 Q1 之前先交出一份硬核的**代码与术语表差异体检报告**：
1. **术语表领先于代码（Glossary ahead of code）**：`Refund Request` 在代码里已有 `open` / `approved` / `declined` 三态（拒绝必填备注、通过选填），但术语表里写的 `Pending` / `Issued` / `Failed Refund` **代码里完全不存在**，没有任何打款事件可触发。
2. **隐式领域概念浮现**：代码里没有单独的 `Question` 模型——`instructor.questions.tsx` 把“课程讲师本人以外任何人发的顶层课节评论”当成提问，且回复只支持 1 层深度；这个概念在 `GLOSSARY.md` 里还是空白。
3. **缺失的生命周期状态**：`Lessons` 在 `instructor.$courseId.tsx` 里创建即直接入库，**不存在 `draft` / `published` / `archived` 状态**——这意味着“加课节发通知”在现有架构下是个灾难陷阱。
4. **可编辑数据特性**：`Ratings` 是 1–5 星，每名学员每门课限评一次且随时可改。

### 2. Round 1（Q1–Q10）与 Round 2（Q11–Q15）完整决策账本（`00:28–03:15`）

| 题号 | 议题 | 最终决策 | 关键工程考量 / 归类去向 |
| :---: | :--- | :--- | :--- |
| **Q1** | 通知入选总原则 | 仅限**他人或系统触发**、且与收件人切身相关的事件 | **不通知本人操作**；直接砍掉摘要、促活催促、营销与“已收到你的退款申请”回执 |
| **Q2** | Refund Request 审批结果 | 批准与拒绝均通知买方（Team Licence 通知 `Team Admin`），**均附带审批备注** | 严格遵守 Q1，不发“申请已提交”确认 |
| **Q3** | 新 Open Refund Request | 通知**所有 `Platform Admin`**；一人审批后，其余管理员已收到的通知保持原样 | 紧迫性强：Open 期间会冻结 `Team Licence` 的 `Unclaimed Seats` |
| **Q4** | 打款态（Pending/Issued/Failed） | 移入 **`Not yet specified`（迷雾）**，等未来建成打款追踪再做 | 代码现状无此事件；将来优先补 `Failed Refund → buyer` |
| **Q5** | `Claimed Seat` | 每次认领发一条通知给 `Team Admin`（谁认领、哪门课） | 不单做“全部席位领完”的聚合通知 |
| **Q6** | 新 `Enrollment` → 讲师 | **【Matt 推翻 AI】** 纳入 v1，但**可由讲师自行配置** | 兼顾“爱看报名反馈获激励”与“怕被打扰”的两类讲师 |
| **Q7** | 课节提问与回复 + 命名 | 提问→讲师；回复→提问者（排除本人）；**【Matt 推翻命名】** 定名 **`Discussion Question`** 与 **`Discussion Reply`** | 避免与平台未来的 Quiz Question 撞词；Platform Admin 虽可回复（`isAdmin`）但不接收提问通知 |
| **Q8** | 课程评分 → 讲师 | **不做**（Out of scope） | 噪声大、无明确后续动作 |
| **Q9** | 新增课节 → 已报名学员 | **直接踢进 `Out of scope`**（而非放迷雾） | 现有代码无发布状态，一建草稿就会轰炸全体学员 |
| **Q10** | Platform Admin 其他通知 | **无**（新购买/新讲师/课程上下架全不发） | v1 仅保留新 Open Refund Request |
| **Q11** | 讲师报名通知默认开关 | **默认关闭（Opt-in）**，复用供应商 `category × channel` 偏好体系 | 不为讲师单独造一套孤立开关；使「偏好设置」正式成为硬依赖 |
| **Q12** | 哪些 `Enrollment` 触发通知 | **所有新 `Enrollment`**（自购、认领 Seat、`Lapsed` 学员复购均算） | 买 `Team Licence` 本身**不触发**（它给的是 `Seats` 而非 `Enrollment`），后续有人认领 Seat 才触发 |
| **Q13** | 谁收到 `Discussion Reply` | **仅 `Discussion Question` 作者**收到他人的回复 | 不做“通知串内所有参与者”的 Follow 机制（Out of scope） |
| **Q14** | 编辑与删除行为 | **编辑/删除永不发新通知**；删除是否撤回旧通知交由 `#19`（Feed 原型票）定 | 严守单票职责边界，不把 UI 展示问题搅进事件目录 |
| **Q15** | 管理员或其他讲师发顶层评论 | 只要作者不是**本课讲师**，即视为 `Discussion Question` 并通知本课讲师 | 与代码 `instructor.questions.tsx` 及新 Glossary 定义 100% 对齐 |

> **细节点赞（`00:55` & `02:47`）**：注意看 Q3（*"a Team Licence's Unclaimed Seats can't be claimed while one is open"*）和 Q12（*"What about a Lapsed Student who enrolls again? Buying a Team Licence doesn't trigger it, because a Team Licence grants Seats, not an Enrollment"*）——每一句都精准命中了 `013`–`015` 沉淀的领域术语。**领域建模越干净，后续 Wayfinder 拷问就越像切黄油一样顺滑。**

### 3. 留在 Smart Zone + 见证「迷雾毕业（Fog Graduation）」（`03:15–04:28`）
- **极低的上下文账单**：
  - 开局加载地图与工单：`27.5k (3.0%)`
  - Round 1 10 题：`37.1k (4.0%)`
  - Round 2 5 题：`42.3k (4.0%)`
  - 关单确认：`46.2k (5.0%)`
  - Matt 借机强调了 Wayfinder 最核心的心理收益：**“始终稳稳待在 Smart Zone（聪明区），因为你从来不把拷问会话变成实现会话——聊完一张决策、写回地图、合上盖子走人，毫无上下文焦虑。”**
- **关单后自动发生的 4 项“活地图”演化**：
  1. **结算 `#15`**：发完整 7 条通知表作为 Resolution Comment，关闭 `#15`，并在 `#12` 的 `Decisions so far` 追加一行压缩摘要。
  2. **迷雾毕业成票（Fog Graduation）**：因为 Q6/Q11 把讲师报名通知的默认关闭落在了偏好系统上，原本模糊躺在 `Not yet specified` 里的 `"User preferences"` 变得足够清晰——Agent **自动将其从迷雾中移除，孵化成一张全新的 `wayfinder:grilling` 子工单 `#20`**（*How do Notification preferences work in Cadence?*），并自动挂上阻塞边（受 `#16` 选供应商与 `#18` 渠道映射阻塞）。地图子工单总数从 `2/7` 动态演化为 `3/8`！
  3. **新迷雾入账**：按 Q4 结论，在 `Not yet specified` 中补入 `Refund payout Notifications`（等待未来打款追踪能力落地）。
  4. **释放下游阻塞边**：`#15` 关闭后，它对 `#18`（渠道映射）和 `#19`（Feed 原型）的阻塞解除（两者目前仍等待 `#16`/`#17`），下一步自然指向 Frontier 上的 `#16`（*Pick the notification vendor*）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实产出：v1 最终 7 条通知目录 & 术语表更新

**① 回写进地图 `#12` `Decisions so far` 的最终 v1 通知目录（7 条，全由他人触发）：**
```markdown
- [Which Notifications does Cadence send, and to whom?](#15): **7 Notifications in v1, all caused by someone else**:
  1. Refund Request approved -> buyer (includes decision note)
  2. Refund Request declined -> buyer (includes decision note)
  3. New Open Refund Request -> all Platform Admins
  4. Claimed Seat -> Team Admin
  5. New Enrollment -> Instructor (off by default, opt-in)
  6. Discussion Question -> Instructor
  7. Discussion Reply -> question author
  *(No ratings, new lessons, edits/deletions, or follow-thread replies.)*
```

**② 本课两次最值得复用的纠偏原话：**
```text
# Q6：用真实用户心理反驳“纯理性去噪”建议
With question six, I think I want this to be customizable per instructor. Some instructors will want to feel validated by receiving new notifications all the time, but for some it will be too onerous.

# Q7：前瞻性双边限定，杜绝与未来功能撞词
With question seven, I agree with your recommendations, but question and reply should be discussion question and discussion reply because we can have quiz questions as well, and I don't want those terms to step on each other.
```

**③ 自动孵化出的新工单 `#20`（`wayfinder:grilling`，由迷雾 `"User preferences"` 毕业而来）：**
```markdown
Title: How do Notification preferences work in Cadence?
Label: wayfinder:grilling
Blocked by: #16 (Pick the notification vendor), #18 (Which channels does each Notification go out on?)

## Question
How can a person control which Notifications they get, and on which channel? Settle three things:
- What they can mute: each catalogue entry, groups of entries, ...
```

### 与 `mattpocock/skills` 最新官方源码对照

对照最新 `skills/engineering/wayfinder/SKILL.md` 与 `docs/engineering/wayfinder.md`：

1. **完美命中「迷雾去重（Single-home Fog）」规则**：
   - 最新 `SKILL.md` 第 5 步明文规定：“*graduate any fog the answer has made specifiable, clearing each graduated patch from **Not yet specified** so it lives only as its new ticket.*” 本课中 `"User preferences"` 一旦变成 `#20`，立刻就从 `#12` 的 `Not yet specified` 里删掉了，绝不同时出现在两个地方。
2. **命中「迷雾 vs 范围外」的清晰分水岭**：
   - 注意 Q4（打款态通知）和 Q9（新课节通知）的区别：两者目前在代码里都不存在，但**打款态通知留在 `Not yet specified`（范围内，只是等前置能力），而新课节通知直接放进 `Out of scope`（本次终点之外，永不毕业）**——这正对应最新 `SKILL.md` 的经典论断：**“决定进迷雾还是进范围外，看的是 Scope（是否在终点内），不是 Sharpness（写不写得清）。”**
3. **官方坦诚的痛点对照 — “三段长问题引发决策疲劳”**：
   - 最新 `docs/engineering/wayfinder.md` 在 FAQ 里直言：社区对 Wayfinder 最大的吐槽是某些前沿模型一次抛出一大堆又长又啰嗦的问题，容易把人问累。本课之所以 4 分半就丝滑扫完 15 题，很大程度归功于两点：① 每次问题都紧扣 `GLOSSARY.md` 短词表达，极大压缩了阅读负荷；② 每题都附带**明确倾向的 Recommendation**，让人类只在 2 个真正有分歧的点（Q6、Q7）上耗费深度脑力，其余 13 题一眼确认即可通过。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Fog Graduation（迷雾毕业）** | 当某张工单的决议让 `Not yet specified` 中的某块模糊区域变得可精准表述时，将其从迷雾区移除并升级为一张正式子工单（附阻塞依赖）的动态过程。 | 提前预切所有待办任务 |
| **Smart Zone（聪明区）** | Coding Agent 上下文占用处于低水位、注意力高度集中且推理质量最优的工作区间（本课整场仅占 `3%–5%`）；单会话只解一票是保持在 Smart Zone 的核心手段。 | 塞满上下文再 `/compact` |
| **Discussion Question（Cadence 术语）** | 除该课程所属 `Instructor` 之外的任何人在某个课节下发表的顶层评论（为防与测验题 Quiz Question 撞词而加前缀限定）。 | `Question`（裸词易与测验题冲突）, `Comment` |
| **Discussion Reply（Cadence 术语）** | 对某条 `Discussion Question` 发表的回复（当前代码架构仅支持一层深度）。 | `Reply`（裸词）, `Answer` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **好的 Grilling 必须“先查代码再开口”**：如果没有开场那 4 条代码侦察，人类很容易顺口拍板“发新课节通知”和“打款失败通知”，结果到编码阶段才撞上既无发布状态又无打款追踪的暗礁。
2. **人类的不可替代价值藏在“非纯逻辑判断”里**：AI 基于“降噪 + 无动作”给出了非常理性的 Q6 建议（砍掉讲师报名通知），但只有懂产品人性的工程师知道“新报名弹窗对创作者的心理激励”值千金——**把常规题放心交给 AI 推荐，把注意力留给产品品味与前瞻性防撞词（Q6、Q7）**。
3. **地图不是刻在石头上的静态计划，而是会呼吸的活拓扑**：每关一张票，都可能同时触发三件事——解除下游阻塞、把旧迷雾“毕业”成新票（`#20`）、把新发现的缺口压回迷雾（打款通知）。
4. **单票关单后顺手提交未提交的 `GLOSSARY.md`**：Wayfinder 关的是远端 Issue，但 `domain-modeling` 改的是本地 `GLOSSARY.md`；随手 commit 能保持每个工单的本地 diff 干净可追溯。

### 高效刷完一张 `wayfinder:grilling` 工单的操作清单
- [ ] **先看代码核对摘要**：确认 Agent 在提 Q1 前已经对照过当前代码库与 `GLOSSARY.md`，而没有凭空假设表结构和状态机。
- [ ] **批量速答 + 定点深究**：对认同的推荐直接合并回复同意，把脑力集中在两类高价值纠偏上——① **产品体验/人性直觉**（像 Q6）；② **未来演进的命名碰撞**（像 Q7 的 Quiz vs Discussion）。
- [ ] **严防职责外溢**：遇到属于另一张票的细节（如 Q14“删评是否撤回 Feed 通知”），果断划清边界交给下游工单，保持当前票精炼。
- [ ] **关单前核对三向分流**：确认本次讨论产出的所有边角项，都准确落到了「本次决议 / `Not yet specified` / `Out of scope`」三处之一，且无重复残留。
- [ ] **收尾卫生检查**：确认 Issue 已 `Closed`、地图 `Decisions so far` 已更新、新孵化票的阻塞边正确，且顺手 `git commit` 本次修改的 `GLOSSARY.md`。

---

## 🔍 批判性思考 & 时效性提醒

- **警惕“一路点同意（Rubber-stamping）”陷阱**：
  本课 15 个问题 Matt 同意了 13 个，看上去效率奇高，但这很容易给读者错觉——“AI 建议都挺靠谱，以后无脑全同意就行”。实际上，全片最有含金量的两个产品与架构决策恰恰藏在仅有的 **2 次反驳（Q6、Q7）** 里：没有 Q6，产品会丢掉讲师最在意的正向激励；没有 Q7，后面一旦做 Quiz 测验功能，整套 `GLOSSARY.md` 和代码命名就会全线撞车。**AI 推荐帮你省下的是“组织答案的力气”，绝不是“独立判断的责任”。**
- **本地工作树状态与远端 Issue 状态的轻微割裂**：
  细心的读者会发现一个有趣的小毛病：Wayfinder 自动完成了全部 GitHub Issue 侧写操作（关 `#15`、建 `#20`、改 `#12`），却把修改完的 `GLOSSARY.md` 留在了本地未提交的工作区里（视频最后 Matt 不得不手动补一句 `commit the glossary on this branch`）。如果你在多个 git worktree 或并发会话里跑 Wayfinder，忘记提交 `GLOSSARY.md` 很容易导致下一个会话读不到最新术语——建议在自己项目的 `CLAUDE.md` 或工单收尾习惯里，固定加上“改完 `GLOSSARY.md` 即单独 commit”。
- **关于模型与上下文配额的实际体感**：
  本课展示的 `46.2k (5.0%)` 是基于超大上下文窗口模型（Claude Code `Opus 5.5`）的比例，即便放到 200k 窗口模型下也仅占 ~23%，完全处于高质量推理区。这再次印证：**拆分单票 + `/clear` 重开，比依赖自动压缩（`/compact`）更能稳定保持长周期项目的推理锐度。**

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wayfinder/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[023 - Grilling Ticket（拷问决策工单）](./023-grilling-ticket-拷问决策工单.md)
- 下一课：[025 - Grilling Ticket 2（拷问决策工单 2）](./025-grilling-ticket-2-拷问决策工单2.md)
