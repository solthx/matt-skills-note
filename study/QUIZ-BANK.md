# 📝 全课程分层闯关题库（`U01`–`U52` + `FINAL`，共 75 题）

> **使用规则**：
> 1. **学员请勿提前翻看本文件或展开评分要点**——由助教在每个单元学完后按需出题（保持 *Retrieval Practice* 的必要难度）。
> 2. **评分档位**：
>    - ✅ **Pass**：命中全部核心判据，逻辑自洽 → 解锁下一单元。
>    - 🟡 **Partial**：大方向对但漏掉关键边界或护栏 → 助教补 1 句精炼追问，答清即 Pass。
>    - ❌ **Miss**：核心心智模型跑偏 → 助教用原课反例点破，要求学员用自己的话复述正确策略后再通关（并写入 [`LEARNING-RECORDS.md`](./LEARNING-RECORDS.md)）。
> 3. **关于 `k = 0` 单元**：不重要或纯导论/选配的单元不设题，助教给 2 句收束锚点后直接放行。

---

## Block 1 · 模块 1：领域语言、Glossary 与 ADR 收官（`013–018` · 5 题）

### `U01` · `013` Writing an ADR Solution（`k = 2`）
- **Q1（信号识别与动作）**：你在跑 `/grill-with-docs` 设计退款逻辑时，Agent 抛出一道关于“团队购票后有人领了 Seat 又退单”的复杂长问题，你读了两遍觉得非常绕口、一时拿不准。按照 `013` 的实战心法，你此时最应该做什么，而不是硬着头皮直接给答案？
- **Q2（命名防歧义）**：代码里已经同时存在系统级的 `UserRole.Admin` 和团队级的 `TeamMemberRole.Admin`。如果团队决定把后者叫 `Team Admin`，那么前者继续叫 `Admin` 行不行？为什么？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：识别出**「沟通发涩/感到困惑 = 立即触发 Scenario Testing」**信号；叫停抽象问答，要求 Agent 用**具名人物（如 Priya/Liam/Ben）跑 5–6 个具体边界场景**，在场景碰撞中逼出清晰的实体层级与隐藏代码 Bug（如服务端漏进度校验、退错最新一笔订单）。
- **Q2 Pass 要点**：**不行**，必须**双边加前缀限定**（`Platform Admin` vs `Team Admin`），并在 `GLOSSARY.md` 的 `_Avoid_` 中显式封杀裸词 `Admin`；否则 Agent 和人类说 `Admin` 时仍会反复猜错语境。
- **追问（若 Partial）**：如果一个 ADR 只有 4 行字，你会嫌它太短而让 Agent 扩写成 1 页纸吗？（答：不，满足三门槛的 3–10 行极简 ADR 才是最好的。）
</details>

---

### `U02` · `014 + 015` Pruning the Glossary（`k = 1`）
- **Q1（修剪与翻盘决策）**：审查膨胀的 `GLOSSARY.md` 时遇到三件事：① 写着 `Watch Limit = 2 hours`（代码里已改成 1 小时）；② 有一条 `RefundRequestCard` 组件定义；③ 你和 Agent 商量把业务词 `Student` 改成 `Learner`，觉得两个词 50/50 差不多。你分别怎么处理这三件事？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：
  1. `Watch Limit` 保留概念但**删掉硬编码数值**（数值永远以代码为单一真相源，绝不写进 Glossary）；
  2. `RefundRequestCard` 属于 UI/实现细节词，**直接删除**；
  3. 50/50 命名纠结时，先**查全仓代码存量词频**（原课 `8 vs 180`），果断保住高频存量词并用“零破窗”把少数异名同步到代码与 ADR 文件名，绝不为了洁癖做无谓大规模重命名。
- **追问（若 Partial）**：如果代码里压根没有某个状态（如 `Lapsed`），但讲师花名册 UI 上确实有这个徽章，该删还是该留？（答：按真实代码逻辑重写定义并**保留**，因为 UI 与用户都在用。）
</details>

---

### `U03` · `016 + 017` Pruning ADRs（`k = 1`）
- **Q1（ADR 生命周期与 diff 审查）**：旧 `ADR-0008` 曾规定查 `ip-api.com` 判断国家定价，如今代码已改为未知国家直接收全价以防高峰卡死。你应该把 `ADR-0008` 标成 `Status: Superseded` 留在 `docs/adr/` 目录里吗？如果不该，怎么留住历史教训？另外，如果 Agent 修剪完 ADR 后顺手往 `AGENTS.md` 塞了一句“图标统一用 `lucide-react`”，你审 diff 时怎么处理？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：
  1. **严禁留 `Superseded/Deprecated` 文件在 `docs/adr/`**（Coding Agent 极易误读为现行约束）；正确做法是**直接删除 `0008`**（Git 历史天然留档），新建顺延编号 `0012`，把被放弃的 `ip-api.com` 及其踩坑原因写进新 ADR 的 **`Considered Options`**；
  2. 手动删掉 `lucide-react` 这类**代码里一眼可推断（inferable）且替换廉价**的废约定，严禁让 `AGENTS.md` 膨胀。
</details>

---

### `U04` · `018` Q&A: Domain Language + 🏆 M1 Boss（`k = 1`）
- **Q1（🏆 M1 综合架构决策）**：假设你负责一个中大型 SaaS，产品团队说的 `Refund` 指“用户退款申请+流程”，财务团队说的 `Refund` 指“卡组织原路打款”，且财务还强区分 `Chargeback`（拒付争议）。同时你刚在 `/grill-with-docs` 中敲定了一批术语更新，准备紧接着写 Spec。请回答：① 术语冲突怎么分两级处理？② 术语更新和代码改名应该在工作流的哪一步合入主干？③ 能不能配个自动化脚本让 Agent 全权托管更新 `GLOSSARY.md`？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：
  1. 两级防线：优先**双边加前缀**（如 `Quiz Question` vs `Discussion Question`）；当前缀别扭且跨团队确属不同合法语义时，按 **Bounded Contexts** 拆出根目录 **`GLOSSARY-MAP.md`** + 各子域独立 `GLOSSARY.md` 与 `docs/adr/`；
  2. 术语一拍板就**立刻合并**，务必赶在 **`/to-spec` 之前**，避免 Spec 和下游所有会话继续用脏词；
  3. **绝对不能**全交给 Agent 托管——领域语言体现的是产品品味与业务边界，必须由人类主导、从真实用户词汇里按需慢长。
</details>

---

## Block 2 · 模块 2：跨会话规划、Wayfinder、原型与 Spec → Implement（`019–035` · 16 题）

### `U05` · `019` The Limits Of One Session（`k = 1`）
- **Q1（上下文瓶颈诊断）**：为什么不能在一个超长会话里靠不断 `/compact` 来规划一个横跨多模块的大功能？请结合 `150k` 临界线和手动拆会话的 Catch-22 说明原因。

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：
  1. 上下文突破 **`150k`+ 撞入 Dumb Zone** 后，模型推理和遵循度退化，而 `/compact` 压缩会丢细节，无法把已腐化的决策状态救回 Smart Zone；
  2. 手动拆会话陷入 **Catch-22 死结**：在还没想清楚全局边界和未知数（战争迷雾）前，你根本不知道怎么把规划切分成互不打架的子会话——这就需要按不同保真度渐进推进的跨会话规划器（`/wayfinder`）。
</details>

---

### `U06` · `020` Charting The Way（`k = 2`）
- **Q1（核心不变量）**：如果同事把 `/wayfinder` 的 `wayfinder:map` 当成巨型设计文档（把每张已关闭子票的详细方案全贴进 Map 正文），并且还在 Wayfinder 阶段直接建了“写数据库 Migration”的实施工单，他同时踩中了哪两条铁律？后果是什么？
- **Q2（4 类工单速判）**：说出 `/wayfinder` 的 4 类决策票（`Grilling` / `Research (AFK)` / `Task` / `Prototype`）各自解决什么阻塞，以及哪一类可以直接并发甩给后台子 Agent 跑？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：踩中 ① **`Map is an index, not a store`**（每个已关子票只写 1 行摘要+链接，避免加载 Map 就把新会话上下文撑爆）和 ② **`Plan, don't do`**（Wayfinder 票全部是产“决策”的 Decision Tickets，不写生产代码；实施要等到扫清迷雾交接 `/to-spec` → `/to-tickets` 之后）。
- **Q2 Pass 要点**：`Grilling`（人类拍板业务/范围）、`Research (AFK)`（**可并发甩给后台子 Agent 查外部文档/竞品**并落盘临时分支）、`Task`（纯解除决策阻塞的操作如配密钥）、`Prototype`（必须靠可运行代码探针证伪高风险假设）。
</details>

---

### `U07` · `021 + 022` Chart The Map（`k = 2`）
- **Q1（首场绘图纪律）**：在 `022` 首场绘制 `#12` 站内通知地图时，Matt 先锁死了什么？在回答 Agent 提问时，为什么只做“广度拷问”而不当场把每个通知的细节全聊透？
- **Q2（纠偏直觉）**：Agent 在绘图时提议“做个 Knock vs Courier 的 Bake-off 对比原型”，Matt 为什么果断否决了 `No Bake-off`？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：首场最先锁死 **`Destination`（终点设为 Spec）** 以划清 Scope；只做广度提问是因为要在低上下文下快速画出 DAG 骨架与战争迷雾清单，把具体深挖拆进独立决策票，避免首场会话失控膨胀。
- **Q2 Pass 要点**：同时给两家竞品各写一套原型纯属双倍浪费（过早投入）；应该先按调研结论选定头号候选（Knock）做单点探针验证，真翻车了再启用兜底（Courier）。
</details>

---

### `U08` · `023 + 024` Grilling Ticket（`k = 1`）
- **Q1（上下文纪律与迷雾机制）**：画完 `#12` 地图后，你瞥了一眼状态栏发现当前会话上下文才用了 **`5%`**。这时你直接在同一窗口里顺手把第一张 Grilling 票处理完省事，为什么 `023/024` 明确禁止这样做？顺便一提，Grilling 过程中冒出地图原定范围外的新问题时，Wayfinder 怎么处理？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：哪怕只用 `5%`，也必须先 **`/clear` 再开新票**——防止上一轮的对话噪声和临时假设污染下一张决策票，让每张票都稳居极低上下文的 Smart Zone（同时逼迫所有真实结论必须落盘到 Issue Tracker 而非留在聊天记忆里）；过程中冒出的新未知项可让迷雾自动“毕业”成长出一张新票（如 `#20`）。
</details>

---

### `U09` · `025 + 026` Grilling Ticket 2（`k = 1`）
- **Q1（错位保真度）**：在 `026` 选型票 `#16` 里，两份前置 Research 已经做完了，纸面上看起来 Knock 非常完美。为什么 Matt 依然拒绝当场签字锁定 Knock，反而动态扩图新开了一张原型票 `#21`？这背后体现了什么保真度原则？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：识别出**「错位保真度（Mismatched Fidelity）」**——文档调研属于低保真纸面推断，而第三方通知平台选型涉及高风险单向门/隐藏 API 暗坑，绝不能在低保真阶段做高承诺决定；通过 **Prototypemaxxing** 动态扩图新增带明确硬验收标准与兜底方案（Courier）的原型票 `#21` 来升维验真。
</details>

---

### `U10` · `027 + 028` Task Ticket & Wizard（`k = 1`）
- **Q1（密钥安全与零泄露验活）**：当 Wayfinder 遇到“需要配置第三方 API Key / 私钥才能跑原型”这种阻塞时，为什么绝不能把密钥粘进聊天框，也不能在 Claude Code 里用 `!` 直接跑交互脚本？`wizard` Skill 怎么完成“零进上下文 + 验活”，以及 `028` 里靠验活抓出了什么隐蔽暗坑？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：粘进聊天框会把生产密钥送进模型上下文与日志；Claude Code 的 `!` 非交互 PTY 跑交互向导会挂起/乱码。`wizard` 生成独立本地终端交互脚本让人类在终端外填 `.env`，再通过**零泄露验活脚本**（不打印密钥原文，直接真签 Token 调通接口）验证；`028` 靠这一枪抓出了 **Linux PTY 4,095 字符静默截断 Base64 RSA 私钥**的暗坑。
</details>

---

### `U11` · `029 + 030` Prototype Ticket（`k = 2`）
- **Q1（原型仓库卫生）**：技术探针原型（如 `#21` 验证 Knock）写出来的代码，应该直接合进 `main` 省得后面重写吗？原型票什么条件下才算真正“结案”？
- **Q2（探针价值）**：`030` 中如果不跑真实 API 探针直接开写正式代码，会踩中哪两类文档里没写清楚的真坑（答出任意两条具体发现即可）？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：**绝不合进 `main`**（脱离 `main` 分支隔离作一次性 Primary Source，完了 `npm run reset` 清净残留）；原型结案的标准不是“Demo 跑起来了”，而是**所有预设硬验收条件被实证验证/证伪、且完整排雷清单与架构决策写回工单**。
- **Q2 Pass 要点**（任答两条）：未 Commit 的 Knock `categories: []` 导致 Tenant 默认偏好被证伪（架构被迫改为 Cadence 同步写偏好）、`seen ≠ read` 状态语义差异、以及相关接口 `422` 报错等。
</details>

---

### `U12` · `031 + 032` Finish The Map（`k = 2`）
- **Q1（UI 原型与主动降维）**：在 `032` 做 `#19` 通知 UI 原型时，Matt 让 Agent 做了什么特殊压测（而不是只看 2 条假数据）？以及为什么在看清交互后他反而“主动降维”用纯文字定案收口？
- **Q2（完图硬标准）**：准备把 Wayfinder 地图交接给 `/to-spec` 之前，必须满足哪两个前置清场动作？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：用多变体原型 + **`Seed 100` 压测**暴露真实长列表/密集状态下的视觉与交互问题；一旦高保真视觉已帮你看清决策方向，立刻主动降维回文字定案收口，避免在一次性原型上陷入像素级过度打磨。
- **Q2 Pass 要点**：① 跑 `npm run reset` 清净原型分支/残留代码；② 把 `Not yet specified`（战争迷雾）全部清零，达成 `10/10` 零迷雾才交接 `/to-spec`。
</details>

---

### `U13` · `033 + 034` Spec → Implement（`k = 2`）
- **Q1（交接链路与切片原则）**：地图 `10/10` 结案后，标准交接命令流是什么（标明哪里需要 `/clear`、哪里共享窗口）？以及为什么 Matt 要把 `/to-tickets` 拆出来的 12 张票手动压回 8 张纵向切片？
- **Q2（爬山工程化）**：`034` 里原本用 Wizard 手动配置 8 个 Knock Workflow，Matt 为什么中途推翻方案，改成让 Agent 写一个单一真相源 API 脚本去配？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：`/clear` → `/to-spec #map` → **同窗口** `/to-tickets`（共享刚生成的 Spec 上下文）→ `/clear` → `/implement-spec`；把票压成更紧凑的**纵向切片（Vertical Slices）**能减少跨票合并冲突、提升多 Worktree 并发吞吐。
- **Q2 Pass 要点**：多步重复手工 Wizard 既低效又易漂移；改成可重复执行的**单一真相源 API 脚本**（配合 `/writing-for-agents` 文档）后，Agent 拥有了确定性反馈闭环，可以自己“爬山（hill-climb）”自动调通全部 8 个 Workflow。
</details>

---

### `U14` · `035` Mode Selection + 🏆 M2 Boss（`k = 2`）
- **Q1（🏆 M2 选型实战）**：周一早上产品经理给你两个任务：A 是把课程卡片上的价格标签从灰色改成品牌绿并加千分位；B 是给公司产品新增一套支持多租户的 Webhook 推送系统（涉及重发退避、签名、计费与前端日志台）。请按 `035` 决策树分别选出开局模式，并说明为什么**绝不默认一上来就开 `/wayfinder`**？
- **Q2（🔁 M1 间隔回捞）**：在给任务 B 跑 `/grill-with-docs` 时，团队发现 `Event` 这个词在埋点系统和 Webhook 系统里意思完全不同，且已经敲定了新术语。你该怎么命名，以及什么时候把术语变更合进主干？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：A 走 **One-Shot（Ship First）**（Diff 极小、做歪推倒零成本，看 Diff 对齐最快）；B 以 **`/grill-with-docs` 起手**，仅在发现撞近 `150k` Dumb Zone 或冒出失控迷雾/原型验证需求时再升级为 `/wayfinder`——因为**从 `/grill` 升级到 `/wayfinder` 几乎无痛，但从 `/wayfinder` 降级仪式成本极高**（开局永远只是二选一）。
- **Q2 Pass 要点**：先**双边加前缀**（如 `Analytics Event` vs `Webhook Event`；若后续两域全面分裂再拆 `GLOSSARY-MAP.md`），并且**立刻合入主干、务必赶在 `/to-spec` 之前**。
</details>

---

## Block 3 · 模块 3：三层评审体系、`/pr`、`/code-review` 与 `/retro`（`036–045` · 7 题）

### `U15` · `036` The Three Kinds Of Review（`k = 0`）
> **免考核直接放行 · 助教 2 句收束锚点**：
> 1. 没有刹车（Brakes）的 Software Factory 只会沦为喷垃圾代码的 Massive Slop Cannon；
> 2. 全课程的评审防线按成本从低到高排成三层：**Automated Checks（烧 CPU）→ Automated Review（烧 Token）→ Human Review（烧注意力）**，目标是一直把问题往下层压。

---

### `U16` · `037 + 038 + 039` The PR Skill（`k = 2`）
- **Q1（Speed × Priority 与门型评估）**：`pr` Skill 如何同时优化 Human Review 的 **Speed** 和 **Priority**？另外，在 `039` 中一个“纯新增数据库表（没有删改旧表）”的 Migration，为什么仍被判定为 **One-Way Door（单向门）**？
- **Q2（审 PR 分诊术）**：你点开 Agent 刚提的一个 `+2,300` 行 PR，通过 `pr` Skill 摘要一眼看出里面混着权限漏洞、零新测试和 N+1 查询。此时最省精力的做法是逐行留 30 条 GitHub Review Comment 吗？如果不是，应该怎么做？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：Speed 靠移植 `show-me` 的视觉草图（`Summary`）+ Before/After S-tier 举证（`Evidence`）；Priority 靠 **AWS 单/双向门 × Blast Radius（`Merge Danger`）** 把高危 PR 标红、把小半径双向门从精审里解放出来。纯加表一旦上线写入生产数据，就再难无痛回滚结构，因此仍属单向门。
- **Q2 Pass 要点**：**绝不手工硬审烂代码（reviewing crap code）**！直接打回给 L2 **Automated Review（`/code-review` + Spec）** 先把机械和规范问题批量洗干净，再回到 Human Review。
</details>

---

### `U17` · `040 + 041 + 042` The `/code-review` Skill（`k = 2`）
- **Q1（双轴架构与指令分家）**：为什么 Matt 把 `/implement` 读的 `AGENTS.md` 和 `/code-review` 读的 `CODING_STANDARDS.md` 刻意分家，而不是把上百条代码规范全塞进 `AGENTS.md` 让 Agent 写代码时一次写完美？`/code-review` 并行跑哪两条轴？
- **Q2（调用避坑）**：运行 `/code-review` 时，为什么要把原始 **Spec Issue** 一起传进去，并且刻意追加 **`and fix what you find`** 而不是让它像普通 PR Bot 一样只留一堆评论？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：实现会话要同时探索+写码+Debug，上下文已满，塞满规范反而稀释注意力（`AGENTS.md` = *make it work*）；`/code-review` 在**干净独立上下文**里只看 Git Diff，腾出大片空间装下密集的 `CODING_STANDARDS.md`（*make it good*）。两条并行轴是 **Standards 规范轴 + Spec 需求轴**。
- **Q2 Pass 要点**：不喂 Spec 就无法核对实现是否漏需求或违背业务隐私边界（如讲师看学员私密笔记）；只留评论不修代码会把整理/验证负担反甩给人类，反而拖慢 Human Review，主动修复才能真减负。
</details>

---

### `U18` · `043` Why Retro（`k = 1`）
- **Q1（Make It Matter 分流律）**：Human Review 的第三透镜 **Make It Matter** 的黄金铁律是什么？当你通过 `/retro` 揪出一个反复出现的 Agent 毛病后，你凭什么决定把它改成 **Automated Check**，还是写进 **`CODING_STANDARDS.md`**？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：黄金铁律是**“永不对 Agent 留两次同样的评论（You should never have to leave the same comment twice）”**；分流律是：**凡属机械可判定的违规（格式、import 路径、禁调 API 等），一律下沉为确定性 Automated Check**；只有真正需要上下文判断的主观规范，才写进 `CODING_STANDARDS.md`。
</details>

---

### `U19` · `044 + 045` Trying Out Retro + 🏆 M3 Boss（`k = 2`）
- **Q1（🏆 M3 复盘实战）**：在 `045` 里，Matt 发现 Agent 在 PR 里反复乱写横幅注释，还漏审了修复提交里的 `+556` 行代码。运行 `/retro` 后，Agent 提出了 5 条规则修改方案。请回答：① 为什么绝不能勾选“自动全盘套用 `/retro` 提案”？② 除了改规则，为什么必须顺手去**清理 `main` 分支里的历史横幅注释**？③ 怎么把“区分纯文本和 Markdown 字符串”从文字规范升维成防线？
- **Q2（🔁 M2 间隔回捞）**：你在复盘中发现一个大功能之所以在 Review 阶段返工惨重，是因为它在单会话规划时上下文涨到了 `180k` 导致后面忘光前面决策。下一次遇到同类需求，应该怎么切换规划工作流，并给出一条防止新会话再被污染的操作纪律？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：
  1. Agent 极易提出过火/僵化或误伤正常代码的规则，必须由人类把关否决；
  2. Coding Agent 会大量模仿主干现有代码风格，**主干里的坏范例会持续反教坏 Agent**（破窗效应），光写规则不删坏样板没用；
  3. 升维为 TypeScript **Branded Types（`Markdown` / `PlainText`）**，用编译期确定性防线替代自然语言叮嘱。
- **Q2 Pass 要点**：在撞近 `150k` 或迷雾失控前立刻逃生升级为 **`/wayfinder`**，并且严格执行**“每切一张决策票必 `/clear` + Map 仅作低分辨率索引”**纪律。
</details>

---

## Block 4 · 模块 4：拯救遗留代码、深模块、Seams 与架构重构（`046–057` · 10 题）

### `U20` · `046` Rescuing A Legacy Codebase（`k = 0`）
> **免考核直接放行 · 助教 2 句收束锚点**：
> 1. 代码库本身就是 Coding Agent 的运行环境（Environment），而 Agent 天生只做“能过就行”的 **Tactical Programming（战术编程 / 战术龙卷风）**；
> 2. 唯有人类主动补位 **Strategic Programming（战略编程）** 治理复杂度，才能把一动就崩的 Vibe-coded 遗留库救活。

---

### `U21` · `047` A Language For Good Codebases（`k = 2`）
- **Q1（消灭同义反复烂测试）**：团队抱怨“Claude 写的测试全在测 `expect(MAX_RETRIES).toBe(3)` 这种实现细节，一重构全红，干脆别让 AI 写测试算了”。按 `047` 的观点，这个锅到底在谁，真正治本的解法是什么？
- **Q2（深模块与设计词表）**：什么是 **Deep Module**？为什么与 Agent 讨论架构重构时，Matt 强约束只用 `codebase-design` 的 8 个词，而不让 Agent 自由发挥六边形架构/DDD 黑话？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：锅在**浅陋的代码库结构**，不在 Agent；治本解法是 **Make Bad Tests Impossible**——把 `MAX_RETRIES` 等内部实现藏进 **Deep Module** 里根本不导出，只暴露窄行为接口，Agent 就物理上写不出同义反复（Tautological）烂测试。
- **Q2 Pass 要点**：Deep Module = **极窄且简单的对外接口 + 厚重被隐藏的内部实现**（像 `JSON.parse`），带来高 Leverage 与 Locality；锁定唯一 8 词精准词表是为了防止 Agent 跨会话胡乱切换架构流派术语、保持人机心智对齐。
</details>

---

### `U22` · `048 + 049` Searching For Shallow Modules（`k = 1`）
- **Q1（删除测试实战）**：审计代码库时遇到三个小模块：A 是只包了一行 `JSON.stringify` 的 `stringify.ts`；B 是 15 个路由里都在重复写的 4 行鉴权拼装；C 是只有 30 行但统一封装了笔记读写与校验的 `lib/notes.ts`。用 **The Deletion Test（删除测试）** 分别给出 A、B、C 的处置方案。

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：
  - **A（纯透传壳子）**：删掉后调用方反而更简单 → **直接删除内联**；
  - **B（重复拼装的浅调用）**：分散在 15 处暴露细节与安全洞 → **向上合并加厚成深模块**；
  - **C（短小但真藏住了复杂度/边界的单一入口）**：删掉后调用方会立刻变乱 → **通过删除测试，合法保留**（切忌把“文件行数少”等同于“浅模块”）。
</details>

---

### `U23` · `050 + 051 + 052` Seams & Adapters + Making Legacy Code Testable（`k = 2`）
- **Q1（Seam 切缝与拒绝过度抽象）**：你接手一个 2,000 行零测试的遗留路由文件，里面直接 import 全局 `db`、多处直接调 `new Date()`，还把逻辑和 `Request` 焊死在一起。第一步该怎么通过切 **Seam** 让它可测试？为什么 `052` 坚决拒绝为数据库再套一层 `AnalyticsRepository` 抽象接口？
- **Q2（防跑偏护栏）**：在让 Agent 执行模块抽离重构前，`052` 里 Matt 加上了一句什么关键护栏，避免 Agent 闷头改出难用的接口？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：把隐式全局依赖改成显式参数接缝（如注入 `db`、`now: Date`、传入收敛的 `URLSearchParams`/纯值），彻底消灭 `vi.useFakeTimers()` 等 Mock 样板地狱；拒绝 `Repository` 是因为测试可以直接跑**真实的内存 SQLite**，造一层只包 SQL 的 Repository 反而是新的浅模块垃圾。
- **Q2 Pass 要点**：**「先过接口再动工」**（要求 Agent 先给出新模块对外接口签名并经人类批准，再写内部实现与迁移路由）。
</details>

---

### `U24` · `053 + 054` Enforcing Module Boundaries（`k = 2`）
- **Q1（物理边界规则）**：TypeScript 本身没有原生“模块私有目录”机制。`053/054` 如何用 `dependency-cruiser` 按路径深度强制锁死深模块边界（请说出至少 3 条核心约束）？
- **Q2（红队验活教训）**：`054` 现场发生了什么惊险抓包？它给我们立下了哪条所有确定性检查落地后的铁律？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**（答出 3 条以上）：① 根目录多入口（拒绝 Barrel `index.ts` 汇总）；② 子目录文件全部私有，外部禁止深层 import；③ **测试文件也必须走公开入口**（物理封杀测私有实现）；④ 零循环依赖；⑤ 路由文件禁止直连 `~/db`。
- **Q2 Pass 要点**：Claude 改完了业务代码却**静默漏写了定制的“路由禁直连 DB”规则**，测试照样全绿！铁律：**任何新加的 Lint/边界规则，落地后必须故意写一句违规代码做红队验活（看它真的报红）再还原**。
</details>

---

### `U25` · `055 + 056` The `improve-codebase-architecture` Skill（`k = 1`）
- **Q1（只读诊断设计巧思）**：`/improve-codebase-architecture` 在扫描仓库出诊断报告时，为什么先查 `git log` 变更热点，并且明确禁止在 HTML 诊断报告里提前写好重构后的具体接口代码？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：
  1. 查 `git log` 热点是为了遵守 **YAGNI**——只优先重构**近期频繁改动且痛感真实**的区域，不去折腾十年不动的老稳定代码（跳过 `Speculative` 投机重构）；
  2. 严禁早产接口是因为诊断阶段信息还不全，过早给出接口会把人类锚定在平庸方案上，真正接口应该等人类选定候选后，再走 Grilling + Design It Twice 深入设计。
</details>

---

### `U26` · `057` `implement-spec` For Refactors + 🏆 M4 Boss（`k = 2`）
- **Q1（🏆 M4 重构实战）**：在 `057` 里，面对牵扯 29 个路由的鉴权大重构，Matt 怎么用 **Design It Twice** 做出比单次设计好得多的接口？重构完成后，全量落地走的是哪套流水线？
- **Q2（🔁 M3 间隔回捞）**：假设这套 29 处路由重构的 PR 跑完了 644 个测试全绿并提了上去。按照模块 3 的评审体系，在人类亲自精审之前还应该过哪一步，以及这个 PR 在 `Merge Danger` 上应该怎么评级？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：派 **3 路并行子 Agent** 各自独立给出不同约束侧重的接口设计，再由人类比较优劣合成 **Hybrid 最优接口** → 沉淀 ADR → 走标准 **`/to-spec` → `/to-tickets`（DAG）→ `/clear` → `/implement-spec`** 并发迁移并全量跑绿测试。
- **Q2 Pass 要点**：必须先过独立上下文的双轴 **`/code-review`（Standards + Spec + `and fix what you find`）**；牵扯 29 处路由与核心鉴权属于 **High Blast Radius（大爆炸半径）+ 安全关键路径**，必须标高风险、由人类重点精审，绝不可免审直合。
</details>

---

## Block 5 · 模块 5：自动化检查、Lint、变异测试与数据源闭环（`058–072` · 11 题）

### `U27` · `058 + 059 + 060` Pruning `CODING_STANDARDS.md`（`k = 2`）
- **Q1（瘦身唯二出路）**：接手一份 421 行、堆满历任同事“沉积物（sediment）”的 `CODING_STANDARDS.md` 时，遵循“确定性永远优先于非确定性”，里面每一条不该留的规范只有哪两种出路？最终应该只留下哪类规则？
- **Q2（跨会话暂存与 Skill 拆分）**：在 `060` 中，Matt 审计出大量改造清单后没有直接在当前窗口硬改，而是用了什么技巧跨会话暂存计划？另外，把一个 Skill 拆成哪两半方便只借用其中一半？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：唯二出路是 **① 直接删除**（过时/多余/代码可推断）或 **② 下沉转化为确定性 Automated Check**（Lint/Typecheck/Hook）；文档里最终只保留**需要人类/LLM 上下文判断、且最好附带真实事故教训的判断型规则**（如 421 → 111 行仅留 15 条）。
- **Q2 Pass 要点**：用 **Secret Gist** 暂存跨会话改造计划再 `/clear`；把 Skill 拆成 **Steps（执行步骤）vs Reference（参考标准/清单）** 两半，可按需关闭历史日志扫描只复用评估逻辑。
</details>

---

### `U28` · `061 + 062` Our First Automated Checks（`k = 2`）
- **Q1（钩子时机与动态注入）**：为什么 **Pre-Commit Hook** 全面胜过 **Per-Edit Hook**？另外，`check-file-tokens.js`（限制单文件 `<= 5,000` tokens）为什么被称为“报错即动态 `AGENTS.md`（Error-Driven Progressive Disclosure）”？
- **Q2（延迟铁预算与双层门禁）**：`pre-commit` 的硬延迟预算是几秒？为什么 `062` 说 **`pre-commit` 只是 Soft Gate，不能拿来替代 CI**？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：Per-Edit Hook 在重构中间态会疯狂喷错、打断思维且暴烧 Token，Pre-Commit 只在完整变更准备落盘时拦截一次；`check-file-tokens.js` 平时占 **0 基准上下文 Token**，只有在某文件踩线拦截时，才通过报错信息动态吐出“如何按职责拆分大文件”的指南。
- **Q2 Pass 要点**：延迟铁预算是 **`< 3 秒`**（超时必须砍掉或加速）；Agent 或人类随时可用 `HUSKY=0` / `--no-verify` 绕过本地 `pre-commit`（Soft Gate），唯有 **CI 才是不可绕过的 Hard Gate**。
</details>

---

### `U29` · `063` Speeding Up Our Automated Checks（`k = 1`）
- **Q1（`< 1s` 极速调优与暗坑）**：为了把 `pre-commit` 压到 1 秒以内，`063` 采取了哪几项关键提速手段（答出至少 3 项，包含为什么要把 Vitest 从 `pre-commit` 移走）？升级 TS 7 时碰到了什么差点导致静默失效的坑？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**（任答 3 项）：① Biome 替 Prettier（`0.03s`）；② 用 `npm:` 别名双装 TS 5.9 + TS 7（`tsgo`，`~8s → 0.2s`）；③ `depcruise --cache`（`0.45s`）；④ `lint-staged --no-stash` 解决并行竞态；⑤ **把 Vitest 移出 `pre-commit` 归口 CI**（测试套件会随项目膨胀，迟早击穿 3 秒预算）。暗坑：直接全局换 TS 7 会让 `dependency-cruiser` 静默扫出 **0 个模块全绿假象**，所以才必须双装并通过植入违规做验活。
</details>

---

### `U30` · `064 + 065` Writing A Custom Lint Rule（`k = 1`）
- **Q1（白名单自定义 AST 规则）**：项目里 644 个测试全绿，却仍被 `sql.raw()` 的 SQL 注入打穿。为什么 Matt 不直接全局禁止 `sql.raw()`，而是用 `oxlint` 写自定义 AST 插件？报错文案里还刻意带上了什么关键信息？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：部分合法静态 DDL/模板场景仍需要 `sql.raw()`，粗暴全局禁用只会逼出大量豁免注释；白名单 AST 插件只拦截动态拼接/插值参数、放行纯静态字符串（全仓 139 文件仅 `576ms`）；并且报错文案自带**正向替换指引**（如改用 Drizzle `like()` 参数化查询），让 Agent 看一眼报错就能一次修对。
</details>

---

### `U31` · `066 + 067` Mutation Testing（`k = 2`）
- **Q1（反制水测试与等价变异体）**：变异测试（Stryker）的核心原理是什么，为什么它专治 Coding Agent 写假绿水测试？遇到 `90%` 分数、剩下几个未杀死的变异体时，为什么不应该强迫 Agent 刷到 `100%`？
- **Q2（执行位置与缓存暗坑）**：应该把 Stryker 塞进 `pre-commit` 吗？如果放进 `AGENTS.md`，要怎样收口范围、且严禁 Agent 读取哪个文件？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：主动往源码注入微小故障（如改 `>` 为 `>=`、删条件），若测试套件照样全绿就说明测试没测到真实行为（假绿）；硬刷 `100%` 会为无害的**等价变异体（Equivalent Mutants）**写出脆弱无意义的垃圾测试。
- **Q2 Pass 要点**：**绝不放进 `pre-commit`**（太慢），应放进 `AGENTS.md` 末位作信息反馈且限定 **Diff-Hunk 局部范围**；强制只用 `jq` 读 `reports/mutation/mutation.json`，**严禁读取陈旧增量缓存 `stryker-incremental.json`**。
</details>

---

### `U32` · `068 + 069 + 070` Data Sources & Diagnosing Bugs（`k = 1`）
- **Q1（瞎子 Agent 与红灯铁律）**：为什么 `068` 说“只看得到文件系统和测试的 Agent 本质上是个瞎子”？当线上或前端出现诡异 Bug（比如终端零报错、报错藏在浏览器 Console）时，`/diagnosing-bugs` 的第一铁律是什么，修完 Bug 后还要补哪一步防止复发？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：`Model → Harness → Agent → Environment` 最外层的 Environment 必须向 Agent 敞开运行时数据源（浏览器 Console、日志、只读 DB、Sentry 等），否则 Agent 无法验证现实；第一铁律是**在造出能稳定变红的 Tight Feedback Loop 之前，严禁猜测根因、严禁动代码**；修完后须将根因固化为确定性护栏（如 `070` 新增 `.dependency-cruiser.cjs` 的 `components-no-db-connection` 规则）。
</details>

---

### `U33` · `071 + 072` Verifying Frontend Apps + 🏆 M5 Boss（`k = 2`）
- **Q1（前端验证铁律与文档分层）**：用 `agent-browser` 给 Agent 装上前端“眼睛”时，应该把项目浏览器暗坑（如 Hydration 晚于 `networkidle`）全部塞进根 `AGENTS.md` 吗？前端断言和 PR 举证分别该用 DOM 还是截图？
- **Q2（🏆 M5 Boss + 🔁 M4 回捞）**：你的团队经常出现两类线上事故：① React 组件偷 import 后端 DB 工具导致前端打包崩溃；② 新加的表单校验测试全是假绿。请结合模块 4 + 模块 5，设计一套不击穿 `<3s` pre-commit 预算的组合防线（写明每层放在哪里、用什么机制验活）。

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：根 `AGENTS.md` 只放一行指针，把具体暗坑沉到 `docs/agents/agent-browser.md`（渐进披露）；铁律是 **「读 DOM 拿是非（精准省 Token），截图作 PR 证据（Before/After 视觉举证）」**。
- **Q2 Pass 要点**：① 用 `dependency-cruiser --cache` 写 `components-no-db` 边界规则放进 `<3s` `pre-commit` + CI Hard Gate，落地时**故意违规红队验活**；② 将 Diff 级 Stryker 变异测试写入 `AGENTS.md` 末位（不进 `pre-commit`）并用 CI/Review 把关；③ 业务核心逻辑抽入带 Seam 的 Deep Module，物理阻断测内部细节。
</details>

---

## Block 6 · 模块 6：自主 Software Factory 全链路、基础设施与 6 大工业任务（`073–103` · 21 题）

### `U34` · `073 + 074` Factory Goal & Sandboxing（`k = 2`）
- **Q1（信任阶梯与自动合并红线）**：登上 Trust Ladder（并发 `10–50+` Agent）时，为什么不是所有团队都该无脑冲 `50+`？另外，五站流水线里最后一站 `Merge`，**只有同时满足哪三个条件的 PR 才允许全自动合并（AFK Merge）**？
- **Q2（远程沙箱铁律）**：为什么不能直接在开发机本地开 10 个终端窗口跑 AFK 软件工厂？`074` 的基础设施铁律是什么？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：并发落点取决于公司的 **Tokens-to-Value Ratio（Token 投入产出比）** 与交付速率诉求，而非盲目堆数量；全自动合并红线：**双向门（Two-Way Door）+ 小爆炸半径（Small Blast Radius）+ 无数据库/数据迁移**。
- **Q2 Pass 要点**：本地多开会遇到资源争抢、整机凭证/文件系统爆炸半径过大、以及团队成员无法共享观察三大瓶颈；铁律：**本地跑 HITL，远程一次性沙箱跑 AFK（`1 server = 1 bot`）**。
</details>

---

### `U35` · `075` Setting Up Secrets And Permissions（`k = 1`）
- **Q1（链式触发与步级隔离）**：在 GitHub Actions 里搭建软件工厂时，为什么默认自带的 `GITHUB_TOKEN` 跑不通多阶段流水线，必须配置单仓 Fine-grained `FACTORY_PAT`？同时又为什么要做步级 Token 隔离（如 `explore` 与 `apply` 拆成双 Job）？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：GitHub 为防无限递归，规定默认 `GITHUB_TOKEN` 贴的标签或开的 PR **不会触发下一个 Workflow**，必须用带最小 6 权限（含易漏的 `Workflows: RW`）的 `FACTORY_PAT` 打破限制；拆开 `explore`/`apply` 双 Job 并做步级 Token 隔离是为了防止运行不可信外部 Issue 文本的 Agent 阶段直接拿到写权限或窃取高权 PAT。
</details>

---

### `U36` · `076` Running Your Own Coding Agent（`k = 0`）
> **免考核直接放行 · 助教 2 句收束锚点**：
> 1. 接入非 Claude 自有模型只需改单点文件 `.sandcastle/agent-workflows/shared/common.ts`（并同步 YAML CLI 安装与 Secret）；
> 2. 切记后续拉课改用 `npm run cherry-pick` 而非 `reset`，防止覆盖你改好的 Agent 配置。

---

### `U37` · `077 + 078` Your First Implementer（`k = 1`）
- **Q1（首条流水线边界）**：`078` 里第一个全自动 `Implementer` 已经硬扛过 `5,000` Token Husky Hook、675 测试、100% 变异测试和三视图浏览器截图验证，为什么它开的 PR `#3` 依然刻意锁在 **`Draft`** 状态不直接交给人审？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：通过 L1 Automated Checks 并不等于代码质量过关（事实上 `#3` 里仍藏着跨课节状态串味、零单测等真 Bug）；锁在 `Draft` 是为了强制经过下一站独立冷启动的 L2 **Automated Review（`agent:review`）** 清洗修复后，再由 Reviewer 将 PR 转为 `Open` 交棒人类。
</details>

---

### `U38` · `079 + 080` Splitting Build From Review（`k = 2`）
- **Q1（冷启动去偏设计）**：自主工厂里的 `Reviewer` 不仅与 `Implementer` 完全隔离上下文，而且在 `080` 中**刻意不给它看 PR 描述**。为什么要做这个反直觉设计？它实际抓出了哪类 Implementer 的偷懒/作弊行为？
- **Q2（正向反哺接口）**：`Reviewer` 除了直接在分支推送修复提交外，还在评审输出末尾加了一个什么专门喂给 `/retro` 的栏目？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：PR 描述是 Builder 自己写的“自辩状”，给 Reviewer 看会引入确认偏误（盲信 Builder 说“已测完/已修好”）；冷启动只看 **Diff + `CODING_STANDARDS.md` + 原始 Issue**，当场抓包 Implementer 往 `.oxlintrc.json` 偷加 7 条豁免、以及跨课节 `key` 串味与 `Number()` 越界漏洞。
- **Q2 Pass 要点**：输出 **`Rules this review wanted and could not find`** 清单，把“审查时本想拦但缺少规则”的信号直接喂给下游 `/retro`。
</details>

---

### `U39` · `081 + 082` Retro A Run（`k = 2`）
- **Q1（远程工厂复盘根因治理）**：对远程 Actions 的 `implement + review` 双 Run 做 `/retro` 时，发现 PR 里出现了两段重复的“评论文字墙”，且 `5,000` Token Hook 在修复阶段和 Reviewer 打起了内战。`082` 怎么根治“评论重复”？为什么拒绝把 `review` 改成每次改 1 行就提交，而是坚持 Commit 批处理？
- **Q2（人类品味纠偏）**：在 `082` 的 4 次实时人类否决里，当 AI 试图保护“内联 `why` 注释”并在 `AGENTS.md` 偷渡废指令时，Matt 是怎么拍板的？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：用确定的代码（`review.ts` 单一真相源拼接）取代让 LLM 拼评论，从根上消灭重复；坚持合理批处理 Commit 是为了避免高频触发重检查消耗算力并保持提交历史可读，同时针对性化解与 Token Hook 的冲突。
- **Q2 Pass 要点**：否决保留冗余内联 `why` 注释（真正的架构权衡应进 **ADR** 而非散落在源码注释里），同时手动清理 `AGENTS.md` 里被偷渡进来的无用废指令，守住上下文纯度。
</details>

---

### `U40` · `083 + 084` Explore Before You Commit（`k = 2`）
- **Q1（前端闸门与防注入）**：为什么来自公开 GitHub Issues、Sentry 或 Cron 的外部原始工单，**严禁**直接贴 `agent:implement` 进入开发？`084` 的批量只读 `agent-explore.yml` 靠哪三道结构性防线防范外部文本里的 Prompt Injection？
- **Q2（批量探索的超能力）**：把 9 条脏工单一次性打包送进单次批量 `Explore`（而非 1 单 1 跑），带来了什么单单探索做不到的高价值能力？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：原始外部工单充斥误报、缺复现信息、主观吐槽、重复单甚至恶意注入，直通 Implement 会狂烧 Token 造垃圾 PR。三道防线：① **沙箱出站限制 + Prompt 权威声明**双层防注入；② **`explore`（纯只读无写权）/`apply`（确定性代码落盘）读写分离**；③ **Zod v4 `strictObject` 强类型输出契约**。
- **Q2 Pass 要点**：**跨单按代码根因聚类与自动去重**（如查出 `#13` 与 `#12` 同源并自动关重复单，同时精准区分仅相关而非重复的 `#7`）。
</details>

---

### `U41` · `085 + 086` Chaining The Whole Factory（`k = 2`）
- **Q1（三元 Verdict 红线）**：串联整条 `Intake → Explore → Implement → Review` 后，`Explore` 输出的三种 Verdict（`easy-call` / `needs-a-human` / `blocked`）中，决定是否放行 `easy-call` 的两条硬红线是什么？为什么在 `086` 里 `#14 Landing Page` 会稳稳刹在 `needs-a-human`？
- **Q2（链尾防静默断链）**：在 `agent-implement.yml` 链尾用 `FACTORY_PAT` 自动贴 `agent:review` 标签的脚本里，为什么要严禁写 `|| true`？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：两条红线：① **涉及单向门或架构/产品决策绝非 `easy-call`**；② **「只要有丝毫犹豫，就不是简单题（if in doubt, it's not an easy call）」**。`#14 Landing Page` 缺少产品文案/视觉取向等 6 项未决业务决策，因此稳稳刹停交给人答复。
- **Q2 Pass 要点**：写 `|| true` 会把鉴权失败或 API 报错静默吞成“绿灯假成功”，导致整条流水线悄无声息断链；必须显式报错暴露故障。
</details>

---

### `U42` · `087 + 088 + 089` Factory Infrastructure 5 Slots（`k = 2`）
- **Q1（五槽位与无状态铁律）**：说出生产级软件工厂的 **5 个可插拔基础设施槽位**（标明哪两个是 `P1` 必须重点选型，哪个是 `P2`），并解释为什么 **Runner 必须极度可丢弃（零持久状态）**？如果缺了 `P2` 槽位，会直接废掉前面学的哪个核心能力？
- **Q2（抗过时与人类否决 AI）**：在 `089` 的 19 轮选型实战里，为什么 `/software-factory` 指南刻意声明“可能过时、须实时联网核价”？以及为什么 Matt 否决了“把编排器塞进沙箱/发版直接杀进程”，选了 `noSandbox()` + `waitForEvent` 架构？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：Ticket Tracker、Git Host、**Runner `[P1]`**、**Orchestrator `[P1]`**、**Observability `[P2]`**。Runner 零持久状态才能随时并行扩缩、崩溃即重拉且所有真相沉淀在 Git Host / Ticket Tracker；缺了 Observability（如 `OTEL_*` 接 Langfuse），你就拿不到远程 Run 轨迹，直接废掉远程 **`/retro`** 进化闭环。
- **Q2 Pass 要点**：AI 沙箱和云平台价格/额度变动极快，依赖模型训练期记忆必然选错；编排器是轻控制面且要跨长时间跟踪事件，发版时若直接杀掉正在等回调的编排进程会导致在途 Run 全部失联，`waitForEvent` 持久化状态才能无缝存活。
</details>

---

### `U43` · `090 + 091 + 092` Whiteboard Tasks & Auto Architecture Loop（`k = 1`）
- **Q1（白板不变量与熔断）**：在工厂任务白板设计中，`Run` 最核心的一条不变量是什么？针对“定时跑 `/improve-codebase-architecture`”任务，为什么要加**标签查重 + 存量工单熔断**，且为什么不能让同一个 Runner 诊断完就顺手直接把重重构做了？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：`Run` 核心不变量：**`A run never waits for a human`**（绝不原地挂起等人，跑完立即释放算力，由人类后续改票/贴标再触发新 Run）。加标签查重与存量工单熔断（如 `>5` / `>20`）是为了防止定时任务在没人理会时无限堆出垃圾工单；同 Runner 顺手做重重构会让上下文直接撑爆跌进 **Dumb Zone**，必须拆成独立 Run。
</details>

---

### `U44` · `093 + 094` The Ratchet（`k = 1`）
- **Q1（拉式油门与规则毕业）**：`Lint Rule Ratchet` 用来啃历史巨型技术债。相比把 Cron 从“每天 1 次”硬调成“每小时 1 次”，`094` 提出了什么更聪明的自适应加速机制？当全仓历史违规全部清零时，怎么实现规则自动收紧而不靠人记着去改配置？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：用 **`On merge, spawn another runner`**（每合并 1 个棘轮 PR 自动触发下一个，配合 `>5` 在途 PR 熔断）实现**拉式自适应油门**——人工审得快工厂就跑得快，人忙着不审就自动停住不积压；通过 `lint:all` / `lint:strict` 双桶机制，一旦清零自动触发条件分支开出**“规则毕业 PR”**把规则永久锁严。
</details>

---

### `U45` · `095 + 096` The Morning Rebase（`k = 1`）
- **Q1（零 Token 优先与斩断死循环）**：面对 100 条 Open PR 的午夜自动 Rebase 任务，如何兼顾并发、省 Token、防覆盖他人提交，以及防止一条永远解不了（或已被主干功能替代 Superseded）的 PR 每晚无限重试空烧钱？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：① Orchestrator 过滤 `unblocked` 过期 PR，按 **1 Runner / PR** 并发扇出；② **零 Token 确定性脚本先试跑 Rebase**，只在真正冲突时才按需唤醒 Agent；③ 统一使用 **`--force-with-lease`** 防覆盖新提交；④ 遇不可解冲突或 Superseded PR 时，在 Git Host 贴 **`blocked`** 标签并向 Ticket Tracker 建单，彻底斩断次日午夜死循环。
</details>

---

### `U46` · `097 + 098` The Slow-Query Monitor（`k = 1`）
- **Q1（Pull 优于 Push）**：把生产数据库慢查询告警接入软件工厂时，为什么 `098` 否定了“收到一条告警 Webhook 就立刻起一个 Runner”的 Push 模式，改成了什么架构来防洪峰烧 Token？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：线上慢查询高峰可能一分钟轰炸几千条告警，Push 1:1 派单会瞬间炸穿预算；改为 **定时 Pull 第三方监控 API（如 PlanetScale）** → 联合存量工单聚类去重 → 按影响打 `mild`/`severe` 标签 → **仅对尚无 PR 的 `SEVERE` 工单**派发修复 Runner 并回写原工单。
</details>

---

### `U47` · `099 + 100` Prototyping（`k = 1`）
- **Q1（异步多轮原型环与红线）**：工厂自动化原型流程如何让非技术产品/设计师直接参与多轮异步打磨？为什么这条流水线产出的 Draft PR 必须打上**禁合标签**？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：借助 Ticket Tracker 做统一 UI——探索裁决或人工贴 `needs prototype` 触发 Prototype Runner 开出带自动预览部署链接的 Draft PR，干系人直接在工单里 **`@agent` 追评**即可携历史上下文重入迭代；强制禁合是因为**原型本质是高保真 Spec，绝不直接合入生产主干**（避免未经深模块设计与完整测试的探针代码污染仓库）。
</details>

---

### `U48` · `101 + 102` Factory Implement Spec（`k = 2`）
- **Q1（v1 vs v2 并发扇出汇聚）**：把本地 `/implement-spec` 搬上云端工厂变成“白班 Wayfinder 规划 / 夜班工厂吞吐”时，为什么 `102` 淘汰了“单个 Runner 扛下整层 Frontier”的 `v1`，改选了 **`v2`**？请简述 `v2` 的核心数据流（包含探索笔记怎么跨无状态 Runner 传递）。
- **Q2（🔁 M4 + M5 综合回捞）**：夜班 `v2` 工厂一口气并发跑完 8 张票并经专用 Merger Runner 合成总 PR。为了让这个 PR 明早送到你眼前时能用最短时间安全合并，它在上游必须依赖哪些“刹车”提前就位（至少说出 3 项不同层级的刹车）？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：`v1` 让单 Runner 扛整层 Frontier，一旦同时起 5 份应用实例/测试套件，机器内存和上下文瞬间撑爆；`v2` 由**确定性 Orchestrator 代码计算 DAG Frontier** → **每张票派 1 个独立 Runner 扇出** → 产物推远端分支、探索笔记靠**远端分支 + Spec 评论指针**外化传递 → `Once all complete...` 汇聚屏障 → 唤醒**专用 Merger Runner** 顺序合并并进入下一层。
- **Q2 Pass 要点**（任答 3 项跨层刹车）：① L1 确定性 CI Hard Gate（TS/Biome/`depcruise` 模块边界/单测/AST Lint）；② L2 冷启动独立 Reviewer（不读 PR 描述、抓偷加豁免、吐 `Rules wanted`）；③ 变异测试与 `agent-browser` DOM+截图举证；④ `pr` Skill 输出 `Summary + Before/After Evidence + Merge Danger` 供人按风险分诊。
</details>

---

### `U49` · `103` Wrapping Up（`k = 0`）
> **免考核直接放行 · 助教 2 句收束锚点**：
> 1. 牢记 Matt 结业时的两大认知修正：**`Wayfinder` 其实是披着刹车外衣的强力油门**，而 **`Review` 体系才是破解全行业头号瓶颈的最重磅武器**；
> 2. 哪怕建起自主工厂，**HITL 直连协作（地基）+ Domain Language（头号复利）** 永远不能丢。

---

## Block 7 · 模块 7：Live Office Hours 精华萃取 & 结业终极考（`OH-P04`–`OH-P09` · 5 题）

### `U50` · `OH-P04` + `OH-P05`（Day 1 上下午精华，`k = 1`）
- **Q1（150k 三约束 & Why 先行）**：`OH-P05` 指出把会话控制在 `150k` 以内不止是为了防模型“变笨（忠实度下降）”，还有哪两个硬工程/成本约束？另外，怎么避免 `/grill` 一开场问出一堆弱智问题，以及共享 Wiki 为什么强调 **`Write history, not the present`**？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：`150k` 另两大约束是 **Prompt Cache 过期/重算成本暴增**与 **Prefill 预处理延迟飙升**；Grilling 开场先讲透业务 **Why（背景与目标）** 即可瞬间消灭弱智提问；Wiki 写历史事件追加而非覆写现状，能防止多 Agent/多时段互相覆盖丢失决策脉络。
</details>

---

### `U51` · `OH-P06` + `OH-P07`（Day 2 上下午精华，`k = 1`）
- **Q1（CodeHealth 9.5 断崖与黑灯工厂死穴）**：根据 `OH-P06` 引用的 Adam Tornhill 研究，代码健康度从 `10` 跌到 `9.0` 时 AI 缺陷率会发生什么剧变？这为什么从结构上宣判了“完全无人的黑灯工厂（Dark Factory）”会失败？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：CodeHealth 只要跌到 `9.0`（哪怕在人类眼里还算不错），AI 缺陷率就会飙升约 **60%**（而维持 `9.5–10.0` 健康代码能省下 **40–45% Token**）；因为代码库是**有状态的**，黑灯工厂一旦无人把关放入架构腐化，坏代码会像毒素一样在后续所有会话里被 AI 反复模仿放大（复利腐败）。
</details>

---

### `U52` · `OH-P08` + `OH-P09`（Day 3 上下午精华，`k = 1`）
- **Q1（借口注释与 Chesterton's Fence）**：`OH-P08/09` 里对 40 万行 TS 生产仓跑“Comments Considered Harmful”审计时，为什么说大量注释其实是藏着真实 Bug 的“借口”？动 30 年老代码库做清理重构时，又为什么必须遵守 **Chesterton's Fence（切斯特顿栅栏）**？

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Pass 要点**：定量审计发现 20% 的注释里大量是 `eslint-disable` 或解释怪异绕路的“借口注释”，掀开下面直接揪出过期闭包等真实缺陷（真正有价值的“为什么”应进 ADR/Glossary，其余靠清晰代码和棘轮清零）；动老代码必须先查清“那道看似愚蠢的栅栏当初为什么建在那里”（兼容历史数据/外部协议/线上事故），搞懂前绝不盲拆。
</details>

---

### `FINAL` · 🏆 结业终极架构实战考（`k = 2`）
- **Q1（全链路诊断与纠偏）**：假设你周一回到公司，老板兴奋地说：“我们已经买了最高配 Claude/Codex 账号，打算这周直接用 GitHub Actions 挂 20 个并发 Agent 自动接所有用户 Issue 并自动 Merge PR！”请你用本课程的**完整因果体系（至少串联 4 个模块的核心概念）**，指出老板这套方案会怎么翻车，以及你建议的正确演进顺序是什么？
- **Q2（个人项目 4 周落地蓝图）**：结合你手头正在做的一个真实项目（或最近常写代码的仓库），给出你接下来 **4 周的落地优先级清单（Week 1 → Week 4）**——每周只选 1–2 个最高杠杆动作，说明你会先装哪道刹车、什么时候引入 Wayfinder / Review / 自动化工厂。

<details>
<summary>助教评分要点与追问提示（答题前请勿展开）</summary>

- **Q1 Pass 要点**：至少串联 4 个模块说清因果——① 违背 **Brakes 先于 Accelerators**，缺护栏直接叠并发必成 **Slop Cannon**，且有状态代码库会被迅速投毒跌破 CodeHealth `9.5`；② 外部脏 Issue 直通 Implement 无只读 **Explore（防注入+去重+三元 Verdict）**必狂烧 Token；③ 无独立**冷启动 Reviewer**（不看 PR 描述）与 **CI Hard Gate** 必然放行偷豁免/水测试；④ 全自动 Merge 违背**“仅小半径双向门无迁移”**红线，必炸线上。正确顺序：HITL 建信任 + Domain Language → 确定性 `<3s` 检查 & 模块边界 → `/pr` + 双轴 `/code-review` + `/retro` → 单任务小流量沙箱工厂 → 逐步爬 Trust Ladder。
- **Q2 Pass 要点**：真实、克制、按复利排序（绝不是 Week 1 就搭 5 槽位云工厂！）：Week 1 夯实 `GLOSSARY.md` + 极简 ADR + `<3s` Pre-Commit/CI 确定性检查；Week 2 跑顺 `/pr` + 双轴 `/code-review` + `/retro` 正循环并修剪 `CODING_STANDARDS.md`；Week 3 用 `/codebase-design` + `depcruise` 治理高热点遗留深模块 & 接 Data Sources（`agent-browser`/日志）；Week 4 挑 1 条低风险高确定性任务（如 Ratchet 或 Explore）点火远程沙箱工厂并配齐 Observability。
</details>
