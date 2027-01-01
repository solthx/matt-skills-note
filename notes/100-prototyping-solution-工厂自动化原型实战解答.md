# 100 - Prototyping Solution（工厂自动化原型实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `100 Prototyping Solution.mp4` |
| **视频时长** | `04:37` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/software-factory`、`/prototype`（`SKILL.md` / `UI.md` / `LOGIC.md`） |
| **前置 / 关联课次** | 上一课：[099 Prototyping](./099-prototyping-工厂自动化原型生成.md) ｜ 下一课：[101 Implement Spec](./101-implement-spec-工厂级Implement-Spec设计.md) ｜ 关联：[029 Prototype Ticket](./029-prototype-ticket-原型工单.md)、[032 Finish the Map Solution](./032-finish-the-map-solution-完成Wayfinder地图实战解答.md) |
| **一句话结论（TL;DR）** | 软件工厂首次走出单向批处理、完整跑通**多轮人机协同异步迭代闭环**：由探索分支或人工 `"needs prototype"` 标签双入口触发，Runner 生成/更新原型并同步落地“禁合 Draft PR（挂部署预览）+ 后置工单回评”，非技术干系人只需在工单 `@agent` 即可反复打磨，把原型打造成**超高保真详细 Spec（绝不直接合入生产）**，并凝练出迭代环、双触发与“工单即人机 UI”三条通用工厂法则。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课为 **4 分 37 秒的白板推演 + 软件工厂方法论升华**（无终端实操或写代码画面）。完整的白板拓扑、顺序调整细节与三大通用设计原则均已通过 Mermaid 图与结构化笔记完整保留，只看文字也能无损吸收。
- 不过其中有两段节奏极佳，若你手头宽裕，值得花 **2 分钟定向跳看**：
  - `00:35–02:35`：看 Matt 现场挪动工单回评顺序、挂载 Draft PR 与 `@agent` 迭代回环、再补上人工 `"needs prototype"` 快捷入口的“活架构”推演；
  - `03:11–04:37`：听 Matt 正面回应业内争议话题“**非技术人员到底该不该写代码？**”并收束出三条贯穿整套软件工厂的通用设计法则。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:35` | 接入 Prototype Runner、强调自动部署预览链接，并修正“先出原型再留评”的顺序 | 可跳过：完整连线变化见下文 |
| `00:35–02:35` | **核心连线演进**：Draft PR 防误合存证 → `@agent` 闭环迭代 → Orchestrator 双态路由 → 补人工 `"needs prototype"` 快捷触发 | **值得跳看**：直观体会如何把 `Run 永不等人类` 落地成顺滑的多轮协同循环 |
| `02:35–03:11` | 拆解对非技术人员（零本地环境做原型）与开发者的双向收益 | 可跳过：核心要点已凝练于下文 |
| `03:11–04:37` | **观点高光**：原型即详细 Spec（非生产代码）+ 总结软件工厂三大通用架构原则 | **值得跳看**：Matt 原声表述极有感染力，适合用来在团队内宣讲这套范式 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 4 分半视频的全部核心信息量。

- **背景与要解决的问题**：接续 [099](./099-prototyping-工厂自动化原型生成.md)，补全 `Agent explores a feature request` 下的第三条分支 `If a prototype needed...`，打通“自动出原型 → 非技术干系人预览与反复反馈 → 沉淀为下游研发高质量输入”的完整工厂闭环。
- **核心观点与判断法则**：
  1. **部署预览 + 评论后置**：Prototype Runner 借助 `/prototype` 技能生成交互原型并尽可能**自动部署预览环境**；工单评论必须挪到**原型创建完成后**再发（附上预览链接），而不是刚决定做原型就发空头预告。
  2. **以带禁合标签的 Draft PR 持久化原型**：原型代码作为 `[Git Host]` 上的 **Draft PR** 存盘，并贴上醒目禁合标签（如 `do-not-merge` / `prototype`）——非技术人员只看部署预览与工单通知，工程师则随时能在 PR 里拿到可运行源码。
  3. **靠 `@agent` 追评闭合无状态迭代环（Dual-Mode Orchestrator）**：人类看完预览后，在 Ticket Tracker 发一条追评并显式 **tag Agent**；Orchestrator 拦截后启动新一轮 `Create/update the prototype` Runner，同时注入**现有 Draft PR** 与**工单完整评论历史**。因此编排器需处理两种模式：**首次创建**（尚无原型）vs **增量更新**（已有原型）。
  4. **双入口触发原则（Agent + Human）**：只靠探索 Agent 自主判断远远不够，必须加设人工直通触发器——**`[Ticket Tracker] Human tags an issue as "needs prototype"`** 直连同一个 Orchestrator 入口。
  5. **正面回答“非技术人员能否写代码？”——Prototype-as-Spec**：**可以，通过这套工单原型闭环完全可行，前提是死守边界——原型是一份极其详尽的高保真 Spec，绝不是生产代码**。永远不要把原型 Draft PR 直接合并进生产；正式开发仍须带着这份原型与完整工单讨论史，走完 Grilling/Wayfinding、TDD 实现与代码审查全流程。
  6. **三条可迁移的软件工厂底层设计法则**：
     - **迭代环模式（Iterative Loop）**：Runner 负责创建/更新持久化产物，Orchestrator 负责跟踪后续对话事件并反复重入；
     - **双触发原则（Dual Triggers）**：凡允许 Agent 触发的流程，一律同步提供人类手动直达入口；
     - **工单系统即人机界面（Ticket Tracker as Human-to-Agent UI）**：把 Ticket Tracker 视为人类（尤其是非技术人员）与远程 Agent 协同的一等前端界面。
- **白板重构链路回放**：`连接 Prototype Runner` → `把工单评论挪到创建之后` → `并行输出 Draft PR（标禁合）与工单评论` → `接入 Human 反应 + @agent 追评回流至 Orchestrator` → `节点改名 Create/update the prototype` → `补齐人工 "needs prototype" 快捷触发入口`。
- **最容易漏掉的隐形细节**：为什么工单追评要强求**显式 `@agent`（tagging the agent）**而不是监听工单下的每一条新评论？因为在多人协作的真实工单里，PM、设计师、研发会在工单里彼此讨论——不加显式 `@agent` 门控，团队每聊一句“你觉得蓝色咋样？”就会误触发一次高昂的 Prototype Runner 空转！

---

## 🧠 核心脉络与深度拆解

### 1. 原型创建、部署预览与评论时序修正（`00:00–00:54`）

从 [099](./099-prototyping-工厂自动化原型生成.md) 的 `[Runner] If a prototype needed...` 出发，Matt 第一时间做出了两项非常老道的工程修正：
1. **调换评论时序（`00:35`）**：最初草稿把 `[Ticket Tracker] Post a comment on the tracker` 直接挂在探索分支后面；Matt 立刻意识到不对劲——**应该把发评动作移到 `[Runner] Create the prototype` 之后**。这样干系人收到一次通知就能直接点进做好的原型链接，避免在工单里刷出“准备做原型…”的无意义噪音评论。
2. **产出双落位（`00:36–00:54`）**：Prototype Runner 借助 `/prototype` 技能生成原型（并自动触发预览部署，让非技术用户直接点击体验多种布局变体或交互状态）后，并行落盘到两个服务槽位：
   - **`[Git Host] Save the prototype as a draft PR`**：解决“无状态 Runner 跑完后代码存哪”的问题，同时务必打上醒目的**禁合标签**（防误合入主干）；
   - **`[Ticket Tracker] Post a comment on the tracker`**：把部署好的预览链接与说明推回工单，唤醒关注者。

### 2. 闭合异步迭代环与双态编排器（`00:54–02:11`）

非技术干系人通常压根不会打开 GitHub 看代码，他们的全部交互都发生在**部署预览页 + Ticket Tracker** 里：
- `[Human] Reacts to the prototype`：点开预览链接试用（“这个布局我喜欢，那个抽屉不要”）；
- `[Ticket Tracker] Post a follow-up comment, tagging the agent`：回到工单发表反馈并**显式 `@agent`**；
- `[Orchestrator] Kick off a prototype runner`：捕获该事件，重新拉起一个全新沙箱执行 `[Runner] Create/update the prototype`（Matt 在 `02:03` 特意将节点名从 `Create` 改为 `Create/update`），并为其装载两份关键上下文：
  1. 挂在 Git Host 上的**现有原型 Draft PR**（检出原分支继续修改）；
  2. Ticket Tracker 上该工单的**完整评论历史**（理解此前历轮取舍与最新诉求）。
- **Orchestrator 的双态职责（`01:59–02:11`）**：虽然增加了少量编排逻辑，但模式非常清晰——编排器只需区分当前触发属于 **Mode 1（首次创建：无关联 Draft PR）** 还是 **Mode 2（增量迭代：已有关联 Draft PR）**，分别注入对应提示词与检出分支即可，完美守住了 [090](./090-whiteboard-your-own-tasks-白板设计自定义工厂任务.md) 的**“单次 Run 绝不原地等人类”**铁律。

### 3. 补齐人类快捷通道：双入口触发架构（`02:11–02:35`）

画完闭环后，Matt 敏锐地指出一个现实盲区：
- **如果只指望探索 Agent 自主决定何时需要原型，系统会过于受限**——模型完全可能把一个 PM 急需看视觉稿的需求误判为 `Complex` 或 `Simple`。
- **一箭双雕的解法**：在 Ticket Tracker 侧增加一条人工监听规则——**`[Ticket Tracker] Human tags an issue as "needs prototype"`**，直接汇入同一个 `[Orchestrator] Kick off a prototype runner` 节点。
- 无需复制下游任何一根箭头，既保留了 Agent 主动出击的惊喜，又把最终控制权稳稳握在人类手里。

### 4. 核心观点交锋：非技术人员“写代码”的正确姿势（`02:35–03:52`）

这套架构顺带为当下软件工程界最热的争论之一——**“产品经理、设计师等非技术人员应不应该用 AI 写代码？”**——给出了极有说服力的工程答案：
- **为什么应该鼓励他们用这套工厂做原型？**
  - 非技术干系人无需装 Git、无需配本地 Node/Python 环境、无需碰 IDE，仅靠在 Linear / GitHub Issues 里贴标与评论（*“I like this, I don't like this”*），就能零门槛迭代出真实可点的交互原型；
  - 接手的研发工程师大赚两份资产：**Draft PR 里已经跑通的一手交互参考代码** + **Ticket Tracker 里原汁原味的全部干系人反馈与决策上下文**。
- **绝对不可逾越的红线——Prototype-as-Spec**：
  - 必须达成全团队共识：**原型本质上是一份“超高保真度的详细 Spec”，而不是生产代码**。
  - 原型在构建时刻意跳过了测试、错误处理、架构边界与安全审查，因此**严禁直接将原型 Draft PR 合入主干**；一旦干系人拍板定稿，正式落地仍要回归正轨（Grilling / Wayfinding 补齐边缘规则 → TDD / Implementer 规范编码 → Automated Review + Human Review 合并上线）。

### 5. 收官提炼：软件工厂的三条通用架构法则（`03:52–04:37`）

在视频最后 45 秒，Matt 把 `100` 提炼为三条适用于所有自定义工厂任务的元设计模式：
1. **迭代环模式（Iterative Loop Pattern）**：单个 Runner 负责 `Create / Update` 同一持久化产物，Orchestrator 负责感知人类后续反馈并携带全量历史反复拉起新 Run——只增加极少量编排状态复杂度，却能把工厂从“一锤子脚本”升级为“多轮人机共创平台”。
2. **双触发原则（Dual Triggers）**：每当你设计了一个由 Agent 自主判断触发的下游流程，顺手补一条人类手动触发（如打标签）的快捷入口，永远不要把人类锁在自动化黑盒外面。
3. **工单系统即人机 UI（Ticket Tracker as Human-to-Agent UI）**：不必动辄自研花哨的 AI 聊天 Web 控制台——团队每天都在用的 Ticket Tracker（Linear / GitHub Issues）天然具备权限管理、评论线程、标签状态机、通知订阅与审计追踪，本身就是最成熟的 Human-to-Agent UI。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 最终完整架构图（`02:22–04:27` 100% 原文还原）

```mermaid
flowchart TD
    %% 上游探索与双触发入口
    E["[Runner]\nAgent explores a feature request"]
    EC["[Ticket Tracker]\nIf complex, post a comment on the ticket"]
    ES["[Runner]\nIf simple..."]
    ES1["[Ticket Tracker]\nPost a comment on the tracker"]
    ES2["[Orchestrator]\nKick off an implement runner"]
    EP["[Runner]\nIf a prototype needed..."]
    H0["[Ticket Tracker]\nHuman tags an issue as 'needs prototype'"]

    %% 编排与异步迭代核心闭环
    O["[Orchestrator]\nKick off a prototype runner\n(Dual-mode: initial create / iterative update)"]
    R["[Runner]\nCreate/update the prototype\n(via /prototype + preview deploy)"]
    G["[Git Host]\nSave the prototype as a draft PR\n(labeled do-not-merge)"]
    T1["[Ticket Tracker]\nPost a comment on the tracker\n(with preview link)"]
    H1["[Human]\nReacts to the prototype"]
    T2["[Ticket Tracker]\nPost a follow-up comment, tagging the agent"]

    E --> EC
    E --> ES
    ES --> ES1
    ES --> ES2
    E --> EP

    %% 双入口汇入编排器
    EP --> O
    H0 --> O

    %% 迭代循环主干
    O --> R
    R --> G
    R --> T1
    G --> H1
    T1 --> H1
    H1 --> T2
    T2 -- "携带现有 Draft PR + 全量评论历史" --> O
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/prototype/SKILL.md`、`UI.md`、`LOGIC.md` 与 `docs/engineering/prototype.md`：

| 对比维度 | 本地 HITL `/prototype` 官方源码（`SKILL.md`） | 远程自主工厂原型流水线（本课 `100`） | 工程差异原因解析 |
| :--- | :--- | :--- | :--- |
| **持久化载体** | 规则 #6：提交到独立抛弃分支 `prototype/<name>`，**不开 PR、不合 `main`**，在实现工单留 Context Pointer | 存为 Git Host 上的 **Draft PR**，并加醒目禁合标签（`do-not-merge`） | 远程工厂需借助托管平台（Vercel / Netlify / Cloudflare）对 **Draft PR 自动触发 Preview Deployment**，把可点击预览 URL 零成本送达非技术干系人；定稿实施后同样关闭（而非合并）并留作一手证据源 |
| **迭代驱动方式** | 开发者在本地会话直接口头反馈或 `/handoff` 回原会话 | 人类在 Ticket Tracker 追评并 `@agent`，Orchestrator 携 Draft PR + 评论史重启无状态 Runner | 适配 `Run 永不等人类` 铁律，把交互前端从本地终端平移至全员可达的 Ticket Tracker |
| **产出形态** | `UI.md`（优先 Sub-shape A 宿主页 `?variant=` 3–5 套结构异构变体 + 悬浮切换条）或 `LOGIC.md`（零依赖单文件 HTML 交互状态演示） | 课中明确提到调用 `prototype` skill 发挥其全部优势（*"all the cool things that the prototype skill gives you"*）并部署预览 | 官方 `UI.md` 提到的典型反馈 *"I want the header from B with the sidebar from C"* 完美契合本课非技术干系人在工单中反复微调的场景 |
| **生产代码红线** | `UI.md` / `LOGIC.md` 反模式明禁直接推广到生产（无测试、最小错误处理、Stub 写操作） | 明确定性为 **very detailed spec**，严禁合并原型 Draft PR，正式落地仍走完整研发与审查管道 | 两者完全一致：原型负责极速消灭“想法里的 Bug”，正式流水线负责生产级工程质量 |

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Prototype-as-Spec（原型即高保真规格书）** | 工厂级原型协作的根本红线：鼓励非技术干系人经由工单驱动 Agent 生成与迭代可交互原型，但严格将其视作高保真详细 Spec 与一手证据源，绝不直接合入生产分支。 | `Ship the Prototype`, `Prototype as Production MVP` |
| **Dual-Trigger Principle（双入口触发原则）** | 软件工厂通用架构法则：凡支持由 Agent 自主判断触发的工作流（如探索分支 `If a prototype needed...`），必须同步开放人工显式快捷入口（如给工单贴 `"needs prototype"` 标签）。 | `Agent-Only Automation`, 缺失人工逃生触发器 |
| **Iterative Artifact Loop（异步工件迭代闭环）** | 严格恪守“单次 Run 永不等人类”前提下的多轮人机协同范式：Runner 创建/更新持久化产物（Draft PR）并回评 → 人类审阅并 `@agent` 追评 → Orchestrator 装载现有产物与完整评论史发起新 Run。 | `Single-Shot Generation`, 挂起容器等待人工回复 |
| **Ticket Tracker as Human-to-Agent UI（工单系统即人机协同界面）** | 将团队既有的 Ticket Tracker（Linear / GitHub Issues）直接用作非技术干系人与远程 Agent 沟通、迭代与验收的一等交互前端，零本地配置成本且天然自带权限与决策历史留痕。 | 强迫非技术干系人审 Git PR 或装本地 CLI |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **好的软件工厂不是用自动化取代人类，而是把非技术人员也拉进高杠杆协同**：通过 `Ticket Tracker + 自动部署预览 + 禁合 Draft PR`，产品经理和设计师可以零门槛把模糊想法打磨成高保真可交互 Spec。
2. **时序与防误触细节决定体验成败**：必须等原型建好并拿到预览 URL 再回评工单；迭代回环必须要求显式 `@agent` 触发；Draft PR 必须打上禁合标签并配合分支保护规则兜底。
3. **三条元法则可直接复制到所有后续工厂设计**：`Iterative Loop`（可反复更新工件）、`Dual Triggers`（Agent 触发必配人工快捷标）、`Ticket Tracker as UI`（别急着自研聊天后台，把工单评论流用到极致）。

### 可直接复用的落地检查清单
- [ ] **配置强制防误合闸门**：为原型 Draft PR 统一挂载标签（如 `prototype:do-not-merge`），并配一条 5 行 GitHub Action / 分支保护校验——只要 PR 带该标签就强制红灯阻止合并，彻底消除人工手滑风险。
- [ ] **打通 Draft PR 预览部署**：接入 Vercel / Netlify / Cloudflare Pages 或临时 Preview 环境，确保 Prototype Runner 推送 Draft PR 后能拿到确定性的 Preview URL 写回工单评论（若为 `LOGIC.md` 单文件 HTML 原型，也可直接上传为静态预览产物或 GitHub Pages 临时路径）。
- [ ] **在编排器中实现双态路由与防死循环上限**：
  - Mode A（无关联原型 PR）→ 创建 `prototype/issue-<id>` 分支，跑 `/prototype` 并开带禁合标签的 Draft PR；
  - Mode B（工单内出现 `@agent` 追评且存在原型 PR）→ 检出原分支，喂入原分支 Diff + 工单完整评论线程执行更新，并设最大迭代上限（如超过 `N` 轮提醒转入正式 `/to-spec`）。
- [ ] **双触发对齐**：同时配置 `Explore Verdict == prototype_needed` 自动触发与工单打标 `needs-prototype` 手动触发，指向同一 Orchestrator Handler。
- [ ] **沉淀衔接下游正式研发**：原型定稿后关闭（而非合并）Draft PR，在正式实现工单或 `/to-spec` 中贴入该原型分支/Draft PR 链接与最终拍板评论作为 **Primary Source**。

---

## 🔍 批判性思考 & 时效性提醒

- **一个隐蔽但极易踩坑的真实部署陷阱（源自 `prototype/UI.md` 第 90 行）**：
  - 仔细对照最新官方源码 `skills/engineering/prototype/UI.md` 第 90 行会发现，悬浮变体切换条默认要求 ***"Hidden in production builds: gate on `process.env.NODE_ENV !== 'production'`"***。
  - **实战踩坑点**：当你把本课的原型 Draft PR 推给 Vercel / Next.js / Vite 等平台做自动 **Preview Deployment** 时，绝大多数前端构建平台在预览环境依然会以 `NODE_ENV=production` 执行生产构建！如果不加适配，非技术人员点开预览链接会发现**底部的多变体切换条直接消失了**。
  - **修复建议**：在工厂的 Prototype Runner 指令中明确规定——悬浮切换条的开关改用显式环境标记（例如 `NEXT_PUBLIC_ENABLE_PROTOTYPE_BAR=true` 或 `VERCEL_ENV === 'preview'` 配合原型分支特征），既保证生产主干绝不泄漏，又确保远程 Draft PR 预览页上的多变体切换丝滑可用。
- **权限与安全边界（Prompt Injection 风险）**：
  - 如果你的 Ticket Tracker 对外部客户或大范围非技术人员开放，直接监听“任意评论里 `@agent` 就跑 Prototype Runner 推代码并触发自动预览部署”存在显著的**提示词注入与算力滥用风险**（攻击者在公开工单 `@agent` 即可消耗你的 LLM 额度并在预览域名下注入恶意前端页面）。
  - 生产级工厂务必在 Orchestrator 层增加**评论者身份白名单校验**（仅限团队内部成员/授权角色可触发 `@agent` 与 `"needs prototype"` 标签），并在 Runner 阶段继续严格坚持 [078](./078-your-first-implementer-solution-第一个自动实现者实战解答.md) 的 **Tokenless Agent Execution** 隔离原则。
- **承上启下的位置**：
  - 至此，白板任务流已完整覆盖“架构巡检、自动 Rebase、外部慢查询监控、特征原型迭代”。下一课 [101 Implement Spec](./101-implement-spec-工厂级Implement-Spec设计.md) 将挑战难度最高的一块拼图——如何把复杂的多工单 `/implement-spec` 编排能力整体搬上远程软件工厂。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/prototype/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/SKILL.md)
- [mattpocock/skills — `skills/engineering/prototype/UI.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/UI.md)
- [mattpocock/skills — `skills/engineering/prototype/LOGIC.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/LOGIC.md)
- [mattpocock/skills — `docs/engineering/prototype.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/prototype.md)
- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- 上一课：[099 - Prototyping（工厂自动化原型生成）](./099-prototyping-工厂自动化原型生成.md)
- 下一课：[101 - Implement Spec（工厂级 Implement Spec 设计）](./101-implement-spec-工厂级Implement-Spec设计.md)
