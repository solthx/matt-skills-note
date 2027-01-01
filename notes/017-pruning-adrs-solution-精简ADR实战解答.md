# 017 - Pruning ADRs Solution（精简 ADR 实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `017 Pruning ADRs Solution.mp4` |
| **视频时长** | `05:12` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/grill-with-docs`（`grilling` + `domain-modeling`）、`ADR-FORMAT.md`、`GLOSSARY.md`、`AGENTS.md` |
| **前置 / 关联课次** | 上一课：[016 Pruning ADRs](./016-pruning-adrs-精简ADR.md) ｜ 下一课：[018 Q&A: Domain Language](./018-qa-domain-language-领域语言答疑.md) ｜ 前置关联：[013 Writing an ADR Solution](./013-writing-an-adr-solution-编写ADR实战解答.md) |
| **一句话结论（TL;DR）** | 5 分钟教科书级 ADR 修剪实录：确立「**删除被推翻的旧 ADR、把放弃方案写进新 ADR 的 `Considered Options`**」以消灭 Agent 误读陷阱；用三门槛 + 代码反查把 11 份 ADR 精炼到 8 份；并在 diff 审阅时果断删掉 AI 顺手塞进 `AGENTS.md` 的冗余 `lucide-react` 约定，点破“记录**决定不做某事**”才是黄金级 ADR。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节极其精炼的 5 分钟实操课，逻辑干净、没有废话。不过与 `013` 那种多轮激烈拉扯的 Scenario Testing 不同，本课 Matt 在一轮内就打包答完了 Q1–Q6，且对 Claude 的大部分判断高度认可——**整份 Q1–Q6 决策清单与前后 ADR 原文通过本笔记即可 95% 吸收**。
- 真正值得花 **2 分钟定向跳看** 的是三个极具工程品味的瞬间：
  1. **Q1 的一针见血（`00:18–00:56`）**：Claude 主动反驳传统“标 `Status: deprecated` 留档”的做法，指出留在 `docs/adr/` 里的旧 ADR 是 **Coding Agent 的致命陷阱**。
  2. **Diff 审查手撕 `AGENTS.md` 冗余规则（`03:53–04:09`）**：Claude 悄悄在 `AGENTS.md` 加了一句“所有图标用 `lucide-react`”，Matt 二话不说手动删掉——**Agent 读代码就能自己看出来的事，绝不该写进指令文件**。
  3. **审阅新生的 `0012`（`04:23–04:56`）**：体会为什么**记录“决定不做某事（the decision *not* to do something）”**是代码本身永远无法表达的最高价值 ADR。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:18–00:56` | **高能 Q1**：为什么 superseded ADR 留在目录里是 Agent 陷阱 → 确立「删旧 + 新 ADR 记 `Considered Options`」 | **核心认知升级**：直接修正了传统人类团队沿用十年的 ADR 归档习惯 |
| `01:46–03:21` | Q3（`0008` `ip-api` 被推翻 → 改写 `0012`）与 Q4（`0010` 换 Postmark 但因 `MailTransport` 接口而不写新 ADR） | 直观对比两种“代码已变”的不同处置：一个是高价值新 ADR，一个是直接删掉零替代 |
| `03:53–04:09` | **高能纠偏**：审 Git diff 时抓出并手动删除 Claude 塞进 `AGENTS.md` 的 `lucide-react` 约定 | 感受极简上下文治理的肌肉记忆——警惕 Agent 替你往 `AGENTS.md` 悄悄灌水 |
| `04:23–04:56` | 审阅 `0012` 并点破“否定决策”的不可替代性 | 读懂什么叫从代码里永远推不出来的 *Why* |
| `00:00–00:18` & `03:40–03:53` | 敲入提示词等待探索 & 等待执行落盘 | **可直接跳过** |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 5 分钟实战课的全部判断准则与细节。

- **背景与要解决的问题**：接 `016` 预埋的 11 份混合质量 ADR（`0001`–`0011`），Matt 在全新会话运行 `/grill-with-docs`，要求对照真实代码完成精简（删除或弃用）。
- **核心观点与判断法则**：
  1. **严禁把 `Superseded / Deprecated` ADR 留在 `docs/adr/`**：留在目录里的过时 ADR 是陷阱，Coding Agent 和新人极易把它当成现行规则。**正确做法**：删掉旧文件（Git 历史天然留底），并在替代它的新 ADR 的 `## Considered Options` 里写明 *"We did this, and dropped it, because..."*；Deprecation 仅保留给“决策直接废弃且无任何替代方案”的极罕见场景。
  2. **代码反查发现的四类精准处置（11 份 → 8 份）**：
     - **纯琐碎不达标 → 直接删**：`0007`（`lucide-react`）与 `0011`（Prettier）替换廉价、毫无意外感（`.prettierrc` 本身就在强制执行），全删。
     - **决策已反转且含真实权衡 → 删旧写新**：`0008` 曾规定查 `ip-api.com` 并否决收全价，但代码现已改成未知国家直接收全价以防高峰卡死；删 `0008`，新建 `0012`（编号顺延不填空缺），把 `ip-api.com`（45 req/min、明文 HTTP、高峰阻塞）放进 `Considered Options`。
     - **前提已过时但新方案有抽象层 → 只删不新建**：`0010`（邮件打服务端日志）已过时，代码已接 Postmark；但因封装在可复用的 `MailTransport` 接口后，换供应商很便宜，**不给 Postmark 写新 ADR**，直接删 `0010`（`mailer.server.ts` 顶部注释已说明 fallback）。
     - **硬核规则 + 稳定编号高于文件数 → 保留不合并**：保留 `0001`–`0006` 与 `0009`；尽管 `0001`/`0002` 相关，但 `refunds.server.ts` 已引用 `docs/adr/0001-0004`，**稳定编号比少 1 个文件更值钱**。
  3. **跨文件一致性核查必须落到源码**：Claude 发现 `0009` 仍用旧词 `"learner"` 和 `"Staff"`，专门核查源码 `checkPppAccess` 确认 `"Staff"` 实际指 `Platform Admins` **外加课程所属 `Instructor`**，于是精准改写 `0009` 而不污染 `GLOSSARY.md`。
  4. **绝不让 `AGENTS.md` / `CLAUDE.md` 被“可推断约定”灌水**：Claude 善作主张往 `AGENTS.md` 加了 `- All icons come from lucide-react. Do not add a second icon library.`，Matt 在审 diff 时直接手动删掉——Agent 自己看代码就能推断出的库选型，没资格占上下文指令位。
- **关键实战回放**：`/grill-with-docs` 发起审计 → Agent 反查真实代码抛出 Q1–Q6 → Matt 一口气语音/单轮答完 Q1–Q6 → 确认 5 点执行计划 → Agent 删 4 改 1 增 1（`0001–0006, 0009, 0012` 共 8 份）→ Matt 审 Git diff 抓出并手删 `AGENTS.md` 多余一行 → 审阅 `0012` 完工。
- **最容易漏掉的隐形细节 / 金句**：**`0012` 是黄金标准 ADR——它记录的是「决定不做某事（the decision *not* to do something）」**。代码永远只能体现“正在做什么”，永远无法表达“试过 `ip-api.com` 踩坑后弃用”；不写下来，未来某个热心的 Agent 迟早会帮你“修复”未知国家查询，把 `ip-api.com` 重新加回来。

---

## 🧠 核心脉络与深度拆解

### 1. 起手关键：先对照真实代码，再聊文档去留（`00:00–00:18`）
- Matt 在干净的 Claude Code 会话里只打了一句自然语言：
  > `/grill-with-docs We have a bunch of ADRs in this repo, and I want to prune them down a little bit either by deleting them or deprecating them.`
- Matt 特别点出观察细节：Claude 没有把主对话外包给子 Agent，而是派后台探索**逐一核对每份 ADR 与真实代码是否还一致**。正是这一步代码反查，才让后续 `0008`（实际已反转）、`0010`（已换成 `MailTransport` + Postmark）和 `0009`（`checkPppAccess` 里 `"Staff"` 的真实语义）全部无所遁形。

### 2. Q1：先立规则——为什么「保留 Deprecated ADR」是 Agent 陷阱（`00:18–00:56`）
Claude 非常聪明地没有直接逐文件建议删留，而是先在 **Q1** 和 Matt 对齐“删除”与“弃用”的边界，给出三个选项：
- **(a)** 从未达标的直接删；曾经真实生效后被推翻的标 `Status: deprecated` / `superseded by ADR-NNNN` 留档防复发。
- **(b) [Claude 强推 & Matt 拍板]**：凡不再适用或从未达标的一律删除；已被推翻的决策，在新 ADR 的 `## Considered Options` 里记录“曾试过 X，因 Y 放弃”，然后删掉旧文件。
- **(c)** 永不删除，全部加状态标记。

**Claude 说服 Matt 的核心论据**：
> *"A superseded ADR sitting in `docs/adr/` is a trap: agents and new readers will treat it as current. The useful part of a reversed ADR is 'we tried X and backed out because Y,' and that reads better as a rejected option in the ADR that replaced it. That leaves deprecation for the rare case where a decision is dropped and nothing replaces it."*

Matt 干脆采纳 **(b)**，并顺带点出安全网：**删掉 ADR 并不是消灭历史——它永远躺在 Git 提交历史里**，真要考古随时能翻出来，但工作树必须只留当前真相。

### 3. Q2–Q6：六把手术刀精准处置 11 份 ADR（`00:56–03:40`）
Matt 采取**单轮打包回答**的高效节奏（不逐题来回拉扯，一口气把 Q1–Q6 全部回应完）：

| 问题 | 涉及 ADR | 代码核查真相 | 决策与底层逻辑 |
| :--- | :--- | :--- | :--- |
| **Q2** | `0007`（`lucide-react`）、`0011`（`Prettier`） | `.prettierrc` 已强制格式；图标库替换极廉价 | **全部删除**。都不满足难逆转与意外性，`0011` 甚至毫无权衡。 |
| **Q3** | `0008`（`ip-api.com`） | 代码现已改做当年否决的方案：未知国家直接收全价，绝不发起外部 HTTP 查询 | **删 `0008` + 新建 `0012`**。反转本身是高价值权衡（高峰不卡页面 vs 损失部分非 Cloudflare 用户的 PPP 优惠），把 `ip-api.com` 写入 `0012` 的 `Considered Options`。 |
| **Q4** | `0010`（邮件打服务端日志） | 代码已接入 Postmark，且封装在可复用的 `MailTransport` 接口之后 | **直接删 `0010`，不建新 ADR**。抽象接口让替换邮件商极其廉价（不满足 Hard to reverse），且 `mailer.server.ts` 注释已交代 fallback。 |
| **Q5** | `0001`–`0006`、`0009` | `refunds.server.ts` 显式引用 `docs/adr/0001-0004`；`0005`（美分整数）、`0006`（SQLite+Drizzle）、`0009`（购买固化国家）全部达标 | **全部保留，且不合并 `0002` 到 `0001`**。**稳定编号比减少 1 个文件更重要**（*"stable numbers are worth more than a smaller pile"*），避免破坏代码注释中的路径引用。 |
| **Q6** | `0009` 术语漂移 | `0009` 写了 `"learner"` 和 `"Staff"`；核查源码 `checkPppAccess` 发现豁免对象是 `Platform Admins` **+ 课程所属 `Instructor`** | **原地改写 `0009` 对齐 `GLOSSARY.md`**；因 `"Staff"` 只在代码中出现，不往术语表硬塞词条。 |

### 4. 全课最锋利的两次工程师品味体现（`03:49–04:56`）
1. **Diff 审查截杀 `AGENTS.md` 灌水（`03:53–04:09`）**：
   - 在 Q2 中 Claude 顺带提了一句“删掉 `0007` 后，在 `CLAUDE.md` 里保留一行 `all icons come from lucide-react`”，Matt 答 Q2 时没注意细节，结果执行时 Claude 往 `AGENTS.md` 的 `## Conventions` 塞进了一行约束。
   - Matt 审完 Git diff 立刻动手把那行删掉：**“我觉得这是 Agent 自己就能从代码里搞明白的指令，没必要留着。”** 这印证了高水平 Agent 工程的一个核心纪律——**只把 Agent 无法从代码推断出的规则写进 `AGENTS.md` / `CLAUDE.md`**，每一行废话都在稀释核心约束的注意力权重。
2. **`0012` 为何是教科书级 ADR（`04:23–04:56`）**：
   - 审阅新建的 `0012-charge-full-price-when-the-country-is-unknown.md` 时，Matt 高度赞叹：代码只呈现“如果缺少 `CF-IPCountry` 就收全价”，但**绝不会告诉你我们曾用过 `ip-api.com`、在流量高峰把课程列表和购买页拖死了、而且它还是明文 HTTP + 45 req/min 限流**。
   - **记录“刻意不做某事”的理由**，才是防范未来人类工程师或新 Agent 重蹈覆辙的最强护城河。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 被删除的 4 份典型反面教材原文

**① 琐碎偏好类（不满足三门槛，直接删除）：**
```markdown
# 0011-use-prettier-and-leave-its-settings-alone.md
# Use Prettier, and leave its settings alone

Every file is formatted with Prettier, with the `.prettierrc`
the repo started with. We will not argue about quotes,
semicolons or print width, and nobody changes the settings to
suit their own taste.
```

```markdown
# 0007-use-lucide-react-for-icons.md
# Use lucide-react for icons

We looked at Heroicons, Phosphor and Lucide. Lucide has the
widest set and matches the shadcn/ui components we already use,
so all icons come from `lucide-react`. Do not add a second icon
library.
```

**② 前提过时 + 已有抽象接口替代类（直接删除，不写新 ADR）：**
```markdown
# 0010-refund-emails-go-to-the-server-log.md
# Refund emails go to the server log until we choose a mail provider

A learner who asks for a refund is promised a confirmation email, but
Cadence has no mail transport. `raiseRefundRequest` builds the
full message and the refund route writes it to the server log, and
the settings page stays the learner's record of a pending
Refund. Sending from our own SMTP server would mean running SPF, DKIM
and a sender reputation ourselves, and signing up with a provider now
would commit us to a pricing tier before we know our volume.

## Consequences

No learner actually receives the confirmation, and the line "we will
email you again when it is done" is a promise we cannot keep yet. When
a provider is chosen, it replaces the `console.log` in the refund
route.
```

### 2. 反转决策的黄金样板：`0008`（删）→ `0012`（增）

**删除的旧文件 `0008-look-up-unknown-countries-with-ip-api.md`：**
```markdown
# Look up a buyer's country with ip-api.com when the request does not carry one

Purchasing-power prices depend on the buyer's country. Behind
Cloudflare the request carries it in the `CF-IPCountry` header,
but not every request comes through Cloudflare. When the header
is missing, `resolveCountry` looks up the first
`X-Forwarded-For` address on ip-api.com's free endpoint, and
only falls back to full price if that lookup fails.

## Considered Options

- **Bundle a MaxMind GeoLite2 database.** Rejected: it needs a
licence key, a download of tens of megabytes, and an update
every month.
- **Charge full price whenever the country is unknown.**
Rejected: it overcharges exactly the learners purchasing-power
pricing is for.

## Consequences

The course list, the purchase page and every lesson page for a
discounted purchase can wait on a network call. The free
endpoint is plain HTTP and limited to 45 requests a minute.
```

**替代新建的黄金范本 `0012-charge-full-price-when-the-country-is-unknown.md`：**
```markdown
# Charge full price when the buyer's country is unknown

Purchasing-power prices depend on the buyer's country, which
`resolveCountry` takes from the `CF-IPCountry` header and
nothing else. When the header is missing, the country is unknown
and the buyer pays full price, so a page never waits on a
network call to learn where the buyer is.

## Considered Options

- **Look up the first `X-Forwarded-For` address on ip-api.com.**
We did this, and dropped it: the course list, the purchase page
and lesson pages for discounted purchases waited on the lookup
and stalled at peak. The free endpoint is also plain HTTP and
limited to 45 requests a minute.
- **Bundle a MaxMind GeoLite2 database.** Rejected: it needs a
licence key, a download of tens of megabytes, and an update
every month.

## Consequences

A Student who would qualify for a purchasing-power price, but
whose request does not come through Cloudflare, is charged full
price.
```

### 3. 被 Matt 手动否决回滚的 `AGENTS.md` 变更与 `0009` 术语对齐

```diff
# AGENTS.md（Matt 在审阅 diff 时手动撤销，拒绝写入可由代码推断的库约定）
  ## Conventions
- - All icons come from `lucide-react`. Do not add a second icon library.
```

```diff
# 0009-record-the-buyers-country-on-the-purchase.md（核查 checkPppAccess 源码后精准对齐）
- ...a learner's price and access would change as they travel...
+ ...a Student's price and access would change as they travel...
- Staff are exempt from the country check...
+ Platform Admins, and the Instructor who owns the course, are exempt from the country check...
```

> **最终 `docs/adr/` 目录（`11` → `8` 份）**：`0001`、`0002`、`0003`、`0004`、`0005`、`0006`、`0009`、`0012`（视频结尾 Matt 扫屏幕随口说 "eight, nine entries"，实际目录精确留存 **8 份**，空号 `0007`/`0008`/`0010`/`0011` 绝不回填）。

### 4. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版 `skills/engineering/domain-modeling/ADR-FORMAT.md`：
- **Q1 选项 (b) 已原封不动写入官方规范**：`## When a decision changes` 明确要求 *"write a new ADR for the new decision, list the old approach in its Considered Options ('we did this, and dropped it, because...'), and delete the old ADR. Git keeps it."* ——几乎逐字复刻了本课 `0012` 的写法！
- **编号策略完全一致**：`## Numbering` 规定 *"Scan `docs/adr/` for the highest existing number and increment by one."* ——所以删除 `0007`/`0008`/`0010`/`0011` 后，新 ADR 编号直接跳到 **`0012`**，永不复用旧号、永不重排已有编号（呼应 Q5 保护 `refunds.server.ts` 引用）。
- **“否定决策”范例被官方重点强调**：`### What qualifies` 专门单列两条——`Boundary and scope decisions ("The explicit no-s are as valuable as the yes-s")` 与 `Rejected alternatives when the rejection is non-obvious`，与本课对 `0012` 的盛赞高度呼应。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Superseded ADR Trap（过时 ADR 陷阱）** | 将已被推翻的 ADR 标为 `Deprecated`/`Superseded` 后仍留在 `docs/adr/` 中，导致后续 Coding Agent 检索时误将其当作现行约束执行。 | 盲目套用传统“只增不删”归档规范 |
| **Negative Decision（否定型决策）** | “决定**不做**某件显而易见之事”的决策（如 `0012` 拒绝接 `ip-api.com`）；因代码本身无法表达“未实现的原因”，属于最高价值的 ADR 素材。 | — |
| **Stable ADR Numbering（稳定 ADR 编号）** | 仅向最大编号递增（如 `0011` → `0012`），绝不为填补删除空缺或合并文件而重排已有编号，以保护代码注释与文档中的既有引用。 | 重排编号（Renumbering） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **对 Agent 而言，删掉旧 ADR 比标 `Deprecated` 安全十倍**：旧文件留给 Git 历史，教训装进新 ADR 的 `## Considered Options`（*"We did this, and dropped it because..."*）。
2. **有良好抽象接口的技术选型，往往不配写 ADR**：Postmark 躲在 `MailTransport` 接口后面，替换成本低，直接删掉旧 `0010` 即可，切忌为每个第三方依赖写 ADR。
3. **像防毒一样防备 `AGENTS.md` / `CLAUDE.md` 灌水**：哪怕是 Agent 好意建议的一行 `"use lucide-react"`，只要 Agent 扫一眼 `package.json` 或现有组件就能自行推断出来，就毫不留情删掉。
4. **审 Git diff 是人机协作的最后闸门**：Matt 在问答阶段对 Q2 笼统点头的附带建议差点溜进 `AGENTS.md`，全靠最后扫 diff 拦住——**永远不要跳过审查直接 commit**。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **单轮打包回复 Grilling 问题**：面对 Agent 一次抛出的 Q1–Q6，不必逐题对话，按 `Q1: ... / Q2: ...` 一次性给出明确指令（配合语音输入更快），省时又省上下文 token。
- [ ] **把“删旧建新”规则固化进你的 ADR 审计 Prompt**：

```text
/grill-with-docs 审计 docs/adr/ 中所有 ADR：
- 必须先对照真实源码核对每一份 ADR 是否已经过时或术语漂移；
- 不要用 Status: deprecated 保留已被推翻的旧文件（避免误导后续 Agent）：如果原决策已反转且新决定仍满足三门槛，新建顺延编号的 ADR，在 Considered Options 里写清 "We did this, and dropped it because..."，然后直接删除旧文件；
- 如果新方案藏在可替换的抽象接口后、或原 ADR 只是琐碎工具偏好，直接删除且不建新 ADR；
- 禁止为任何 Agent 可从代码自行推断的库/格式约定往 AGENTS.md 或 CLAUDE.md 追加规则。
```

---

## 🔍 批判性思考 & 时效性提醒

- **关于 `0007`（`lucide-react`）该不该写进 `AGENTS.md` 的细微边界**：
  在 Cadence 这样结构清晰的单一应用中，Agent 读 2 个组件就知道全站用 `lucide-react`，删掉 `AGENTS.md` 那行规则非常明智。但在**历史遗留的大仓**里（如果代码里已经混着 `heroicons`、`react-icons` 和 `lucide-react` 三套库，且团队正处于迁移期），Agent 仅靠读代码就**无法推断**该用哪套——此时才需要在 `AGENTS.md` 或 ESLint `no-restricted-imports` 里显式禁止旧库（并且 **Lint 规则永远优于自然语言 Prompt**，后文模块 5 会重点展开）。
- **关于在代码注释里硬引用 `docs/adr/0001-0004`**：
  本课 Q5 因 `refunds.server.ts` 引用了编号而放弃合并 `0001`/`0002`，这提示我们一个很好的工程习惯：**当某段反直觉业务代码强依赖某份 ADR 时，在代码旁留一句简短注释指向 `docs/adr/NNNN` 非常有用**，同时配合“永不重排编号”纪律，让代码与 ADR 形成稳固双向锚点。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/domain-modeling/ADR-FORMAT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/ADR-FORMAT.md)
- [mattpocock/skills — `docs/engineering/domain-modeling.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/domain-modeling.md)
- 上一课：[016 - Pruning ADRs（精简 ADR）](./016-pruning-adrs-精简ADR.md)
- 下一课：[018 - Q&A: Domain Language（领域语言答疑）](./018-qa-domain-language-领域语言答疑.md)
