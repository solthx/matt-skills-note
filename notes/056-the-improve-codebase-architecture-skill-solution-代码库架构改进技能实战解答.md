# 056 - The improve-codebase-architecture Skill Solution（代码库架构改进技能实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `056 The improve-codebase-architecture Skill Solution.mp4` |
| **视频时长** | `05:35` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/improve-codebase-architecture`、`codebase-design`、`Explore` 子 Agent、`/to-spec`、`/to-tickets`、`/implement-spec` |
| **前置 / 关联课次** | 上一课：[055 The improve-codebase-architecture Skill](./055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) ｜ 下一课：[057 implement-spec For Refactors](./057-implement-spec-for-refactors-用implement-spec做架构重构.md) |
| **一句话结论（TL;DR）** | 仅耗 `36.3k`（4% 上下文）即扫出 `access.server.ts` 背后触目惊心的碎片化现实（仅 4 个路由导入、`~25` 个路由自行重写鉴权、15 份手抄 `getUserById`、0 测试、2 个真实安全漏洞），并以极具视觉冲击力的 HTML 报告给出 4 张分层候选卡（2 `Strong` + 1 `Worth exploring` + 1 `Speculative`），示范了跳过 `Speculative`、选中 1+2+3 启动 Grilling，并明确“架构重构极耗 Token，默认走 `/to-spec` → `/to-tickets` 而非原地硬改”。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课的全部事实数据、4 张候选卡详情、ADR 冲突批注、以及后续转入 Spec/Tickets 的工作流决策，均已在本文档中完整无损还原；同时，真正的 Grilling 深度拷问与代码落地全部放在了下一课 [057](./057-implement-spec-for-refactors-用implement-spec做架构重构.md)（本片在 Grilling Q1/Q2 刚开场时便收尾）。
- 但仍然**强烈建议花 2 分半钟按时间戳跳看 HTML 报告演示片段（`00:55–03:37`）**——亲眼看看 Agent 混用 **Mermaid 蜘蛛网依赖图** vs **手工暗色深模块卡片**，以及用**红色堆叠横条（Cross-section）**把“27 个路由重复解 Cookie / 18 次 4 种措辞抛 401 / 15 份手抄 `getUserById`”坍缩成一条 `Request → Viewer` 虚线接缝时的视觉冲击力。这种直观体感，能让你立刻明白为什么视觉报告远胜终端里的万字分析。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:54` | 输入 Prompt + `Explore` 子 Agent 后台扫描过程 | 可跳过：一句话 Prompt 与 `36.3k` 上下文占用已在笔记还原 |
| `00:55–02:38` | **HTML 报告总览 KPI + 候选 1（Course Access 深模块）图文对比** | **⭐ 推荐跳看**：直观感受 Mermaid 混乱调用图 vs 暗色深模块卡 + 黄色 ADR 冲突警示盒 |
| `02:38–03:37` | **候选 2（拆分 `Request → Viewer` 接缝）堆叠截面图** | **⭐ 推荐跳看**：教科书级的“先用纯值接缝剥离 HTTP Request，让权限测试摆脱 Cookie/Session Mock”视觉示范 |
| `03:37–04:28` | 候选 3（统一购买国规则）、跳过 `Speculative` 候选 4 与 Top Recommendation | 可跳过：卡片逻辑与 3 处国家校验差异已在下文表格完整呈现 |
| `04:28–05:35` | 输入 `explore one, two, and three`、Q1/Q2 开场与重构 Token 成本忠告 | 可跳过：直接衔接 `057` 从同一画面继续 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 5 分半视频的全部核心信息量。

- **背景与要解决的问题**：接 [055](./055-the-improve-codebase-architecture-skill-代码库架构改进技能.md) 练习，Matt 对 Cadence 项目里逐渐失控的 `app/lib/access.server.ts` 实战运行 `/improve-codebase-architecture`，评估如何把散落在各路由中的鉴权逻辑重塑成可测试、AI 易导航的深模块。
- **核心发现（HTML 报告顶部 4 大 KPI）**：
  - `4` 个路由导入 `access.server.ts`；
  - `~25` 个路由（标红）自行重新实现了鉴权检查；
  - `15` 份（标红）手抄的本地 `getUserById` 副本；
  - `0` 个（标红）针对 `access.server.ts` 的测试。
- **4 张候选卡与筛选决策**：
  1. **候选 1（`Strong` · `local-substitutable`）— 把单课权限收拢进 1 个深模块**：`access.server.ts` 太浅导致各路由各写一套规则，甚至曝出真实安全隐患（`lesson` 路由把正文下发给了无权访客；`mark-complete` 和 `submit-quiz` 压根没做鉴权！）。收拢进 `app/modules/` 并像 `instructor-analytics` 一样注入 `db`，即可删掉 9 份手抄 staff 检查，用 `createTestDb` 零 Mock 测试。同时黄色 ADR 框精准提示：**`ADR-0009` 要求保留 staff 免除 PPP 校验；`ADR-0004` 下 `findPurchase` 取首条记录会误读 `Team Licence` 的国家，深模块必须精准取 `Individual Purchase`**。
  2. **候选 2（`Strong` · `in-process + local-substitutable`）— 拆开「谁在请求」与「他能干什么」**：`getCurrentUserId` 只是 Cookie Session 的浅透传，导致 27 个路由重复解 Cookie、18 处用 4 种措辞抛 `401`、15 处手抄 `getUserById`；更糟的是 `getAccess` 把读 `Request` 和做权限判断揉在一起，导致单测被迫 Mock Session 和国家。改用纯值接缝 `Request → Viewer`（`401` 留在入口处），下游课程权限只吃纯值 `Viewer`，测试彻底告别 `Request`！
  3. **候选 3（`Worth exploring`）— 命名并统一“购买国校验规则”**：`GLOSSARY.md` 里根本没有给 PPP 拦截起名字，导致 3 处代码（`checkPppAccess`、`redeem.$code`、`seat-claims`）对「未知国家、Tier 1 豁免、Staff 豁免」写出三套互相打架的规则，没人分得清哪些差异是有意为之。应补入术语表并显式决定“统一规则”还是“明确写清为何 Seat 认领更严格”（衔接 `ADR-0009` 与 `ADR-0012`）。
  4. **候选 4（`Speculative` · `local-substitutable`）— 统一 `Team Admin` 定义**：普通页面查 `teamMembers.role`，而 `notification-preferences.server.ts:131` 查 `bought with coupons`。因标为 `Speculative` 且依赖候选 2 的接缝，**Matt 当场跳过**。
- **关键实战链路回放**：输入 `/improve-codebase-architecture` + 定向提示 `access.server.ts` → 自动加载 `codebase-design` + `GLOSSARY.md` + `docs/adr/` 并派发 `Explore` 子 Agent（仅占 `36.3k / 4.0%` 上下文）→ 产出报告给出 `Top Recommendation`（候选 1 + 候选 2 的 `Viewer` 纯值接缝）→ Matt 回复 `I'd like to explore one, two, and three.` → Agent 立即把三者编排为单一决策树 `Viewer → per-course access → purchase-country rule`，并在 Q1 敏锐建议**先把 4 个安全/数据 Bug 作为独立小改动修掉，再做架构重构**。
- **最容易漏掉的隐形细节 / 金句**：Matt 在 `04:53` 给出一条硬核省成本经验——**架构重构极其消耗 Token（very token-hungry），因此他几乎总是默认走 `/to-spec` → `/to-tickets` → `/implement-spec`，绝不在同一个扫描+拷问会话里直接动手改代码**。

---

## 🧠 核心脉络与深度拆解

### 1. 极低主上下文成本的定向体检（`00:00–00:54`）
- **起手方式**：平时对陌生仓库或日常保养，Matt 会不带任何参数直接运行 `/improve-codebase-architecture` 让它自己查 `git log` 找热点；本课为了沿课程主线推进（也演示“人工 Review 闻到某个模块发臭时定点排查”的用法），他直接指定 `app/lib/access.server.ts`。
- **底层上下文治理**：
  1. 主会话加载 `codebase-design` 词汇表、读取 `access.server.ts`、`GLOSSARY.md`、ADR 列表与现有 `app/modules/` 范例；
  2. 繁重的全仓调用链追踪（查所有调用方、路由内自写鉴权、PPP/国家判断、测试基础设施）全部卸载给后台子 Agent **`Explore(Walk access-control code paths)`**；
  3. 报告写完并拉起浏览器时，主会话上下文仅消耗 **`36.3k (4.0%)`**——为接下来长达数十轮的 Grilling 留足了 96% 的 Smart Zone 空间。

### 2. 拆解 HTML 报告的 4 张加深候选卡（`00:55–04:28`）

报告头部只放元信息（`COHORT-005-PROJECT · 2026-10-12 · SCOPE: app/lib/access.server.ts`）、标题 `Deepening Course access`、4 个极简图例（白框=`module`、虚线=`seam`、红线=`leakage`、深蓝框=`deep module`）与 4 项红字警报 KPI（`4` 导入 / `~25` 路由自实现 / `15` 份 `getUserById` 副本 / `0` 测试），没有半句废话前言，直奔 4 张卡片：

#### 候选 1：`1. Pull per-course access into one deep module`（`00:55–02:38`）
- **徽章**：`Strong`（绿）｜ `local-substitutable`（灰，意味着依赖本地可替身数据库 `createTestDb`，无需外部 Mock）
- **视觉冲击（Before vs After）**：
  - **Before（Mermaid 依赖图）**：`quiz`、`lessons.$id`、`students`、`getAccess`、`instructor.$courseId`、`.$moduleId`、`courses.$slug`、`lesson route`、`checkPppAccess`、`getCurrentUserId` 与 `db` 之间缠满红字连线（`copy`、`own 401`、`own getUserById`、`own isUserEnrolled`）。
  - **After（手工深模块卡）**：虚线 `SEAM` 之上只有简洁的调用方（`LESSON ROUTE`、`INSTRUCTOR ROUTES ×5`、`COURSE ROUTES ×4`）；虚线之下是厚重的深蓝卡片 `COURSE ACCESS MODULE / small interface`，一口气吞下 6 块内部复杂度：`owning Instructor?`、`Platform Admin?`、`Enrollment lookup`、`PPP country check`、`which Purchase?`、`401 / 403 shape`，底部标明 `DB INJECTED · CREATETESTDB IN TESTS`。
- **架构体检顺手挖出生产级安全洞**：
  - `app/routes/courses.$slug.lessons.$lessonId.tsx` 仍把课程正文发给了无权查看的访客；
  - `mark-complete` 与 `submit-quiz` 两个动作干脆**没有任何访问校验**！
- **ADR 精准护航（黄色 Callout）**：
  - 严守 **`ADR-0009`**：讲师/管理员免除 PPP 国家限制；
  - 结合 **`ADR-0004`**：指出当前 `findPurchase` 随便抓查到的第一笔 `Purchase`，可能把用户买的 `Team Licence` 国家拿去做个人播放 PPP 校验——深模块必须精准选取 `Individual Purchase`。

#### 候选 2：`2. Split "who is asking" from "what may they do"`（`02:38–03:37`）
- **徽章**：`Strong`（绿）｜ `in-process + local-substitutable`（灰）
- **视觉冲击（Cross-section 堆叠分层图）**：
  - **Before**：每个路由都得亲自走一遍 5 层红色冗余管道：`Request → cookie → userId (×27)` → `throw 401 "Select a user..." (×18, 4 wordings)` → `getUserById (local copy) (×15)` → `role === Admin / Instructor (3 variants)` → `throw 403 (varied text)` → 才轮到路由干正事。底注一针见血：*"Course access needs a Request, so its tests need a cookie and a mocked session."*
  - **After**：顶部单条模块把 `Request` 一次性转为纯值 `Viewer`（含登录态、`Platform Admin?`、`Instructor?`，统一在此抛 `401`）→ 中间一道虚线 **`SEAM: A PLAIN VIEWER VALUE`** → 底部接候选 1 的 `COURSE ACCESS`（只吃纯值 `Viewer`，不碰 `Request`），且直接对齐既有的 `instructor-analytics` 模式。
- **工程收益**：一条纯值接缝同时解决 6 件事——删除 15 份 `getUserById` 副本、消灭 4 种乱七八糟的 `401` 文案、避免 Action 里重复解析 Cookie、把 `Platform Admin` 领域词真正写进代码、最关键的是**课程权限核心测试彻底零 `Request`、零 Cookie Mock**！

#### 候选 3：`3. Name and unify the purchase-country rule`（`03:37–04:10`）
- **徽章**：`Worth exploring`
- **揭露的隐形逻辑分裂（3 处代码对同一概念写出 3 套规则）**：

| 调用位置 | 未知国家（Unknown） | Tier 1 高价区豁免 | Staff（讲师/管理员）豁免 |
| :--- | :--- | :--- | :--- |
| `app/lib/ppp.ts` (`checkPppAccess`) | 允许（`allowed`） | 豁免（`exempt`） | 豁免（`exempt`） |
| `app/routes/redeem.$code.tsx:80-91` | 拦截（`country !== (user ?? "")`） | **无豁免** | 无显式豁免 |
| `app/lib/seat-claims.server.ts:92-100` | 简单 `!==` 直接拦截 | **无豁免** | **无豁免** |

- **核心病因**：`GLOSSARY.md` 里压根没有给“PPP 国家拦截”起名字！因为没有承重词，三个地方各自凭感觉写 `!==`，没人能分清哪些差异是产品有意设计的，哪些纯属疏漏。
- **ADR 关联**：不违背 `ADR-0009` 与 `ADR-0012`——那两份 ADR 只规定了定价，对“认领 `Seat` 时的国家限制”留白了。

#### 候选 4：`4. One definition of Team Admin`（`04:10–04:17`）
- **徽章**：`Speculative`（灰）｜ `local-substitutable`
- **问题**：`team.tsx`、`layout.app.tsx`、`courses.$slug.purchase.tsx` 通过查 `teamMembers.role` 判断 `Team Admin`，而 `notification-preferences.server.ts:131` 却靠“是否买过 coupons”反向猜测。
- **Matt 的克制决策**：一眼看到 `Speculative` 且卡片自己也写了 *"Leave this until the Viewer seam from candidate 2 is in place"*，**果断跳过不纳入本轮范围**。

#### 底部 `TOP RECOMMENDATION`（`04:18–04:28`）
- 报告自动收束出首推组合：**候选 1（课程访问深模块）+ 候选 2 的 `Viewer` 纯值接缝**——直接命中业务最易出错的区域，复用 `createTestDb` 零 Mock 测试范式，可一次性删除约 15 处手写鉴权副本。

### 3. 从报告切入 Grilling 与架构重构的标准管线（`04:28–05:35`）
- **选择合并探索**：Matt 回复 `I'd like to explore one, two, and three.`（上下文仅升至 `58.8k / 6.0%`）。
- **Agent 自动串联成单棵依赖树**：`Viewer → per-course access → purchase-country rule`（先定行为与模块边界，后半程再谈接口形态、测试计划与迁移顺序）。
- **高质量开场第一问（Q1 — 安全漏洞先修还是顺路修？）**：
  - Agent 列出报告挖出的 4 个真实 Bug（未拦课程正文、未校验 `mark-complete`/`submit-quiz`、`findPurchase` 选错 `Purchase`），给出三选项并力荐 **`(a)` 先用现有 `requireContentAccess` 做独立小修复，再重构**——理由极硬：其中两个是安全漏洞、各仅几行代码、且完全不依赖大重构落地。
- **Q2（拆成 2 个模块还是 1 个模块 2 个入口？）**：打开模块边界讨论（完整解答与后续 Q3–Q24 见 [057](./057-implement-spec-for-refactors-用implement-spec做架构重构.md)）。
- **关键流程定调（`04:43–05:00`）**：
  - 跑完 Grilling 与 `GLOSSARY.md` 更新后，**不要直接让 Agent 开始大改 25 个路由**，而是沿用标准软件工厂流水线：
    ```text
    /improve-codebase-architecture（报告 + Grilling + 术语/ADR）
      → /to-spec → /to-tickets → /clear → /implement-spec
    ```
  - 原因非常务实：**架构重构极其烧 Token 且触及面极广**，切成带依赖边的工单交给并行 Worktree 实施，既保住 Smart Zone，又大幅降低一次改崩 25 个路由的风险。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实 Prompts

**① 定向启动架构扫描（`00:00`）：**
```text
/improve-codebase-architecture I think our access.server.ts file is getting a little bit out of control and is a good candidate for deepening.
```

**② 阅完 HTML 报告后跳过 Speculative，合并选取 1、2、3（`04:28`）：**
```text
I'd like to explore one, two, and three.
```

### 报告卡片核心设计对照（`Candidate 1` & `Candidate 2`）

```text
[Before — 散落且浅]
27 routes ──▶ getCurrentUserId() [浅透传]
          ├──▶ 自写 401 (×18, 4 种文案)
          ├──▶ 手抄 getUserById (×15)
          ├──▶ 自写 role === Admin/Instructor (3 种变体) & 9 份手抄 staff 检查
          └──▶ 仅 4 个路由调 access.server.ts，且 getAccess 紧耦合 Request/Cookie/Country

[After — 双层纯值接缝]
HTTP Request ──▶ [Person / Viewer 入口] (统一 401 & 平台级角色门禁)
                      │
              ════════╪════════  SEAM: plain value (无 Request!)
                      ▼
             [Course Access 深模块] (注入 db；单测直接用 createTestDb，零 Mock)
               ├── owning Instructor? / Platform Admin?
               ├── Enrollment lookup
               ├── 统一 Purchase-Country Rule (仅查 Individual Purchase)
               └── 统一 403 / 决策输出
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `skills/engineering/improve-codebase-architecture/HTML-REPORT.md` 与 `docs/engineering/improve-codebase-architecture.md`：
- **高度吻合的规范执行**：
  - 本课生成的 HTML 报告堪称 `HTML-REPORT.md` 的教科书样例：完美混用了 **Mermaid 依赖图**（候选 1 Before）+ **手工深模块卡片**（候选 1 After）+ **堆叠分层截面图 Cross-section**（候选 2 Before/After）+ **黄色 ADR Callout** + **极短 Wins 子弹**（如 `locality: one place for access rules`、`leverage: one interface, ~15 call sites`，零空洞形容词）。
  - 卡片徽章严格对应 `codebase-design/DEEPENING.md` 的依赖分类（`local-substitutable`、`in-process`），直接把“该怎么测”编码进了报告。
- **官方 `docs` 中对“多候选合并探索”的微妙补充**：
  - 官方 FAQ 建议 *"Use one candidate per session"* 以防上下文爆炸；而本课 Matt 一次选了 **1 + 2 + 3**。之所以能成立而不撑爆窗口，是因为 **1、2、3 并非三个独立重构，而是同一棵强耦合依赖树上的三个切面**（`Viewer` 接缝为 `Course Access` 去耦合，而 `Country Lock` 则是 `Course Access` 内部的子规则）。若是彼此无关的候选（例如模块 A 和模块 B），仍应严格遵守“一会话一候选”。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Plain-Value Seam（纯值接缝）** | 将 HTTP `Request`/Cookie 解析隔离在薄入口模块中，向核心深模块仅传递纯数据值（如 `Viewer`/`Person`），从而让核心业务逻辑测试彻底摆脱网络与 Session Mock。 | 把 `Request` 一路透传进业务深模块 |
| **Local-Substitutable Dependency（本地可替身依赖）** | 源自 `DEEPENING.md` 的 4 类依赖之一：存在本地高保真替身（如 `createTestDb` / PGLite / 内存文件系统）的外部依赖，可直接在深模块内部消费并用真替身测试，无需对外暴露额外 Port/Mock。 | 无脑用 `vi.mock` 假装数据库 |
| **In-Process Dependency（进程内纯依赖）** | `DEEPENING.md` 的第 1 类依赖：无 I/O 的纯计算或内存状态，永远可直接合并加深并通过顶层接口直测，不需要任何 Adapter。 | 为纯逻辑硬拆假接缝 |
| **AI-Navigability（AI 可导航性）** | 代码库通过深模块、高 Locality 与显式领域命名，使 Coding Agent 在极少文件跳转和低 Token 消耗下就能准确理解规则、修改代码并避免漏改隐蔽副本的结构属性。 | 仅追求人类眼中的“小函数拆分” |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **浅模块最可怕的后果不是“多写了几行封装”，而是“调用方绕开它各自重造轮子”**：`access.server.ts` 只有 4 个路由愿意用、其余 ~25 个路由全在自己手抄鉴权，最终必然导致规则漂移与安全漏洞（`mark-complete` / `submit-quiz` 漏检、课程正文泄漏）。
2. **用“纯值接缝”斩断 `Request` 污染**：把 `Request → Viewer/Person` 抽到薄入口层，把核心业务留在只吃纯值的深模块里，是 Web 后端实现“零 Mock 高覆盖单测”的最高杠杆重构手法之一。
3. **先读术语和架构词汇，报告才看得懂**：正如 Matt 在结尾点出的，学过 `module`、`seam`、`deep module`、`locality`、`leverage` 后，看这种可视化架构报告几乎无需费脑翻译；反之如果跳过词汇直接跑报告，满屏卡片反而会让人无所适从。
4. **“安全漏洞独立先修”原则**：重构发现真实安全洞时，不要把修复绑死在庞大的架构迁移里——先用现有接口几行代码堵住漏洞，再优雅重构。

### 可直接复用的操作清单
- [ ] 阅读 `/improve-codebase-architecture` 报告时，按以下 3 步快速分诊：
  1. 先看顶部 KPI 与 `TOP RECOMMENDATION`，确认是不是真正的高频痛点；
  2. 只聚焦 `Strong` 与强关联的 `Worth exploring`，**默认直接跳过 `Speculative`**；
  3. 重点核对黄色 **ADR Callout**，确认候选是否踩中历史不可逆决策。
- [ ] 检查自己项目的鉴权 / 中间件层是否存在同类味道：核心业务函数是否直接接收了 `Request` / `ctx` / `cookies`？尝试画一道 **Plain-Value Seam** 把“解析身份”和“业务裁决”劈开。
- [ ] Grilling 结束后若波及超过 5–10 个调用方，一律转入 `/to-spec` → `/to-tickets` → `/clear` → `/implement-spec`，切忌在已经聊了 60k–120k 的规划会话里直接改代码。

---

## 🔍 批判性思考 & 时效性提醒

- **定向 Prompt vs 盲扫的权衡**：
  - 本课之所以报告质量极高、精准挖出 4 个真实 Bug 和 3 处国家校验不一致，很大程度是因为 Matt **凭工程师嗅觉直接指明了痛点文件 `access.server.ts`**。在真实工程里，最有效的用法往往不是“无头苍蝇式全仓盲扫”，而是结合 Code Review / 改 Bug 时的“发臭直觉”或下一份 Spec 的范围定向扫描。
- **HTML 报告只是“诊断切片”，不是“长期文档”**：
  - 报告故意放在 OS `/tmp` 里用完即抛——千万不要把它 commit 进仓库当“架构文档”。过了一周代码一变，静态 HTML 里的数字（如 `15 getUserById copies`）立刻过时并误导后续 Agent；真正长期沉淀下来的，只有更新后的 `GLOSSARY.md`、ADR 以及变成真实代码的深模块。
- **警惕“一次勾选过多候选”的失控风险**：
  - 本课 1+2+3 合并探索最终在 [057](./057-implement-spec-for-refactors-用implement-spec做架构重构.md) 里演化成了 24 轮问答、123.5k 上下文与 11 张工单的大型重构。实战中如果只是日常见缝插针做架构保养，**单选 1 个 `Strong` 候选**往往更轻量、更可控。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/improve-codebase-architecture/HTML-REPORT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/HTML-REPORT.md)
- [mattpocock/skills — `skills/engineering/codebase-design/DEEPENING.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/DEEPENING.md)
- 上一课：[055 - The improve-codebase-architecture Skill（代码库架构改进技能）](./055-the-improve-codebase-architecture-skill-代码库架构改进技能.md)
- 下一课：[057 - implement-spec For Refactors（用 `/implement-spec` 做架构重构）](./057-implement-spec-for-refactors-用implement-spec做架构重构.md)
