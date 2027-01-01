# 026 - Grilling Ticket 2 Solution（拷问决策工单 2 实战解答：Knock 选型与地图动态生长）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `026 Grilling Ticket 2 Solution.mp4` |
| **视频时长** | `03:23` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/wayfinder`, `grilling`, `domain-modeling`, `wayfinder:prototype` |
| **前置 / 关联课次** | 上一课：[025 Grilling Ticket 2](./025-grilling-ticket-2-拷问决策工单2.md) ｜ 下一课：[027 Task Ticket](./027-task-ticket-任务型工单与Wizard技能.md) |
| **一句话结论（TL;DR）** | 一场 3 分半高密度 `/wayfinder` 选型实战：Matt 敏锐拒绝在“错位保真度（Wrong Fidelity）”下纸面锁死 Knock，借 Agent 揪出隐藏的 Firebase/邮件次生注册依赖，并现场把纯技术可行性拆成一张带 4 条硬验收标准的微型原型工单 `#21`（预设 Courier 兜底），生动示范 Wayfinder 地图如何随决策动态生长（`3/8` → `4/9`）并重排阻塞边。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课仅 `03:23`，节奏极紧、没有废话。三家供应商对比数据、两轮问答（Q1–Q6）和最终依赖图变动看本文档即可完整吸收；但仍有**两处约 1 分钟的思考直觉切片**值得按时间戳跳看：
  1. **对抗 AI 的“过早收敛”**：Q1 里 Agent 建议直接 `Commit to Knock`，Matt 立刻踩刹车，点出 **“making a decision at the wrong fidelity（在错误的保真度上做决定）”**——在没注册、没动手跑通原型前，任何纸面选型都只能是「优先试跑」而非「永久承诺」。
  2. **亲眼看 Wayfinder 地图如何“活过来”**：后半段能直观看到 Agent 主动把技术可行性验证（`#21`）从视觉交互原型（`#19`）中剥离出来，写死 4 条可判定的验收标准、重排依赖边把无耦合的 `#18` 释放回 Frontier，让地图从 `3 / 8` 动态长成 `4 / 9`。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:09` | 清空上下文并输入 `wayfinder with issue #16` | 可跳过，常规起手式 |
| `00:09–01:43` | **建议跳看**：Q1 提出“错位保真度”拒绝锁死 Knock + Q2 撞见 Firebase/Email 隐藏注册项 + “感受迷雾”金句 | 体会高频用 Wayfinder 时如何通过对话把看不见的次生依赖“逼出来” |
| `01:44–03:23` | **建议跳看**：Q4–Q6 拆分原型工单 `#21`、设定 Courier 兜底、重排依赖图并展示更新后的 `#12`（`4 / 9`） | 直观理解 **Prototypemaxxing** 与动态扩展地图的核心体感 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 75 秒读完这一节，即可拿走这 3 分半实战课的全部信息量。

- **背景与要解决的问题**：接上一课 `025`，基于已完成的前置调研 `#13`（供应商）与 `#14`（Web Push 可达性），在干净会话里解决 `#16`（*Pick the notification vendor*），拍板到底选哪家托管通知供应商进入下一步。
- **核心观点与判断法则**：
  1. **警惕“错位保真度（Wrong Fidelity）”决策**：因 `#14` 已把 Email 定为默认站外通道、Web Push 降为可选，MagicBell 原生 Web Push 优势大降（且免费仅 1K 次/月，开发期 seed + 测试就不够用），候选收敛为 **Knock**（10K/月免费、RS256 强制签名、分类×通道偏好、最成熟 Headless Feed API，短板是 Web Push 依赖 FCM 且付费起跳 `$250/mo`）vs **Courier**（Scoped 过期 Token、主题×通道偏好、`$0.005`/次按量付费无悬崖，Web Push 同样需 FCM/OneSignal）。但 Matt 拒绝在纸面上永久绑定 Knock——**先试跑、看原型手感，不合意就调头**。
  2. **主动暴露并延后“次生服务注册”**：虽然 `Notes` 要求尽量少注册服务，但 Agent 指出无论选哪家，**Web Push（需另建 Firebase 项目走 FCM）和生产 Email（需另接 Resend/Postmark/SendGrid）都需要第二个账号**。决策是精准延迟：`#17` 只配 Knock，等 `#18` 确定 v1 真要上 Email 或 Web Push 再衍生对应注册工单。
  3. **用“薄抽象接缝（Thin Seam）”化解定价悬崖**：v1 仅 7 类低频用户行为触发通知（1 条同时推 Feed + Email 算 2 条消息），10K/月足够覆盖开发与早期生产；把触发代码收口在薄接缝后即可控住未来切换成本，无需被 `$250/mo` 远期悬崖绑架当下选型。
  4. **拆小原型 + 写死客观验收门槛**：将纯技术可行性验证拆成独立小工单 **`#21`（*Does Knock hold up against Cadence?*）**，写死 4 条全过才算通过的验收项（RS256 + DevUI 切人、Node SDK 实发 1 条进 Feed、Headless API 列表/未读/已读、默认关闭的分类×通道偏好），任一失败直接切兜底方案 **Courier**（且在 Knock 失败前绝不提前注册 Courier）。
  5. **Wayfinder 地图不是静态计划**：随着 `#16` 关闭并动态生出 `#21`，父地图 `#12` 从 `3 / 8` 变为 `4 / 9`，同时把原本误标受阻的 `#18` 解放回 Frontier。
- **关键实战回放**：`/clear` + `wayfinder with issue #16` → 第一轮 Q1–Q3（把“永久选定 Knock”修正为“暂定试跑”、延后 Firebase/Email 注册、接受 `$250/mo` 悬崖）→ 第二轮 Q4–Q6（从 `#19` 拆出 4 条验收标准的 `#21`、定 Courier 兜底、重连依赖 `#17 → #21 → {#19, #20}` 并释放 `#18`）→ 关闭 `#16` 并刷新 `#12` 至 `4 / 9`。
- **最容易漏掉的隐形细节 / 金句**：Matt 在 `01:26` 谈起隐藏的 Firebase/邮件注册依赖时说道：*"I always feel like whenever I'm running Wayfinder, I can feel the fog in front of me... sometimes you can only figure this stuff out by talking about it, by working it out."*——你以为自己已经在做最后拍板，其实只要一深挖就会撞到原本压根没意识到的迷雾（比如连 FCM 要建 Firebase 项目都是拷问时才意识到的）。

---

## 🧠 核心脉络与深度拆解

### 1. 第一轮拷问（`00:09–01:43`）：破除“纸面锁定”，揪出隐藏依赖

Matt 清空上一会话上下文，用极简一句 `wayfinder with issue #16` 启动工单。Agent 读取 `#12` 地图及 `#13`、`#14` 调研结论后，一次性抛出三道直击要害的问题（Q1–Q3）：

1. **Q1 — 要不要直接敲定 Knock？（`00:09–00:39`）**
   - **前置事实联动**：因为 `#14` 已经把 Email 定为默认站外通道、Web Push 降格为可选，MagicBell 最大的卖点（原生 Web Push）权重骤降，而其免费层仅 `1K deliveries/month` 的短板立刻变得致命（本地 seed 数据和自动化测试一跑就超限）。
   - **Agent 推荐**：选 Knock，因其在 **Headless Feed API** 与 **Category × Channel 偏好模型** 上比 Courier 更成熟，而这两项直接决定下游 `#19`、`#20` 的形态。
   - **Matt 的工程直觉纠偏（Wrong Fidelity）**：Matt 没有顺势点同意，而是敏锐指出——现在就宣称“永久锁定 Knock”是在 **错误的保真度（wrong fidelity）** 上做决定。**文档上的参数永远替代不了亲手注册、写两行 SDK、看真实响应的手感**；正确姿态是“先拿 Knock 试跑原型，保持开放心态，不对劲随时掉头”。

2. **Q2 — 供应商背后绑定的“隐藏注册账号”（`00:40–01:16`）**
   - Agent 主动把父地图 `Notes` 里的约束（*"sign up for as few services as possible"*）与现实做了交叉碰撞，点出两个无论选谁都绕不开的次生账号：
     - **Web Push** → Knock 必须走 **FCM（Firebase Cloud Messaging）**，意味着必须额外建一个 Firebase 项目（Matt 现场坦言自己之前甚至不清楚 FCM 到底是什么、还要另开 Firebase，觉得挺烦人）；
     - **生产 Email** → Knock、Courier、MagicBell 三家**都不自带生产发信**，全都要你自己另接邮件供应商（Resend / Postmark / SendGrid）。
   - **决策——延迟绑定（Defer）**：`#16` 只决定通知主引擎 Knock，`#17` 也只注册 Knock 一家；至于 Firebase 和邮件供应商，全部押后到 `#18`（*Which channels does each Notification go out on?*）确认 v1 确实需要对应通道后，再按需新建工单。

3. **Q3 — 能否接受 Knock `$250/mo` 的付费悬崖？（`01:16–01:25`）**
   - **账本拆解**：v1 只有 7 类用户触发型通知；Knock 免费层 `10K messages/month` 按“每发一个通道计 1 条”计算（例如同时推 Notification Feed + Email = 2 条）。
   - **决策逻辑**：10K/月足以轻松覆盖整个开发期与早期生产流量；更重要的是，只要在 Cadence 代码里用一层**薄接缝（Thin Seam）**包住通知触发逻辑，未来真撞到付费悬崖时切换供应商的重写成本就完全可控——**不要让远期定价反过来拖累当下的开发体验与 API 契合度**。

### 2. 第二轮拷问（`01:44–02:39`）：把原型拆成可证伪的最小闭环

正是因为 Matt 在 Q1 坚持“先原型验证、不纸面锁死”，Agent 立刻顺着这个决定在第二轮展开 Q4–Q6，把“试跑 Knock”彻底工程化：

1. **Q4 — 这个原型到底要证明什么？（`01:44–02:11`）**
   - 地图里原本已有一张 `#19`（*What does the Notification Feed look like in Cadence?*），但它的焦点是**前端 UI 与交互布局**，而非供应商技术适配度。
   - Agent 提议把两者解耦，新开一张更小、目标单一的原型工单 **`#21` *Does Knock hold up against Cadence?***，并列出 **4 条非黑即白的通过门槛**（必须全部满足，否则推翻选型）：
     1. 服务端能为 `DevUI` 切换器选中的任意用户签发 **RS256 用户 Token**，Feed 端能用其鉴权，且切人时 Feed 随之切换；
     2. **Node SDK** 能触发一条真实的目录通知（例如给提问者发 `Discussion Reply`）并成功出现在目标用户的 Feed 中；
     3. **Headless Feed API** 能完整覆盖拉取列表、查询未读数、标记已读/已查看（read/seen）；
     4. **Category × Channel 偏好模型**能表达“默认关闭、按需开启（opt-in）”的规则（例如新 `Enrollment` → `Instructor`）。
   - Matt 非常认可“拆成两张小原型工单”，指出颗粒度小了之后甚至具备在独立 `git worktree` 中并行推进的潜力。

2. **Q5 — 如果 Knock 挂了，兜底选谁？（`02:11–02:17`）**
   - 直接定死 **Courier** 为唯一 Fallback（Scoped 过期 Token + Topic×Channel 偏好 + `$0.005`/次按量计费），但严格执行“仅当 Knock 原型不通过时才注册”，守住“少注册账号”的底线。

3. **Q6 — 哪些工单必须等原型，哪些可以立刻开工？（`02:17–02:33`）**
   - 精准重连依赖图：
     - `#17`（注册 Knock 配开发密钥）→ 阻塞 `#21`（验证 Knock 是否扛得住）；
     - `#21` → 阻塞 `#19`（Feed 外观基于 Knock Headless API）与 `#20`（偏好设计基于 Knock 分类×通道模型）；
     - **`#18`（各通知走哪些通道）不依赖任何具体供应商**，直接解绑并留在 **Frontier** 上。

### 3. 活的地图：从 `3 / 8` 动态长成 `4 / 9`（`02:39–03:23`）

回到父地图 `#12`，子工单计数从开场时的 `3 / 8` 变成了 **`4 / 9`**（`#16` 关闭、`#21` 新建并打上 `wayfinder:prototype` 标签）。Matt 结尾点明全课最核心的方法论洞察：

> **Wayfinder 地图不是一开始写死就不再动的静态计划表——随着你在迷雾中每走一步、每做一个决定，地图会动态扩展、拆出新工单、重连阻塞边，一步步把原本模糊的终局照亮。**

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 三家托管通知供应商关键维度对比（Q1 / Q3 / Q5 决策依据）

| 供应商 | 免费额度 | 用户鉴权机制 | 偏好模型 | Web Push 支持 | 付费门槛 | 本课定位 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Knock** | `10K msgs/mo`（按通道计次） | 强制 **RS256** 签名用户 Token | Category × Channel（最契合） | 需另接 **FCM**（Firebase） | 跳崖至 `$250/mo` | **首选试跑对象**（Headless Feed API 最成熟） |
| **Courier** | 有开发免费层 | Scoped 过期 Token | Topic × Channel | 需另接 FCM 或 OneSignal | 按量 `$0.005/send`（无悬崖） | **预设 Fallback**（仅当 `#21` 失败才注册） |
| **MagicBell** | 仅 `1K deliveries/mo` | 支持 | 支持 | 原生支持 Web Push | 免费层在开发测试期即告急 | **淘汰**（`#14` 降级 Web Push 后优势消失） |

### 2. Matt 两轮真实 Steering Prompts 原文

**Round 1（`01:24` — 拒绝过早锁死 + 延后次生注册 + 接受定价）：**
```text
I think that we can really only commit to Knock once we've seen a prototype, and so I'm happy to give it a go first of all. But I think we should still keep our mind open and maybe change direction if Knock isn't the thing that we actually want. For question two, I agree. Let's put off any service sign up until we actually know it's required. For question three, yes, I'm fine with that pricing.
```

**Round 2（`02:33` — 确认拆分双原型 + Courier 兜底 + 依赖重排）：**
```text
I agree with your recommendation for question four. Let's have two prototype tickets. For question five, career sounds fine as a fallback. Yep, your recommendation sounds fine.
```
*(小花絮：Matt 使用语音输入，“Courier”被误转成 `career`，但前沿模型结合上下文毫秒级纠偏，最终准确写入了 **Courier**。)*

### 3. `#16` 关闭后的新依赖拓扑（地图从 `3/8` 扩展至 `4/9`）

```mermaid
flowchart LR
    subgraph Closed ["已关闭 (4)"]
        I13["#13 供应商调研"]
        I14["#14 Web Push 调研"]
        I15["#15 通知目录"]
        I16["#16 选定供应商"]
    end

    subgraph Frontier ["当前 Frontier (2 · 可立即认领)"]
        I17["#17 注册 Knock 与开发密钥 (task)"]
        I18["#18 各通知走哪些通道 (grilling)"]
    end

    subgraph Blocked ["阻塞中 (3)"]
        I21["#21 Knock 适配原型验证 (NEW · prototype)"]
        I19["#19 Notification Feed UI 原型"]
        I20["#20 通知偏好机制"]
    end

    I13 --> I16
    I14 --> I16
    I16 --> I17
    I17 --> I21
    I21 --> I19
    I21 --> I20
```

### 4. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `skills/engineering/wayfinder/SKILL.md` 与 `docs/engineering/wayfinder.md`：

- **高度一致的核心机制**：
  - `wayfinder/SKILL.md` *Work through the map* 第 5 步明确要求：**解决完一张工单后，立即追加新浮现的工单（先创建、再二遍连线 `create-then-wire`），并修正受影响的阻塞边**——本课现场新增 `#21`、把 `#18` 移回 Frontier、让 `#21` 串联起 `#17` 与 `#19/#20`，就是该步骤的标准示范。
  - `docs/engineering/wayfinder.md` 用了一个极为传神的词总结这种哲学：**Wayfinder is "prototypemaxxing", not "planmaxxing"**——对抗“画了 27 张瀑布工单到第 13 张全废掉”的唯一解药，就是像本课这样积极用便宜、具体的原型（`#21`）在写生产代码前验证不确定性。
- **官方最新文档补充的隐蔽风险（与本课高度相关！）**：
  - 官方 FAQ 明确指出一个尚未完全修复的缺陷：**一旦某张已关闭工单的决策后来被推翻，Agent 默认往往不会主动推翻它，而是“绕着错误决策继续打补丁”**。本课在 `#21` 工单正文里提前写死 **“4 条检查任一失败即重开选型并切换 Courier”**，正是预防 Agent 盲从历史 `Decisions so far` 的关键护栏。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Wrong Fidelity（错位保真度决策）** | 在仅有纸面文档、缺乏真实动手或原型反馈的低保真阶段，过早对高不确定性技术选型做出永久性承诺的决策失误。 | `Premature Optimization`（范围不同） |
| **Prototypemaxxing（原型驱动探路）** | Wayfinder 的核心策略（与 `Planmaxxing` 相对）：拒绝在纸面上过度规划下游细节，而是尽早派生小型、带客观验收条件的原型工单，用真实代码和外部 API 反馈驱动地图演进。 | `Waterfall Planning`, `Planmaxxing` |
| **Thin Seam（薄抽象接缝）** | 业务代码与外部第三方服务之间刻意保持的一层薄隔离边界，用于将未来更换供应商时的重写范围控制在局部，避免定价或选型变化引发全局地震。 | `Heavy Abstraction Layer` |
| **Fallback Vendor（兜底供应商）** | 在主选方案进入原型验证前即预先确认的次优候选（本课为 Courier），仅在主选未能通过客观验收项时才触发注册与切换。 | `Multi-vendor Setup` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **外部选型绝不在纯文字阶段“永久锁死”**：把「选定 X」改写成「拿 X 跑一个 4 条可证伪指标的最小原型 + 写死兜底方案 Y」，既符合 No bake-off 的效率要求，又彻底消灭了纸面误判风险。
2. **用“次生账号审计”守住系统复杂度**：选任何第三方 SaaS 前，务必让 Agent 追问“它背后还偷偷要求注册哪些配套服务（如 FCM、独立 SMTP/发信商）？”，并将非当下必需的账号注册后置到真正拍板对应功能之后。
3. **把“技术可行性原型”和“UI 视觉原型”拆开**：一张原型工单只验证一类风险（`#21` 验 Knock 后端/SDK/偏好/签名，`#19` 验 Feed 视觉交互），验收标准立刻变得清晰可测。
4. **允许地图长出新节点、也敢给旧依赖边松绑**：发现 `#18` 其实不依赖供应商就立刻把它从阻塞列表释放回 Frontier，让并行度与真实逻辑保持一致。

### 可直接复用的选型拷问 Prompt 模板

```text
在最终承诺采用 <候选供应商 A> 之前，先按以下 4 点和我对齐：
1. 隐藏依赖：接入它是否会强制引入额外的第三方账号/基础设施（如 Firebase、独立邮件商、独立队列）？哪些可以延后到确定需求后再签？
2. 账单与接缝：按我们当前核心场景估算免费层能撑多久？如果未来触及付费悬崖，我们能否用一层 Thin Seam 控住换型成本？
3. 最小可行性原型：请单独拆出一张小型 prototype 工单，列出 3–5 条必须全部通过的客观技术验收项（不要和 UI 视觉设计混在同一张工单里）。
4. 明确兜底：如果任一验收项失败，次选 Fallback 是谁？在主选失败前绝不提前注册次选。
```

---

## 🔍 批判性思考 & 时效性提醒

- **关于“并行跑原型（git worktree）”与“实际依赖边”的一处微妙张力**：
  Matt 在 `01:59` 兴奋地提到拆出两张小原型工单后可以放到不同 `git worktree` 里并行推进；但到 `02:25`（Q6）时，他又接受了 Agent 的建议让 `#21`（Knock 验证）阻塞 `#19`（Feed UI）——这意味着两者实际上**变成了串行**。这给了我们一个很实际的工程启发：如果你真的想让前端 UI 原型与后端供应商验证并行，UI 原型必须基于假数据/接口契约（Mock）独立先行；一旦 UI 原型直接绑定真实 SDK，它就天然受阻于技术验证，无法并行。
- **语音口述（Voice-to-Text）对抗 Grilling 疲劳的隐藏技巧**：
  官方文档 `docs/engineering/wayfinder.md` 里，社区抱怨最多的问题之一就是“多轮 Grilling 让人决策疲劳”。本课提供了一个极实用的细节观察：Matt 全程用语音口述回复，甚至连 `Courier` 被错转成 `career` 都懒得改直接发送——把精力 100% 留给判断与取舍、把文字纠错丢给大模型上下文，能把 3 分钟的高密度问答体验变得非常顺滑。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wayfinder/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`（含 Prototypemaxxing 与动态改图说明）](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[025 - Grilling Ticket 2（拷问决策工单 2）](./025-grilling-ticket-2-拷问决策工单2.md)
- 下一课：[027 - Task Ticket（任务型工单与 Wizard 技能）](./027-task-ticket-任务型工单与Wizard技能.md)
