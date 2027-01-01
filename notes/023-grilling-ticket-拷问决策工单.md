# 023 - Grilling Ticket（拷问决策工单）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `023 Grilling Ticket.mp4` |
| **视频时长** | `00:49` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/clear`、`/wayfinder <issue-url>`（进入 Work through the map 模式） |
| **前置 / 关联课次** | 上一课：[022 Chart The Map Solution](./022-chart-the-map-solution-绘制Wayfinder地图实战解答.md) ｜ 下一课：[024 Grilling Ticket Solution](./024-grilling-ticket-solution-拷问决策工单实战解答.md) |
| **一句话结论（TL;DR）** | 一节仅 49 秒的练习布置短片，只传递一条高价值操作纪律：**绝不要在刚画完图的原会话里顺手推进下一张决策工单，必须先 `/clear` 清空上下文，再带目标 Issue URL 启动 `/wayfinder`**，把第一张 `wayfinder:grilling` 工单（`#15` 通知目录）聊透并关闭。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 全片仅 `00:49`，是一节标准的过渡型作业布置短片。Matt 展示了 `2/7` 完结态的地图 `#12`、点开了目标工单 `#15`、演示了 **`/clear` → `/wayfinder <issue-url>`** 后就在 Agent 刚认领完 Issue 时主动打断（把完整问答留给下一课 `024`）。
- 对日常高频用 Coding Agent 的工程师而言，本课的全部信号量压缩成一句话就是：**“换票必 `/clear`，一票一会话”**。直接跳过原视频，看完本页后切去 [024 Grilling Ticket Solution](./024-grilling-ticket-solution-拷问决策工单实战解答.md) 即可。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:26` | 说明可用 reset 脚本对齐进度或沿用自己的地图，快速浏览 `#12`（`2/7`）与目标票 `#15` 题目 | `#12` 状态与 `#15` 原文已完整摘录在下文 |
| `00:27–00:49` | 强调先 `/clear` 再执行 `/wayfinder <issue-url>`，演示认领即打断并交代练习目标 | 核心命令与纪律仅 2 行，完整演示在下一课 `024` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——本片不足 1 分钟，读完下面 3 点已完全替代观看原片。

- **背景与要解决的问题**：绘图会话与 2 个 AFK Research 工单（`#13`、`#14`）已全部收尾，地图 `#12` 进度来到 `2/7`，现在正式从 **Chart the map（绘图）** 切换到 **Work through the map（逐票推进）** 阶段，攻克第一张人类参与的 `wayfinder:grilling` 工单——`#15`（*Which Notifications does Cadence send, and to whom?*）。
- **核心观点与判断法则**：
  1. **铁律：跨工单必须 `/clear`**：哪怕上一个绘图会话的上下文占比只有区区 `5.0%`（`51.1k`），也**不要接着原会话继续聊**——先 `/clear` 拿到一张全新白纸，再用 `/wayfinder <目标工单 URL>` 精准切入。
  2. **明确的完结标准**：本次练习结束时，第一张 `wayfinder:grilling` 工单应当被彻底聊透、写清决议并**正式关闭（Closed）**。
- **容易漏掉的现场状态细节**：此时 `#12` 的前线（Frontier）其实已有两张可接的未阻塞工单（`#15` 通知目录与刚被 `#13`/`#14` 解锁的 `#16` 选供应商），而 `#15` 阻塞着下游的 `#18`（渠道分配）与 `#19`（Feed 原型）；同时本地工作树里的 `GLOSSARY.md` 还处于绘图会话修改后的**未提交状态**。

---

## 🧠 核心脉络与深度拆解

### 1. 地图前线状态与目标工单 `#15`（`00:00–00:26`）
- **练习起点二选一**：学员既可以运行课程下方的 reset 脚本直接对齐 Matt 的 GitHub Issue 与本地仓库状态，也可以直接在自己上一课画出的 Wayfinder 地图上推进第一张 Grilling 工单。
- **当前地图 `#12` 状态（`2 / 7` 已完成）**：
  - 已关闭：`#13`（托管通知供应商调研）、`#14`（Web Push 覆盖调研）；
  - 开放可认领（Frontier）：`#15`（通知目录，**本课目标**）、`#16`（选定供应商）；
  - 仍处于阻塞（Blocked）：`#17`（注册并配开发密钥）、`#18`（各通知渠道映射）、`#19`（Notification Feed 原型）。
- **目标工单 `#15` 定位**：
  - 标签：`wayfinder:grilling`，父 Issue `#12`，阻塞 `#18` 和 `#19`。
  - 核心问题：围绕 `Student`、`Instructor`、`Platform Admin`、`Team Admin` 四个角色，从代码库现有事件出发（Refund Requests 及其结果、Refunds、Enrollments、Claimed Seats、评论、提问、评分、新课节），敲定 v1 到底发哪些通知、谁收、大概说什么。

### 2. 为什么要坚持「哪怕只用了 5% 上下文也要 `/clear`」？（`00:27–00:49`）
- 细心看 Matt 的终端状态栏：上一轮绘图会话收尾时，上下文只占了 `51.1k (5.0%)`（还留有 `.claude/worktrees/` 和未提交 `GLOSSARY.md` 的提示）。
- 很多高频使用 Coding Agent 的开发者看到“才 5% 呢，顺手接着问吧”就会直接续聊——**Matt 在这里专门示范反直觉的自律**：
  1. **保护 Smart Zone 的注意力纯度**：绘图会话里充满了 5 家供应商参数、Web Push 浏览器兼容细节以及范围外争论；如果带着这些噪声去聊 `#15`（业务事件目录），模型很容易被无关上下文牵偏。
  2. **验证地图本身的自包含性（Self-containment）**：强制开新会话只靠读 `#12`（低分辨率地图索引）+ `#15`（当前工单）就能顺畅开展工作，这本身就是对 Wayfinder “地图即外部记忆”机制的真实压力测试。
  3. **落实「一会话一工单」纪律**：`wayfinder` 的核心约束是每次会话只解决一张决策工单，关单回写地图即退出，防止上下文在多张票之间滚雪球腐烂。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中目标工单 `#15` 原文与启动命令

**目标工单 `#15`（`Which Notifications does Cadence send, and to whom?`）正文：**
```markdown
## Question

What is the notification catalogue? For each of Student, Instructor, Platform Admin and Team Admin: which events produce a Notification, who exactly receives it, and what it says at a high level. Start from events that already exist in the code (Refund Requests and their outcomes, Refunds, Enrollments, Claimed Seats, comments, questions, ratings, new lessons) and decide which make the cut for v1.
```

**本课唯一且最关键的两行启动命令（`00:27–00:40`）：**
```text
/clear
/wayfinder https://github.com/ai-hero-dev/cohort-005-project/issues/15
```

### 与 `mattpocock/skills` 最新官方源码对照

对照最新 `skills/engineering/wayfinder/SKILL.md`（*Work through the map* 章节）与 `docs/engineering/wayfinder.md`：

1. **传入“地图 URL” vs 传入“具体工单 URL”的细微差别**：
   - 最新 `SKILL.md` 说明：推进地图时既可以只传地图编号/URL（`/wayfinder #12`，由 Agent 自动按序挑选 Frontier 里的第一张未认领工单），也可以像 Matt 本课这样直接指定某张具体工单 URL（`/wayfinder .../issues/15`）。指定工单时，Agent 会先读取其父地图的低分辨率视图再**立即认领（Assign 给自己）**该工单。
2. **关于并发运行多张 Frontier 工单的官方警示**：
   - 虽然此刻 `#15` 和 `#16` 同处 Frontier、理论上可以并行跑两个会话，但最新 `docs/engineering/wayfinder.md` 专门泼了一盆冷水：**“纸面上安全，实战中默认一次跑一张票更稳。”** 原因是两个无共享上下文的 Grilling 会话经常重复问同一个刚答过的偏好问题，反而把人问到决策疲劳（Decision Exhaustion）。
3. **认领机制（Claim）先于任何实质工作**：
   - 视频里 Matt 在 `00:40` 打断 Agent 前，Agent 的第一个动作就是校验未阻塞、未认领并先执行 **Claim（Assign）**——与最新 `SKILL.md` 规则（“分配即认领，必须先于一切调研与对话发生”）完全一致。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Work Through the Map（逐票推进地图）** | `/wayfinder` 的第二模式：在干净会话中加载低分辨率地图、认领单张 Frontier 工单、按其 `wayfinder:<type>` 标签加载对应 Skill 完成决策、回写决议并关单。 | `Continue Chatting` |
| **Claim a Ticket（认领工单）** | 会话在开展任何工作前，先在 Tracker 上将目标工单 Assign 给当前驱动者的动作；`Assignee` 本身就是并发锁，防止并行会话重复抢同一张票。 | `Start Working`（口头声明无并发锁效果） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **换决策工单必 `/clear`，别心疼“才用了 5% 上下文”**：上下文污染的质量衰减往往远早于物理窗口上限，靠外部地图（Map Issue）传递压缩后的结论，远胜把旧聊天记录拖进下一张票。
2. **每次推进只盯一张票**：选定当前 Frontier 上的一张票（如 `#15`），聊清、记决议、关单即止，绝不顺手拉长战线。

### 开工一张 `wayfinder:grilling` 工单的标准起手清单
- [ ] 在终端执行 `/clear`，确保上下文归零。
- [ ] 选择传参方式：想自己指定优先攻克的票 → `/wayfinder <ticket-url>`；想让 Agent 自动挑 Frontier 第一张 → `/wayfinder <map-url>`。
- [ ] 确认 Agent 第一步先认领（Assign）了该工单，并按地图 `Notes` 自动加载了 `grilling` + `domain-modeling`。
- [ ] 全程保留人类裁决权（HITL 票绝不允许 Agent 替你自问自答），结束后确认该票已贴出 Resolution Comment 并处于 `Closed` 状态。

---

## 🔍 批判性思考 & 时效性提醒

- **什么时候“不 `/clear`”的诱惑最大？**
  正是像本课这种**前一个会话刚刚只用了 5% 上下文、而且本地 `GLOSSARY.md` 还没提交**的瞬间。实操中还有一个容易忽略的小习惯：在 `/clear` 切换工单前，顺手把上一轮改好的 `GLOSSARY.md` 提交掉（或至少明确知道工作树里有未提交改动），否则下一张工单再改 `GLOSSARY.md` 时，`git diff` 会混在一起不好审阅（下一课 `024` 末尾 Matt 也注意到了这一点，特意补了一句 `commit the glossary on this branch`）。
- **单人开发时的“并行幻觉”**：
  虽然 GitHub Issues 把 `#15` 和 `#16` 都标成了可开工的 Frontier，但两张都是 `wayfinder:grilling`（高脑力消耗的 HITL 对话）。同时开两个终端左右互搏地被两个 Agent 轮番拷问，除了极速耗光人的决策精力外几乎没有收益；真正适合并行的是 **AFK 工单（`research`）**，不是 **HITL 工单**。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wayfinder/SKILL.md`（Work through the map）](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
- 上一课：[022 - Chart The Map Solution（绘制 Wayfinder 地图实战解答）](./022-chart-the-map-solution-绘制Wayfinder地图实战解答.md)
- 下一课：[024 - Grilling Ticket Solution（拷问决策工单实战解答）](./024-grilling-ticket-solution-拷问决策工单实战解答.md)
