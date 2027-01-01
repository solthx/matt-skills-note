# OH-P07 - Day 2, Afternoon: Office Hours（第 2 天下午答疑实录）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers*（Cohort 005 Live Office Hours） |
| **原视频文件** | `P07 Day 2, Afternoon _ Office Hours.mp4` |
| **视频时长** | `49:10` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/retro`、`/wayfinder`、`/to-spec`、`/to-tickets`、`Sandcastle`、`/ea`（Wiki 规范对照）、`steipete/openclaw` `test-audit` |
| **前置 / 关联课次** | 上一场：[OH-P06 Day 2 Morning Office Hours](./OH-P06-day2-morning-office-hours-第2天上午答疑实录.md) ｜ 下一场：[OH-P08 Day 3 Morning Office Hours](./OH-P08-day3-morning-office-hours-第3天上午答疑实录.md) ｜ 关联主课：[018](./018-qa-domain-language-领域语言答疑.md) · [037](./037-the-pr-skill-PR技能设计与合并风险评估.md) · [043](./043-why-retro-为什么需要复盘技能.md) · [046](./046-rescuing-a-legacy-codebase-拯救遗留代码库.md) · [074](./074-sandboxing-the-factory-为工厂构建安全沙箱.md) |
| **一句话结论（TL;DR）** | Cohort 005 Week 1 收官答疑：19 组高票实战快问快答 + **13.5 分钟真仓深潜 Matt 的 179 万字生产级 `personal-wiki`（GitHub Actions + Sandcastle + Sonnet + `pnpm lint:wiki` 每小时自动摄取）**，一次性厘清“软件工厂”定义争议、AI 时代如何培养架构远见、单向门降险与 1/10 抽样审查、以及用 **Just-in-Time Docs** 取代易腐静态文档的完整实操准则。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本场总长 `49:10`，包含上下半场共 **19 组社区投票 Q&A**（其中 Q3 存量术语表、Q12 修剪 ADR、Q17 中途改 Spec、Q19 三层评审均在正课详讲过，另有 Q6/Q10/Q15 属于 Matt 坦诚划清边界的简答）。**直接读下方分组精华表即可无损替代 75% 以上的直播时长**。
- **真正不可替代、值得按时间戳跳看的精华只有 1 段主秀 + 1 段加餐**：
  1. **`17:29–31:00`（`personal-wiki` 生产仓库直播拆解与现场查询演示）**：Matt 亲自切进 VS Code 展示这套存有 **179 万词 / 172 份 Markdown**、跑在 GitHub Actions + Sandcastle + Sonnet 上的实时知识库（含 `ingest.yml`、`ingest-prompt.md`、`pnpm lint:wiki`、`audience/gap-skill-evaluation.md` 与现场提问演示），对想搭建个人知识库或“公司大脑（Company Brain）”的工程师体感极强。
  2. **`36:17–40:28`（Q14：新手编排 Agent 时如何炼成架构远见）**：Matt 坦诚复盘职业生涯首份工作里酿成客户情绪崩溃的**时区 Bug**，讲透 AI 吃掉战术编码后如何把新人更快推入战略反馈闭环，对初中级工程师与团队导师很有共鸣。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–02:35` | 开场问候、预产期更新（约 16 天后）与投票板说明（从第 46 题起步） | **直接跳过** |
| `02:36–17:28` | 上半场 Q1–Q9（“软件工厂”正名、Classitis 治理、多 Harness、协作 Grilling、Varlock、1/10 抽样、绿地 Effect 4.0、独立开发做产品） | 看下方分组速查表即可 100% 吸收；所涉网站与定义已完整摘录 |
| `17:29–31:00` | **核心实演：Matt 的 `personal-wiki` 生产架构、代码走读、实时查询与 10 连答** | **强烈推荐跳看**：真实 179 万字 Karpathy LLM Wiki 生产流水线与落地细节 |
| `31:01–36:16` | Q10–Q13（自托管主权云、禁 AFK 弹窗骚扰与沙箱边界、修剪 ADR、Peter Steinberger `test-audit` 治理测试膨胀） | 看笔记即可；`test-audit` 核心机制已还原 |
| `36:17–40:28` | **Q14：新手在 Agent 编排时代如何培养“架构远见”？** | **按需跳看**：战术→战略跃迁模型 + 真实时区事故复盘 |
| `40:30–48:08` | Q15–Q19（数据工程、Opus vs Sonnet A/B 裁判、中途改 Spec 四步法、Just-in-Time Docs 取代静态文档、Code Review 人机分工） | 纯问答与已知图复用（同 `OH-P06`），看文字版效率高 10 倍 |
| `48:09–49:10` | Week 1 顺利收官与散场闲聊（墨西哥菜、CDMX/GT 问候） | **直接跳过** |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看 49 分钟直播的读者——花 90 秒读完下方 **4 大主题分组 Q&A 速查表** + **`personal-wiki` 生产拆解卡片**，即可 100% 拿走与看完整场等价的信息量。

### 主题一：人机审查边界、PR 过载与文档防腐（Q5 · Q7 · Q11 · Q18 · Q19）

| 题号 & 票数 | 核心问题 | Matt 的结论与关键避坑 |
| :--- | :--- | :--- |
| **Q5** (`08:56`) `Ioan Lucut` · 13 票 | **团队里 Agent 产出的 PR 多到看不过来，能靠 Spec 对齐吗？** | 多人投喂工厂后的 PR 过载仍是业界未解难题。落地抓两个人类对齐锚点：① **事后看 PR Body**（问题/方案/Diff 摘要）；② **事前做协作 Grilling**（无需开会，像 Anthropic 那样**拉同事在 Slack 里一起拷问 Agent**）。**关键警示**：*“Spec 其实是写给 Agent 看的，不是给人类看的”*——人类对齐永远发生在 **Grilling** 和 **Review**。 |
| **Q7** (`11:47`) `Batdorj` · 12 票 | **人类自己该审多少、审哪些代码来反哺 `CODING_STANDARDS.md`？** | ① **必审全部单向门 PR**（核心现代开发技能是**给 AI PR 降险 / De-risking**——把单向门改造成双向门）；② 对低风险双向门不搞全量卡死，采用**稳态抽样审查**（如每 **10 个 PR 抽 1 个**，或让 Agent 规则把久未审阅的区域派给人审），既保持代码库手感，又持续向 `CODING_STANDARDS.md` 输送战略级规则。 |
| **Q11** (`31:52`) `racheykat` · 11 票 | **怎么平衡 Agent 自主权与“动不动问我要权限（Babysitting）”？** | **绝对不要给 AFK 远程 Agent 留“发消息向人求助/要权限”的口子**——只要给了选项它就会疯狂骚扰你，AFK Run 必须端到端跑完。建立信任靠**确定性边界**而非弹窗审批：① 用自动检查 + 自动审查 + 事后人工审查爬信任阶梯；② 用严格受限的 GitHub Token 或锁死沙箱，等 Agent 退出后由外层确定性脚本统一 Push 和开 PR。 |
| **Q18** (`44:22`) `Florian Zick` · 10 票 | **给 Agent 看的文档（ADR/Glossary）和给人类看的理解文档怎么分治？** | 应用代码库**能不写静态人类文档就坚决不写**——立刻腐烂且同步极其烧 Token。改用 **Just-in-Time（JIT）Docs**：人类有疑问时直接问 Agent *“这块怎么工作的？”*，让它现场读源码 + ADR + 术语表即时生成解答（很多时候 ADR + 术语表 + 代码本身就够人类看了）。万不得已必须有静态人类文档时，挂一个定时任务（每天或每 ~10 次提交）自动同步。 |
| **Q19** (`46:35`) `brunodahora` · ~10 票 | **软件工厂里的 Code Review 形态与人类角色？** | 沿三层成本阶梯（自动检查烧 CPU → 自动审查烧 Token → 人工审查烧脑力时间），把人工评审压缩到**最快、优先级最清、体量最小**；人类留在环里的两个不可替代理由是：**团队知识共享/事后对齐** + **安全掌舵（单向门 + 抽样改进工厂）**。 |

### 主题二：代码腐化治理、绿地护栏、测试膨胀与中途改 Spec（Q2 · Q3 · Q8 · Q12 · Q13 · Q17）

| 题号 & 票数 | 核心问题 | Matt 的结论与关键避坑 |
| :--- | :--- | :--- |
| **Q2** (`05:15`) `kerker` · 13 票 | **Agent 患上“类碎裂症（Classitis）”，Review Agent 还帮倒忙扩 Scope？** | 三步治本：① 针对具体坏味道加**确定性 Lint 检查**；② 直接对 Review Agent（或整条流水线）跑 **`/retro`**；③ **核查你是否在优化错误指标**——Classitis 可能只是人类看着不爽、Agent 跑得很稳，动手整治前先查真实**缺陷率**（把线上 Bug 溯源回具体改动与会话）。 |
| **Q3** (`07:14`) 存量术语表 | **老代码库起初没术语表，中途怎么切入？** | **从当前正在做的功能向外生长**（如正在改 `billing`，先定义计费词，再顺藤摸瓜补关联的 `user`/`organization`），切忌一上来硬盘全仓。 |
| **Q8** (`13:47`) `rahuljordashe` · 11 票 | **绿地新仓还没有 `/retro` 历史数据，开局装什么护栏？** | 绿地项目并非一片空白——你自带技术栈偏好。在 Wayfinder/规划定好技术栈之后、**写第一行业务代码之前**，直接把自动检查与最严苛 Lint 规则拉满（Agent 非常擅长配严苛 Lint）。现场力推 **`Effect 4.0`**（`effect.website`）写 TypeScript 后端：极严格的 Lint 与 API 约束让 Agent 几乎没法写歪。 |
| **Q12** (`34:02`) `sesa` · 11 票 | **如何防止 ADR 和 Glossary 无限膨胀失控？** | 正课专项覆盖（见 [014](./014-pruning-the-glossary-精简术语表.md)–[017](./017-pruning-adrs-solution-精简ADR实战解答.md) 定期修剪与删旧留 `Considered Options`）。 |
| **Q13** (`34:21`) `Stan` · 11 票 | **AI 狂写测试导致套件膨胀失控、删都理不清怎么办？** | 现场展示 Peter Steinberger（`steipete`）开源的 **`test-audit` Skill**（`openclaw/.agents/skills/test-audit/SKILL.md`，Matt 也在自家仓库用）：设准入门禁、清扫重复及耦合实现的烂测试、按子系统跑清理战役（`CAMPAIGN.md`）。把它做成**每周定时维护循环**对抗熵增。 |
| **Q17** (`43:05`) `Dani B` · 11 票 | **实施做到第 3/8 张票时业务改需求，怎么改已建好的 Spec 和 Tickets？** | 记住类比：**Spec = 目的地，Tickets = 路线图**。四步止损：① 保留已有代码（除非写砸了）；② **删光所有剩余未做 Tickets**；③ 重新 Grilling 并**更新 Spec（新目的地）**；④ 基于代码库当前状态**重新生成 Tickets**（必要时回滚旧改动）。 |

### 主题三：Matt 的 `personal-wiki` 生产深潜速览（`17:29–31:00`）

- **范式与规模**：受 Andrej Karpathy `LLM Wiki` Gist 启发，用持久互链的 Markdown 替代无状态 RAG；目前在私有 GitHub 仓（`personal-wiki`）已沉淀 **179 万词 / 172 份 Markdown 文件**。
- **全自动摄取流水线**：8 路数据源（Gmail、合伙人 Slack、X/Twitter、LinkedIn、书签、YouTube 评论、全仓 GitHub Issues、Discord）→ GitHub Actions `ingest.yml`（周一至周五每小时 Cron，虽有 GitHub 调度延迟）→ `pnpm run ingest` → **Sandcastle + Claude Sonnet（走订阅制不烧裸 API 账单）** + `ingest-prompt.md` + 新增条目 JSON → 归档进 `wiki/`（如 `audience/gap-skill-evaluation.md`）→ 跑确定性校验 **`pnpm lint:wiki`**（查重名页与断链）→ 严格只暂存 `git add wiki/`（绝不 `git add -A`）提交 → 输出 `<promise>COMPLETE</promise>`。
- **核心边界判断（极易漏掉的洞见）**：
  - 早期曾每天生成一份 **24 小时 Wiki Diff 播客**人工连听 ~30 期审计防跑偏；
  - 之所以把 Wiki 写得极详尽，是因为 ***“这是给 Agent 看的 Wiki，不是给我看的”***；
  - **最关键适用红线**：Wiki 极其适合追踪**模糊、持续演进的受众情绪或“公司大脑（Company Brain）”**（每两小时摄取 Slack/公开渠道）；但**拿 Wiki 记录高速变动的代码库极易变成过时二手垃圾文档**（直接读源码更真）。
  - 副产品：`linkedin-topup.yml` 不编造新文案、仅精选 Matt 的高分推文再分发到 LinkedIn，3 周涨粉 ~3 万。

### 主题四：行业争议、基础设施、模型降档与成长心法（Q1 · Q4 · Q6 · Q9 · Q10 · Q14 · Q15 · Q16）

| 题号 & 票数 | 核心问题 | Matt 的结论与关键避坑 |
| :--- | :--- | :--- |
| **Q1** (`02:36`) `sunflower_sage` · 12 票 | **“Software Factory”只是 X 上的营销噱头吗？** | 坦承营销层面大多是蹭热度的废话（本质只是给现有 Agent 工作流接上循环，并非什么魔法应用），但坚持行业需要精准词来指代“搭建自动化闭环让 Agent 替人干活”的更高一层抽象（比 *loop engineering* 清晰）。现场读 `aicodingdictionary.com` 定义：**由事件/定时/CI 失败/上游会话结束而非人类触发的 AFK Agent 工作系统**。 |
| **Q4** (`07:59`) `Karl` · 12 票 | **公司额度受限要混用 Codex + Copilot，课程工作流跨 Harness 吗？** | **高度跨 Harness**：核心全在纯文本 `skills` + `AGENTS.md`，刻意不教绑定单一厂商的 Hooks 特性；`Sandcastle` 原生插拔多 Harness，课程选 GitHub Actions 也正是为了通用性。 |
| **Q6** (`11:01`) `Mentalvelcro` · 12 票 | **防 Agent 遭 Prompt 注入泄露 `.env` 密钥怎么防？** | 坦诚自己个人业务爆炸半径小所以偏懒，但强烈推荐 **`Varlock`**（`varlock.dev` — *“AI-safe .env files”*），且指出在远程沙箱（Docker）里做密钥隔离已是主流防线。 |
| **Q9** (`15:28`) 独立 SaaS 起步 | **一人独立开发者如何用软件工厂从零起 SaaS？** | 声明自己偏爱工作生活平衡的课程生意而非 SaaS。泛化到做产品：**找一个被忽视的垂直社区 → 倾听并吸收他们的领域语言 → 为他们定制极小原型持续迭代（“社区公仆”）**。金句：*“从不和活人说话的独立开发者，永远做不出好产品。”* |
| **Q10** (`31:02`) `Sean Henney` · 11 票 | **如何在自有硬件或主权云上搭私有/开源模型软件工厂？** | 坦诚超出专长范围；务实建议是把全部私有化/合规/GPU 约束直接喂进 **Grilling** 会话，让 Spec 围绕你的真实环境来设计。 |
| **Q14** (`36:17`) `levinec14` · 12 票 | **新手靠编排 Agent 干活，怎么才能长出“架构远见”？** | AI 吃掉了**战术编程**，却让新人以远超以往的速度直达**战略编程反馈闭环**。没有捷径：别只做会原谅自己 Bug 的个人玩具，去**负责有真实用户的线上系统**，踩真坑（如 Matt 首份工作的惨痛时区事故）、读经典、进社群同行互学。 |
| **Q15** (`40:30`) `Tom` · ~12 票 | **数据工程（Data Engineering）怎么落地软件工厂？** | 坦诚非数据工程师、没和该岗位共事过；指向课程 **Data Sources** 原则——只要给 Agent 干净的数据只读通道，它天生极擅长扫数据、找规律与抓异常。 |
| **Q16** (`41:39`) 模型降档 | **主用 Opus（中档推理）有必要换 Sonnet 吗？如何验证没变差？** | Matt 自己主编码也用 Opus（口播 `"Opus 5.5"`，中档 effort），但在速度快、够用且便宜一个数量级的环节（如 `personal-wiki` 摄取）果断切 **Sonnet**。衡量方法：用 **A/B Testing + LLM Judge**（并行跑 Opus vs Sonnet 分支给裁判打分，打平就切）——直呼这是*“本领域被严重低估的技术”*。 |

---

## 🧠 核心脉络与深度拆解

### 1. 上半场 Q&A（Q1–Q9，`02:36–17:28`）

1. **Q1（`02:36–05:14`，`sunflower_sage`，12 票）— 给“Software Factory”去魅与正名**：
   - 面对 X（Twitter）上 `poteto`、`dax` 等人批“软件工厂是营销话术”，Matt 展现了一贯的务实：先大方承认社群里确实充斥着借词造势的泡沫，软件工厂并不是某个神秘黑科技产品，底层就是给成熟 Agent 流程挂上自动循环。
   - 但他立刻捍卫命名本身——年初大家停留在“用 Agent 写业务代码”，如今一线团队已经上移一层，专门构建**让 Agent 能稳定写代码的自动化触发器、循环与护栏**。这一层急需准确领域语言（Peter Steinberger 提过的 *loop engineering* 反而容易让人迷糊）。
   - `04:38–05:10` 现场打开 **`aicodingdictionary.com`** 朗读词条原文：
     > *"A system of work where agent sessions are started by triggers (an issue being created, a schedule, a CI failure, or another session finishing) rather than a human, so that more work runs AFK."*
2. **Q2（`05:15–07:13`，`kerker`，13 票）— 专治 Agent “类碎裂症（Classitis）”与帮倒忙的审查者**：
   - 明确 *Classitis* 出自 John Ousterhout《A Philosophy of Software Design》，表现为 Agent 习惯把连贯逻辑拆成海量浅小类与零散函数；雪上加霜的是审查 Agent 不仅抓不住设计病根，还不断扩张范围加剧复杂度。
   - Matt 给出三步诊断处方：① 用确定性 Lint 规则卡死具体坏结构；② 拿 `/retro` 复盘审查 Agent 的会话日志（修审查者的 Prompt 与规则）；③ **先核实缺陷率再发火**——如果这种碎裂只是让人类读着别扭、并未抬高真实 Bug 率（通过将故障回溯到具体提交与会话验证），就别把精力浪费在纯审美洁癖上。
3. **Q3（`07:14–07:57`）— 存量老库冷启动术语表**：
   - 重申正课策略：**以当下正在开发的功能为圆心向外辐射**（例如改 `billing` 就先钉死计费词汇，再延伸至相连的 `user`、`organization`），伴随迭代自然生长，绝不企图第一天盘完整个旧仓库。
4. **Q4（`07:59–08:54`，`Karl`，12 票）— 跨多 Harness（Codex + GitHub Copilot）防锁死**：
   - 全套方法论 100% 寄宿在开放的 `skills` 与 `AGENTS.md` 中；课程刻意避开各家私有的 Hooks 机制正是为了防厂商锁定；`Sandcastle` 与 GitHub Actions 也都围绕可替换性与普及度选型。
5. **Q5（`08:56–10:59`，`Ioan Lucut`，13 票）— 破解团队 PR 洪峰与 Spec 的真实定位**：
   - 区分**单人开发 vs 团队协作**：单人时每条需求都是自己 Grill 进去的，心里有数；多人团队同时往工厂喂票，PR 爆炸至今是行业尚未彻底解决的痛点。
   - 当下最稳的两个对齐点：**事后靠结构化 PR Body 快速扫清上下文**；**事前靠异步协作 Grilling**——不需要拉一小时全员会议，直接像 Anthropic 内部那样在 **Slack 频道里拉同事共同拷问 Agent**。
   - **金句校准**：*“The spec is really a document for the agent, not the human.”* 别指望队友去通读几百行 Spec 达成共识，人类对齐在 Grilling（动工前）和 Review（落盘后）。
6. **Q6（`11:01–11:45`，`Mentalvelcro`，12 票）— 防公网 Issue 提示词注入窃取 `.env`**：
   - Matt 坦承自己个人项目密钥不涉及敏感客户数据、爆炸半径低，所以平时没做重装甲；对高敏生产环境，现场展示 **`Varlock`**（`varlock.dev` — *"AI-safe .env files"*，称赞其官网风格鲜明），并指出该细分赛道工具正在快速普及。
7. **Q7（`11:47–13:45`，`Batdorj`，12 票）— 人工代码审查的量与质**：
   - **绝对底线**：所有不可逆、高爆炸半径、涉风险数据变更的 **One-Way Door PR 必由人工精审**。今天工程师最值钱的能力之一是 **De-risking（降险）**——主动把单向门拆解转化成双向门。
   - **质量雷达**：对双向门既不全部卡死，也不彻底放羊，而是建立稳态**抽样机制**（例如 **1/10 PR 抽检**，或配规则让 Agent 把长期未审的子系统轮转指派给人看），专门提炼战略改进写进 `CODING_STANDARDS.md`。
8. **Q8（`13:47–15:26`，`rahuljordashe`，11 票）— 绿地项目开局装哪些护栏？**：
   - “绿地”只代表代码是新的，不代表你的工程经验是空白的。用 Wayfinder 敲定技术栈后、**动笔写第一行业务代码前**，就让 Agent 把该技术栈下最严苛的静态检查与 Lint 规则一次性配满。
   - `14:40–15:10` 展示 **`effect.website`**（*"Effect 4.0: Reliable TypeScript for the AI era"*），大力推荐 TypeScript 后端选用 **Effect**——其极高约束力的类型 API 与严苛 Lint 规则把 Agent 牢牢锁在正确轨道上。
9. **Q9（`15:28–17:28`）— 一人独立开发如何用软件工厂起盘产品**：
   - 先给透明前提：Matt 自己追求工作生活平衡，从未想过运营 7×24 承压的 SaaS（课程业务更灵活）。
   - 核心产品心法：切入一个**被忽视的细分社区**，深度倾听并提取他们的原生**领域语言**，先做一个只为这群人量身定制的微型实用原型（拒绝大而空的通用工具），化身“社区公仆”与真实用户高频共创（用户就是你团队的一员），锚定领域语言后再用 Wayfinder 向外扩建。

---

### 2. 核心直播拆解：Matt 的 `personal-wiki` 生产级 LLM 知识库（`17:29–31:00`）

1. **思想源头（`18:04–19:55`）**：
   - 屏幕展示 Andrej Karpathy 的 **`LLM Wiki` Gist**（`gist.github.com/karpathy/442a6bf555914893e9891c11519de94f`）：核心是抛弃每次查询临时检索拼凑的无状态 RAG，转而让 LLM 持续增量维护一张**可复利生长的互链 Markdown 页面网络**。
2. **8 路实时数据源与受众洞察样本（`19:56–22:35`）**：
   - 汇聚 **Gmail、与商业合伙人的共享 Slack 频道、X/Twitter、LinkedIn、书签、YouTube 评论、Matt 名下全部 GitHub 仓库 Issues、以及 Discord**。
   - 现场打开 `audience/gap-skill-evaluation.md`：记录着社区读者（如 Alireza Najafi）对“如何做 Skill 评测 & 从可观测 Agent Trace 中自动抽取 Skill”的真实困惑，并排附带 Matt 迄今最接近的公开回答以及“为什么这个缺口值得写内容/做课”。
3. **工程实现全貌（`19:35–23:05`，VS Code 真实仓库走读）**：
   - **`.github/workflows/`**：`ingest.yml`（周一至周五每小时定时，Matt 提醒 GitHub Actions Cron 天然存在调度滞后）、`linkedin-topup.yml`、`mutation.yml`、`on-demand.yml`、`x-listening.yml`、`factory-deploy.yml`。
   - **`.sandcastle/`**：`Dockerfile`、`guarded-push.sh`、`ingest.ts`、`ingest-prompt.md`、`pipeline.ts`、`own-reread.ts`、`on-demand.ts`、`x-listening.ts`、`linkedin-topup.ts`、`linkedin-topup-prompt.md`、`x-listening-prompt.md`、`x-listening-weekly-prompt.md`。
   - **完整执行链**：`ingest.yml` 注入凭据运行 `pnpm run ingest` → 启动 **Sandcastle**，调用走订阅额度（非高价裸 API）的 **Claude Sonnet**，喂入 `ingest-prompt.md` 与一大包新增条目 JSON → Agent 把新信息揉进 `wiki/` → 运行确定性校验 **`pnpm lint:wiki`**（基于 `node --experimental-strip-types src/packages/wiki-...` 抓重名页与断链）→ 强制仅暂存 `wiki/`（`git add wiki/ && git commit -m "ingest: fold N items into the wiki"`，**严禁 `git add -A`**）→ 打印 `<promise>COMPLETE</promise>` 收尾。
4. **现场实时查询 Demo（`23:05–24:44`）**：
   - Matt 向自己的 Wiki Agent 发问：“昨天发完 Home Repo 视频后，大家最困惑的是什么？我要补进文章 FAQ。”
   - Agent 迅速归纳出三大高频质疑：① *“为什么不直接用 X？”*（直接放 Harness 全局目录、直接用 Monorepo、或用 Git Submodules/Subtrees）；② 上下文成本（担心所有 Skill/MCP 塞进每次会话）；③ 权限泄露隐患（Home Repo 的 Allow-list 边界）。
5. **观众聊天室 10 问快答（`24:00–30:55`）**：
   - **手动还是自动摄取（`24:00`）**：100% 全自动走 `ingest.yml`，从不手工录入。
   - **页面会不会太啰嗦（`24:05`）**：*“This is a wiki for the agent, it's not for me.”*（这是写给 Agent 检索用的，不是给人当散文读的。）
   - **还用不用 Claude/Codex 内置 Memory（`24:46`）**：按课程纪律**全部关掉**，换取显式可控的仓库级记忆。
   - **GitHub 仓库 vs Notion（`24:54`）**：放进私有 GitHub 仓（`personal-wiki`）白嫖完整 Git 历史与回滚能力，但 Notion 也能跑通。
   - **用 Docker 沙箱隔离密钥吗（`25:11`）**：是的，用 Docker 沙箱把密钥与 Agent 隔离开。
   - **如何防信息过时、防 Agent 把旧话当圣旨（`25:31–27:00`）**：上线初期 Matt 盯得很紧——甚至每天把 **24 小时 Wiki Diff 自动转成播客音频**连听了约 **30 期**来把关。最关键的分野在于领域属性：他面向 ~40 万 X 粉丝与 ~45 万 YouTube 订阅者的**受众情绪**本就是流动模糊的趋势，极适合用 Wiki 追踪；反过来，**拿 Wiki 记录高速变动的代码库极危险**，容易把一手源码复制成发霉的二手假真相。
   - **Obsidian 能替代吗（`27:03`）**：Obsidian 只是看 Markdown 的 IDE/阅读器，取代不了后台持续复利摄取的 Agent 工作流。
   - **当前体量与扩展上限（`28:25–29:15`）**：已达 **179 万词 / 172 份文件**，目前运行依然顺畅，未来若继续膨胀可能需要强化渐进式披露索引。
   - **`linkedin-topup.yml` 干什么用（`29:17–29:40`）**：从 Wiki 挑出 Matt 在 X 上表现最好的推文直接搬运分发到 LinkedIn（严禁 AI 瞎编新词），3 周带来约 **3 万新关注者**。
   - **企业怎么抄作业（`29:50–30:40`）**：直接复刻成 **“公司大脑（Company Brain）”**，每隔几小时自动摄取公司 Slack 与公开沟通频道。

---

### 3. 下半场 Q&A（Q10–Q19，`31:01–48:08`）

1. **Q10（`31:02–31:49`，`Sean Henney`，11 票）— 私有硬件 / 主权云 + 开源模型工厂**：
   - Matt 干脆划清能力边界（自己不玩自建 GPU 集群和主权云），建议把全套私有部署与安全合规要求原封不动喂进 **Grilling**，让 Agent 在设计阶段就围绕这些硬约束出 Spec。
2. **Q11（`31:52–34:00`，`racheykat`，11 票）— 杜绝 AFK “求许可弹窗”与确定性沙箱**：
   - 核心原则：**AFK 代理的正确设计不是“遇到拿不准就发消息问我”，而是“在锁死的权限边界内安静跑到终点”**。一旦允许远程 Agent 向人求救，它会不停打断你。安全感来自“自动检查 + 自动审查 + 事后人工审查”的信任阶梯，以及**外层确定性脚本代执行 Push/开 PR**（正如课程 [075](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md)/[078](./078-your-first-implementer-solution-第一个自动实现者实战解答.md) 的 Tokenless Agent 架构）。
3. **Q12（`34:02–34:18`，`sesa`，11 票）— 控住 ADR 与 Glossary 膨胀**：
   - 指向正课专门的 Pruning 课次（`014`–`017`）。
4. **Q13（`34:21–36:04`，`Stan`，11 票）— 用 `test-audit` 定时循环清理 AI 测试垃圾**：
   - 现场打开 Peter Steinberger（`steipete`）仓库里的 **`test-audit/SKILL.md`**（`openclaw/.agents/skills/test-audit/SKILL.md`，Matt 自己仓库也在用）：内置测试准入门禁、清扫重复/紧耦合实现的低价值测试，并靠 `CAMPAIGN.md` 按子系统分批治理。
   - **落地方式**：不要等测试烂到不敢动才手动大扫除，像治理慢 CI 一样把 `test-audit` 配成**每周定期维护循环**。
5. **Q14（`36:17–40:28`，`levinec14`，12 票）— 新手在 Agent 时代如何修出“架构远见”？**：
   - 援引《A Philosophy of Software Design》二分法：**战术编程（Tactical）**已被 AI 吞噬，工程师的护城河全面转向**战略编程（Strategic）**。
   - **没有外挂可开**：远见只能从“扛起**有真实用户的生产系统** → 酿出真事故 → 吸收反馈循环”中长出来（个人练手项目没用，因为你会轻易原谅自己的 Bug）。Matt 现身说法回忆第一份工作里写的严重**时区 Bug**导致客户情绪崩盘——那次刻骨铭心的教训让他至今见到时区就会本能复查三四遍。
   - **反直觉的好消息**：因为 AI 抹平了底层语法与战术编码的耗时长墙，今天的新人进入**战略反馈闭环**的速度其实比老一代程序员快得多；配齐经典书单 + 接手真实用户系统 + 抱团同行交流即可加速跃迁。
6. **Q15（`40:30–41:38`，`Tom`，~12 票）— 数据工程与软件工厂**：
   - 坦诚自己不是数据工程师；强调课程的 **Data Sources** 通用原则——给 Agent 接上干净、安全的数据只读接口，它天生极其擅长翻滚海量数据、捕捉异常模式，并邀请 Tom 完课后回社群分享一线实践。
7. **Q16（`41:39–43:04`）— 主用 Opus（中档推理）何时切 Sonnet，如何度量？**：
   - 透露个人配置：Matt 在 Claude Code 主力写代码同样是 **Opus（口播 `"Opus 5.5"`，medium effort）**，但在高频、够用且成本低一个数量级的后台流水线（如 `personal-wiki` 每小时摄取）果断下探到 **Sonnet**。
   - `42:25–43:00` 再次调出 Excalidraw 的 `Improve Codebase Architecture` **A/B Testing + LLM Judge** 架构图：同任务双分支跑 Opus vs Sonnet 给 Judge 裁决，打平即切换降本，并感叹 A/B 测试是当前 AI 工程领域*“被严重低估的利器”*。
8. **Q17（`43:05–44:20`，`Dani B`，11 票）— 做到一半需求突变，如何改 Spec 与 Tickets？**：
   - 复用课程核心心智模型：**Spec = 目的地（Destination），Tickets = 行进路线（Journey）**。
   - 做到第 3/8 张票突然改需求的标准四步操作：
     1. 现有已落地代码先留着（除非方向全错非常糟糕）；
     2. **彻底删除所有剩余未执行的 Tickets**；
     3. 重新 Grilling 并**更新 Spec（重设目的地）**；
     4. 从代码库当前状态出发**重新拆解 Tickets**（如需回撤前 3 票的部分改动，自然纳入新路线）。
9. **Q18（`44:22–46:33`，`Florian Zick`，10 票）— Agent 文档与人类文档如何共存？**：
   - **激进但极其省钱的法则**：应用代码库**尽可能晚、尽可能少地写静态人类文档**——它写完即过时，靠 AI 同步又狂烧 Token。
   - **用 Just-in-Time（JIT）Docs 取代静态说明书**：人类要搞懂某段逻辑时，直接向 Agent 提问 *"How does this work?"*，让它沿着**源码 + `docs/adr/` + `GLOSSARY.md`** 即时生成量身定制的讲解。况且高质量的 ADR 与术语表本身就是极好的人类文档。
   - 若因合规或对外交付实在绕不开静态人类文档，挂定时自动任务（每天或每 ~10 个 Commit）统一刷新；至于和 Agent 文档分目录还是混放，无关紧要。
10. **Q19（`46:35–48:08`，`brunodahora`，~10 票）— 工厂时代的 Code Review 与人类终极角色**：
    - 重申三层成本阶梯（CPU 周期 → 模型 Token → 人类脑力与注意力）：理想的人工审查必须**极快、优先级极清、体量极小**，集中火力服务于**团队事后知识对齐**与**安全掌舵（单向门 + 抽样反哺工厂）**。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中真实 `personal-wiki` 生产流水线还原（`19:35–23:05`）

```mermaid
flowchart LR
    S["8 Sources: Gmail / Slack / X / LinkedIn / Bookmarks / YT / GitHub / Discord"] --> GH["GitHub Actions: ingest.yml (Hourly Cron Mon-Fri)"]
    GH --> SC["Sandcastle + Claude Sonnet (Subscription) + ingest-prompt.md + JSON Payload"]
    SC --> W["Fold Items into wiki/ (e.g., audience/gap-*.md)"]
    W --> L["Deterministic Check: pnpm lint:wiki (Dupes & Broken Links)"]
    L --> G["git add wiki/ && git commit (NEVER git add -A)"]
    G --> P["Emit <promise>COMPLETE</promise> & guarded-push.sh"]
```

#### `personal-wiki` 仓库核心文件布局（VS Code 实拍还原）

```text
personal-wiki/
├── .github/workflows/
│   ├── ingest.yml                 # 周一至周五每小时定时摄取
│   ├── x-listening.yml            # X/Twitter 舆论监听
│   ├── linkedin-topup.yml         # 高分推文无改写搬运至 LinkedIn（3 周 +30k 粉）
│   ├── on-demand.yml              # 按需触发任务
│   ├── mutation.yml               # 变异/自检任务
│   └── factory-deploy.yml         # 工厂部署
├── .sandcastle/
│   ├── Dockerfile                 # Docker 密钥隔离沙箱
│   ├── guarded-push.sh            # 外层受控推送脚本
│   ├── ingest.ts & ingest-prompt.md
│   ├── pipeline.ts & own-reread.ts
│   └── x-listening*.{ts,md} / linkedin-topup*.{ts,md}
└── wiki/
    └── audience/
        └── gap-skill-evaluation.md  # 179 万词 / 172 份互链 Markdown
```

#### 课中 `ingest-prompt.md` 关键落盘铁律
```bash
# 1. 跑确定性 Wiki 完整性检查（查重名页、查断链）
pnpm lint:wiki   # 底层：node --experimental-strip-types src/packages/wiki-...

# 2. 只暂存 wiki/ 目录，绝不用 git add -A 防止带入脏文件或凭据
git add wiki/ && git commit -m "ingest: fold N items into the wiki"

# 3. 输出确定性完结信号
<promise>COMPLETE</promise>
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新 `main` 分支，本场多个口头经验已被正式沉淀进官方技能规范：
- **🔥 `personal-wiki` 经验已沉淀进 `skills/in-progress/ea/SKILL.md`（原 `chief-of-staff`）**：
  - 官方 `ea` 明确固化了 Karpathy LLM Wiki 的三大操作——**`Ingest`（增量更新关联页与 `index.md`）**、**`Query`（决策前先读 `index.md` 与关联页）**、**`Lint`（定期排查矛盾、孤儿页、断链与被新来源覆盖的旧结论）**；
  - 更关键的是，最新 `ea/SKILL.md` 直接把本场 `25:31–27:00` 提到的“代码 Wiki 容易发霉当圣旨”痛点写成硬规则 **`### Write history, not the present`**：每条记录必须落日期（`"On 2026-10-13, Matt decided..."`），涉代码结论必须锚定精确 Commit（`"As of mattpocock/skills@abc1234, ..."`），**严禁裸写 `"currently"` / `"now"` / `"is"`**，变更时只追加带日期的新结论并标记旧条为 superseded。
- **🔥 Q7 的“1/10 抽样审查”已落入官方 `software-factory/EXAMPLE-TASKS.md`**：
  - 最新 `skills/in-progress/software-factory/EXAMPLE-TASKS.md` 末尾的 **`Retro task`** 明确写道：*`Trigger: a PR merges, throttled to one merged PR in ten`*——正是把本场 Q7 的“每 10 个 PR 抽 1 个反哺规范”与 `/retro` 融合成了工厂标准节流模板（在 `ea/SKILL.md` 中则按每 5 次子 Agent 会话抽 1 次跑 `/retro`，优先抽出错会话）。
- **Q13 的测试膨胀治理与官方 `/tdd` 互补**：
  - `mattpocock/skills` 内置的 `/tdd` 负责源头只测公开行为接口，但尚无专门的“存量烂测试清扫战役”技能；Matt 现场推荐并自用的第三方 **`steipete/openclaw` `test-audit`** 恰好补齐了周期性测试去熵这一环。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。下表仅沉淀本场答疑新增的承重方法论词汇。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Personal LLM Wiki / Company Brain（个人 LLM 知识库 / 公司大脑）** | 基于 Karpathy `LLM Wiki` 范式的持久化互链 Markdown 知识库，由定时工厂流水线持续摄取多路非结构化流式信息并经确定性 `lint:wiki` 护航；适合受众趋势与组织记忆，忌直接镜像高速变动源码。 | 无状态一次性 RAG、拿静态 Wiki 复制高频变动源码 |
| **Just-in-Time (JIT) Docs（按需即时文档）** | 替代易腐烂静态人类说明书的现代实践：仓库仅维护高杠杆源真相（源码 + ADR + `GLOSSARY.md`），人类有疑问时由 Agent 按当前问题即时遍历生成解释。 | 手写厚重静态架构手册、强求每个 PR 同步更新长文档 |
| **Classitis（类碎裂症）** | 源自 Ousterhout《A Philosophy of Software Design》的反模式，指 Coding Agent 把连贯逻辑过度切碎为海量微小类与浅函数；治本须先核查真实缺陷率，再配确定性 Lint 与 `/retro` 校准审查者。 | 为追求“短函数”机械拆出大量浅模块 |
| **EA / Chief of Staff（执行助理模式，原 `/chief-of-staff`）** | 将执行全权派发给干净子 Agent、用带日期与 Commit 戳的互链 Wiki 持久记忆并免去人工管理主上下文的实验性长会话技能（官方仓已更名为 `/ea`）。 | 在单主会话内直接干重活撑爆上下文、写无时间戳“当前真相” |
| **De-risking PRs（PR 降险 / 单向门转双向门）** | AI 时代工程师的核心高杠杆技能：通过拆分迁移、加开关或隔离边界，把不可逆、高爆炸半径的单向门 PR 转化为低成本可回滚的双向门，再配合 1/10 抽样审查持续反哺规范。 | 全量卡死人工逐行细审、彻底放弃抽样盲目 YOLO 合并 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **人类对齐不在 Spec，而在 Grilling（事前）与 Review（事后）**：Spec 是写给执行 Agent 看的施工图；多人团队对抗 PR 过载的最高杠杆，是把 Grilling 搬进 Slack 做异步集体对齐，并在事后靠结构化 PR Body + 单向门降险 + 1/10 抽样审查守住质量。
2. **区分“流动趋势记忆”与“高速演进源码”**：Karpathy 式 LLM Wiki（定时摄取 + `lint:wiki` + 严禁 `git add -A`）极适合做个人受众情报库或“公司大脑”，但**绝不要给频繁改动的业务代码维护静态人类 Wiki**——源码 + ADR + Glossary + **Just-in-Time Docs** 才是零腐烂正解。
3. **不要训练 AFK Agent 动不动向你请示**：远程自主循环必须端到端运行完毕，安全靠**确定性沙箱、外层受控 Push 脚本与密钥隔离（如 Docker / Varlock）**，而不是靠聊天窗口里的“请批准”。
4. **AI 没有消灭成长路径，而是快进了“战术 → 战略”的进程**：新手不必焦虑自己手敲代码少，关键是尽早接手**有真实用户的生产系统**，在真实反馈与事故复盘中练出架构远见。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **绿地新项目初始化清单（写第一行业务代码前）**：
  - 确定技术栈后立刻让 Agent 拉满最严格类型配置、严苛 Lint（TS 后端优先评估 **Effect 4.0**）、`dependency-cruiser` 模块边界与 `<= 3s` `pre-commit` 检查。
- [ ] **需求中途变更止损 SOP（`Spec = 目的地，Tickets = 路线`）**：
  - 保留已写好且可用的代码 → **删光全部剩余 Tickets** → 重新 `/grill-with-docs` 更新 Spec → 基于当前仓库状态重新跑 `/to-tickets`。
- [ ] **搭建你的个人 / 团队 LLM Wiki 最小闭环**：
  - 用私有 GitHub 仓存 `wiki/` + 定时 Actions（Sonnet 订阅/廉价模型）+ 确定性 `pnpm lint:wiki`（检重名与断链）+ 仅 `git add wiki/` 提交；参考最新 `ea/SKILL.md` 为每条事实强制打上**日期（及代码 Commit SHA）**。
- [ ] **把 `test-audit` 接入周级维护循环**：借鉴 `steipete/openclaw` 的 `test-audit` 思路，每周定时清理 AI 堆积的重复与紧耦合实现的烂测试，并抽检 10% 已合入 PR 跑 `/retro` 反哺 `CODING_STANDARDS.md`。
- [ ] **Just-in-Time Docs 即时问答 Prompt（替代翻找过期 Wiki）**：
  ```text
  Explain how <subsystem/feature> works today for an engineer onboarding to this area.
  Traverse the actual source code, docs/adr/, and GLOSSARY.md.
  Cite exact file paths, entry points, invariants, and any known gotchas—do not rely on or edit static README prose.
  ```

---

## 🔍 批判性思考 & 时效性提醒

- **关于用个人 Claude 订阅跑 GitHub Actions 无人值守任务（`22:00–23:00`）**：
  Matt 提到 `personal-wiki` 的定时 `ingest.yml` 走的是 Claude 订阅制（`CLAUDE_CODE_OAUTH_TOKEN`）以省下原始 API 账单。**务必注意服务条款与风控时效性**：Anthropic/OpenAI 对个人订阅 OAuth Token 用于无人值守 CI/CD 自动化跑批的限额与 ToS 政策持续收紧；企业生产环境搭建“公司大脑”或高频软件工厂，应优先使用**官方 API Key / 企业 Bedrock / Vertex 账号**（配合 Sonnet 等高性价比模型控制账单），避免账号风控中断流水线。
- **关于口播 `"Opus 5.5"` 与模型版本演进（Q16）**：
  视频中提问者与 Matt 口播提及 `"Opus 5.5"`（属直播口误或当时语境代指最新主力 Opus 模型）。请忽略具体版本号数字，吸收其**不变的工程方法论**：主力高复杂编码用前沿旗舰模型（中档推理平衡速度与质量），高频确定性清晰的流水线（如每小时 Wiki 摄取、常规分类）下探至高性价比小一档模型，且一律用 **A/B Testing + LLM Judge** 拿本仓数据拍板。
- **关于“尽量不写静态人类文档”的适用边界（Q18）**：
  JIT Docs 对**内部应用代码库**极其奏效（开发者人人手头有 Coding Agent），但对**对外开源 SDK、公开 API 开发者门户、跨公司合规审计文档**依然必须维护权威静态文档；此时可采用 Matt 提到的折中方案——把静态对外文档的漂移检查与更新纳入定时自动工厂任务（如每 10 次提交核验一次）。
- **关于 `Varlock` 与密钥防注入纵深（Q6）**：
  给 `.env` 套一层防 AI 读取包装器（如 `varlock.dev`）能挡住大部分本地误读，但无法单独防范拥有 Shell 执行权限的 Agent 通过运行子进程间接打印环境变量。高敏感环境仍须落实课程 [075](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) 与 [084](./084-explore-before-you-commit-solution-自动探索阶段实战解答.md) 的**无凭据沙箱（Tokenless Execution）+ 出站网络白名单 + 步级凭据隔离**。

---

## 🔗 延伸参考

- [Andrej Karpathy — `LLM Wiki` Gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [mattpocock/skills — `skills/in-progress/ea/SKILL.md`（LLM Wiki `Ingest/Query/Lint` 与 `Write history, not the present` 规范）](https://github.com/mattpocock/skills/blob/main/skills/in-progress/ea/SKILL.md)
- [mattpocock/skills — `skills/in-progress/software-factory/EXAMPLE-TASKS.md`（含 1/10 PR 节流 Retro 任务）](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/EXAMPLE-TASKS.md)
- 课中提及外部工具与站点：[AI Coding Dictionary (`aicodingdictionary.com`)](https://www.aicodingdictionary.com/) · [Varlock (`varlock.dev`)](https://varlock.dev/) · [Effect 4.0 (`effect.website`)](https://effect.website/) · Peter Steinberger (`steipete`) `openclaw` `test-audit` Skill
- 关联答疑：[OH-P05 - Day 1, Afternoon: Office Hours（第 1 天下午答疑实录）](./OH-P05-day1-afternoon-office-hours-第1天下午答疑实录.md)
- 上一场答疑：[OH-P06 - Day 2, Morning: Office Hours（第 2 天上午答疑实录）](./OH-P06-day2-morning-office-hours-第2天上午答疑实录.md)
- 下一场答疑：[OH-P08 - Day 3, Morning: Office Hours（第 3 天上午答疑实录）](./OH-P08-day3-morning-office-hours-第3天上午答疑实录.md)
