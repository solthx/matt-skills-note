# 022 - Chart The Map Solution（绘制 Wayfinder 地图实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `022 Chart The Map Solution.mp4` |
| **视频时长** | `07:42` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/wayfinder`（编排 `grilling` + `domain-modeling` + 并行后台 `research`）、GitHub Sub-issues & Blocking |
| **前置 / 关联课次** | 上一课：[021 Chart The Map](./021-chart-the-map-绘制Wayfinder地图.md) ｜ 下一课：[023 Grilling Ticket](./023-grilling-ticket-拷问决策工单.md) |
| **一句话结论（TL;DR）** | 仅用 7 分半完整跑通一次 `/wayfinder` 绘图实战：看 Matt 如何用 2 轮广度优先拷问、4 次果断反驳纠偏（拒接预制 UI、拒绝多供应商 Bake-off、自定 `Notification Feed` 命名），产出涵盖全部 4 种工单类型的 GitHub 地图 `#12`，并目睹 2 个 AFK 后台 Research 子 Agent 在录像期间自动完成调研、落盘临时分支并关单。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- **极高密度的 7 分 42 秒，强烈建议完整观看。** 如果说 `020` 是纸上讲架构，这节课就是首次把 Wayfinder 整套机器真实转给你看——单看文档你很难建立以下四个关键体感：
  1. **广度优先（Breadth-first）Grilling 的节奏感**：和 `013` 里往死里钻细节的 `/grill-with-docs` 完全不同，Matt 这里故意给了极简的 4 句话开场 Prompt，2 轮共 10 个问题就干脆利落地把整个多会话大项目切成了「7 张工单 + 8 块迷雾 + 4 条范围外」，绝不在绘图期陷入细节泥潭。
  2. **人对 AI 的 4 次精准纠偏（Steering）**：AI 给的默认建议并不全对——Matt 当场推翻了“只做站内流”（改探索 Web Push + Email）、推翻了“要求预制 React 组件”（改要 Headless API + 免费开发额度）、推翻了“两家供应商做 Bake-off 对比原型”（坚持“少注册服务，先挑一家靠谱的直接原型验证”），还推翻了 AI 提议的 `Inbox`（改回更自然的 `Notification Feed`）。
  3. **前置领域建模（Module 1）开始复利返现**：Agent 自动读取 `GLOSSARY.md`，直接用 `Student / Instructor / Platform Admin / Team Admin` 和 `Refund Request` 提问，沟通效率肉眼可见地拉满。
  4. **AFK 并行 Research 子 Agent + 临时分支（Throwaway Branch）上下文指针模式**：建完 `#12` 和 `#13`–`#19` 后，2 个调研子 Agent 立刻在后台开跑，视频还没录完地图进度就从 `0/7` 跳到 `1/7` 再到 `2/7`；长调研报告推到永不合并的 `research/notification-vendors` 分支，Issue 评论只留精炼结论与链接——这套保持上下文清爽的模式看完直接就能照抄。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:00–01:54` | 极简 4 句话起手 `/wayfinder` + Round 1（定 Spec 终点、反推探索 Push/Email、锁死托管 SaaS、定生产级鉴权） | 体会“故意不写太细（Deliberate under-specification）”的起手式与范围边界谈判 |
| `01:55–03:56` | Round 2（认知谦逊延后渠道决策、复用 4 角色 Glossary、3 次关键反驳：不要预制组件 / No Bake-off / 否决 `Inbox`） | **全片人机纠偏精华**：看资深工程师如何砍掉 AI 的过度推荐 |
| `04:02–04:51` | 审阅包含全部 4 类工单的 7 张票地图提案 + 批准创建后自动拉起 2 个后台 Research 子 Agent | 直观看到「7 张工单 vs 8 块迷雾 vs 4 条范围外」的清晰切分 |
| `04:54–06:19` | 巡检 GitHub Map Issue `#12`（`wayfinder:map`）与原生 Blocking 依赖树（进度实时从 `0/7` 变成 `1/7`） | 直观感受“前沿（Frontier）可视化”在 GitHub Sub-issues 里的实际观感 |
| `06:20–07:42` | 拆解自动关单的 `#13`（5 家供应商横评 → 推荐 Knock）与 `#14`（Web Push 边界）+ `research/*` 临时分支模式 | **必看工程模式**：Issue 留精炼摘要 + 完整溯源报告放临时分支，防止污染主干与上下文 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完本节，即可完整拿走这 7 分半演示里的全部决策、数字与工程模式。

- **背景与要解决的问题**：为 Cadence 课程平台绘制「站内通知系统」的 Wayfinder 规划地图，把跨越多次会话的选型、渠道、通知目录与 UI 设计拆解成清晰的决策工单图，并自动消化外部知识调研。
- **核心观点与判断法则**：
  1. **广度优先绘图 + 刻意欠规约（Under-specification）**：对业界成熟概念（站内通知），初始 Prompt 只需 4 句话交代意图与大约束，让 `/wayfinder`（内部加载 `grilling` + `domain-modeling`）靠两轮广度优先提问反推全貌。
  2. **AI 应具备“认知谦逊（Epistemic Modesty）”**：面对未知事实（无原生 App 时浏览器 Web Push 到底多靠谱），好 Agent 不会瞎猜硬拍，而是主动建议**先开 Research 工单查清事实，再在后续 Grilling 工单决策**。
  3. **资深工程师的 4 次反向纠偏**：
     - 渠道别过早写死仅站内，把 Web Push 与 Email 拉进评估；
     - 自己手写 UI，**不要供应商的预制 React 组件，只要 Headless Feed API + 开发期免费额度**；
     - **No Bake-off**：宁可少注册账号，调研后挑一家最靠谱的直接做原型，不做双供应商对比实验；
     - 命名按品味拍板：选 `Notification` + `Notification Feed`，拒掉 AI 提议的 `Inbox`。
  4. **单张地图的“三层分流”结构**：能写清问题的立刻建工单（**7 张，恰好集齐 `research` / `grilling` / `task` / `prototype` 全部 4 类**）；确定要做但还写不清问题的进 `Not yet specified`（**8 块迷雾**）；明确不做的锁进 `Out of scope`（**4 条硬边界**）。
  5. **调研成果的“指针分离”存法**：Research 子 Agent 关单时，只在 GitHub Issue 评论写精炼结论和决策，**带原始出处 URL 的完整调研报告提交到永不合并的 `research/<slug>` 临时分支**（如 `docs/research/notification-vendors.md`），下游会话按需拉取，既不撑爆 Issue 也不污染 `main`。
- **关键实战回放**：4 句话 `/wayfinder` → Round 1 锁死终点（Spec）、托管 SaaS 与生产级签名鉴权 → Round 2 复用既有 `GLOSSARY.md` 4 角色 + 3 次纠偏 + 更新 `Notification`/`Notification Feed` → 批准创建 `#12` 与 `#13`–`#19` → 2 个后台 Research 子 Agent 自动并行跑完 `#13`（5 家对比胜出 **Knock**）与 `#14`（确立 **Email 为默认站外渠道、Web Push 仅作可选增强**）并同步写入 `#12` 的 `Decisions so far`。
- **最容易漏掉的隐形细节**：Knock 虽然在免费额度（`$0` / `10K` 条/月）、RS256 签名 JWT、分类×渠道偏好与 Headless API 上胜出，但调研同步暴露了两个必须留给后续工单拍板的暗坑——**无原生 Web Push（需额外配 Firebase FCM）**以及**付费档断崖跳涨到 `$250/mo`**；这也是为什么 `#13`（Research）只出事实和建议，最终选型仍专门阻塞了一张人类参与的 `#16`（Grilling: *Pick the notification vendor*）！

---

## 🧠 核心脉络与深度拆解

### 1. 起手式与 Round 1：钉死终点、范围与不可妥协底线（`00:00–01:54`）
- **极简起手 Prompt**：Matt 只输入了 4 句话，并点评：像站内通知这种通用概念，**不需要在开场就写长篇大论过规约**，把精力留给后面的交互校准。
- **底层组合**：`/wayfinder` 自动加载了 `Skill(grilling)` 与 `Skill(domain-modeling)`，Matt 形容此刻状态为 *“本质上是一次 `/grill-with-docs`，只是多了一层 Wayfinding 的地图视角”*。
- **第一轮 4 个核心定调问题**：
  1. **Q1 终点（Destination）**：Agent 主动给出「Spec / 可运行构建 / 仅决策」三选一 → Matt 锁定 **`Spec`**。
  2. **Q2 范围（Scope）**：Agent 偏保守，建议只做站内 Feed 并把 Email/Push 划入 Out of scope → **Matt 纠偏**：肯定要站内 Feed，但也想探索 Push 和 Email；同时坦诚 Cadence 没有移动 App，不确定 Push 可行性，可能需要默认回退到 Email。
  3. **Q3 供应商模式（Vendor）**：Agent 列出 Knock、Novu、MagicBell、Courier、SuprSend 5 个候选，建议选有免费额度的托管 SaaS → Matt 锁死**选型纳入地图、纯托管 SaaS、坚决不自建（Never self-host）**。
  4. **Q4 工程等级（Production vs Demo）**：Agent 扫了代码发现 Cadence 当前靠 DevUI 切换器模拟用户而非真实登录，建议**按生产级标准写 Spec（如服务端签发用户 Token），同时兼容 DevUI 切换器**，避免日后真 Auth 上线时推倒重来 → Matt 当场认可。

### 2. Round 2：广度扫描全局空间 + 3 次经典品味纠偏（`01:55–03:56`）
确认终点和底线后，Agent 先对浏览器 Web Push 的物理限制做了准确澄清（Service Worker 支持桌面 Chrome/Edge/Firefox/macOS Safari，但 **iOS 必须先手动“添加到主屏幕”装成 PWA 才行**），随后展开 6 个广度优先问题：

| 题号 | 议题 | Agent 原建议 | Matt 的决策 / 纠偏 | 背后的工程意图 |
| :---: | :--- | :--- | :--- | :--- |
| **Q1** | 第二渠道决策时机 | 先开 Research 查清 Web Push 覆盖率与供应商支持，等通知目录定完再开 Grilling 决断 | **全盘同意** | 赞赏 Agent 的**认知谦逊**：不盲拍，把客观事实先剥离给 Research |
| **Q2** | 覆盖用户角色 | 覆盖 `GLOSSARY.md` 既有全部 4 角色（`Student` / `Instructor` / `Platform Admin` / `Team Admin`） | **全盘同意** | 领域建模开始复利回报，角色边界直接复用零摩擦 |
| **Q3** | 供应商硬指标 | 6 条硬指标，首条是兼容 React Router 8 SSR 的预制 React 组件 | **推翻第 1 条**：自己建 UI，不要预制组件，核心是要 **免费开发额度 + Headless Feed API** | 避免被第三方 UI 组件锁死视觉风格与 SSR 兼容坑 |
| **Q4** | 是否做双供应商对比原型 | 调研缩窄到 2 家后，两家都注册各做一次一次性 Spike 对比 | **推翻**：**No Bake-off**，尽量少注册第三方账号，挑一家靠谱的直接原型验证 | 严控人工注册、配密钥、清理测试账号的摩擦成本 |
| **Q5** | 用户通知偏好设置 | 若供应商白送，支持 `category × channel` 细粒度静音；先放进迷雾等目录和渠道定完再建票 | **全盘同意** | 一旦引入 Email，退订/静音几乎是刚需；未成型前留在迷雾不瞎切票 |
| **Q6** | 新增领域术语 | 提议 `Notification` + `Inbox`（担心 `Feed` 与课程内容流混淆） | **否决 `Inbox`**，改定 **`Notification`** 与 **`Notification Feed`** | 领域词必须贴合团队自然语感，人掌握最终命名品味 |

### 3. 一张包含全部 4 类工单的教科书级 Map 结构（`03:58–06:19`）
Agent 先原地更新 `GLOSSARY.md`（追加 `Notification` 与 `Notification Feed`），再呈现完整地图提案；获 Matt 确认后，在 GitHub 自动创建父地图 `#12`（标签 `wayfinder:map`）与 7 张子工单 `#13`–`#19`，并用原生 **Blocking 依赖边**连成 DAG：

```mermaid
flowchart LR
    T13["#13 [research / AFK]<br/>托管通知供应商横评"] --> T16["#16 [grilling / HITL]<br/>拍板选定供应商"]
    T14["#14 [research / AFK]<br/>无原生App下Web Push覆盖边界"] --> T16
    T14 --> T18["#18 [grilling / HITL]<br/>每条通知走哪些渠道"]
    T15["#15 [grilling / HITL]<br/>通知目录：发什么、发给谁"] --> T18
    T15 --> T19["#19 [prototype / HITL]<br/>Notification Feed 交互原型"]
    T16 --> T17["#17 [task / HITL]<br/>注册供应商并配开发密钥"]
    T16 --> T18
    T17 --> T19
```

这张图完美展示了 Wayfinder 的 3 个设计精髓：
1. **一次性集齐 4 种决策工单类型**：
   - `wayfinder:research`（AFK）：`#13`、`#14` — 纯外部文档查证，不占人类注意力；
   - `wayfinder:grilling`（HITL）：`#15`、`#16`、`#18` — 需要人拍板取舍的核心问题；
   - `wayfinder:task`（HITL）：`#17` — 唯一“动手做事”的票，但目的不是交付功能，而是**为了解锁原型验证 `#19`**（没 API Key 没法测真实供应商 Feed）；
   - `wayfinder:prototype`（HITL）：`#19` — “界面长啥样、用着顺不顺手”靠嘴聊不清，直接拿真实供应商跑粗糙原型。
2. **8 块迷雾（`Not yet specified`）留白不强行切票**：
   - 用户偏好设置、本地 SQLite 是否落库通知、代码触发点与幂等/重试策略、用户与角色同步（如何向全体 Platform Admin 广播）、何时弹窗申请 Web Push 权限、Email 模板与发件域名、`vitest` 下怎么测第三方通知、撰写最终 PRD。
   - 这些问题**现在都还写不尖锐**（取决于供应商和渠道），硬切只会造废票。
3. **4 条范围外（`Out of scope`）彻底焊死**：
   - 原生移动 App（及原生移动推送）、自建通知服务、自研推送投递基建、SMS 与 Slack 等聊天渠道。

### 4. AFK 后台 Research 自动落地与「临时分支上下文指针」模式（`06:20–07:42`）
就在 Matt 浏览 `#12` 和 `#15` 的不到两分钟里，建图时自动派发的 2 个后台 Research 子 Agent 相继完工并自动关单：

- **工单 `#13`（5 家托管通知供应商实测横评，调研基线 `2026-10-07`）**：
  | 供应商 | 免费额度 / 付费门槛 | 生产级 Feed 鉴权 | 用户偏好模型 | Headless Feed & Web Push | 综合结论 |
  | :--- | :--- | :--- | :--- | :--- | :--- |
  | **Knock** | 免费 `10K`/月；Starter 跳至 `$250/mo`（50K 条，超出 `$0.005`/条） | 强制 **RS256 签名 JWT**（`sub=userId`，兼容 DevUI） | 供应商托管 `category × channel` | 成熟 Headless API + Node SDK；Web Push 需走 **Firebase FCM** | **首选推荐**（综合能力与免费额度最优，但需评估 FCM 成本与 `$250` 阶梯） |
  | **Courier** | PAYG `$0.005/send` | 带过期时间的 Scoped JWT | `topic × channel` | Web Push 需接 OneSignal 或 FCM | **次选（Runner-up）**（定价更平滑） |
  | **Novu Cloud** | 付费最便宜 `$30/mo` | 静态 HMAC（**无过期时间**） | 仅 `workflow × channel`（**无分类**） | — | 鉴权与分类偏好弱于 Knock |
  | **MagicBell** | 免费仅 `1K`/月；下一档 `$249/mo` | User JWT | `category × channel` | 原生 VAPID Web Push | 免费额度偏低 |
  | **SuprSend** | 分类偏好需 Business `$250/mo` | ES256 JWT | 免费档**不含**托管偏好 | 原生 Web Push | 违反“免费开发可用”底线，淘汰 |

- **工单 `#14`（无原生 App 下的 Web Push 覆盖边界）**：
  - 结论直白：**Email 必须作为默认站外渠道，Web Push 只能当可选增强渠道**（iOS 必须手动装到主屏幕成 PWA、权限弹窗必须由用户点击手势触发、投递仅尽力而为）；同时标注 MagicBell 和 SuprSend 支持原生 Web Push，供 `#16` 选型参考。
- **高价值工程细节 — 临时分支上下文指针（`06:45–07:05`）**：
  - Matt 专门停下来夸了 `#13` 的存储设计：Issue 评论里只有一屏能看完的精炼决策摘要；完整、逐条带官方 URL 引用的研究报告被提交到了一个专门的**临时分支 `research/notification-vendors`** 的 `docs/research/notification-vendors.md`（commit `6d63adb`），**永不提 PR、永不合并进 `main`**。这样下游任何 Agent 只要顺着 Issue 里的上下文指针就能读到全量调研原文，同时彻底避免了过时调研文档烂在代码仓库主干里！

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实起手 Prompt 与地图核心产出

**① 刻意保持精简的起手 Prompt（`00:02–00:23`）：**
```text
/wayfinder I want to build in-app notifications inside Cadence. I want a real third-party service to handle this. I want to figure out what kind of notifications I want to send. We'll need to figure out what it actually looks like in the application.
```

**② 三段值得直接借鉴的纠偏回答（Round 2）：**
```text
# 拒绝预制 UI 组件，锁死核心刚需（Q3）
With question three, I don't really care about the React in-app components. I feel comfortable building this ourselves. The main thing we need is a free tier that's usable in development.

# 拒绝多供应商 Bake-off，严控注册摩擦（Q4）
With question four, I think I would like to sign up for as few services as possible. I just kind of want to choose one as a sensible one, and then we can prototype it to see if it's working.

# 按工程师品味拍板领域词汇（Q6）
For question six, could you do notification and notification feed? I think those feel most natural to me.
```

**③ 生成的 Map Issue `#12` 核心骨架（`Notes` + 自动回填的 `Decisions so far`）：**
```markdown
## Destination
A spec (PRD issue) for production-grade Notifications in Cadence, delivered through one hosted third-party vendor. It covers the vendor, the notification catalogue across all four roles, which channel each Notification goes out on (the Notification Feed plus web push and/or email), user preferences, and how the Notification Feed looks and behaves in the app.

## Notes
- Domain: Cadence app (`app/`). Use language in `GLOSSARY.md`: **Notification** and **Notification Feed** added for this effort; recipients are `Student`, `Instructor`, `Platform Admin`, and `Team Admin`.
- Production grade: real per-user security against the vendor (signed user tokens etc.). Must still work with whichever user the DevUI switcher selects.
- Hosted vendor only. Never self-host.
- Vendor must have a free tier usable in development. We build the Notification Feed UI ourselves, so the vendor's React components don't matter, but a headless feed API does.
- Sign up for as few services as possible: pick one sensible vendor, then prototype against it. No bake-off.
- There's no mobile app, so "push" means browser web push.
- Default skills for grilling tickets: `grilling` + `domain-modeling`.
```

### 与 `mattpocock/skills` 最新官方源码对照

对照最新 `skills/engineering/wayfinder/SKILL.md`、`docs/engineering/wayfinder.md` 与 `docs/engineering/research.md`：

1. **核心机制 100% 吻合源码规范**：
   - **两阶段建单连边（Create-then-wire）**：先创建子 Issue 拿到真实 ID，再在第二遍写入原生 Blocking 边和交叉引用（防止 `#<n>` 占位符误链到无关 Issue）。
   - **“按名指代（Refer by name）”规则**：`#12` 的 `Decisions so far` 均采用 `[工单完整标题](链接): 一句话结论`，绝不用裸 `#13`、`#14`，保证人类一眼扫清逻辑。
   - **唯一例外于“每会话一张票”的规则**：最新文档明确说明，`research` 工单是唯一允许在绘图会话末尾**批量并行派发**的例外，因为它们是纯 AFK 任务，不阻塞人类。
2. **官方最新文档揭露了本课未暴露的 3 个真实生产暗坑（极重要！）**：
   - **坑 1 — Research 嵌套派生 Bug（[issue #530](https://github.com/mattpocock/skills/issues/530)）**：`/research` 提示词要求起一个后台 Agent，但没限制子 Agent 类型，导致被派出去的 `general-purpose` 子 Agent 读到同一份 Skill 后**又递归派出了第二个、第三个重复 Research Agent**，曾有用户一次调研白烧 450k tokens！调用后务必盯一眼后台任务列表，看到重名任务立刻杀掉。
   - **坑 2 — 删临时分支会打断上下文指针**：最新 `docs/engineering/research.md` 坦承——把调研推到 `research/<name>` 临时分支虽然保持了 `main` 整洁，但**一旦有人按习惯清理远端分支，Issue 里指向该分支的链接就会 404 断链**。
   - **坑 3 — 地图 `Notes` 里的“越权写代码”漏洞**：`wayfinder` 允许在 `Notes` 中覆盖“只规划不编码”的默认规则，而 `Notes` 本身又是 Agent 写的！实测中出现过 Agent 自己在 `Notes` 写了“本地图包含执行”，后续会话直接照单全收开始改生产代码。**每次建完图务必亲自核对 `Notes` 全文！**

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Frontier（决策前沿）** | Wayfinder 地图中所有「开放 + 未被阻塞 + 未被认领」的子工单集合，代表当前已知边界上可直接开干的下一批决策。 | `Todo List`, `Open Issues` |
| **HITL / AFK Ticket** | 区分工单的协作模式：**HITL（Human-in-the-Loop）** 必须经真人实时对话/评审才能关闭（如 `grilling`、`prototype`）；**AFK（Away From Keyboard）** 可由后台 Agent 独立跑完并关单（如 `research`）。 | `Manual / Auto Task` |
| **Context Pointer（上下文指针）** | 地图索引与调研工单中“只写一行结论 + 附链接指向详细工单或 `research/*` 临时分支文档”的低分辨率引用机制，避免每次会话全量装载历史文本。 | 整段粘贴调研报告进 Issue/Map |
| **Throwaway Research Branch（临时调研分支）** | 命名如 `research/<name>`、仅用于存放完整带出处 Markdown 调研报告的远端分支，**推送但不开 PR、永不合并进主干**。 | `Feature Branch`, `Docs Branch` |
| **Notification（Cadence 术语）** | Cadence 发送给某人的消息，用于告知对方“某件与他相关的事情已经发生”。 | `Alert`, `Message`, `Activity` |
| **Notification Feed（Cadence 术语）** | 用户在 Cadence 应用内部查看所有 `Notification` 的入口/界面区域。 | `Inbox`, `Activity feed` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **广度优先绘图的核心纪律是“克制好奇心”**：绘图会话只定终点、划边界、建第一层清晰的票、把模糊的留在迷雾——**任何具体方案的争论都留到对应的 `grilling` 工单里开干净上下文再谈**。
2. **Research 解决“事实”，Grilling 解决“权衡”**：哪怕 `#13` 调研工单给出了“推荐 Knock”的强结论，它依然只阻塞 `#16`（*Pick the notification vendor*）而不是替人类直接拍板——因为 `$250/mo` 价格台阶与额外配 Firebase FCM 是业务权衡，不是纯技术事实。
3. **前期沉淀的 `GLOSSARY.md` 会在 Wayfinder 阶段爆发巨大杠杆**：无需重复解释角色和业务状态，Agent 第一轮就能用精确的领域语言切出高质量工单。
4. **“No Bake-off” 是务实工程品味**：AI 很喜欢建议“两家都接一遍做对比实验”，但注册账号、配环境变量、删测试数据的现实摩擦成本全在人身上；除非选型极难逆转且文档含糊，否则“挑一家靠谱的直接原型验证”远更划算。

### 绘图会话结束后的 5 分钟人工审核清单
- [ ] **核对 `Destination`**：确认写的是整张地图的终点（如 Spec），且无隐藏范围扩张。
- [ ] **逐行审阅 `Notes`**：确认没有混入允许 Agent 直接写业务代码的异常条款，且你刚才的每次反驳（如 `No bake-off`、自写 UI）都被准确固化。
- [ ] **检查工单标题是否全为“问题”**：凡是长得像“实现 XXX 模块”的工单，说明 Agent 滑坡进了实施规划，必须打回重写或移到 Map 下游。
- [ ] **盯一眼后台任务列表**：确认每个 `research` 工单只跑了 **1 个**后台子 Agent（防范 `#530` 递归嵌套烧 token）。
- [ ] **抽检 2–3 条调研引用链接**：`research` Skill 没有自动域名白名单，随机点开报告里的 2 个官方链接核对确为第一手文档，防止被二手博客误导。

---

## 🔍 批判性思考 & 时效性提醒

- **关于调研数据的时效性（`2026-10-07` 快照）**：
  本课 `#13` 产出的 5 家通知供应商定价与功能矩阵（Knock `$250/mo` 起步、Novu 静态 HMAC 无过期、MagicBell 免费 1K、SuprSend 免费档无偏好）只代表调研当天的快照。正如官方 `docs/engineering/research.md` 所强调的：**Research 产出的是短保质期事实（Short-lived facts），绝对不要当成永久真理合并进主干文档**；在你的真实项目中运行 `/wayfinder` 时，务必让子 Agent 重新拉取当下最新官方文档。
- **单人 vs 团队场景下 `research/*` 分支的治理权衡**：
  在有 CI/CD 分支清理机器人或分支命名门禁的企业仓库里，保留永不合并的 `research/*` 远端分支可能会触发告警或被误删（导致 Issue 里的 Context Pointer 404）。如果是受控企业仓，可以把完整调研文件转存到独立知识库/Wiki/Issue 附件，或直接提交到仓库 git 历史中的某个 tag/gist，兼顾“不污染 `main`”与“永不断链”。
- **为什么 Matt 没当场在同一个会话里顺手把 `#15` 也聊完？**
  虽然此时会话上下文才用了约 `5%`（`51.1k`），看似余量还很大，但下一课 `023` 会专门点明 Wayfinder 的铁律：**一次会话只干一件事（绘图完就停，下一张决策工单必须 `/clear` 重开干净上下文）**——防止绘图期的琐碎讨论污染单张决策工单的注意力权重。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wayfinder/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- [mattpocock/skills — `skills/engineering/research/SKILL.md` 与 `docs/engineering/research.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/research.md)
- 上一课：[021 - Chart The Map（绘制 Wayfinder 地图）](./021-chart-the-map-绘制Wayfinder地图.md)
- 下一课：[023 - Grilling Ticket（拷问决策工单）](./023-grilling-ticket-拷问决策工单.md)
