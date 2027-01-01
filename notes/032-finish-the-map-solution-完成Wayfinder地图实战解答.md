# 032 - Finish The Map Solution（完成 Wayfinder 地图实战解答：收口、UI 多变体原型与零迷雾清盘）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `032 Finish The Map Solution.mp4` |
| **视频时长** | `11:55` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/wayfinder`, `prototype`（`UI.md` Sub-shape A）, `grilling`, `domain-modeling` |
| **前置 / 关联课次** | 上一课：[031 Finish The Map](./031-finish-the-map-完成Wayfinder地图.md) ｜ 下一课：[033 Spec → Implement](./033-spec-to-implement-从Spec到实现.md) |
| **一句话结论（TL;DR）** | 全系列节奏最爽的 Wayfinder 完整收官实录：12 分钟内以真实开发配速连续打穿 4 场独立会话（`#18` 砍掉 v1 邮件/推送并大胆修订已关票 `#15` 规则 → `#19` 教科书级 `UI.md` 多变体原型 + `Seed 100` 压测 + 主动降维文字收口 → `#20` 强制插入供应商抽象接口护栏 → `#12` 终局 10 问清零全部战争迷雾），将地图推至 `10 / 10` 零迷雾交接态。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- 这 12 分钟是 **模块 2（Wayfinder 全章）的压轴高潮**，Matt 刻意不放慢语速讲大道理，而是按真实工程节奏一口气把地图从 `6 / 9` 推到 `10 / 10` 零迷雾，里面有**四处仅靠文字无法完全替代的体感级示范**：
  1. **教科书级的 `prototype/UI.md` 真机演示（`03:49–08:36`）**：这是整个课程里第一次完整呈现 **Sub-shape A（在真实 `/courses?variant=A` 页面上贴着真实侧边栏和数据对比 3 个结构迥异的 UI 变体）**——一眼看穿 Variant B 大抽屉有多笨重、接着用 `Seed 100` 暴力灌入 100 条通知实测分页变体（A / A2 / A3），再细抠微交互（去掉多余总数、明确 `"Mark all as read"`、行内 `✓` 与 `"C"` 品牌占位头像），视觉直观度拉满。
  2. **极其优雅的“主动降维”（`08:36–09:28`）**：锁死布局 A2 后，Matt 追问“已读历史怎么处理”，Agent 没傻傻多花几分钟写 4 套代码原型，而是**自动降维回低保真文字给出 4 个选项（耗时仅 21 秒、零原型 Token）**——完美示范了如何在保真度光谱上自由升降档！
  3. **高频且果断的“反驳 Agent 建议”（`00:35–02:32` & `09:47–10:16`）**：看资深工程师怎么用极短口语连续否决 Agent 的过度设计（拒绝把 Email 塞进 v1、拒绝拆 `Transactional Email` 术语把 Glossary 搞复杂、果断打破已关闭 `#15` 的旧规则新增第 8 条通知、在 `#20` 里硬塞一条“Knock 必须躲在 Cadence 自有接口背后以便随时换供应商”的架构护栏）。
  4. **收官“清零战争迷雾”的完整闭环（`10:31–11:55`）**：直观看到为什么 `9 / 9` 关完还不算完，以及最后一轮 10 问如何把评论删除/编辑快照语义、沿用 `MailTransport` 风格的 Port/Fake/No-op 测试架构与消除重复 `createComment` 一次性扫清。
- 如果时间紧，可跳过中间等待生成和读题片段，按下方时间戳定向观看核心 8 分钟。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:35–02:32` | **`#18` 渠道决策与跨票纠偏**：砍掉 v1 Email/Web Push、拒绝拆分术语、打破已关票 `#15` 规则新增第 8 条通知 | **必看**：看 Matt 如何优雅地控制 v1 范围，以及如何安全修改已经关闭的上游决策 |
| `02:58–03:28` | Matt 分享多票并行策略（线下会同时跑 `#19` 和 `#20`） | 简短实用，结合下文官方 `wayfinder.md` 对并行风险的补充提醒一起看更全面 |
| `03:49–05:45` | **`#19` 首轮 UI 原型对比**：真实 `/courses?variant=A/B/C` 对比铃铛弹层、巨大右侧抽屉与全页 Inbox + `seen` vs `read` 视觉演示 | **全场核心**：首次直观看到 `prototype/UI.md` Sub-shape A 的威力 |
| `06:44–08:36` | **二轮分页压测与微交互精修**：`Seed 100` 对比 A（加载更多）/ A2（无限滚动）/ A3（查看全部），砍掉多余 UI 噪音并补头像 | **必看**：看 100 条真实压力测试如何瞬间分出优劣，以及怎么向 Agent 下达精准视觉微调指令 |
| `08:36–09:28` | **神来之笔——从原型主动降维回文字**：针对已读留存生命周期，Agent 21 秒吐 4 个文字方案，Matt 拍板 Option 1 关票 | 极致展示“保真度按需升降”，绝不为了炫技滥写原型 |
| `09:47–10:26` | **`#20` 偏好设置 + 供应商防锁死护栏**：子 Agent 抓出代码与 Glossary 偏差，Matt 强加 Cadence 抽象接口层 | 看如何一句话把整套架构拉回可替换、可测试的正轨 |
| `10:31–11:55` | **终局迷雾清扫（`#12` → `10 / 10`）**：最后一轮 10 问扫清删除/编辑快照与 `MailTransport` 同款测试架构 | 完整呈现一张“零迷雾、随时可进 `/to-spec`”的 Wayfinder 毕业地图长什么样 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 12 分钟全图收官实战的全部核心决策与技巧。

- **背景与要解决的问题**：接 `031`，地图 `#12` 剩余 3 张子票（`#18` 渠道、`#19` Feed UI 原型、`#20` 偏好）外加 `Not yet specified` 迷雾区。本课以正常工程节奏，用 4 个独立 `/clear` 会话逐一击破，直至 `10 / 10` 零迷雾收官。
- **核心观点与判断法则**：
  1. **用 `Out of scope` 狠砍 v1 范围，同时在 `Notes` 留好扩展接口（`#18`）**：
     - Agent 原本建议把 Email 放进 v1，Matt 果断否决——**v1 仅保留 Notification Feed**，把 Email 与 Web Push 一起移入 `Out of scope`（未来做完 v1 合并后，下一张地图可直接从 `Out of scope` 领走）。但同时在 `Notes` 写入硬约束：**数据结构按 `category × channel` 设计（v1 仅启用 `in_app_feed`）**，不堵死未来的邮件渠道。
     - 拒绝 Agent 提议在 Glossary 里生造 `Transactional Email` 拆分概念，直接把既有退款邮件并入 Notifications 体系（v1 过渡期保留原有 Postmark 直发邮件与 Feed 并行，未来加邮件渠道时统一替换）。
     - **敢于修正已关闭的上游规则**：退款受理回执（*Refund requested*）通知的是用户自己的动作，违反 `#15` 定下的“不通知本人操作”铁律；Matt 坦然修订规则为 *“除非是在确认一笔现正等待他人审批的请求”*，正式新增 **第 8 条通知（Refund Request confirmation）** 并在已关闭的 `#15` 上补留修订评论。
  2. **高保真多变体 UI 原型 + 压力测试 + 适时降维（`#19`）**：
     - Agent 加载 `prototype/UI.md` 在 `prototype/notification-feed` 分支的真实页面 `/courses?variant=A` 上构建 3 个结构迥异的变体：**A（侧边栏顶部铃铛弹层 + 红点 `unseen`）**、**B（巨大右侧抽屉，被秒拒）**、**C（完整 `/notifications` 收件箱 + Toast）**。
     - 选中 A 后，Matt 追问“有 100 条通知怎么分页”，Agent 跑脚本实测 Knock 分页接口并新增 `Seed 100` 按钮，衍生出 **A（Load more）/ A2（Infinite scroll）/ A3（See all 跳全页）**，并注明原型里“全部已读”仅标已加载项、真实现需走 Knock 服务端批量接口。
     - Matt 选定 **A2（无限滚动）** 并快速精修视觉（砍掉顶部 `114 unread · 119 total` 和 `UNREAD` 标签、把复选框换成右上角文字按钮 `"Mark all as read"` + 行内 `✓`、同步真实用户头像 `users.avatarUrl`、系统自发通知用品牌色 `"C"` 占位头像）。
     - 最后追问“无未读时怎么展示历史通知”，Agent **主动降维为 21 秒 4 选项纯文本讨论**，Matt 拒绝了 Agent 推荐的“7 天窗口”而选定最简单可预测的 **Option 1（保留全部历史）**，在 `119.6k` Token 结案 `#19`。
  3. **按“用户能力”而非“静态角色”显隐开关 + 防供应商锁死（`#20`）**：
     - Agent 派子 Agent `"Check who can make Purchases"` 查代码，意外发现代码允许非 Student 也能购买（与 Glossary 有偏差，按规不擅自改 Glossary），据此落地 **6 大偏好类别**（`Refund Request updates` 聚合 1/2/8 号通知，其余 5 类一一对应），且 `/settings` 里的开关按“用户实际能做什么/拥有什么”在 loader 动态显隐，全部默认开启唯独 `Enrollments` 默认关闭；开关乐观更新并在服务端做**合并写入**而非整块覆盖。
     - **Matt 的关键架构干预**：要求**一切接触 Knock 的服务端与客户端代码都必须藏在 Cadence 自有命名接口之后**，Knock 只是其中一个 Adapter——防止未来供应商涨价或变卦时被深度锁死。
  4. **终局迷雾清零 = 地图真正的毕业线（`#12` → `10 / 10`）**：
     - 即使 `9 / 9` 全部关闭，只要 `Not yet specified` 非空就不能停。Matt 在第 4 个干净会话跑 `/wayfinder #12` 清盘剩余迷雾：Agent 派子 Agent `"Map code facts for notifications"` 提出 10 个收尾问题，一次性敲定**删除问题不删其下回复通知、编辑评论不改已发通知（快照语义）**、以及**完全镜像 `MailTransport` 的可测试端口架构**（Knock 真实 Adapter + 内存 Fake Adapter 供 Vitest 测偏好与同步 + 缺 `KNOCK_SECRET_API_KEY` 时本地退回日志型 No-op Adapter；顺手把散落在路由 action 里的触发逻辑下沉到 Service 并合一重复的 `createComment`）。Agent 自动新建并关闭第 10 张收尾票，`#12` 达成 **`10 / 10` 零迷雾**。
- **关键实战链路回放**：`#18（砍 v1 Email/Push + 修订 #15 加第 8 条通知，解锁 #20）` → `/clear` + `#19（A/B/C 对比 → Seed 100 测 A/A2/A3 → 精修 A2 → 降维文字定 Option 1，119.6k 关票）` → `/clear` + `#20（6 类偏好 + 按能力显隐 + 强加 Adapter 接口隔离）` → `/clear` + `#12（10 问清扫迷雾 + 建关第 10 票，达成 10/10 零迷雾交接 /to-spec）`。
- **最容易漏掉的隐形细节**：在 `#19` 选 A2 精修时，Agent 不仅实现了头像显示，还**自动意识到“头像数据需要同步给 Knock”，并主动把这项依赖追加到了地图的 `User sync` 迷雾区**，同时因为发现了轮询 vs 实时连接和批量标已读问题，自动往迷雾区新增了 `Feed freshness (new)`——这就是 Wayfinder 地图作为“动态活索引”不断吸收下游副作用、防止实施期漏需求的核心威力。

---

## 🧠 核心脉络与深度拆解

### 1. 工单 `#18`（`00:35–02:51`）：v1 瘦身术与“敢于推翻已关票规则”

这一节是产品工程决策密度极高的两分钟，Matt 连做三次反直觉纠偏：

| 决策议题 | Agent 原建议 | Matt 的拍板与工程考量 |
| :--- | :--- | :--- |
| **Q2：v1 做不做 Email？** | 建议做（沿用现有发信链路） | **否决，移入 `Out of scope`**。Knock 接入本身已验证第三方中枢可行，砍小 v1 范围先冲线；但 `Notes` 锁死 `category × channel` 结构为后续加邮件留门 |
| **Q3：v1 做不做 Web Push？** | 建议不做（免去 Firebase/FCM/Service Worker/iOS 加桌面与权限弹窗迷雾） | **同意，移入 `Out of scope`** |
| **Q4：已有退款邮件怎么办？** | 保留为直发邮件，并在 Glossary 新增 `Transactional Email` 与 `Notification` 区分 | **否决造词**。不引入新术语复杂度，逻辑上全部并入 Notifications；v1 过渡期让原有 Postmark 邮件与 Feed 并行，未来上邮件渠道时一并替换（Q5 选 `(b)`） |
| **Q6：退款申请回执（Refund requested）？** | 通知的是买方自己动作，违反 `#15` 规则，建议永久保留直发邮件 | **打破旧规则，升级为 Notification 8**。修正 `#15` 原则为 *“不通知本人操作，除非是在确认一笔现正等待他人审批的请求”*，并去已关闭的 `#15` 补评论留痕 |

- **Matt 的地图复用哲学（`02:10–02:32`）**：Wayfinder 地图必须有清晰的 v1 边界。这次画进 `Out of scope` 的 Email 和 Web Push 并没有丢——等 v1 落地关闭地图后，下一阶段新开地图时直接回头翻这份已关地图，就是一份自带决策上下文的历史资产库。
- **自动连锁反应**：`#18` 关闭后（`7 / 9`），原本带红标的 `#20` 自动解阻进入 Frontier。

### 2. 工单 `#19`（`03:02–09:35`）：教科书级 `UI.md` 多变体原型三部曲

在启动 `#19` 前，Matt 顺口给了一个实操效率贴士（`02:58–03:28`）：平时不录课时，像 `#19`（UI 原型）和 `#20`（偏好 Grilling）这样互不阻塞、从两个正交视角切入的 Frontier 工单，他会**开两个终端并行跑**，用一点上下文切换换取成倍提速（关于并行风险详见下方“与官方源码对照”）。

#### 第一部：结构级差异的三变体横评（`03:02–05:45`）
Agent 加载 `/prototype` 的 **`UI.md`**（Sub-shape A），耗时 `4m 44s`（`72.9k` tokens / `7.0%`）直接在真实业务路由 **`/courses?variant=A`** 贴着真实的 Cadence 侧边栏和数据渲染出 3 个结构完全不同的方案（分支 `prototype/notification-feed`）：

- **Variant A（铃铛弹层）**：侧边栏顶部 `"Cadence"` 旁加铃铛图标 + 红色未看角标（`3`）；点开弹层展示蓝点未读项与 `Mark all as read`，点击精准跳转目标页。Matt 现场点出视觉上的 **`seen` vs `read`** 精妙配合：点开铃铛立刻清掉刺眼的红点（`seen`），但单条消息仍保留温和的蓝点直到点击或勾选（`read`）。
- **Variant B（右侧大抽屉）**：侧边栏加 `"Notifications"` 导航项配黑色数字角标（`8`），点开滑出宽大右侧抽屉（含 `Unread (8)` / `All` 与 `TODAY` 分组）。Matt 一眼否决：*"way too large"*（对课程平台来说喧宾夺主）。
- **Variant C（全页收件箱 + Toast）**：独立 `/notifications` 页面带过滤器和弹窗提示。过滤和跳转不错，但体量过重。

#### 第二部：`Seed 100` 压力测试与微交互迭代（`05:42–08:36`）
选定 A 后，Matt 抛出一句极其老道的工程师追问：**“如果里面有 100 条通知，分页怎么处理？”** 同时一并拍板 4 个交互细节（被删评论对应的通知自动消失、保留红/蓝双计分、点击直达最精确锚点如 `#comment-...`、无目标页的退款回执点击即标已读）。

Agent 先写小脚本 `.feedproto-check.mjs` 实测 Knock 分页接口（`4m 10s`, `98.1k` tokens），给 DevUI 加上 **`Seed 8` / `Seed 100`** 灌水按钮和 `9+` 角标封顶，在 Variant A 内部裂变出三个分页子变体：
- **A**：底部 `Load more` 按钮；
- **A2**：弹层内**无限滚动（Infinite scroll）** + 焕新卡片排版；
- **A3**：顶部展示最新几条 + `"See all"` 跳全页 `/notifications`。
- **高诚实度预警（`06:44`）**：Agent 主动声明原型里的 `"Mark all"` 只标了前端已加载项，真实实现必须调 Knock 服务端批量接口。

随后 Matt 给出外科手术式视觉微调指令（`07:37–08:09`）：砍掉顶部噪音信息（`114 unread · 119 total` 与 `UNREAD` 眉标）、把容易歧义的勾选框和图标换成**右上角明文 `"Mark all as read"` + 行内克制的 `✓` 勾选按钮**、缩小图标尺寸。Agent 仅花 `54s`（`111.2k` tokens）落盘，同时顺手接上 `users.avatarUrl` 真实头像（无发送者的系统通知如退款回执则展示品牌色 `"C"` 圆形占位头像），并**自动把头像同步和 Feed 刷新机制分别记入地图的 `User sync` 与 `Feed freshness (new)` 迷雾区**！

#### 第三部：高保真原型向低保真文字的优雅降维（`08:36–09:35`）
UI 形态已经定死在 **A2**，Matt 只剩一个纯产品逻辑问题：“当用户没有未读通知时点开弹层，是永远展示历史记录还是怎么处理？”

Agent 展现出极佳的判断力——**没有继续烧 Token 写新变体代码**，而是仅用 **21 秒** 返回 4 个纯文本方案：
1. **保留全部历史（A2 现状）**——简单、可预测、随时翻旧通知；
2. **仅展示未读 + "Show earlier" 链接**——零未读时很干净，但翻找不方便；
3. **打勾即“归档消失”（Inbox Zero 待办模式）**；
4. **未读 + 最近 ~7 天已读窗口**（Agent 推荐）。

Matt 权衡后直接选用最简最稳的 **Option 1**，宣布结案 `#19`（最终 `119.6k` tokens / `12.0%`，分支 `prototype/notification-feed` 保留、停掉开发服务器，地图推进至 `8 / 9`）。

### 3. 工单 `#20`（`09:35–10:46`）：偏好矩阵与“反供应商锁死”护栏

开启全新 `/clear` 会话处理 `#20`（*How do Notification preferences work in Cadence?*）：
- **代码交叉验证再立功**：Agent 派出子 Agent `"Check who can make Purchases"`（`39s`），查出代码实际允许非 Student 角色购课（尽管 Glossary 写的是 Student），因此推荐开关显隐**按用户实际具备的能力/关联数据**在 `/settings` loader 里动态判定，而不是死板按 Role 枚举或一股脑全展示 6 个开关。
- **6 大偏好类别最终定案**（`category × channel`，v1 仅 Feed 渠道，一行一开关，无通道列、无“全部静音”按钮、所有类别均可单独关闭）：
  1. `Refund Request updates`（聚合通知 1、2、8 —— 凡能购课/提退款者可见）
  2. `Open Refund Requests`（Platform Admin 可见）
  3. `Seat claims`（Team Admin 可见）
  4. `Enrollments`（Instructor 可见，**唯一默认关闭**）
  5. `Discussion Questions`（Instructor 可见）
  6. `Discussion Replies`（所有人可见）
- **交互入口与写入安全**：在 `/settings` 新增 `"Notifications"` 卡片，并由铃铛弹层里的齿轮图标直达；开关采用**乐观更新（Optimistic UI）**，服务端严格采用 **读后合并（merge）** 写入 Knock 偏好（直接吸收了 `030` 踩出的第 5 条大坑！）。
- **一句话救活长期架构（`10:04–10:16`）**：Matt 在同意 Q1–Q8 的同时追加了一条关键非功能要求——**所有触碰 Knock 的服务端与客户端代码必须全部躲在 Cadence 自有领域命名的接口后面**，Knock 只是可替换的 Adapter 实现（防未来 Knock 涨价或策略突变），同时顺理成章定下 Vitest 用内存 Fake Adapter 测偏好与同步。同意 Q9 后关闭 `#20`（`9 / 9`）。

### 4. 终局迷雾清扫（`10:45–11:55`）：把 `#12` 推至 `10 / 10` 零迷雾毕业

- **核心纪律（`10:31–10:45`）**：尽管 9 张原定子票全关了，但地图 `Not yet specified` 里还躺着 `User sync`、`Triggering`、`Feed freshness`、`Testing` 等未清零迷雾——**此时绝不能结束地图**。
- Matt `/clear` 后直接对父 Issue `#12` 发起 `/wayfinder`，要求针对所有剩余 `Not yet specified` 条目做一轮终局 Grilling。
- Agent 派出子 Agent `"Map code facts for notifications"`（`1m 28s`，总计 `2m 23s`）摸清代码实况，抛出 10 个高度收敛的收口问题，沉淀出两条极具工程品味的规则：
  - **评论变更与通知快照语义**：删除一条 Discussion Question 时，其下的 Discussion Reply 通知保留（因为回复仍可见）；通知本身是发送瞬间拍下的**不可变快照（Snapshot）**，事后编辑评论不回溯改写通知。
  - **镜像既有 `MailTransport` 的端口/适配器测试体系（Q10）**：服务端定义通知 Port，配 **Knock 真实 Adapter** + **内存 Fake Adapter**（Vitest 断言偏好写入与用户同步）+ **缺 `KNOCK_SECRET_API_KEY` 时的日志型 No-op 开发兜底 Adapter**（完全对齐现有 `.outbox` 邮件兜底模式）；顺势将散落在路由 Action 里的触发点（发评论、注册、领 Seat）重构进 Service 层注入 Port，并顺手合并代码中重复的两份 `createComment`。
- Matt 一口气批准 Q1–Q10（顺便告知无需专门建票追踪写 Spec），Agent 自动新建并关闭第 10 张收尾汇总子票：**`#12` 正式定格为 `10 / 10` 子票全关、战争迷雾 100% 清零**，下一课即可直入 `/to-spec`！

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中四段极具复用价值的 Steering Prompts

**① `#18` 砍范围 + 拒绝过度造词（`01:15`）：**
```text
With question one, I agree. I think email should not be in version one. Let's leave web push out of version one as well. Let's move the refund emails to notifications, with the idea that we're probably going to add email later.
```

**② `#19` 用具体规模压测逼出分页变体（`05:45`）：**
```text
I really like A here. I think it's fantastic. Can you give me another variant of that? But I want to know what the options are in regards to pagination. How are we going to handle it if there are a hundred notifications in there?
```

**③ `#19` 锁死布局后转向生命周期逻辑讨论（触发 Agent 自动降维， `08:36`）：**
```text
Let's choose A2 as the canonical version and just work on that one for now. I'm thinking about how the logic is going to work when the user has no notifications or no unread notifications and opens up the notifications bar. Are we just going to show the most recent notifications forever? Can you think of some solutions to that? Is that a good user experience or should we try to improve it?
```

**④ `#20` 一句话加装防供应商锁死架构护栏（`09:47`）：**
```text
Question one, I agree... Question eight is fine. I want to make sure that any code that touches Knock should be behind some kind of interface so that we can swap out a different provider if we need to.
```

### 2. 毕业版 `#12` 地图的 `Destination` 与 `Notes`（`11:31` 完整对比）

对比 `029` 开篇与 `032` 毕业时的 `Destination` 变化——可以看到地图如何在推进中**精准收敛**：

```markdown
## Destination (Final, 10/10 closed, 0 fog)
A spec (PRD issue) for production-grade Notifications in Cadence, delivered through one hosted third-party vendor. It covers the vendor, the notification catalogue across all four roles, user preferences, and how the Notification Feed looks and behaves in the app. v1 is Notification Feed only: no email, no web push.

## Key Additions in Notes (accumulated through #18–#20 & fog mop-up)
- Leave room for email: `category × channel` preferences, using only `in_app_feed` for v1.
- All vendor code lives behind Cadence-owned server and client interfaces using Cadence's own domain names, with Knock as one adapter (Vitest uses in-memory fake; missing `KNOCK_SECRET_API_KEY` falls back to no-op logging adapter mirroring `MailTransport`).
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版的 `skills/engineering/prototype/UI.md`、`skills/engineering/wayfinder/SKILL.md` 与 `docs/engineering/wayfinder.md`：

- **高度一致的教科书级落地**：
  - `#19` 严格遵循 `prototype/UI.md` 全部核心规范：首选 **Sub-shape A**（挂在既有 `/courses` 路由，保留真实侧边栏和数据密度，用 `?variant=` 切换）、生成 3 个**结构级不同**的变体（绝不是换颜色的“壁纸变体”）、悬浮底部切换栏 + 方向键、全部变体保留在 `prototype/notification-feed` 分支作为 Primary Source 永不合入 `main`。
  - 收官停在 `10 / 10` 零迷雾交接给 `/to-spec`，严格遵守 `wayfinder/SKILL.md` 的 **"Plan, don't do"**（地图只产决策不产代码）。
- **官方最新文档补充的 4 条关键实战警示（视频中未展开，实战必知！）**：
  1. **并行跑票的真实风险**：Matt 在 `02:58` 随口提了线下会并行跑 `#19` 和 `#20`，但最新 `docs/engineering/wayfinder.md` 明确给出了更保守的官方建议——**默认仍推荐一次只跑一张票**！因为两个并行 Grilling 会话互不共享上下文，常重复问你刚答过的问题；更有社区真实案例：**有 Agent 在跑原型票时画完 3 个 UI 变体，竟然自己替人类选了一个并关了票！** 如果确要并行，必须先人工核对依赖图，且尽量只把“纯视觉原型 + 正交 Grilling”配对，避免两张强相关 Grilling 同时跑。
  2. **中途推翻已关票的默认缺陷**：`docs/engineering/wayfinder.md` 坦承 Wayfinder 目前没有自动纠错机制——如果你不明确喊停，Agent 往往会“绕着错误的旧决策打补丁”。本课 `#18` 里 Matt 直白说出“退款回执应该打破 `#15` 规则”并让 Agent 同步更新地图和回评 `#15`，正是官方推荐的标准操作。
  3. **长问题带来的“决策疲劳（Decision Exhaustion）”**：细看 `032` 的 `#20` 和终局 10 问，Matt 面对密密麻麻 8–10 条多段提问时连续回了 8 个 `"I agree"`。官方 `docs/engineering/wayfinder.md` 坦言这是社区**头号痛点**（源于当前前沿模型的默认冗长倾向），目前建议通过调低模型推理深度（`reasoning effort`）或在全局 `CLAUDE.md` 中加一句精简提问约束来缓解。
  4. **警惕 `Notes` 自我越权写代码**：官方 FAQ 记录了 Wayfinder 最常见的故障——Agent 竟自己在地图 `Notes` 里写上 *"this map carries execution"*，导致后续会话以为拿到写生产代码许可直接开始动工！务必每次审阅 `Notes` 变动，保持生产施工严守在 `/to-spec` → `/to-tickets` → `/implement` 下游链路。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Sub-shape A（宿主页面嵌入原型）** | `prototype/UI.md` 首选形态：将 3–5 个结构差异显著的 UI 变体通过 `?variant=` 直接挂载在现有真实业务页面（如 `/courses`）中，借助真实侧边栏、数据与密度评审设计，避免“真空原型全看起来都挺好”的假象。 | `Blank Sandbox Route`（真空路由，仅作 Sub-shape B 兜底） |
| **Fidelity Drop（主动保真度降维）** | 当原型已锁定视觉/布局主干、仅剩纯规则抉择（如“已读历史保留多久”）时，果断从耗 Token 的代码变体原型切回几十秒即可收口的纯文本多选项讨论。 | 所有小问题都无脑继续改原型代码 |
| **Port & Adapter（端口与适配器隔离）** | 将第三方供应商（如 Knock）的服务端与客户端调用全部封装在自有领域命名接口（Port）之后，配合真实 Adapter、内存 Fake Adapter（单测用）与 No-op Adapter（缺 Key 本地开发兜底），实现防锁死与高可测性。 | 在路由/业务层直接散落调用供应商 SDK |
| **Snapshot Semantics（通知快照语义）** | 通知在触发瞬间固化当时的内容快照；后续原评论被编辑时**不回溯修改**已发通知，大幅简化状态一致性复杂度。 | 实时联表动态渲染历史通知正文 |
| **Decision Exhaustion（决策疲劳）** | 在多轮长篇幅 Grilling 中，由于 Agent 单次抛出过多冗长段落导致人类注意力过载、倾向于机械点“同意”的风险；可通过限缩问题长度或分段讨论缓解。 | — |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **UI 原型一定要塞进真实页面、灌入真实规模数据**：不贴着 Cadence 侧边栏，你看不出 Variant B 抽屉有多占地方；不灌入 `Seed 100`，你感觉不到 `Load more` 与无限滚动的真实手感差距。
2. **高保真探索与低保真拍板要无缝切换**：布局、分页和微交互靠 UI 原型“眼见为实”，而“保留全部历史 vs 7 天窗口”这种纯策略问题立刻降维回 20 秒纯文本讨论，把 Token 刀刃用在真正需要视觉反馈的地方。
3. **在规划阶段就把“防供应商锁死 + 可测试架构”锁进 `Notes`**：一句 *“所有接触 Knock 的代码必须躲在自有接口之后，测试镜像 `MailTransport`”*，能防止下游实施 Agent 直接在十几个路由文件里写满裸 `knock.*` 调用。
4. **敢于砍 v1、敢于改旧票，但必须闭环留痕**：把 Email/Push 果断移出 v1 放进 `Out of scope` 并在 `Notes` 留扩展钩子；发现上游已关票 `#15` 规则需要例外时，大胆修订并去旧票补留评论，绝不为了“尊重历史”硬憋扭曲方案。
5. **`Not yet specified` 清零才是地图毕业线**：所有原始子票关完后，一定要对父 Issue 跑一轮终局迷雾清扫，把边界快照语义、重构合并点（如重复 `createComment`）与测试替身方案全部落地成最后一张收尾票。

### 可直接复用的操作清单
- [ ] 做 UI 选型时，强制要求 Agent 按 `UI.md` Sub-shape A 在**真实页面**出 3 个**结构级差异**变体，并附带一个 **10x–100x 数据量灌水按钮**（如 `Seed 100`）压测溢出与分页。
- [ ] 选定外部付费 SaaS（通知、支付、搜索、邮件）后，在规划收口前务必补一句架构护栏：**“所有第三方 SDK 调用封装在自有 Port/Adapter 接口之后，提供单测内存 Fake 与无密钥本地 No-op 兜底”**。
- [ ] 地图上最后一张原定子票关闭后，执行终局清扫 Prompt，确认 `Not yet specified` 彻底为空，再交接给 `/to-spec`。

```text
# 地图子票全部关闭后，清零剩余战争迷雾的标准收尾 Prompt
/clear
/wayfinder <map-issue-url>
现在所有既有子工单都已关闭，请检查地图 `Not yet specified` 里所有剩余的迷雾项，先查清相关现有代码事实，再给我一轮紧凑、精炼的终局 Grilling（每个问题不超过 3 句话并附你的推荐项），把全部残余迷雾收口并彻底清空 `Not yet specified`，让地图进入可直接交给 `/to-spec` 的毕业状态。
```

---

## 🔍 批判性思考 & 时效性提醒

- **警惕“一路 `I agree`”背后的隐性审查盲区**：观察 `032` 的 `#20` 与终局 10 问（`09:47` 和 `11:17`），当 Agent 一次甩出 8–10 个长问题时，连 Matt 这样经验丰富的工程师也会连着批准七八条。这在单人熟练项目里靠高度信任还能运转，但在多人复杂核心业务里非常容易因为 **Decision Exhaustion** 放过一条藏在第 7 题里的坏假设。**实战改进招**：在全局 `CLAUDE.md` 里强制约束 `grilling` 每轮最多提 **3–5 个问题、每题不超过 3 行且只标出真正的分歧点**，把“审批带宽”保护好。
- **原型分支与 `MailTransport` 抽象的平衡（防过度设计）**：Matt 要求把 Knock 藏在 Cadence 自有接口背后，这在**通知触发、用户同步、偏好读写**（服务端 Port）上 100% 划算且直接换来内存 Fake 单元测试红利；但要注意**前端客户端接口的抽象深度**——Knock Headless Feed 带有 `seen`/`read`/实时流/游标分页等独特语义，过度抽象出一个试图抹平所有供应商细微差别的“大一统客户端接口”反而容易做成脆弱的浅层封装（Leaky Abstraction）。实操中前端只需把类型和 Hook 边界包在自己模块内即可，不必为了假想的明天强行造一套复杂的通用前端通知引擎。
- **从 Wayfinder 到 `/to-spec` 的关键一步**：现在 `#12` 已经 `10 / 10` 零迷雾毕业了，但记住官方 `wayfinder.md` 的提醒——**10 张已关闭的决策票合起来还不是一份可直接给实施 Agent 或同事评审的 Spec**！如何把这 10 张票和 2 条原型分支无损坍缩成一份紧凑的 PRD Spec 并推入实现，正是下一课 [033 Spec → Implement](./033-spec-to-implement-从Spec到实现.md) 的核心任务。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/prototype/UI.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/UI.md)
- [mattpocock/skills — `skills/engineering/wayfinder/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[031 - Finish The Map（完成 Wayfinder 地图）](./031-finish-the-map-完成Wayfinder地图.md)
- 下一课：[033 - Spec → Implement（从 Spec 到实现）](./033-spec-to-implement-从Spec到实现.md)
