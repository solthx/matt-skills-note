# 068 - Data Sources（为 Agent 接入数据源）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `068 Data Sources.mp4` |
| **视频时长** | `02:28` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | 衔接 `/retro`（`Information access` 类）与 `/diagnosing-bugs`（下一课）；对照 `software-factory` 体系的 `Ticket source` / `Observability platform` |
| **前置 / 关联课次** | 上一课：[067 Mutation Testing Solution](./067-mutation-testing-solution-变异测试实战解答.md) ｜ 下一课：[069 Diagnosing Bugs](./069-diagnosing-bugs-系统化Bug诊断循环.md) |
| **一句话结论（TL;DR）** | 只接触本地文件系统和单测的 Coding Agent 本质上是“瞎的”——本课用 **Model → Harness → Agent → Environment** 四层模型正式从“静态代码检查（Automated Checks）”切入“运行时环境观测（Data Sources）”，盘点可接入的 7 类高杠杆数据源，并将二者统一归结到同一核心原则：**Feedback Loops（反馈闭环）**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节 **2 分 28 秒的纯概念承上启下导览片**，全程使用 Excalidraw 风格架构图与要点幻灯片，**没有任何终端操作、代码演示或配置实战**。
- 它的核心价值在于建立一个清晰的顶层心智模型：把前几课的 **Automated Checks**（Lint 规则、变异测试、单测）和接下来即将展开的 **Data Sources**（日志、前端交互、本地/只读生产库、错误追踪器、客户访谈记录）纳入同一个 **Feedback Loops（反馈闭环）** 框架。
- 本文档已完整还原四层同心圆架构图、Automated Checks vs Data Sources 对比及全部 7 类数据源，读完即可 100% 替代原视频，直接进入下一课 [069 Diagnosing Bugs](./069-diagnosing-bugs-系统化Bug诊断循环.md) 的实战环节。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:23` | Automated Checks vs Data Sources 核心定位对照 | 可跳过：一句话定义对比已完整收录 |
| `00:24–01:35` | `Model → Harness → Agent → Environment` 四层同心圆图与“只给文件+测试 = 瞎子 Agent”论断 | 可跳过：下方架构图与金句已无损还原 |
| `01:36–02:28` | 7 类高杠杆数据源清单 + 回归 **Feedback Loops** 大一统主线 | 可跳过：完整 7 项清单与落地路径见下文表格 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：在模块前半段，我们给 Agent 装备了自定义 Lint、模块边界检查、变异测试等密集的 **Automated Checks**，但默认把 Agent 的工作环境局限在了“本地代码仓库 + 测试套件”。一旦遇到运行时异常、UI 渲染错位、生产数据脏状态或真实用户反馈，Agent 看不到现场真相，只能靠读源码盲猜。
- **核心观点与判断法则**：
  1. **Automated Checks vs Data Sources 的本质分工**：
     - **Automated Checks**：*Deterministic checks that check on the quality of the code.*（像糖果棒里的夹心 *"like a stick of rock"* 贯穿全课程，校验代码静态与测试质量）。
     - **Data Sources**：*Give your agent information about its own environment, so it can verify its work.*（向 Agent 敞开运行时与业务现实，使其能自己观察环境、验证改动是否真有效）。
  2. **四层同心圆心智模型**：由内向外依次是 **`Model` → `Harness` → `Agent` → `Environment`**；最外层的 `Environment` 远不止文件系统，而是环绕 Agent 的一系列实时数据节点（图示 9 个环境节点）。
  3. **全片核心金句**：
     - *"An agent that only has access to the file system and your tests is essentially blind."*（只看得到文件系统和测试的 Agent 本质上是个瞎子。）
     - *"Whereas an environment rich in data is an incredibly productive place for an agent to work in."*（相反，数据丰沛的环境才是 Agent 爆发超高生产力的沃土。）
  4. **7 类可直接接入 Agent 的数据源**：① **Dev Server Logs**（含浏览器控制台日志）、② **Production Logs**、③ **Your App's Frontend**（直接点击操作运行中的前端）、④ **Local Database**、⑤ **Read-only Production Database**（需配置受限只读凭据）、⑥ **Issue/Bug Tracker**（含 **Sentry**、**Bugsnag** 等线上报错平台）、⑦ **Transcripts of client calls**（将客户/用户访谈纪要沉淀成 Wiki 让 Agent 直读一手诉求）。
  5. **大一统底层原理 — Feedback Loops（反馈闭环）**：无论是 Automated Checks 还是 Data Sources，本质上都在做同一件事——**让 Agent 从环境中拿到一手真实反馈，并据此自我验证与持续修正**，而不是靠人类充当“人肉复制粘贴报错的中转站”。
- **最容易漏掉的隐形细节**：在 7 类偏工程运维的数据源之外，Matt 特别点出了第 7 类常被工程师忽略的高杠杆数据源——**客户通话/访谈逐字稿（Transcripts of client calls）**。把它们整理成仓库或 Wiki 供 Agent 检索，相当于直接打通了“真实用户痛点 → 需求规划与 Bug 排查”的最后一公里，而不再只靠二手转述的简短工单。

---

## 🧠 核心脉络与深度拆解

### 1. Automated Checks vs. Data Sources：从“检验代码”到“感知现实”（`00:00–00:23`）
Matt 用两句极简定义划清前后两个章节的边界与衔接关系：
- **Automated Checks**（前序主题：类型检查、自定义 Lint、模块边界、变异测试、单测）：检验**代码本身的质量**，是确定性的规则门禁，贯穿整套课程（Matt 用英式比喻 *"like a stick of rock"*——切到哪一段都能看到这条红线）。
- **Data Sources**（本节开启的新主题）：向 Agent 暴露**它所处运行环境的真实状态**，让 Agent 不必盲猜代码跑起来会怎样，而是直接看现场、验证自己的工作成果。

### 2. 四层同心圆模型：为什么只给文件 + 测试的 Agent 是“瞎的”（`00:24–01:35`）
视频用一张极为清晰的四层嵌套同心圆图，重构了工程师对“如何提升 Agent 能力”的发力点认知：

```mermaid
flowchart LR
    subgraph Env["Environment（外层环境：9+ 运行时与业务数据源节点）"]
        DS1["Dev / Prod Logs"]
        DS2["Frontend / Browser Console"]
        DS3["Local & Read-Only Prod DB"]
        DS4["Sentry / Issue Tracker / Call Wiki"]
        subgraph Ag["Agent（虚线边界：模型 + 脚手架的运行体）"]
            subgraph Ha["Harness（编排与工具壳：Claude Code / Codex 等）"]
                Mo["Model（内层核心：LLM）"]
            end
        end
    end
```

- **过去隐含的狭隘假设**：大多数人把 `Environment` 默认等同于 `Git 仓库里的源文件 + 测试命令`。
- **现实落差**：
  - 有些数据源开箱即用（本地文件、本地终端输出）；
  - 另一大批决定排查效率的关键数据源需要工程师**显式接入与授权**（例如给生产库配只读凭据、拉取生产部署平台日志、把 Dev Server 日志和浏览器 Console 日志导给 Agent）。
- **范式转换**：与其一味等待更强的 `Model` 或折腾 Prompt 措辞，不如把功夫花在最外层的 **`Environment` 建设**上——把瞎子 Agent 放进一个四通八达、信息丰沛的数据环境里，它的决策准确度与自主排障能力会出现质变。

### 3. 可接入的 7 类高杠杆数据源清单（`01:36–02:05`）

| 序号 | 数据源（原词） | 典型形态 / 课中举例 | 为 Agent 补齐的盲区 | 接入门槛与安全注意 |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Dev Server Logs** | 本地开发服务器日志 + **Browser Console** 浏览器控制台输出 | 直接看到服务端堆栈、热更新异常与前端运行时报错，告别人工截图贴报错 | 低：常见做法是将 dev server 输出 `tee` 到本地文件或借助浏览器自动化读取 Console |
| **2** | **Production Logs** | 生产部署平台的运行日志 | 核实线上真实请求路径、环境变量差异与间歇性线上故障 | 中：需通过 CLI / 只读 API Token 接入，严防写操作权限 |
| **3** | **Your App's Frontend** | 在运行中的前端界面上实际点击、交互与观察 DOM | 验证布局、交互流、状态切换与端到端真实体验，而非只看 JSX 源码脑补 | 低–中：结合无头浏览器/Playwright CLI 或内置浏览器工具 |
| **4** | **Local Database** | 本地开发数据库（如 SQLite / Postgres） | 直接查表核对迁移结果、种子数据、孤儿行与写入副作用 | 低：通过 CLI（`psql`/`sqlite3`）或轻量脚本直接查询 |
| **5** | **Read-only Production Database** | 带受限只读凭据的生产数据库 | 定位仅在真实数据分布/边界脏数据下才触发的疑难 Bug | **高（安全红线）**：必须数据库层强制 **Read-Only** 账号 + 警惕敏感 PII 泄露进上下文 |
| **6** | **Issue / Bug Tracker** | GitHub Issues / Linear + **Sentry**、**Bugsnag** 等错误收集器 | 获取线上聚合堆栈、影响用户面、复现频次与历史工单上下文 | 中：通过 `gh` / MCP / 只读 API 拉取具体 Issue 或异常详情 |
| **7** | **Transcripts of client calls** | 将客户/用户访谈逐字稿整理成可检索的 Markdown Wiki | 直接读取客户原话、高频抱怨与真实使用场景，消除产品需求传递失真 | 中：做好脱敏与归档整理，避免一次性塞入过长全文冲爆上下文 |

### 4. 大一统主线：Feedback Loops（反馈闭环）（`02:06–02:28`）
- Matt 在最后 20 秒完成了概念收拢：前面讲了一大堆 Automated Checks（单测、Lint、边界、变异测试），接下来要讲一大堆 Data Sources（一个 *"grab bag"* 实用工具箱），但它们并不是两套割裂的方法论——**两者共同服务于同一个最高原则：Feedback Loops（反馈闭环）**。
- Coding Agent 的本质是一个在环境里做「假设 → 行动 → 观察反馈 → 修正」循环的系统；反馈环越紧、信号越真、维度越全，Agent 就越接近能独立交付和自愈的“软件工厂”单元。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 本课核心概念框架对照

```text
                ┌──────────────────────────────────────────┐
                │        Feedback Loops（反馈闭环）          │
                └────────────────────┬─────────────────────┘
                     ┌───────────────┴───────────────┐
                     ▼                               ▼
          [ Automated Checks ]              [ Data Sources ]
          检验代码质量的确定性防线             暴露运行与业务现实的感官
          ─────────────────────             ─────────────────────────
          • Typecheck / Custom Lint         • Dev Server & Browser Console Logs
          • Module Boundary Lint            • Production Logs
          • Unit / Integration Tests        • Live App Frontend (Click & Inspect)
          • Mutation Testing (066–067)      • Local DB & Read-Only Prod DB
                                            • Issue Tracker / Sentry / Bugsnag
                                            • Client Call Transcripts Wiki
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新源码，有 **三处高度关键的生态联动与术语演进** 值得重点掌握：

1. **与 `skills/engineering/retro/SKILL.md`（及 `docs/engineering/retro.md`）的直接闭环**：
   - 官方 `retro/SKILL.md` 第 7 大环境复盘维度明确写着 **`Information access`**：
     > *"look for opportunities to increase the agent's access to information. Teeing dev server logs, readonly access to third-party services. Use when a crucial piece of information was not available to the agent."*
   - 这意味着数据源建设不必第一天一步到位——每当你在会话里发现自己正在**替 Agent 手动复制日志、查数据库或贴 Sentry 堆栈**，会话结束跑一遍 `/retro`，它就会把这个缺口精准提炼为环境升级项。
2. **与下一课 `docs/engineering/diagnosing-bugs.md` 的紧耦合**：
   - 最新 `diagnosing-bugs` Skill 的核心铁律是“没有 **Tight Feedback Loop**（一条已运行并复现红灯的命令），严禁进入 Phase 2 猜原因”。其 Phase 1 列出的 10 种构造闭环手段——对 Dev Server 发 `curl`、跑无头浏览器断言 DOM/Console/Network、重放捕获日志——全部以本课接入的 **Data Sources** 为前提；若环境缺失数据权限，Skill 会强制 Agent 停下来向人类索要环境访问权，而不是盲猜。
3. **与实验性 `skills/in-progress/software-factory/SKILL.md` 的术语辨析（防混淆提醒）**：
   - 在官方仍在演进的 *Software Factory* 设计词汇表（`skills/in-progress/software-factory/SKILL.md`）中，Matt 将架构术语进一步精细拆分为：
     - **`Ticket source`**（`_Avoid_: data source, trigger source, intake`）：专指从工厂外部往工单系统**自动建单**的入口（如监控告警、反馈按钮、错误追踪器触发建单）；
     - **`Observability platform`**（见 `OBSERVABILITY-PLATFORMS.md`）：专指让**人类**查看远程无人值守 Agent 每次 Run 的轨迹、Span、Token 成本与日志的平台（如 Langfuse / Datadog / GitHub Actions 日志）。
   - **区分要点**：本课（Lesson 068）讲的 **`Data Sources`** 指向的是**让正在工作的 Agent 自己读取外部运行环境与业务上下文以验证改动**（读日志、点前端、查库、看访谈 Wiki）；不要将其与无人值守工厂里的“自动建单入口（`Ticket source`）”或“给人看 Agent 轨迹的平台（`Observability platform`）”混为一谈。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Data Sources（Agent 运行时数据源）** | 接入 Agent 所处 `Environment` 的运行时与业务信息源（开发/生产日志、前端页面、本地/只读生产库、报错追踪器、客户访谈纪要等），用于让 Agent 感知真实状态并自主验证改动。 | `Automated Checks`（静态/测试门禁）, `Ticket source`（软件工厂中的外部建单入口） |
| **Feedback Loops（环境反馈闭环）** | 统领 Automated Checks 与 Data Sources 的底层工程原则：让 Agent 在“行动 → 观测真实环境反馈 → 纠偏”的紧凑闭环中自主收敛，消除人类充当报错搬运工的瓶颈。 | 单次盲写（Blind One-Shot） |
| **Model / Harness / Agent / Environment 四层模型** | 课程中刻画 AI 编程系统的四层同心圆结构：内核大模型（Model）→ 运行编排与工具壳（Harness）→ 具身执行体（Agent）→ 包含代码、测试与各类外部数据源的外围环境（Environment）。 | 把全部调优都押注在换 Model 或写长 Prompt 上 |
| **Read-Only Production Database（只读生产库访问）** | 通过数据库层面严格限权的只读凭据向 Agent 开放生产数据查询能力，使其可定位真实数据导致的线上缺陷，同时从权限根源杜绝误写删库风险。 | 直接把读写管理员连接串塞进 Agent 环境 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **每次你替 Agent 复制粘贴报错/日志/截图，都是一次“缺失数据源”的告警信号**：别把精力浪费在当人肉中转站上，花 10 分钟打通数据源（如把 dev server 日志 `tee` 到文件、接上 Playwright CLI 或 Sentry CLI），未来几十个会话都会持续吃复利。
2. **提升 Agent 产出的最大隐藏杠杆在最外层的 `Environment`**：很多时候 Agent 表现“蠢”或反复改错，不是模型智商不够，而是它对真实运行环境完全失明（*essentially blind*）。
3. **数据源不止于运维日志，业务一手语料同样致命有效**：把客户通话纪要、用户访谈、支持工单脱敏沉淀成可检索 Markdown Wiki，能让 Agent 在做架构/需求权衡时直接对齐真实用户声音。

### 可直接复用的操作清单（自查你的项目让 Agent “瞎了”几层？）
- [ ] **Dev Server & Browser Console**：改造本地启动脚本（如 `npm run dev 2>&1 | tee .logs/dev.log` 并写入 `.gitignore`），并在 `AGENTS.md` 留下 1 行导航指针，让 Agent 随时 `tail` 查看服务端报错。
- [ ] **Live Frontend**：为本地开发环境配备无头浏览器访问手段（Playwright CLI / Chrome DevTools / MCP），让 Agent 能自己打开页面点击、抓取 Console 报错与网络状态码。
- [ ] **Local Database**：在 `AGENTS.md` 记录一条非破坏性的本地数据库只读查询命令（如 `sqlite3` / `psql` 路径），减少 Agent 盲猜表数据状态。
- [ ] **Issue / Error Tracker**：确保 `gh` CLI（GitHub Issues）已认证，并按需接入 Sentry / Bugsnag 只读 CLI 或 API 脚本。
- [ ] **Read-Only Prod DB（高阶按需）**：确有线上数据排障需求时，**单独创建数据库级 `READ ONLY` 角色** + 脱敏视图（隐藏密码哈希/Token/个人隐私列），并把连接方式封装为只读查询工具而非裸露根凭据。
- [ ] **Client Call Wiki**：若团队定期做客户访谈或用户回访，建立按日期/主题归档的脱敏 Markdown 摘要目录，用按需检索（`rg`）喂给需求规划会话。

---

## 🔍 批判性思考 & 时效性提醒

- **安全红线 #1 — 凭据隔离与 PII/密钥泄露风险**：
  - 接入生产日志、只读生产库或 Sentry 时，最大的隐患并不是“改坏库”（只读权限可硬拦），而是**敏感数据（客户邮箱、Cookie、JWT、支付信息、API Key）通过工具输出进入 LLM 上下文、甚至被 Agent 顺手贴进公开 GitHub Issue 或 PR 描述**。
  - 这并非杞人忧天：在 `mattpocock/skills` 官方文档 `docs/engineering/diagnosing-bugs.md` 中，Matt 专门引用了尚未关闭的 [issue #674](https://github.com/mattpocock/skills/issues/674) 提醒用户——**当前 Skill 不会自动脱敏日志和抓包产物，输出脱敏目前必须由工程师和外围查询包装脚本负责**。
- **安全红线 #2 — Prompt Injection（间接提示词注入）面扩大**：
  - 一旦 Agent 直接读取**生产日志、用户提交的 Issue、错误追踪器或客户通话记录**，来自不受信任外部用户的恶意文本就可能混入上下文。接入外部数据源时，务必遵守最小权限原则（只读凭据、禁止自动执行高危写操作、生产变更保持 HITL 人工审批）。
- **Tool Economy 警示 — 别为了接入 7 类数据源而塞爆 50 个 MCP 工具**：
  - 丰富 Environment ≠ 无脑挂载十几个庞大的 MCP Server。每个重型 MCP 的 Tool Schema 都会在每轮对话常驻消耗数千 Token，反而把 Agent 提前推入 **Dumb Zone**。优先采用 **“本地日志文件 + 轻量 CLI + 按需触发的薄 Skill”** 组合（符合 `/retro` 的 Tool Economy 原则），只在确实高频需要结构化交互时才引入专用 MCP。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`（`Information access` 环境审计维度）](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/diagnosing-bugs.md`（基于数据源构造 Tight Feedback Loop）](https://github.com/mattpocock/skills/blob/main/docs/engineering/diagnosing-bugs.md)
- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`（`Ticket source` 与 `Observability platform` 术语辨析）](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- 上一课：[067 - Mutation Testing Solution（变异测试实战解答）](./067-mutation-testing-solution-变异测试实战解答.md)
- 下一课：[069 - Diagnosing Bugs（系统化 Bug 诊断循环）](./069-diagnosing-bugs-系统化Bug诊断循环.md)
