# 088 - Choosing Your Infrastructure（工厂基础设施选型练习）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `088 Choosing Your Infrastructure.mp4` |
| **视频时长** | `02:48` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/software-factory`、`/grill-me`、`npm run cherry-pick add-software-factory-skill` |
| **前置 / 关联课次** | 上一课：[087 What Infrastructure Do I Need](./087-what-infrastructure-do-i-need-软件工厂基础设施五要素.md) ｜ 下一课：[089 Choosing Your Infrastructure Solution](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md) |
| **一句话结论（TL;DR）** | 2 分 48 秒练习布置与新技能开箱短片：安装课程新增的 `/software-factory` 技能（含 4 份刻意标明“可能过时、须实时联网复查”的选型参考文档），并用 `/grill-me` 附带 **`Ask one question at a time.`** 逐项拍板 5 大基础设施槽位——**暂不真正采购部署，但必须按真实生产价格与流量口径做高保真选型**；完整选型实战全在 `089`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节典型的 **Problem / 练习布置短片（`02:48`）**，没有任何实际选型问答或技术推演——真正的 `/grill-me` 深度拉扯、实时查价与架构取舍全部在下一课 [089](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md)。
- 对高频使用 Coding Agent 的工程师，本课值得吸收的 3 个关键设计点都已完整浓缩在本文中：
  1. **`software-factory` 技能的“刻意声明过时（Staleness Disclaimer）”设计模式**：用静态分类图帮 Agent 快速定锚方向，再强制要求它去外部实时调研最新价格、限额与 Beta 状态；
  2. **开放式发散 Grilling 的控场技巧**：在架构分支极多的对话里显式追加 **`Ask one question at a time.`**，防止 Agent 一次甩出 8 个耦合大题导致决策过载；
  3. **“先定基础设施，再画任务流”的顺序逻辑**：只有先锁定具体产品，后续画工厂任务白板才不会流于空中楼阁。
- 看完本文档即可 100% 跳过原片，直接阅读或观看 [089](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:55` | 练习目标与范围边界（选型落地但不必马上运维部署） | 可跳过：纯任务背景与 `087` 五槽位图复述 |
| `00:55–01:55` | Cherry-pick 安装 `software-factory` 技能并翻阅 4 份参考文档 | 可跳过：下文已完整还原文件清单、时效声明原文与 5 类 Runner 分类表 |
| `01:55–02:48` | 展示 `/grill-me` 起手 Prompt 与高保真评估要求 | 可跳过：Prompt 原文与 3 条评估纪律已完整收录于下文 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走与直接看原片等价的全部核心信息量。

- **背景与要解决的问题**：在 `087` 拆清软件工厂的 5 个基础设施槽位后，下一步（`090` 起）要设计各种具体的工厂任务流。如果不先敲定这 5 个槽位用什么产品，后面画的流程图就全是悬浮的抽象方框；因此本练习要求先用 `/grill-me` + `/software-factory` 把自家团队的基础设施栈定下来。
- **核心观点与判断法则**：
  1. **只选型、不急着动手部署（Scope Boundary）**：本练习**不需要**立刻花钱开账号或搭建服务器，只需在合理约束下敲定“准备先试跑的 5 个槽位选型方案”，为后续任务设计提供具体落脚点。
  2. **“静态分类定锚 + 强制实时调研”的 Skill 文档写法**：新引入的 `.agents/skills/software-factory/` 包含 `SKILL.md`、`EXAMPLE-TASKS.md` 与 4 份分槽位调研手册（`GIT-HOSTS.md`、`TICKET-TRACKERS.md`、`RUNNERS.md`、`OBSERVABILITY-PLATFORMS.md`）。每份手册顶部都刻意印着防过期声明（*`Surveyed 2026-10, and not guaranteed to be up to date...`*）——**只用来给 Agent 建立分类坐标，绝不直接信里面的价格数字，逼着 Agent 自己上网核对最新定价与限额**。
  3. **多分支开放架构讨论，强制单问模式**：当 `/grill-me` 面对“从零选整套云基础设施”这种树状分支极广的问题时，显式加上 **`Ask one question at a time.`**，让每一轮只锁死一个关键分支，避免一次性面对 8 个互相依赖的宏大问题。
  4. **锁死已知槽位 + 生产级真实口径**：先向 Agent 报出团队已固定的 **Ticket Tracker** 与 **Git Host**，再逐个攻克 **Runner**、**Orchestrator** 和 **Observability Platform**；评估时必须代入**真实团队的预计日均运行量、真实公开定价与安全/权限约束**，拒绝空泛纸面拍脑袋。
- **练习执行路径**：`npm run cherry-pick add-software-factory-skill` 拉入技能（`7 files, +519 lines`）→ 在 Claude Code 中执行 `/grill-me` 选型 Prompt → 锁定 Ticket Tracker & Git Host → 按真实用量与价格逐一敲定 Runner / Orchestrator / Observability。
- **最容易漏掉的隐形细节**：
  - `software-factory/SKILL.md` 设置了 **`disable-model-invocation: true`**——这意味着你在 Prompt 里只随口提到 `software-factory` 时，Claude 很可能**不会自动加载该 Skill 的受控词汇**（下一课 `089` 开场第 54 秒 Matt 就当场踩了这个坑，被迫补发 `/software-factory use the language here`！）。
  - `RUNNERS.md` 底部埋了一句极具实用价值的架构提示：**"Runner choice is per run"**——例如用廉价 CI Runner 跑 `review`，用 MicroVM 跑 `implement`，无需全工厂一刀切。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么要先选基础设施，再设计任务？（`00:00–00:55`）

Matt 再次调出 `087` 的五槽位图（`Ticket Tracker`、`Git Host`、`Runner [P1]`、`Orchestrator [P1]`、`Observability Platform [P2]`），解释了课程刻意安排“先定设施、后画任务”的工程原因：
- 后续章节会带大家头脑风暴并白板设计各种自主工厂任务（如定时架构巡检、自动修 Bug 等），而**不同基础设施会直接改变任务流的画法**（例如：Linear Agent App 用“委派 / `@`提及”触发并 10 秒内回发 `thought`，GitHub Issues 用标签触发；支持 `waitForEvent` 的耐用编排器与纯定时 Cron 的超时兜底方式截然不同）。
- **明确边界**：本次练习的目标是产出**有理有据的选型结论**，而非要求你在课堂上立刻把所有 SaaS 账号配齐并上线（当然，想顺手落地也没问题）。

### 2. 开箱 `software-factory` 技能包（`00:55–01:55`）

通过课程仓库封装的脚本一键拉取新技能：

```bash
npm run cherry-pick add-software-factory-skill
```

该命令从 `https://github.com/ai-hero-dev/cohort-005-project` 抓取提交 `44a4ef0 Add the software-factory skill` 并应用到当前分支（`5d26bde`，共 `7 files changed, 519 insertions(+)`）：

| 文件路径 | 职责与核心内容 |
| :--- | :--- |
| `.agents/skills/software-factory/SKILL.md` | 工厂设计受控词汇表（`Task` / `Trigger` / `Run` / `Runner` 及服务槽位）与设计法则（`disable-model-invocation: true`） |
| `.agents/skills/software-factory/GIT-HOSTS.md` | 代码托管平台分类指南（首类即 All-in-one 平台如 GitHub/GitLab，打包 4 个槽位共用一套事件流、权限与账单） |
| `.agents/skills/software-factory/TICKET-TRACKERS.md` | 工单系统分类指南（如 Git-host tracker 以 **Labels** 为可靠路由、外部非研发需经 API 反馈按钮提单等） |
| `.agents/skills/software-factory/RUNNERS.md` | 明确 Runner 的 **Disposable** 原则，并用「谁拥有 Agent Loop × 谁拥有机器 × 顺带填补哪些槽位」划分 5 类 Runner |
| `.agents/skills/software-factory/OBSERVABILITY-PLATFORMS.md` | 可观测平台分类与遥测接线方式指南 |
| `.agents/skills/software-factory/EXAMPLE-TASKS.md` | 按业务痛点分组的经典工厂任务目录（供后续设计任务时查阅） |
| `.agents/skills/software-factory/agents/openai.yaml` | 适配 Codex / OpenAI 生态的技能元数据声明 |

#### `RUNNERS.md` 展示的 5 类 Runner 分类框架（`01:50`）

| Runner 类别 | Agent Loop 归属 | 算力机器归属 | 顺带填补的其他槽位 | 典型起点 |
| :--- | :--- | :--- | :--- | :--- |
| **1. CI runner** | 你自己（在 CI Job 内） | CI 厂商或你自己 | Orchestrator、Observability | GitHub Actions、Claude Code GitHub Action、GitLab hosted runners、ARC |
| **2. MicroVM API** | 你自己（在编排器或 Runner 内） | 沙箱厂商 | 无 | E2B、Daytona、Modal Sandboxes、Vercel Sandbox |
| **3. Bundled agent platform** | 厂商 | 厂商 | 部分 Orchestrator、Observability | Claude Code cloud、Claude Managed Agents、Codex cloud、Copilot coding agent |
| **4. Bring-your-own worker** | 厂商 | 你自己 | 部分 Orchestrator、Observability | Claude Code self-hosted environments、Cursor self-hosted pool |
| **5. Own VPS or containers** | 你自己 | 你自己 | 无 | Fly Machines、Hetzner Cloud + Docker、Kubernetes Jobs |

#### 极值得抄作业的 Skill 设计技巧：显式保质期声明（`01:23–01:53`）
Matt 专门停下来指出 `GIT-HOSTS.md`、`TICKET-TRACKERS.md` 与 `RUNNERS.md` 顶部那行一模一样的引用块：
> `Surveyed 2026-10, and not guaranteed to be up to date. Use it to get oriented, then research the current options yourself: products, prices, limits and betas change fast.`

**为什么这行字非常聪明？**
- 写进 Skill 里的参考知识天然会过时，尤其是 AI 基础设施的价格、限额和 Beta 状态。如果不加这句警示，Coding Agent 往往会盲信本地文档里的旧数字而不去联网查证；加上这句后，本地 Markdown 负责提供**长半衰期的分类学（Taxonomy）与评估问题清单**，实时工具负责补齐**短半衰期的最新价格与限额**——两全其美。

### 3. `/grill-me` 选型起手式与三大实操纪律（`01:55–02:48`）

Matt 在 Claude Code（`v2.1.310`，`Opus 5.5 · Claude Max`，`auto mode on`）中敲出了本次练习的起手 Prompt，并给出三条高保真实操要求：
1. **显式限流：`Ask one question at a time.`**
   - 面对高发散度的架构选型，如果放任模型一次问一轮 6–8 个问题，第 1 题（如选哪个 Orchestrator）的选择会直接让第 3–6 题的前提失效。单问模式能让树状决策逐层剪枝、清晰收敛（待主干锁定后，如 `089` 后半段所示，可以再切回 `"Ask in rounds again"` 加速收尾）。
2. **先交代固定槽位，聚焦未知槽位**
   - 直接告诉 Agent 你们团队已经锁死的 Ticket Tracker 和 Git Host，集中火力攻克 Runner、Orchestrator 与 Observability。
3. **坚持生产级高保真评估（`02:31–02:44`）**
   - 别把这当成走过场的纸面填空题：追问真实定价、免费额度、并发上限、自己团队预计的日均 Run 次数与真实运维边界——越逼近“明天真要掏信用卡上线”的认真程度，`/grill-me` 挖出的架构死角越值钱。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实起手 Prompt（`02:12` 完整还原）

```text
/grill-me about creating a new /software-factory. I want to move off this GitHub Actions-based setup into new infrastructure. Let's not worry about any new tasks yet, let's just think about the services. Ask one question at a time.
```

> **踩坑预警（衔接 `089`）**：注意 Matt 这里虽然在句子里写了 `/software-factory`，但在 Claude Code 里把第二个斜杠命令夹在自然语言中间，**并不会触发 `disable-model-invocation: true` 的 Skill 加载**。如果你想一开始就让 Agent 严格遵守 `software-factory` 的术语表与调研清单，务必显式提醒它读取 `.agents/skills/software-factory/SKILL.md`，或在首轮立即单独触发 `/software-factory`。

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库最新的 `skills/in-progress/software-factory/` 目录：
- **发布位置与安装方式**：`software-factory` 目前位于 `skills/in-progress/`（Beta 试验区，未默认打包进稳定版插件），可通过以下命令单独安装到自己的任何项目：
  ```bash
  npx skills@latest add mattpocock/skills --skill=software-factory
  ```
- **文件结构高度一致**：官方仓库同样包含 `SKILL.md`、`EXAMPLE-TASKS.md`、`GIT-HOSTS.md`、`TICKET-TRACKERS.md`、`RUNNERS.md`、`OBSERVABILITY-PLATFORMS.md` 共 6 份核心 Markdown（课程 cherry-pick 仅多了一个面向 Codex 的 `agents/openai.yaml`）。
- **官方 `SKILL.md` 隐藏的“终结验收标准”**（视频未展开）：最新 `SKILL.md` 末尾定义了设计完成的硬标准——**每个服务槽位必须明确写出具体产品名（唯独 Observability 允许明确写下 `deliberate none`），且每个 Task 与 Ticket Source 都必须答完 5+1 个灵魂拷问**，绝不留含糊占位符。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Task（工厂任务）** | 软件工厂执行的一类工作，定义一次、运行多次（如 `review`、`explore`、`implement`、`ratchet`），作用对象可以是单张工单、PR 或整个代码库。 | `job`, `workflow`, `action`（这些是 CI 编排载体，不是 Task 本身） |
| **Trigger（触发器）** | 启动一次 **Run** 的事件源：工单系统或代码托管的状态变更、编排器时钟（Cron）或另一次 Run 的完成事件。 | — |
| **Run（单次运行）** | 某项 **Task** 在某个 **Runner** 上从触发到结束的一次完整黑盒执行；**Run 永不原地干等人类**，而是结束释放资源，等人类后续操作工单/PR 再触发下一次 Run。 | `session`（本地交互会话词） |
| **Per-Run Runner Choice（按任务选算力）** | `RUNNERS.md` 倡导的混用策略：无需全工厂绑定同一种 Runner，可根据任务特征为轻量 `review` 选廉价 CI Runner、为重型 `implement` 选独立 MicroVM。 | 全工厂强行一刀切同规格算力 |
| **Staleness Disclaimer（文档时效声明）** | 放在 Skill 参考文档顶部的显式警示，要求 Agent 只借用本地稳定分类框架，而对易变的价格、配额与 Beta 状态强制联网查验一手来源。 | 把易变价格写死在 Prompt 里当作永真事实 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **给易变领域的 Skill 注入“反陈旧免疫”**：在任何涉及云服务选型、SDK 版本或价格限额的 Skill 参考文档开头，显式注明“调研日期 + 不保鲜 + 先借分类定锚再联网查一手价目表”，能大幅降低 Agent 拿过期训练记忆一本正经胡说的概率。
2. **用单问模式驾驭高分叉架构树**：探索性选型用 `Ask one question at a time.` 逐级收口，等核心骨架拍板后（只剩零碎配置时）再切回批量提问，兼顾决策深度与交互效率。
3. **先分清楚“人定什么、Agent 查什么”**：人类负责给定组织约束（现有工具、合规边界、预算敏感度、是否愿意运维自建服务），Agent 负责基于分类框架做实时价格/限额/架构隐患调研与方案对比。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 安装 `software-factory` 技能：`npx skills@latest add mattpocock/skills --skill=software-factory`（或课程项目内运行 `npm run cherry-pick add-software-factory-skill`）。
- [ ] 列出自己团队的固定约束（现用 Ticket Tracker、现用 Git Host、源码是否必须留在私有内网、预估每天跑多少次 Run、是否已有现成 APM）。
- [ ] 在干净会话（`/clear`）中使用下方改良版 Prompt 启动基础设施选型 Grilling（修复了原视频中未能第一时间加载 `software-factory` 词汇的小坑）：

```text
请先读取 .agents/skills/software-factory/SKILL.md 并严格使用其中的规范术语（Task / Trigger / Run / Runner / 6 个服务槽位），然后用 /grill-me 帮我为团队设计新的软件工厂基础设施。

我们的固定约束：
- Ticket Tracker：<如 Linear / Jira / GitHub Issues>
- Git Host：<如 GitHub / GitLab / 自建 Forgejo>
- 预计频次与合规：<如 每天 5–15 次 Run；私有仓库；代码能否出内网>

先不讨论新增工厂任务，只聚焦服务槽位选型。请按真实最新公开定价与限额联网核查，并遵循：Ask one question at a time.
```

---

## 🔍 批判性思考 & 时效性提醒

- **关于“只选型不部署”的隐蔽陷阱（回扣 `026` Wrong Fidelity）**：
  - 本课刻意把练习边界画在“只做纸面选型、先不部署”，这在教学节奏上是合理的，但在真实企业落地上要警惕 Matt 在 [026](./026-grilling-ticket-2-solution-拷问决策工单2实战解答.md) 自己强调过的 **Wrong Fidelity（错位保真度）**——许多厂商的定价页面并不写清 Max Run Length、并发上限或冷启动真实耗时（下节课 `089` 中 Daytona 的定价页就缺了关键限制，需要翻深层文档甚至实测）。因此，本课产出的选型 Spec 应视为**待微型原型验证的候选方案**，在正式采购年付套餐前，务必拿最简单的一个 `review` 任务跑通端到端真机冒烟测试。
- **单问模式 vs. 批量模式的切换时机**：
  - 全程强制 `Ask one question at a time.` 在 15–20 个问题的长选型里会拉长轮次；最佳实践正是 Matt 在 `089` 展示的动态节奏：**前 6–9 个决定架构分叉的 `P1` 大题用单问模式逐一深挖，后 8–10 个独立配置细节（密钥存放、仓库目录、灰度顺序）切回 `"Ask in rounds again"` 打包拍板**。
- **工具生态时效性**：
  - `software-factory` 目前仍处于 `mattpocock/skills` 的 `in-progress` 分区，文档中的调研基线标注为 `2026-10`。其中关于 GitHub 自托管 Runner 收费计划、Claude Managed Agents / Self-hosted environments 的 Beta 状态以及各家 MicroVM 的免费额度均会随时间快速变动，切忌照抄历史截图数字。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/in-progress/software-factory/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/in-progress/software-factory/SKILL.md)
- [mattpocock/skills — `skills/in-progress/README.md`（Beta 技能安装说明）](https://github.com/mattpocock/skills/blob/main/skills/in-progress/README.md)
- 上一课：[087 - What Infrastructure Do I Need（软件工厂基础设施五要素）](./087-what-infrastructure-do-i-need-软件工厂基础设施五要素.md)
- 下一课：[089 - Choosing Your Infrastructure Solution（工厂基础设施选型实战解答）](./089-choosing-your-infrastructure-solution-工厂基础设施选型实战解答.md)
