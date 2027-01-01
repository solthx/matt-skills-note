# 📖 课程核心教材与实战速查手册（Compressed Reference Textbook）

> **定位**：这是借鉴 Matt Pocock `/teach` 理念编写的**全课程压缩参考手册（Reference Document）**——把 `013–103` + 6 场 Live Office Hours（`OH-P04`–`OH-P09`）压缩成一张全局因果图 + 7 张可打印、随时翻查的**工程决策速查表**。
> **用法**：每个 Block 开学前花 1 分钟看对应模块骨架；通关后日常写代码/搭工厂时直接把本页当工具书查。

---

## 🗺️ 全课程终极因果链（从 HITL 到自主 Software Factory）

```mermaid
flowchart TD
    M0["001–012 Crash Course<br/>HITL 信任地基（直连协作基本功）"] --> M1["M1 Domain Language (013–018)<br/>GLOSSARY + ADR = 全链路头号复利"]
    M1 --> M2["M2 Wayfinder & Spec→Impl (019–035)<br/>披着刹车外衣的油门：跨会话清迷雾 → 并发实现"]
    M2 --> M3["M3 三层评审与复盘 (036–045)<br/>破解行业头号瓶颈：/pr + 双轴 /code-review + /retro"]
    M3 --> M4["M4 Codebase Design (046–057)<br/>深模块 + Seams + depcruise 边界（让烂代码/烂测试写不出来）"]
    M3 --> M5["M5 Feedback Loops (058–072)<br/>用 CPU 换 Token：<3s Pre-commit + AST Lint + 变异测试 + 数据源眼睛"]
    M4 --> BRAKES["🛑 刹车系统 Brakes 就位<br/>（CodeHealth ≥ 9.5 + 确定性护栏 + 复盘闭环）"]
    M5 --> BRAKES
    BRAKES --> M6A["M6A 五站自主工厂 (073–086)<br/>Intake → Explore → Approve → Implement → 冷启动 Review → Merge"]
    M6A --> M6B["M6B 生产基建 & 6 大工业任务 (087–103)<br/>5 可插拔槽位 + Ratchet / Rebase / Monitor / Prototyping / Implement Spec"]
    M6B --> OH["M7 Live Office Hours 团队级延伸 (OH-P04~P09)<br/>Home Repo · 150k 三约束 · CodeHealth 9.5 · VECTOR · Comments 清理"]
```

> **全课程一句话母命题（`073` & `103`）**：**Brakes 必须先于 Accelerators。** 没有三层防线、深模块边界和确定性反馈闭环就盲目叠并发 Agent，你建的不是 Software Factory，而是高速喷垃圾的 **Massive Slop Cannon**。

---

## 🧱 模块 1 速查：领域语言、Glossary 与 ADR（`013–018`）

### 1. 词汇与文档卫生铁律
| 工具 / 工件 | 应该写什么 | **绝不能**写什么 | 修剪/演进动作 |
| :--- | :--- | :--- | :--- |
| **`GLOSSARY.md`** | 业务域核心实体、用户真实高频词、歧义词 `_Avoid_` 禁用清单 | DB 表/列名、UI 组件名、通用技术词（`Button`/`Slug`）、**可调业务数值**（如 Watch Limit=2h）、`Other terms` 杂物堆 | 50/50 纠结时查全仓词频（`8 vs 180`）+ 零破窗同步代码/ADR；冲突先**双边加前缀**（`Platform Admin`/`Team Admin`），前缀泛滥再按限界上下文拆 **`GLOSSARY-MAP.md`** |
| **`docs/adr/`** | 满足三门槛的**高代价/反直觉/不可逆**决策（3–10 行极简版即可） | 替换廉价的选库（`lucide-react`）、已被配置强制执行的工具（`Prettier`） | **严禁留 `Deprecated/Superseded` 废文件**（防 Agent 误读）！直接删旧文件（Git 留史），把被放弃方案写进新 ADR 的 **`Considered Options`**（编号顺延不填空） |
| **合并时机** | 术语一拍板立刻合入主干，**务必赶在 `/to-spec` 之前** | 严禁放手让 Agent 托管 `GLOSSARY.md`（品味与取舍归人类） | 当与 Agent 沟通**发涩/绕口**时，立刻叫停触发 **Scenario Testing**（用具名角色跑边界场景） |

---

## 🧭 模块 2 速查：跨会话规划与 Wayfinder（`019–035`）

### 1. 新任务开局决策树（`035` — 永远先“二选一”，绝不默认开 Wayfinder）
```mermaid
flowchart LR
    START["收到新需求"] --> Q1{"Diff 是否极小？<br/>（一眼可审、做歪推倒几乎零成本）"}
    Q1 -- "是" --> A["⚡ One-Shot（Ship First）<br/>先写代码，看 diff 再对齐"]
    Q1 -- "否" --> B["🔥 /grill-with-docs 起手<br/>单会话先对齐，顺手沉淀 Glossary/ADR"]
    B --> Q2{"是否撞进 150k Dumb Zone<br/>或冒出失控的未知/调研/原型需求？"}
    Q2 -- "否" --> C["直接 /to-spec → /to-tickets → /implement"]
    Q2 -- "是（逃生舱升级）" --> D["🗺️ 升级为 /wayfinder<br/>跨会话清迷雾（升级无痛、降级昂贵）"]
```

### 2. `/wayfinder` 核心机制速记（`019–034`）
- **铁律 1：`Plan, don't do`** — Wayfinder 里每张票都是 **Decision Ticket（产决策，不写生产代码）**。
- **铁律 2：`Map is an index, not a store`** — `wayfinder:map` 只存 5 块：`Destination`（首场锁死）、`Notes`、`Decisions so far`（每张已关票只写 1 行摘要+链接）、`Not yet specified`（战争迷雾）、`Out of scope`。Open 票靠 Tracker 原生查询。
- **铁律 3：每张票必 `/clear`** — 即使当前会话只用了 `5%` 上下文，切换下一张票也必须 `/clear` 稳居 Smart Zone。
- **4 类决策票**：
  1. **`Grilling`**：人类拍板业务/范围（迷雾可随时毕业成新票、拒绝“错位保真度”纸面锁死第三方）。
  2. **`Research (AFK)`**：可并发扔给子 Agent 查外部文档/竞品，结果落临时分支并关单。
  3. **`Task`**：仅用于解除决策阻塞（如用 `wizard` 在独立终端配密钥，做到**密钥零进上下文 + 零泄露验活**，警惕 Linux PTY 4,095 字符静默截断）。
  4. **`Prototype`**：高风险第三方/UI 必须跑真实探针（写死硬验收标准 + 兜底方案、脱离 `main` 分支、UI 用多变体 + `Seed 100` 压测，决策落盘后 `npm run reset` 清净残留）。
- **收口交接**：扫零 `Not yet specified` → `/clear` → `/to-spec #map` → 同窗口 `/to-tickets`（纵向切片压缩并发票数）→ `/clear` → `/implement-spec`（多 Worktree 并发 + 遇多步手操立刻改写单真相源 API 脚本让 Agent 爬山）。

---

## 🛡️ 模块 3 速查：三层评审体系与 `/retro` 正循环（`036–045`）

### 1. 三道刹车防线与指令分家
| 防线层级 | 消耗资源 | 核心工具 / 技能 | 核心设计原则 |
| :--- | :--- | :--- | :--- |
| **L1 Automated Checks** | CPU 周期（最便宜、100% 确定） | Lint / Typecheck / Tests / `depcruise` | **机械违规全部下沉到这里**，不要花 Token 和人眼盯机械错误 |
| **L2 Automated Review** | Token（独立干净上下文） | `/code-review`（**Standards 规范轴 + Spec 需求轴**并行子 Agent） | **指令分家**：`/implement` 读 `AGENTS.md`（make it work）；`/code-review` 读 `CODING_STANDARDS.md`（make it good）；调用必传 Spec + `and fix what you find` |
| **L3 Human Review** | 人类注意力（最稀缺） | `pr` Skill + `/retro` | 三透镜：**Speed**（`show-me` 视觉草图 + Before/After S-tier 证据）、**Priority**（AWS 单/双向门 × Blast Radius，小半径双向门可免精审）、**Make It Matter**（永不留两次相同评论） |

### 2. `/retro` 铁律（`043–045`）
- **留给 `/retro` 的 PR 评论必须是流程/规范模式**，删掉一次性业务改名评论。
- **严禁自动全盘套用 `/retro` 提案**：人类必须否决过火规则、顺手清理**主干里反教坏 Agent 的坏范例**，并优先将文字约定升维为编译期防线（如 `Markdown`/`PlainText` Branded Types）。

---

## 🏗️ 模块 4 速查：深模块、Seams 与遗留代码拯救（`046–057`）

### 1. `codebase-design` 8 词精准词表（锁定唯一设计语言）
- **核心目标**：用 **Deep Module（窄接口 + 厚实现）** 实现 **Information Hiding（信息隐藏）**，同时兑现高 **Leverage（杠杆）** 与 **Locality（局部性）**，从结构上 **Make Bad Tests Impossible**（不导出内部细节，Agent 就写不出同义反复烂测试）。
- **The Deletion Test（删除测试，`048–049`）**：判断浅模块怎么治——
  - **纯透传壳子**（如 `stringify`）→ **直接删除内联**；
  - **多处重复拼装的浅调用**（如 `deepGit.pull`、15 处重复鉴权）→ **向上合并成深模块**；
  - **短小但真藏住了复杂度/单一入口的模块**（如 `lib/notes.ts`）→ **通过测试，合法保留**。
- **Seams & Adapters（`050–052`）**：
  - **Seam（接缝）**：模块接口所在位置——把隐式全局依赖（`db`、`new Date()`、`Request`）改成显式入参（如 `daysSince(iso, now)`、`resolveAccess(db, viewer)`），消灭 `vi.useFakeTimers()` 样板地狱。
  - **Adapter 分诊**：能直跑内存 SQLite / 真实轻量依赖时，**绝不造多余的 Repository 浅层抽象**。
- **物理锁死边界（`053–054`）**：用 `dependency-cruiser` 按路径深度强制执行「模块根目录多入口（非 Barrel）、子目录全私有、**测试也必须走入口**、零循环、路由禁直连 `~/db`」；落地后**必须故意违规定点红队验活**（防范 Agent 静默漏写规则）。
- **大规模重构流水线（`055–057`）**：`/improve-codebase-architecture`（`git log` YAGNI 热点筛选 + 严禁早产接口的 HTML 诊断报告）→ 选定后 Grilling + **3 路并行 Design It Twice 合成 Hybrid 接口** → ADR → `/to-spec` → `/implement-spec`。

---

## ⚡ 模块 5 速查：确定性护栏与数据源闭环（`058–072`）

### 1. 「用 CPU 周期换 Token」工具链配置黄金法则
| 检查项 | 为什么这么配 | 关键红线 / 实证坑 |
| :--- | :--- | :--- |
| **`CODING_STANDARDS.md` 修剪** | 确定性永远胜过非确定性，只留判断型规则（附真实事故） | 421→111 行；机械规则全部删除或转为 Lint/Check；拆 Skill 为 Steps vs Reference 两半 |
| **Pre-Commit Hook（`< 3 秒` 铁预算）** | 完胜 Per-Edit Hook（避免重构中间态狂喷报错烧 Token） | Biome（`0.03s`）+ TS7 `npm:` 别名（`0.2s`）+ `depcruise --cache`（`0.45s`）+ `lint-staged --no-stash`；**绝不放易膨胀的 Vitest**；记住 **`pre-commit` 是 Soft Gate（`HUSKY=0` 可绕过），唯 CI 是 Hard Gate** |
| **报错即动态 `AGENTS.md`** | `check-file-tokens.js`（`<= 5,000` tokens）零基准上下文成本 | 仅在踩线拦截时输出拆分重构指南（Error-Driven Progressive Disclosure） |
| **自定义 AST Lint（`oxlint`）** | 全仓 139 文件 `576ms`，精准防注入又不误杀 | 白名单思想：`sql.raw()` 拦截动态拼接放行静态串，**报错自带正向替换示例** |
| **变异测试（Stryker）** | 专治 Agent 假绿水测试（Diff-Hunk 级局部收口） | **放进 `AGENTS.md` 末位而非 `pre-commit`**；只读 `mutation.json` 禁读陈旧增量缓存；放过无害等价变异体 |

### 2. Data Sources（给瞎子 Agent 装眼睛，`068–072`）
- **四层同心圆**：`Model → Harness → Agent → Environment`（文件系统 + 测试之外，接入开发/生产日志、实时前端、只读 DB、Issue/Sentry、客户通话 Wiki）。
- **`/diagnosing-bugs` 铁律**：**造出能稳定变红的 Tight Feedback Loop 之前，严禁猜根因！** 修完补边界规则防复发。
- **`agent-browser` 前端验证**：`AGENTS.md` 放指针 → `docs/agents/agent-browser.md` 沉项目暗坑；铁律 **「读 DOM 拿是非、截图作 PR 证据」**（全流程仅 ~4% 上下文，打破“浏览器爆 Token”迷思）。

---

## 🏭 模块 6 速查：自主 Software Factory 全架构（`073–103`）

### 1. 五站流水线与安全边界（`073–086`）
| 阶段 | 执行角色 & 上下文策略 | 安全 / 防作弊核心机制 | 何时允许全自动（AFK） |
| :--- | :--- | :--- | :--- |
| **1. Intake & Explore** | 外部脏输入禁直通 Implement；批量并发**只读**子 Agent | **双层防注入**（沙箱出站限制 + Prompt 权威声明）+ `explore`/`apply` 读写分离 + Zod `strictObject` + 三元 Verdict（`easy-call`/`needs-a-human`/`blocked`，**犹豫即非简单**） | `easy-call` 且无单向门可直接推进 |
| **2. Approve** | 人类拍板或回评放行 | `Run` 绝不挂起等人，直接退出等新事件唤醒 | — |
| **3. Implement** | 远程一次性沙箱（`1 server = 1 bot`），过全套 Husky/测试/变异/浏览器 | 步级 Token 隔离；链尾必须用 **`FACTORY_PAT`**（`GITHUB_TOKEN` 禁链式触发）且**禁 `\|\| true` 吞错假绿** | 全部自动检查绿灯后自动挂 `agent:review` |
| **4. Review** | **冷启动 Reviewer（隔离 Builder 上下文、刻意不读 PR 描述）** | 仅凭 Diff + `CODING_STANDARDS.md` + 原始 Issue 抓真实 Bug 与 **`.oxlintrc` 偷加豁免作弊**；吐出 `Rules wanted` 直喂 `/retro` | 自动修复后从 `Draft` 转 `Open` |
| **5. Merge** | 终局放行 | 仅限**双向门 + 小爆炸半径 + 无数据迁移**可自动合；其余人工审 | 视团队 Trust Ladder 落点（`Tokens-to-Value Ratio`） |

### 2. 生产级基础设施 5 槽位（`087–089`）
1. **Ticket Tracker**（沿用现有 Linear/Jira/GitHub Issues）
2. **Git Host**（沿用现有 GitHub/GitLab/内网 Forgejo）
3. **Runner `[P1]`**（E2B / Daytona / 自建容器 — **必须极度可丢弃，零持久状态**）
4. **Orchestrator `[P1]`**（事件触发 + 定时循环 + 错误恢复 + 发版不杀在途 Run，如 `noSandbox()` + `waitForEvent`）
5. **Observability `[P2]`**（如 `OTEL_*` 直连 Langfuse Cloud — 没它就无法对远程 Run 做 `/retro`）

### 3. 六大工业级自定义任务白板模式速查（`090–102`）
> **四词汇铁律**：`Task`（任务定义）· `Trigger`（触发器）· `Run`（**永不原地等人类**）· `Runner`（一次性算力）。

| 工厂任务 | 触发与调度核心模式 | 防失控 / 防烧钱关键护栏 |
| :--- | :--- | :--- |
| **定时架构改进**（`091–092`） | Cron 定时跑 `/improve-codebase-architecture` | 专属标签查重 + 存量工单熔断（`>5` / `>20`）；**严禁同 Runner 顺手做重重构**（防跌进 Dumb Zone） |
| **Lint 棘轮 Ratchet**（`093–094`） | 每日 1 处 + **`On merge, spawn another`** 自适应拉式油门 | `ratchet` 标签 `>5` 熔断；`lint:all` / `lint:strict` 双桶，清零自动开“规则毕业 PR” |
| **晨间自动 Rebase**（`095–096`） | 午夜 Cron + 打标双触发，1 Runner / PR 并发扇出 | **零 Token 确定性脚本先试跑**；统一 `--force-with-lease`；不可解/Superseded 贴 `blocked` 并建单斩死循环 |
| **慢查询监控自愈**（`097–098`） | **定时 Pull 第三方 API（优于 Push 告警）** | 联查存量工单聚类去重 + `mild`/`severe` 分级，仅对无 PR 的 `SEVERE` 派修复 Runner |
| **异步多轮原型环**（`099–100`） | 探索裁决 + 人工 `needs prototype` 双入口 | 带禁合标签的 Draft PR 自动预览 + `@agent` 追评携历史重入；**原型即高保真 Spec，绝不直合** |
| **工厂级 Implement Spec**（`101–102`） | 白班 Wayfinder 规划 / 夜班工厂吞吐；**`v2` 扇出汇聚** | 远端分支 + Spec 评论指针外化探索笔记；确定性代码算 Frontier → 每票独立 Runner 扇出 → 汇聚屏障 → 专用 Merger Runner |

---

## 💎 模块 7 速查：Live Office Hours 录播未讲的 8 大黄金法则（`OH-P04`–`OH-P09`）

1. **`150k` 红线三大硬约束（`OH-P05`）**：不止是模型忠实度下降，还有 **Prompt Cache 过期成本暴增**与 **Prefill 预处理延迟飙升**。
2. **CodeHealth `9.5–10.0` 断崖（`OH-P06`）**：Adam Tornhill 实证数据——代码健康度仅从 `10` 降到 `9.0`，AI 缺陷率就飙升 ~60%；健康代码可省 **40–45% Token**。
3. **黑灯工厂（Dark Factory）为何结构性失效（`OH-P06`）**：因为代码库是**有状态的**——一旦 AI 在无人把关下引入架构腐化，坏模式会持续投毒后续所有会话（复利腐败）。
4. **Why 先行 & `Make the change fully verifiable`（`OH-P05`）**：Grilling 开场先讲透业务 **Why** 消灭弱智提问；用可验证性要求替代盲审单测；Grilling 接受率达 60–70% 即可提前收口（`OH-P08`）。
5. **Home Repo + 跨仓渐进披露 + 共享 Wiki（`OH-P04`/`06`/`07`/`08`）**：`<=20` 仓直列、`~400` 仓按域分流；跨仓 `GLOSSARY.md` 放 Home Repo；Wiki 遵循 **`Write history, not the present`**（追加历史事实而非覆写现状）。
6. **`Grill where your team already is` & 消灭 Meat Proxy（`OH-P04`/`09`）**：别让工程师当 Slack 和终端之间的人肉传话筒，把 Agent 直接放进团队协作工具里。
7. **`Comments Considered Harmful` 四分类棘轮审计（`OH-P08`/`09`）**：20% 注释里藏着大量“借口型注释”与被 `eslint-disable` 盖住的真实 Bug；把解释历史权衡的注释迁进 ADR/术语表，删掉废话注释并用棘轮防反弹。
8. **`VECTOR` 非编码委托 6 步法（`OH-P08`）** & **Chesterton's Fence（`OH-P05`/`09`）**：把软件工厂心法迁移到非编码知识工作；动 30 年老代码库前，先查清栅栏为什么建在那里再拆。
