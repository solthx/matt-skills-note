# 034 - Spec → Implement Solution（从 Spec 到实现实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `034 Spec → Implement Solution.mp4` |
| **视频时长** | `11:39` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/clear`, `/to-spec`, `/to-tickets`, `/implement-spec`, `/tdd`, `/code-review`, `/compact`, `/writing-for-agents`, `/wizard` |
| **前置 / 关联课次** | 上一课：[033 Spec → Implement](./033-spec-to-implement-从Spec到实现.md) ｜ 下一课：[035 Grill vs Wayfinder vs Ship First](./035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md) |
| **一句话结论（TL;DR）** | 模块 2 最具冲击力的全链路交付实录：完整解剖 `/to-spec #12`（61 条用户故事）→ `/to-tickets`（手压 `12 → 8` 张并发切片）→ 无人值守 2 小时 5 路 Worktree 并行实现与双轴 `/code-review` 抓出 15 处真实缺陷，更在下半场示范如何用 **`/compact` 承接上下文、推翻手动 Wizard 改写 Management API 脚本、用 `/writing-for-agents` 固化 Skill 并放权 Agent 跑出 Hill-Climbing 调试闭环**，最终真机浏览器一次验通。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- 这 11 分半是整个模块 2（跨会话规划与自主交付）的**巅峰收官战**，含金量极高、强烈建议亲眼看原片。它打破了“自主 Coding Agent 要么是玩具 Demo、要么完全不可控”的刻板印象，呈现了四大只看摘要会损失体感的关键现场：
  1. **真实的 2 小时多 Worktree 编排复盘（`02:55–05:17`）**：亲眼看编排器如何先读原型分支写共享笔记、如何中途发现 `.claude` worktree 导致 Vitest 重复采集测试并在下一张票顺手修掉、如何 5 路并发推进并在最终由双轴 `/code-review`（Standards + Spec）揪出 15 个真问题（包含会擦除未展示偏好分类的高危 Bug）。
  2. **拒绝人肉运维的临场反杀（`05:18–07:31`）**：Agent 交出一份让人类手动跑的 `knock-wizard.sh`，Matt 直接追问出 Knock Management API，并用 **`/compact`（`122.1k → 0`）替代 `/clear`** 保留 PR 记忆、写出共享单一真相源的推送脚本，紧接着调用 `/writing-for-agents` 写成一个 30 行项目 Skill 留给未来的 Agent。
  3. **教科书级 Hill-Climbing Loop（`08:01–09:18`）**：本地跑脚本撞上 `422 invalid_params` 后，Matt 不自己改代码，而是把脚本执行权和完整报错交回给 Agent——看它如何自动修载荷、验幂等、再用 `curl` 逐一打通 8 个真实 Knock Workflow。
  4. **真机跨角色浏览器 QA（`09:19–11:39`）**：直观验证“高保真原型锁铃铛 UI + 低保真口述放手做 `/settings`”的混合保真度交付效果。
- 若时间紧张，可跳过 `00:35–01:44`（逐段滚动朗读 Spec `#23` 文本，下方已完整结构化），直接从 `01:44` 看起。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:35` | `/to-spec #12` 自动拉取 `#13–#22` 并先和 Matt 敲定测试 Seam | 看 `/to-spec` 如何仅用 1 分半、`56k` token 压平整张地图 |
| `00:35–01:44` | 逐屏浏览生成的 Spec Issue `#23`（61 条用户故事、8 类通知目录、原型链接） | *可跳过*——全部业务规则与目录清单已在下方完整还原 |
| `01:44–02:41` | `/to-tickets` 初稿 12 张票 → Matt 凭直觉压成 8 张（含 5 路可并发拓扑） | 体会“人对过度拆分说不”的把关直觉 |
| `02:55–05:17` | **核心复盘**：2 小时无人值守 `/implement-spec 23` 全过程 + 双轴 `/code-review` 抓出 15 处真问题 | **必看**：看 Worktree 编排、Vitest 误采自纠、Standards/Spec 双轴评审威力 |
| `05:18–09:18` | **全场最高能**：推翻 `knock-wizard.sh` → `/compact`（`122.1k → 0`）→ 写单真相源脚本 + `/writing-for-agents` Skill → `422` 报错触发自主 Hill-Climbing Loop | **绝对必看**：高频 Agent 工程师最该吸收的四连招 |
| `09:19–11:39` | 真机浏览器 DevUI 跨角色实测通知流、深链跳转、开关生效 + 混合保真度复盘 | 验证端到端成品质量与“混合保真度策略” |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 11 分半视频的全部核心信息量。

- **背景与要解决的问题**：接续 [033](./033-spec-to-implement-从Spec到实现.md)，把已完成 10/10 决策票的 Wayfinder Map `#12`（Cadence 站内通知系统，托管于 Knock）通过 `/to-spec` → `/to-tickets` → `/implement-spec` 全自动落地成可验收的真实功能。
- **核心观点与判断法则**：
  1. **`/to-spec` 先钉 Seam 再压平地图（`#23`）**：尽管 `/to-spec` 并不内置 Wayfinder 概念，它依然顺着 `#12` 抓回 `#13–#22` 全部决策票，先与 Matt 敲定测试接缝（自有 `Notifications` Server Port + Knock / In-memory Fake / No-op 三适配，并从路由抽离 Enrollment/Seat claim/Comments 服务、合并重复 `createComment`），随后 1 分 28 秒输出 61 条用户故事的 Spec `#23`（含 `prototype/knock-spike` 与 `prototype/notification-feed` variant A2 指针），本质上是在给实现子 Agent“喂饭（spoon-feeding）”。
  2. **`/to-tickets` 必须由人纠偏颗粒度（`12 → 8`）**：Agent 默认偏爱拆得太碎，Matt 直接要求 *"Can you cut these down to eight?"*，得到极其干净的 DAG：`#24` Prefactor → `#25` Tracer Bullet → `#26–#30` 五路并行 → `#31` Opt-in Enrollment。
  3. **`/implement-spec 23` 无人值守 2 小时 ≠ 盲飞，而是多层护栏协同**：探索子 Agent 先把原型笔记存到共享目录 `cohort-005-notes`；编排器在 `#24` 后发现 Vitest 误扫了 `.claude` worktree 里的重复测试，立刻让 `#25` 修 Vitest 配置（434 测通过）；`#26–#30` 5 路独立 Worktree 并行合入 `feature/notifications`；最后双轴 `/code-review`（Standards + Spec）一口气扫出 **15 处真实缺陷**（含覆盖其他偏好分类的严重 Bug、`GLOSSARY.md` 硬违规与 4 类 Fowler 代码异味），由独立 Fix 子 Agent 一次修复。
  4. **绝不替 Agent 做它自己能自动化的运维（Wizard → Management API + `/compact` + Skill）**：面对 Agent 交付的手动脚本 `knock-wizard.sh`，Matt 追问出 Knock Management API；随后用 **`/compact`（而非 `/clear`）** 将上下文从 `122.1k` 压到 `0`（甩掉子 Agent 噪音、保住 PR 记忆），驱动 Agent 写出共享 `KNOCK_WORKFLOWS` 单一真相源的 `scripts/push-knock-workflows.ts`（497 测通过），并立刻用 `/writing-for-agents` 写成 ~30 行 `.agents/skills/knock-workflows/SKILL.md` 固化团队记忆。
  5. **Hill-Climbing Loop（爬山调试闭环）**：跑脚本遇 `422 invalid_params` 报错时，把**完整报错真相** + **安全可反复执行的按钮**交给 Agent（*"Can you run it yourself and debug?"*），它就会自动修正载荷、验证幂等性，并用 `curl` 把 8 个真实 Knock Workflow 全部打通。
  6. **混合保真度策略（Mixed-Fidelity Strategy）**：关键交互界面（通知铃铛 Popover）用高保真原型锁死样式，辅助功能（`/settings` 偏好卡片）留低保真约束让 Agent 发挥创造力。
- **关键实战链路回放**：`/clear` + `/to-spec #12`（敲定 Seam → `#23`）→ `/to-tickets`（手压 `12 → 8`）→ `/clear` + `/implement-spec 23`（探索原型 → `#24` Prefactor → `#25` Tracer Bullet + 纠偏 `.claude` worktree → `#26–#30` 5 路并发 → `#31` → 双轴 `/code-review` 修复 15 项缺陷）→ 否决手动 `knock-wizard.sh` → `/compact`（`122.1k → 0`）→ 写单真相源推送脚本 + `/writing-for-agents` 固化 Skill → 配 `KNOCK_SERVICE_TOKEN` → 碰 `422` 放权 Agent 爬山打通 8 个真实 Workflow → `localhost:5175` 跨角色浏览器 QA 一次通过。
- **最容易漏掉的隐形细节**：
  - **Vite 环境变量暗坑**：`.env` 中不带 `VITE_` 前缀的变量在开发态不会自动注入 `process.env`，服务端必须显式调用 `process.loadEnvFile(".env")`；
  - **Worktree + Vitest 暗坑**：开多 git worktree 时，根目录 Vitest 若未排除 `.claude/`，会把每个 worktree 里的测试重复收集执行；
  - **偏好更新的静默数据毁损 Bug**：Spec Review 抓出 `/settings` 保存偏好时若不 merge 而直接覆盖，会把当前角色隐藏的分类与未来 `email` 渠道全擦掉（直接违背 User Story 61）。

---

## 🧠 核心脉络与深度拆解

### 1. `/to-spec #12`：先锁测试 Seam，再把整张地图压平为 Spec `#23`（`00:00–01:44`）
- **无需内建 Wayfinder 知识也能无缝拉取**：Matt `/clear` 后运行 `/to-spec` 并传入 `#12`。虽然 `/to-spec` 本身不知道 Wayfinder 的存在，但它顺着 Issue 引用自动抓回了 `#13–#22` 全部 10 张决策子票。
- **最关键的前置确认——测试接缝（Seams）**：在动笔写 Spec 正文前，Agent 先抛出架构与测试接缝方案，给人类一次极廉价的把关窗口：
  - **核心 Seam**：新建 Cadence 自有的服务端 `Notifications` Port，挂载 `Knock`、内存 `Fake`、`No-op` 三个适配器，像 `db` 和 `now` 一样依赖注入给业务 Service；
  - **前置抽离服务**：将原本散落在路由里的 Enrollment、Seat claim、Comments 抽成独立可测 Service，并把代码库中重复的两份 `createComment` 合并为一；
  - **诚实划定测试边界**：Knock 真实适配器与前端 Feed UI 不进 Vitest，改用真实 Knock 环境手工核验。
- **极简确认与产出**：Matt 只回复了一句 `That seam looks good to me.`。全程仅耗时 `1m 28s`、消耗 `56.0k` tokens（`6.0%` 上下文），Agent 自动创建缺失的 `ready-for-agent` 标签并发布 GitHub Issue **`#23`（`PRD: In-app Notifications for Cadence`）**（并诚实提醒：尚未从 `#12` 反向回链到 `#23`）。
- **Spec `#23` 核心内容拆解（61 条用户故事）**：
  - **5 大痛点**：`Student` 查退款状态、`Platform Admin` 找待审 `Open Refund Request`、`Team Admin` 追踪席位认领与余量、`Instructor` 漏看 `Discussion Question`、`Student` 漏看 `Discussion Reply`（此前站外唯一信号只有 Postmark 退款邮件）。
  - **厂商与存储**：全部通知状态托管于 Knock（**Cadence 数据库零 Schema 变更**），接受免费档 10K 消息/月与 \$250/月阶梯价；4 个环境变量（`KNOCK_PUBLIC_API_KEY`、`KNOCK_SECRET_API_KEY`、`KNOCK_SIGNING_KEY`、`KNOCK_FEED_CHANNEL_ID`，开启 Enhanced Security）；因 Vite 开发态不向 `process.env` 暴露无 `VITE_` 前缀变量，服务端显式调 `process.loadEnvFile(".env")`。
  - **核心触发准则与 8 类通知目录**：
    > **核心准则**：*A Notification is about something that concerns the recipient and was caused by someone else, or by the system. The one exception is confirming a request that waits on someone else's decision.*
    - 8 类通知涵盖 4 类角色（见下方表格），其中仅 `Enrollments`（发给讲师的新注册提醒）默认 **Off（opt-in）**，其余全默认 **On**。
  - **偏好、用户同步与前端 Port**：
    - `/settings` 位于 Profile 下方的 Notifications 卡片按角色与资产动态显隐开关（如持有 ≥1 笔 `Purchase` 才显示 `Refund Request updates`、≥1 份 `Team Licence` 的 `Team Admin` 才显示 `Seat claims`、`Discussion Replies` 永远显示）；被隐藏的开关保持默认值；前端乐观更新 + 后端 `zod` 校验 + 失败 Toast；
    - 用户同步在注册、`/settings` 改名、`Platform Admin` 编辑用户、seed 及一次性 backfill 脚本中触发，同步 `name`、`email`、`avatar`（`users.avatarUrl`），不同步 role，失败捕获打日志；
    - Client Feed Port 封装游标分页、未读角标、单条已读、全部已读、全部已见与实时 Socket 订阅，底层 `@knocklabs/client` 使用 RS256 签名 Token（`sub` = 当前 DevUI 选中的 Cadence user id）。
  - **原型指针**：显式回链 `#15/#18/#19/#20/#21/#22` 与两个原型分支 `prototype/knock-spike`、`prototype/notification-feed`（UI 变体 A2），并强制约束全篇使用 `GLOSSARY.md` 术语。

### 2. `/to-tickets`：手压颗粒度 `12 → 8`，构造高并发 DAG（`01:44–02:41`）
- **抵抗 LLM 过度拆分本能**：在同一上下文窗口直接运行 `/to-tickets`，Agent 初稿拆出约 12 张小票（含 5 张可并行）。Matt 凭工程直觉喊停：**`Can you cut these down to eight?`**——既保持每张票装得进单次干净会话，又避免过多碎片票增加合并与编排开销。
- **最终落盘的 8 张子工单拓扑（`#24–#31`）**：
  ```mermaid
  flowchart LR
      T24["#24 Prefactor\n(Comments/Enrollment/Seat Services)"] --> T25["#25 Tracer Bullet\n(Discussion Reply E2E)"]
      T25 --> T26["#26 Feed Full Behaviour\n(Scroll/Seen/Read/Refresh)"]
      T25 --> T27["#27 Discussion Questions\n& Deleted Comments"]
      T25 --> T28["#28 Refund Request\nNotifications"]
      T25 --> T29["#29 Seat Claim\nNotification"]
      T25 --> T30["#30 User Sync &\n/settings Card"]
      T30 --> T31["#31 Enrollment Notification\n(Opt-in)"]
  ```
  - **`#24`（Prefactor，无阻塞）**：合并两份重复 `createComment`，将 `enrollUser` 和 `redeemCoupon` 抽离为带单测的 Service，**外部行为严格不变**。
  - **`#25`（Tracer Bullet，被 `#24` 阻塞）**：端到端打通「讨论回复通知」一条细线——Server Port（Knock/Fake/No-op + 失败日志）、带幂等键的 Trigger `#7`、兼容 DevUI 的签名 Token、Client Feed Port + 铃铛 Popover + 实时 Socket、点击标已读并直达评论锚点。
  - **`#26–#30`（5 路并发 Frontier，均仅被 `#25` 阻塞）**：`#25` 一合入即可 5 路同时开工！
  - **`#31`（Opt-in Enrollment，被 `#30` 阻塞）**：依赖 `/settings` 偏好卡片落地后补齐默认关闭的讲师新注册通知。

### 3. 解剖 2 小时无人值守 `/implement-spec 23` 运行轨迹（`02:41–05:17`）
Matt `/clear` 后敲下 `/implement-spec 23` 便离桌约 2 小时，回来后逐段解剖整条执行链路：
1. **阶段 1 — 前置探索沉淀共享笔记（`03:02–03:14`）**：先派 Exploration 子 Agent 读取 `prototype/knock-spike` 与 `prototype/notification-feed` 分支，把关键事实写入仓库外的共享目录 `cohort-005-notes`，让后续 8 个实现子 Agent 省去重复摸索。
2. **阶段 2 — Prefactor `#24`（`03:14–03:24`）**：Implementer 耗时 `6m 44s` 完成重构；Merger 子 Agent 仅 `18s` 合入 `feature/notifications` 并跑完 typecheck + 测试。
3. **阶段 3 — Tracer Bullet `#25` 与编排器自纠偏（`03:24–03:45`）**：
   - 编排器敏锐发现 `#24` 的测试输出里**重复采集了 `.claude` worktree 目录下的测试文件**！
   - 于是它主动向 `#25` 的 Implementer 追加指令排除该目录——最终 Vitest 干净跑过 **434 个测试**，`22s` 合入集成分支。
4. **阶段 4 — 5 路 Worktree 真并行施工（`03:46–04:06`）**：`#25` 合入瞬间释放 Frontier，编排器一口气拉起 5 个后台 Implementer（`#26`–`#30`），各自在独立 git worktree 推进，谁先完成就由 Merger 即刻合入 `feature/notifications`。
5. **阶段 5 — 实弹联调与诚实汇报未验项（`04:06–04:25`）**：
   - 针对 Knock Development 环境完成实弹验证：跨用户访问 Feed 返回 `403`、幂等键触发、实时 Socket 推送（~1s，无轮询）、分页与批量 mark-seen/mark-read、删除评论后对应 Notification 自动归档；
   - `#31`（`15s` 合并）结束后，Agent **主动暴露 3 项未验证项**（沙箱拦截了 `#31` 的 Knock 网络检查、`new-enrollment` Workflow 尚未在 Knock 后台建好、内存 Fake 未测默认关闭偏好），绝不报喜不报忧。
6. **阶段 6 — 双轴自动化 `/code-review` 与 15 项真缺陷清零（`04:25–05:17`）**：
   - `Skill(code-review)` 在 `feature/notifications` 上并行启动两名独立评审子 Agent：
     - **Standards 评审轴**（对照 `CODING_STANDARDS.md` + `GLOSSARY.md` + Fowler 异味基线）：抓出 `Repeated Switches`（`notification-feed.tsx` 与 `WORKFLOW_KEYS`）、`Speculative Generality`（冗余 channel 维度）、`Mysterious Name`（`notificationSwitches`/`resolved`）、`Feature Envy`（`notifyInstructorOfEnrollment`），以及 **2 类硬性 `GLOSSARY.md` 违规**（测试辅助函数写了 `addLearner`、`seat-claim.server.ts` 残留 `coupon`/`code`、文案里 `"your question"`/`"refund request"` 没按术语大写）。
     - **Spec 评审轴**（逐条核对 Spec `#23`）：
       - *Missing/Partial*：`Preference merge` 会直接覆盖擦除 6 个分类或当前渠道之外的偏好（**直接破坏 User Story 61**）；空偏好集 `{}` 没落盘写入默认值；
       - *Scope Creep（没让做的）*：多写了 `/api/notification-feed-token` 刷新端点、给幂等键私自拼了 recipient id；
       - *Looks Wrong*：讲师开关显示条件误写为 `role === Instructor || ownsCourse`、术语大小写不统一。
   - 随后单个干净上下文的 Fix 子 Agent 修复了 **15 项评审发现**，并有理有据地保留了 5 项刻意设计。

### 4. 拒绝人肉 Wizard：`/compact` + Management API + `/writing-for-agents`（`05:18–08:00`）
- **拆穿“伪人工步骤”（`05:18–06:06`）**：收尾时，Agent 给 Matt 交了一份需要手工跑的 `bash scripts/knock-wizard.sh`（依赖 `jq`）以及 `npm run knock:sync-users`。Matt 立刻反问：“能不能不用手动去后台点，直接自动化？”——Agent 一查文档立刻确认：Knock 提供 **Management API** 与 CLI（`knock workflow push` / `knock commit`），只需配一个 **Service Token**，8 个 Workflow 就能全代码化管理！
- **精准选择 `/compact` 而非 `/clear`（`06:06–06:36`）**：此时主会话已被 2 小时子 Agent 交互塞到 `122.1k` tokens。若用 `/clear`，会丢掉刚完成的 PR 脉络与刚恢复的 `code-review` 状态；Matt 敲下 **`/compact`**，把上下文瞬间压成 `0` 起步但完整保留了关键任务记忆。
- **单真相源推送脚本（`06:36–07:07`）**：Agent 写出 `scripts/push-knock-workflows.ts`（`npm run knock:push-workflows`，支持 `-- --promote production`），直接复用 `app/lib/notifications.knock.server.ts` 导出的 `KNOCK_WORKFLOWS`——**代码与远端 Workflow 键名/分类永不漂移**（此时单测增至 **497 项全绿**）。
- **顺手把操作规程固化为项目 Skill（`07:07–07:31`）**：Matt 意识到“以后每次新增通知都得维护这份脚本”，立刻触发 `/writing-for-agents` 生成仅 ~25–32 行的 **`.agents/skills/knock-workflows/SKILL.md`**（经 `.claude/skills` 软链），清晰指出 `WORKFLOWS`/`CATEGORY_KEYS`、`TEMPLATES`、`npm run typecheck`、`npm run knock:push-workflows` 与 `.env` 中的 `KNOCK_SERVICE_TOKEN`。

### 5. Hill-Climbing 调试闭环与真机浏览器验收（`08:01–11:39`）
- **把“安全的按钮”交回给 Agent（`08:01–09:18`）**：
  - Matt 在 Knock 后台（`Settings > Service tokens` → `+ Add service token` → `local agent`）生成开发用 Service Token 写入 `.env`，本地一跑 `npm run knock:push-workflows` 立刻报错：`422 invalid_params` on `PUT /workflows/discussion-reply`（`must have exactly one of: action_url, ...template`）。
  - Matt 没有自己去翻 Knock API 文档修脚本，而是直接把执行权交给 Agent：Agent 自己跑命令看到精确报错 → 修请求体 → 重跑验证幂等性 → 再用 `curl` 实弹触发全部 8 个 Workflow（中途还自查出“传不存在用户的裸 ID 会导致 Feed 为空”，改为匹配 Wizard 的内联用户对象后全线打通）。
  - **核心金句（`08:49–09:13`）**：给 Agent **完整准确的信息（perfect information）** + **安全自主按按钮的能力（safely press the button itself）**，它就会自动进入 **Hill-Climbing Loop（爬山闭环）**，必然一步步收敛到可用解。
- **真机跨角色浏览器 QA（`09:19–11:39`）**：
  - 在 `http://localhost:5175/` 用 DevUI 切换器实测：
    1. 切到讲师 `Marcus Johnson`：铃铛展示空态；`/settings` 仅展示讲师相关 3 个开关（`Enrollments` 关、`Discussion Questions` 开、`Discussion Replies` 开）；
    2. 切到学员 `Emma Wilson`，在 *Building REST APIs with Node.js* 的 *Pagination and Filtering*（`/lessons/30`）发帖 `"Why is this course so cool?"`；
    3. 切回 `Marcus Johnson`：铃铛实时收到 `"Emma Wilson asked a Discussion Question: Why is this course so cool? just now"`，点击直达 `#comment-16` 并自动标已读；
    4. Marcus 回复 `"Because I'm cool"` → 切回 Emma：铃铛带 Marcus 头像呈现（外观一比一命中 `prototype/notification-feed` 变体 A2）；
    5. Emma 在 `/settings` 关掉 `Discussion Replies` → Marcus 再发 `"Hey!"` → Emma 静默无打扰。
  - **收官洞察（`11:00–11:39`）**：**混合保真度策略（Mixed-Fidelity Strategy）**——把高保真原型与精细人工反馈花在最吃体感的铃铛 Popover 上，把低保真口头约束留给 `/settings` 卡片这类常规页面，让 Agent 发挥创造力。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中 5 段高复用 Steering Prompts

```text
# ① 确认 /to-spec 提出的测试 Seam（00:35）
That seam looks good to me.

# ② 压缩 /to-tickets 过度拆分的工单数量（01:48）
Can you cut these down to eight?

# ③ 推翻手动 Wizard，推动第三方配置全代码化（06:36）
Okay, do some research on the management API and the CLI to see what we need and see if you can handle that yourself. can write the script.

# ④ 立刻用 /writing-for-agents 沉淀轻量项目 Skill（07:07）
This seems like the kind of thing that we should be writing a skill for, just to make sure that the agent knows about it going forward. So can you just write a very short skill? /writing-for-agents

# ⑤ 把真实报错和执行按钮交回 Agent 触发 Hill-Climbing Loop（08:01）
We hit an error when we ran npm run knock push workflows. Can you run it yourself and debug?
```

### 2. Spec `#23` 确立的 8 类通知目录速查

| # | 触发事件 | 接收者 | 偏好分类 | 默认值 |
| :---: | :--- | :--- | :--- | :---: |
| 1 | `Refund Request` 获批 | 买方（Buyer） | `Refund Request updates` | On |
| 2 | `Refund Request` 被拒 | 买方（Buyer） | `Refund Request updates` | On |
| 3 | 新建 `Open Refund Request` | 触发时全体 `Platform Admin` | `Open Refund Requests` | On |
| 4 | `Seat` 被认领 | 对应 `Team Licence` 的 `Team Admin` | `Seat claims` | On |
| 5 | 新 `Enrollment`（含 `Lapsed` 复购/领席，不含买 Team Licence） | 课程 `Instructor` | `Enrollments` | **Off** |
| 6 | 新 `Discussion Question`（非讲师本人发帖） | 课程 `Instructor` | `Discussion Questions` | On |
| 7 | 新 `Discussion Reply`（非原提问者回复） | 仅原提问者 | `Discussion Replies` | On |
| 8 | `Refund Request` 提交确认（准则唯一例外） | 买方（Buyer） | `Refund Request updates` | On |

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新 `implement-spec/SKILL.md`、`docs/engineering/implement-spec.md`、`code-review/SKILL.md`、`wizard/SKILL.md` 与 `ask-matt/PHASE-BOUNDARIES.md`：

1. **`/implement-spec` 的最新硬规约（修正了早期社区痛点）**：
   - **强制内嵌 `/tdd`**：早期版本曾被反馈“Implementer 子 Agent 不继承 `/tdd` 指令”；最新 `implement-spec/SKILL.md` Step 4 明确强制每个 Implementer 必须调用 `Skill(tdd)` 红绿循环开发，并在汇报完成前**先把集成分支最新 tip 合入自己分支**，确保 Merger 子 Agent 能做无冲突快进合并（Fast-forward）。
   - **防 Code Review 无限循环警示（`docs/engineering/implement-spec.md`）**：官方特别收录了一起真实事故——某 5 票功能的 Review-Fix 循环竟跑了 4 小时！核心纪律是 **`code-review` 只能在所有票全部落地后跑一次**（中途跑会把未建工单误报成缺失），修完后若见 Agent 试图再启第二轮全量 Review，必须叫停并改为只定向验证已修项。
   - **GitHub 阻塞边运行期失真陷阱**：GitHub 原生 `blocked-by` 计数要等 Issue 关闭（即最终 PR 合并）才会归零，因此编排器不能只靠查询 GitHub 来算 Frontier，必须在本地自维护“已合入集成分支的工单集合”。
   - **Worktree 遗漏未追踪文件风险**：Git worktree 只含被 Git 追踪的文件，依赖 `.env` 或本地 DB 的测试极易静默跳过（本课 `#31` 也踩了沙箱环境壁垒）；这类验证应指定在主工作区运行。
2. **双轴 `code-review/SKILL.md` 与课中输出高度吻合**：
   - 官方源码明确写死 **12 种 Fowler 代码异味基线**（本课当场命中的 `Repeated Switches`、`Speculative Generality`、`Mysterious Name`、`Feature Envy` 全在基线里），并规定 **Standards 与 Spec 两轴严禁合并重排**，防止“风格完美但需求做错”或“功能对了但满篇术语违规”互相遮蔽。
3. **`/wizard` 的禁用边界印证 Matt 的纠偏**：
   - 最新 `wizard/SKILL.md` 描述写着 *"Don't invoke this for steps the agent can perform itself."* —— Agent 在课中先做了 `knock-wizard.sh` 属于越界依赖人类，Matt 追问出 Management API 后彻底淘汰 Wizard，与官方设计哲学完全一致。
4. **`/compact` 的时机完美命中 `PHASE-BOUNDARIES.md` 决策树**：
   - 官方文档给出的阶段边界 5 步判断树顺序为：**继续 → `/clear` → `/handoff` → 子 Agent → `/compact`**。本课在 2 小时编排完 PR 后准备做 Knock 自动化运维，满足“上下文仍相关 + 同 Harness 同目录 + 需要人机交互 + 已被 `122.1k` 噪音填满”，精准落在第 5 步 `/compact`。
5. **`/implement-spec` 并不替代 Sandcastle / 确定性 AFK 循环**：
   - 官方 `docs/engineering/implement-spec.md` 明言：`/implement-spec` 是在单会话里由 LLM 充当编排器，零基建且方便人类盯盘纠偏；若是彻底无人看管的规模化 AFK 跑量，确定性的外层循环（Sandcastle / Shell / CI）更便宜、更快、更稳。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Task Graph & Blocking Edges（任务图与阻塞边）** | `/to-tickets` 为实现工单声明的 DAG 依赖边，使 `/implement-spec` 按拓扑 Frontier 并行推进，而非按列表序号串行。 | `Flat Checklist`, `Linear Step List` |
| **Integration Branch（集成分支）** | `/implement-spec` 为整份 Spec 维护的单一汇总分支（如 `feature/notifications`），所有 Worktree 实现快进合入于此，并在末尾统一跑双轴 `code-review`。 | `Direct to main` |
| **Seam（测试接缝）** | 隔离外部依赖或核心边界的接口切口（如 Server `Notifications` Port + Knock/Fake/No-op 适配）；在 `/to-spec` 阶段先由人敲定，供后续 `/tdd` 与 `/code-review` 对齐。 | `Mock Everywhere`, `Implementation Detail Test` |
| **Prefactoring（前置重构）** | 遵循 *"Make the change easy, then make the easy change"*，排在首条功能切片之前、外部行为严格不变的独立整理工单（如 `#24`）。 | `Big Bang Refactor`, `Mixing refactor into feature` |
| **Hill-Climbing Loop（爬山调试闭环）** | 给 Agent 提供完整报错真相与安全可重跑的执行入口，使其通过 `运行 → 读错 → 修正 → 验证` 自动迭代逼近可用解。 | `Human Copy-Paste Relay` |
| **Mixed-Fidelity Strategy（混合保真度策略）** | 高歧义核心界面投入高保真原型与人工定稿（铃铛 Popover 变体 A2），常规界面用低保真文字约束释放 Agent 创造力（`/settings` 卡片）。 | `Uniform High Fidelity`, `Prototyping Everything` |
| **Discussion Question / Discussion Reply** | Cadence 课程讨论区的提问与回复；新提问通知课程 `Instructor`（讲师自发除外），新回复仅通知原提问者（自回除外），删除评论时同步归档对应 Notification。 | `Comment`（不区分提问/回复触发规则的泛称） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **人的核心杠杆在“切口、粒度、边界、闭环”四个卡点**：整场 2 小时自动化，Matt 真正介入的只有 5 句话——批 Seam、压票数（`12 → 8`）、砍手动 Wizard 改 API、沉淀 30 行 Skill、交出报错让 Agent 爬山。每句话都撬动了百倍杠杆。
2. **`/implement-spec` 跑出来的只是初稿，双轴 `/code-review` 才是保底防线**：哪怕上游经过 10 张 Wayfinder 决策票，8 张并行票合完后依然暴露出“偏好覆盖擦除”和术语违规等 15 处真问题——把双轴评审锁死在流程末尾是不可省略的刚需。
3. **遇到“手点第三方后台”时，多问一句 Management API**：一旦第三方服务有管理接口，就把它代码化并和业务代码共享单一真相源（`KNOCK_WORKFLOWS`），再顺手用 `/writing-for-agents` 写个 30 行 Skill，从此团队和未来 Agent 永不再踩坑。

### 可直接复用的操作清单
- [ ] 使用多 Worktree 并行跑 `/implement-spec` 前，先在 `vitest.config.*` / `jest.config.*` 与 linter 配置中显式排除 `.claude/`（或 Harness 的 worktree 目录），避免重复采集测试。
- [ ] `/to-tickets` 产出初稿后，用一句判断把关颗粒度：每张票是否能回答“做完能演示什么行为”？太碎就当场要求合并压缩。
- [ ] 跑完长编排会话想进入收尾/联调阶段时，优先考虑 `/compact <下一步目标>` 而非直接 `/clear`，丢弃子 Agent 过程噪音的同时保住高层状态。
- [ ] 当 Agent 给你写了个手动操作清单或 Wizard 脚本时，追问一句：*“目标服务有 Management API 或 CLI 吗？配一个开发态 Token 后你能直接脚本化并自测吗？”*
- [ ] 任何新建的自动化脚本或非显而易见的项目运维流程，立刻用 `/writing-for-agents` 写成 20–40 行的项目 Skill（只放指针与单真相源入口，绝不抄代码）。

---

## 🔍 批判性思考 & 时效性提醒

- **并行 Worktree 的隐性摩擦不容低估**：
  正如最新 `docs/engineering/implement-spec.md` 所警告，Worktree 并没有消灭代码冲突，只是把冲突推迟到了合并时刻——两个并发子 Agent 看不到彼此正在写的代码，极易在共享类型、消息表或常量命名上各起各的名（如 `blockedSince` vs `blockedOn`）。对明显共用核心注册表的两张票，**要么加一条人为阻塞边串行，要么在共享探索笔记里提前锁死字段与符号名**。
- **给 Agent 跑 Hill-Climbing 的安全红线**：
  把 `KNOCK_SERVICE_TOKEN` 放进 `.env` 让 Agent 自主执行 `npm run knock:push-workflows` 和 `curl` 之所以成立，前提是按钮“**安全可按**”——即 Token 严格限定在 **Development 环境**，且脚本设计为**幂等 PUT**。切忌把带有 Production 写权限或不可逆破坏动作的凭证直接丢进爬山闭环！
- **何时该放弃 `/implement-spec` 退回单兵 `/implement`**：
  如果任务图几乎是纯串行链条、总票数只有 2–4 张、或者你对某个模块的架构拿不准需要边写边改方向，那么跑 2 小时黑盒编排反而不如每票 `/clear` + `/implement` 逐票微调来得快、来得省 token。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/implement-spec/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md)
- [mattpocock/skills — `docs/engineering/implement-spec.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/implement-spec.md)
- [mattpocock/skills — `skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)
- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- [mattpocock/skills — `skills/engineering/wizard/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/SKILL.md)
- [mattpocock/skills — `skills/engineering/ask-matt/PHASE-BOUNDARIES.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/PHASE-BOUNDARIES.md)
- 上一课：[033 - Spec → Implement（从 Spec 到实现）](./033-spec-to-implement-从Spec到实现.md)
- 下一课：[035 - Grill vs Wayfinder vs Ship First（三种模式选型决策）](./035-grill-vs-wayfinder-vs-ship-first-三种模式选型决策.md)
