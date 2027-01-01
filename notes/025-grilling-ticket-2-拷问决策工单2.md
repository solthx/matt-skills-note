# 025 - Grilling Ticket 2（拷问决策工单 2：通知供应商选型）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `025 Grilling Ticket 2.mp4` |
| **视频时长** | `00:29` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/wayfinder`, `grilling`, `domain-modeling` |
| **前置 / 关联课次** | 上一课：[024 Grilling Ticket Solution](./024-grilling-ticket-solution-拷问决策工单实战解答.md) ｜ 下一课：[026 Grilling Ticket 2 Solution](./026-grilling-ticket-2-solution-拷问决策工单2实战解答.md) |
| **一句话结论（TL;DR）** | 一节仅 29 秒的练习衔接短片：展示 Cadence 通知系统的 Wayfinder 地图（`#12`）在完成 `3 / 8` 子工单后的实时快照，布置下一张位于前沿（Frontier）的 `wayfinder:grilling` 工单 `#16`（选定唯一托管通知供应商）；所有实质性博弈与操作全部在下一课 `026`，可直接跳过原片。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是全系列最短的过渡型 **Problem / Exercise Brief**（仅 `00:29`），没有任何人机交互演示或踩坑过程。
- Matt 自己也在片中坦言：之所以单拆这一课，只是为了课程流程的完整性（completeness），其方法论动作与上一组 `023 / 024`（`#15` 通知目录拷问）一致——如果你正在跑自己的 Wayfinder 地图，就继续解决自己地图上的所有 `grilling` 工单；如果跟着课程的 Cadence 地图走，下一步就是拿下 `#16`（*Pick the notification vendor*）。
- **直接跳过原视频**，快速扫一眼下方还原的 `#12` 地图快照与 `#16` 依赖关系，即可无缝进入 [026 Grilling Ticket 2 Solution](./026-grilling-ticket-2-solution-拷问决策工单2实战解答.md)。

### 定向跳看指南

| 时间戳 | 片段内容 | 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:22` | 展示父工单 `#12`（`3 / 8` 完成）并说明跟学指引 | 地图上的 `Notes` 与 `Decisions so far` 已在下方完整还原，无新增演示 |
| `00:22–00:29` | 切到子工单 `#16`（*Pick the notification vendor*）展示阻塞关系并收尾 | 问题正文与 `Blocked by / Blocking` 边已在下方原样记录 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 45 秒读完这一节，即可拿走与看原片 100% 等价的全部信息。

- **背景与要解决的问题**：在 `024` 关闭通知目录工单 `#15` 后，Cadence 站内通知的 Wayfinder 父地图 `#12`（*Wayfinder: In-app notifications for Cadence*）已推进至 **`3 / 8` 完成**（`#13`、`#14`、`#15` 均已关闭），现在轮到解锁后的下一张 `wayfinder:grilling` 工单 **`#16`（*Pick the notification vendor*）**。
- **核心观点与判断法则**：
  1. **地图的 `Notes` 锁死了全局护栏**：必须选托管第三方服务（绝不自建）、必须有开发期可用的免费额度、必须提供 **Headless Feed API**（由 Cadence 自绘 `Notification Feed` UI，不看重供应商的 React 组件）、支持真实逐用户签名鉴权且兼容 `DevUI` 用户切换器、无原生 App（Push 仅指浏览器 Web Push），并且**尽量少注册服务——选定一家靠谱供应商直接原型验证，不搞多供应商大比武（No bake-off）**。
  2. **Research 永远阻塞 Grilling**：两张 AFK 调研工单 `#13`（供应商调研：Knock 胜出，但 Web Push 需经 FCM 且付费跳至 `$250/mo`）与 `#14`（Web Push 可达性调研：确立 Email 为默认站外通道，Web Push 仅作额外 Opt-in）关闭后，才共同解除 `#16` 的阻塞，让选型拷问手里有扎实事实可谈。
  3. **推进节奏一致**：无论沿用自己的地图还是跟随 Matt 的地图，都要把当前 Frontier 上的 `grilling` 工单逐个清掉，才能解锁下游的注册配密钥（`#17`）、通道分配（`#18`）与偏好设计（`#20`）。
- **本课练习任务**：以干净上下文启动 `/wayfinder`，基于 `#13` 与 `#14` 的调研结论，解决 `#16`（确定选定哪一家托管通知供应商进入原型验证）；完整实操与反转决策见下一课 `026`。
- **最容易漏掉的隐形细节**：注意 `#16` 在初始地图里同时标着阻塞 `#17`、`#18`、`#20` 三张工单——但到了下一课 `026` 实战时你会看到，经过真正拷问后，`#18`（各通知走哪些通道）会被识别出与具体供应商无关而提前留在 Frontier 上，说明初版依赖边不必苛求一步画死。

---

## 🧠 核心脉络与深度拆解

### 1. 父地图 `#12` 的实时快照：低分辨率索引如何跨会话传递全局护栏（`00:00–00:09`）

在视频开场展示的 GitHub Issue `#12`（`3 / 8` 子工单完成）中，可以清晰看到 Wayfinder 地图在实战中盘阶段的真实形态——**短小精悍、只留索引与硬约束，绝不堆砌长篇聊天记录**：

- **`Notes`（所有子会话共享的常驻护栏）**：
  - **领域语言约束**：沿用 `GLOSSARY.md`（为本次需求新增了 `Notification` 与 `Notification Feed`，接收方覆盖 `Student`、`Instructor`、`Platform Admin`、`Team Admin` 四类角色）。
  - **生产级安全边界**：必须对接供应商的真实逐用户安全机制（如签名用户 Token），且不能破坏本地开发用的 `DevUI` 用户切换器。
  - **选型红线**：只用托管 SaaS（Never self-host）、具备开发可用的免费层、必须提供 **Headless Feed API**（UI 自己写，不依赖供应商的现成 React 组件）。
  - **反过度调研原则（No bake-off）**：尽量少注册外部服务，选定一家合理供应商后立刻做原型验证，绝不同时注册三四家做横评。
  - **默认技能组合**：所有 `grilling` 工单统一挂接 `grilling` + `domain-modeling`。
- **`Decisions so far`（每张已关闭工单浓缩成 1 行摘要 + 链接）**：
  - `#13`（供应商调研）→ Knock（10K/月免费、强制 RS256 签名用户 Token、分类 × 通道偏好、Headless Feed API；短板是 Web Push 依赖 FCM 且付费起跳 `$250/mo`）。
  - `#14`（Web Push 可达性）→ Email 为默认站外通道，Web Push 仅作额外 Opt-in（iOS 需安装主屏 Web App、授权需用户手势、送达率尽力而为；MagicBell / SuprSend 原生支持）。
  - `#15`（通知目录，即 `024` 成果）→ v1 仅发 7 类均由他人触发的 `Notification`（退款获批/被拒 → 买方；新 `Open Refund Request` → 全部 `Platform Admin`；`Claimed Seat` → `Team Admin`；新 `Enrollment` → `Instructor`，默认关闭按需开启；`Discussion Question` → `Instructor`；`Discussion Reply` → 提问作者；排除评分、新课节与编辑）。
- **`Not yet specified`（尚未散去的战争迷雾）**：
  - 通知是否还需在 Cadence 自有 SQLite 落库；
  - 代码中各处触发点放在哪、同步还是异步触发、以及供应商调用失败时的降级策略。

### 2. 依赖拓扑如何把 `#16` 推上 Frontier（`00:09–00:29`）

切换到子工单 `#16`（*Pick the notification vendor*，标签 `wayfinder:grilling`），可以看到 GitHub 原生子工单依赖关系把整个推进秩序渲染得一目了然：

```mermaid
flowchart LR
    I13["#13 调研托管供应商 (Closed)"] --> I16["#16 选定通知供应商 (Frontier · grilling)"]
    I14["#14 调研 Web Push 可达性 (Closed)"] --> I16
    I16 --> I17["#17 注册供应商并配置开发密钥 (Open · task)"]
    I16 --> I18["#18 各通知走哪些通道 (Open)"]
    I16 --> I20["#20 通知偏好如何工作 (Open)"]
```

这个小图完美体现了 Wayfinder 的核心运转律：
1. **AFK 调研为 HITL 拷问铺路**：`#13` 与 `#14` 都是无需人类盯盘的外部事实收集，它们全数关闭后，`#16` 才自动进入可认领的 **Frontier（前沿）**；
2. **决策工单撬动后续执行与细化**：在没敲定供应商之前，既不能去注册账号拿 Key（`#17`），也无法确定依赖供应商能力的偏好模型（`#20`）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实工单原文（GitHub Issue `#16`）

```markdown
Title: Pick the notification vendor #16
Labels: wayfinder:grilling
Parent: Wayfinder: In-app notifications for Cadence #12

## Question
Given the research, which single hosted vendor do we commit to?
We'll sign up for this one only and prototype against it.

Blocked by (2, closed):
- #13 Which hosted notification vendor fits Cadence?
- #14 How far can web push reach without a native app?

Blocking (3, open):
- #17 Sign up for the notification vendor and provision dev keys
- #18 Which channels does each Notification go out on?
- #20 How do Notification preferences work in Cadence?
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `skills/engineering/wayfinder/SKILL.md` 与 `docs/engineering/wayfinder.md`：

- **高度一致的核心机制**：
  1. **地图是索引而非仓库（Index, not a store）**：`#12` 的 `Decisions so far` 严格遵守“每张已关闭工单仅 1 行摘要 + 链接”，让每个新会话以低分辨率加载全局，仅在需要细节时再拉取具体工单（Zoom as needed）。
  2. **Research 必然阻塞 Grilling**：最新 `wayfinder/SKILL.md` 明确写死——*Research (AFK) always blocks a grilling ticket where the findings are discussed*，正是本课 `#13` / `#14` → `#16` 的结构来源。
  3. **原生依赖边驱动 Frontier 可视化**：官方强调优先使用 GitHub 原生 Blocking 关系，让人类不用翻地图正文就能直接在 Tracker UI 看出谁处于 Frontier。
- **官方最新文档补充的实战警示**：
  - `docs/engineering/wayfinder.md` 在 FAQ 中特别提醒：**尽管依赖图允许并行处理多张位于 Frontier 的工单，但 `grilling` 类工单默认最好一次只跑一张**——因为两个并行 Grilling 会话互不共享上下文，极易出现“你在 A 会话刚拍板的偏好，B 会话又重新拷问你一遍”的重复摩擦。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Frontier（前沿工单集合）** | Wayfinder 地图中所有“处于 Open 状态、全部前置阻塞已关闭、且尚未被任何会话认领（Unclaimed）”的子工单集合，代表当前可立即推进的认知边界。 | `Backlog`, `Todo List` |
| **Headless Feed API** | 仅提供数据读写、未读数与已读状态接口而不强制绑定 UI 组件库的通知流 API，允许应用完全自研前端界面。 | `UI Kit`, `Widget SDK` |
| **No Bake-off（不做多方大比武）** | 外部选型约束原则：基于前期调研直接押注一家最合理的候选方案进入真实原型验证，避免同时注册并横向搭建多个竞品浪费工程时间。 | `POC Comparison` |
| **Notification / Notification Feed** | Cadence 领域术语：`Notification` 指系统发给用户、告知与其相关事件已发生的消息；`Notification Feed` 指用户在 Cadence 站内查看通知的界面区域。 | `Alert`, `Message`, `Inbox`, `Activity feed` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **好的选型工单必须站在“调研事实 + 硬性约束”的肩膀上**：把“必须有免费层、只要 Headless API、绝不自建、不做 Bake-off”写进地图 `Notes`，能把后续 Grilling 讨论收敛在 3 分钟内，防止 Agent 漫无边际地列 10 家供应商。
2. **用依赖边把“查事实（AFK）”和“拍板（HITL）”解耦**：先让后台子 Agent 跑完外部文档研究（`#13`、`#14`），人类只把宝贵的注意力花在真正需要权衡拍板的 `#16` 上。

### 可直接复用的操作清单（发起选型类 Grilling 前自检）
- [ ] 检查父地图 `Notes` 是否已经写清不可妥协的硬红线（预算/免费层、自建 vs 托管、鉴权方式、是否自研 UI）。
- [ ] 确认该选型工单前置的 `wayfinder:research` 工单均已关闭，并将一句话结论回写到父地图 `Decisions so far`。
- [ ] 在新会话先执行 `/clear` 清空上一张工单的残留上下文，再带着工单号或 URL 启动 `/wayfinder`，严格遵守 **One ticket per session**。

---

## 🔍 批判性思考 & 时效性提醒

- **“No bake-off（不搞大比武）”的适用边界**：
  在快速验证新功能或中小规模团队里，同时给 3 家 SaaS 写 Demo 做横评是典型的过度工程化；但若选型涉及**高迁移成本的核心基础设施**（如主数据库、支付清结算、底层消息队列），单押一家仍需搭配清晰的「原型淘汰红线」与「兜底方案（Fallback）」——下一课 `026` 恰好演示了如何把“不搞大比武”和“绝不盲目锁死”结合得天衣无缝。
- **初版依赖图允许有小瑕疵**：
  本课截图中 `#16` 写着阻塞 `#18`（*Which channels does each Notification go out on?*），但事实上“哪些业务事件该走站内/邮件/Web Push”更多是产品体验决策而非供应商决策。不要在画初版地图时为了依赖边完美而陷入分析瘫痪——随着推进随时修正即可。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wayfinder/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[024 - Grilling Ticket Solution（拷问决策工单实战解答）](./024-grilling-ticket-solution-拷问决策工单实战解答.md)
- 下一课：[026 - Grilling Ticket 2 Solution（拷问决策工单 2 实战解答）](./026-grilling-ticket-2-solution-拷问决策工单2实战解答.md)
