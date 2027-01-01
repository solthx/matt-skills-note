# OH-P06 - Day 2, Morning: Office Hours（第 2 天上午答疑实录）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers*（Cohort 005 Live Office Hours） |
| **原视频文件** | `P06 Day 2, Morning _ Office Hours.mp4` |
| **视频时长** | `49:30` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/writing-for-agents`、`/grill-me`、`/wait-what`、`/wayfinder`、`/chief-of-staff`（官方仓已更名为 `/ea`）、`/code-review`、`/retro` |
| **前置 / 关联课次** | 上一场：[OH-P05 Day 1 Afternoon Office Hours](./OH-P05-day1-afternoon-office-hours-第1天下午答疑实录.md) ｜ 下一场：[OH-P07 Day 2 Afternoon Office Hours](./OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md) ｜ 关联主课：[018](./018-qa-domain-language-领域语言答疑.md) · [036](./036-the-three-kinds-of-review-三种代码评审层级.md) · [040](./040-the-code-review-skill-双轴代码审查技能.md) · [046](./046-rescuing-a-legacy-codebase-拯救遗留代码库.md) · [094](./094-the-ratchet-solution-棘轮机制实战解答.md) |
| **一句话结论（TL;DR）** | Cohort 005 第 2 天上午高密度直播：14 组社区票选深度问答 + 17 分钟 Adam Tornhill（CodeScene）*"Code for Machines"* 精剪同看，打通三条硬核主线——**代码健康度（`9.5–10.0` AI 红线）同时决定缺陷率与 40–45% Token 浪费**、**全自主黑灯工厂（Dark Factory）因“有状态代码库投毒”必然失效**、以及 **Home Repo + 引导词（Leading Words）+ A/B Judge 评测**的团队级落地方法。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 全片近 50 分钟包含开头音频调试与班务说明（`00:00–03:49`）、14 组口播 Q&A，以及中段 17 分钟的外部演讲同看。**完整看完全程的时间投入产出比偏低**——下方「无损精华总结」与「核心脉络拆解」已经完整收录全部 14 问、每一个数据图表结论与现场白板/编辑器示例。
- 但以下 **3 个定向片段**自带极强的直观演示或“说服老板级”口播张力，建议按时间戳跳看（总计约 20 分钟，或直接单看演讲原片）：
  1. **`18:18–35:15`（Adam Tornhill *"Code for Machines"* 同看与 Matt 点评）**：CodeHealth 与 AI 破坏率、*Street Fighter III: 3rd Strike* 重构剧本、以及各语言 Token 浪费柱状图极具说服力（若只想直奔干货，也可直接找 Adam Tornhill GOTO Copenhagen 原演讲视频，Matt 于 `27:57` 在聊天区分享了链接）。
  2. **`08:13–11:31`（写好 Skill 的引导词压缩实演）**：Matt 现场翻看 `writing-for-agents`、`/grill-me` 与 `/wait-what`，演示寥寥数词如何锚定整片模型行为空间。
  3. **`35:18–37:28`（为什么还需要人类开发者）**：2 分钟浓缩“有状态代码库投毒导致黑灯工厂失效”的结构性论点，非常适合拿去回应管理层“AI 能不能全替代程序员”的拷问。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–03:49` | 麦克风调音、Cohort 005 班务与投票板（`127.0.0.1:4747`）说明 | **直接跳过**：无技术干货 |
| `03:50–08:12` | Q1（200 仓库文档防腐 / Home Repo）+ Q2（`/wayfinder` vs `/chief-of-staff`） | 看笔记即可 100% 吸收；最新 `/ea` 演进见下方源码对照 |
| `08:13–11:31` | **Q3：如何编写与迭代高质量 Skill（引导词 Leading Words 实演）** | **推荐跳看**：现场拆 `writing-for-agents`、`/grill-me` 与 `/wait-what` |
| `11:32–18:17` | Q4（设计模式与防 `if/else`）+ Q5（安全/可观测入 Grilling & Review 3 轴）+ Q6（A/B Judge 省 Token） | 看笔记即可；`CLAUDE.md` 修改与 Excalidraw 架构图已在文中完整还原 |
| `18:18–35:15` | **同看 Adam Tornhill（CodeScene）*"Code for Machines"* + Matt 实时点评** | **核心高能段**：AI 代码质量红线（`9.5–10.0`）、30 万行 C 街霸重构案例、省 `40–45%` Token 实证 |
| `35:18–37:28` | **Q7：Agentic Coding 时代为什么还需要开发者？（黑灯工厂结构性失效论）** | **强烈推荐跳看**（仅 2 分钟）：高密度反驳“AI 替代论”的硬核逻辑 |
| `37:30–48:35` | Q8–Q14（IaC/Remotion、JEV 分类器、黑盒读代码、拯救 Vibe Code、DORA 度量、Home Repo + S3 存会话、Bend 形式化验证） | 纯问答与快速网页浏览，看下方分组精华表即可完全替代 |
| `48:35–49:30` | Week 2 预告与 Pi 维护者 Mario/Armin 直播预告 | **直接跳过** |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看 50 分钟直播的读者——花 90 秒速览下方 **4 大主题分组速查表** + **演讲实证卡片**，即可 100% 拿走整场答疑与同看的全部决策干货。

### 主题一：多仓库、团队级共享与 Prompt/Skill 工程（Q1 · Q2 · Q3 · Q13）

| 题号 & 票数 | 核心问题 | Matt 的结论与关键避坑 |
| :--- | :--- | :--- |
| **Q1** (`03:50`) `Etienne` · 31 票 | **200 个微服务仓库如何防止 `README`/`ADR`/`GLOSSARY` 腐烂？** | ① 先问文档是否真有必要，能删先删、能合先合（200 个仓库不需要 200 份术语表）；② 采用 **Home Repo 模式**（`acme/home` 统一托管共享术语表、Skills、工具链去协调各业务仓）；③ 用**每周定时清理任务**扫描被推翻的 ADR 并开 PR 修剪——**避坑**：做业务功能的 Implementer 天然会把文档越写越胖，清理必须交给独立周期任务。 |
| **Q2** (`05:52`) `bekudno` · 28 票 | **跨会话大任务用 `/wayfinder` 还是 `/chief-of-staff`？** | `/wayfinder` 久经考验，擅长穿越复杂战争迷雾（“像开了外挂”）；`/chief-of-staff`（单条永不 `/clear` 持续压缩会话 + 本地 Wiki + 派发子 Agent）是 Matt 近两周为省去高频建会话而做的实验，但**目前属“部分失败的实验”**——原本期望它具备战略性主动优化代码库的视角，实际仍停留在战术执行层，**不建议全职主力使用**（最新官方仓已重命名为 `/ea`）。 |
| **Q3** (`08:13`) `milkha` · 22 票 | **写出清晰高质量 Skill 并持续迭代的流程？** | 遵循 `writing-for-agents`：权衡 **Context Load vs Cognitive Load**、信息层级与渐进披露、防膨胀（Sprawl），核心胜负手是 **Leading Words（引导词）**——用预训练里自带厚语义的词（`/grill-me` 的 `design tree`/`rounds`/`frontier`/`interview the user relentlessly`；`/wait-what` 的 `ASD-STE100`）以极少 Token 锚定行为。循环：**极简引导词内核 → 只因真实翻车补规则 → 持续反压压缩**。 |
| **Q13** (`44:42`) 团队配置共享 | **团队如何共享 Agent 配置/技能/会话且避免厂商锁死？** | ① 配置与工具走 **Home Repo 模式**（天然跨 Harness，不绑死厂商）；② 团队所有 Agent 会话日志统一落盘到中央存储（如合伙人 Joel 用的 **S3 Bucket**），供人类或 `/retro` Agent 跨 Harness 长期挖掘改进。 |

### 主题二：代码质量、架构防线与安全/观测门禁（Q4 · Q5 · Q10 · Q11 · Q14）

| 题号 & 票数 | 核心问题 | Matt 的结论与关键避坑 |
| :--- | :--- | :--- |
| **Q4** (`11:32`) `engbizcoder` · 20 票 | **Agent 总无视 SOLID/策略模式乱写 `if/else`，设计模式还有用吗？** | **极其重要**（本质是代码质量）。经典模式名本身就是极佳的 **Leading Words**。靠三板斧落地：① 写入编码规范 + 自动 Review 拦截漂移；② 做好代码库抽象设计，让“沿既有模式扩展”成为阻力最小路径；③ 叠加确定性 Lint 规则兜底。 |
| **Q5** (`13:25`) `agent-purin` · 19 票 | **如何把安全威胁建模与可观测性焊进 `grill -> spec -> implement -> merge`？** | **掐住一头一尾，中间自然对齐**：① 入口端——在 `AGENTS.md`/`CLAUDE.md` 加作用域限定小节（如 `## Grilling` 指定触及安全面必问安全，避免污染无关 Prompt），或定制专属 Skill（Matt 也在考虑 `grill.md` 配置）；② 出口端——在 `/code-review` 既有 `Spec` + `Standards` 双轴外，新增**第 3 个并行子 Agent 轴：`Security`（及 Observability）**。 |
| **Q10** (`40:47`) `Tim L` · 16 票 | **以后是否把代码当“纯黑盒”，只看外部行为？** | **否**——纯黑盒状态下你根本无从判断内部代码健康度。人类无需逐行审阅，但必须守住两条线：**① 必审所有单向门（One-Way Doors）**；**② 抽样审阅双向门（Two-Way Doors）**，揪出反复出现的反模式并反向提升代码库质量。 |
| **Q11** (`41:40`) `Denys` · 15 票 | **怎么抢救高速 Vibe-coded、满是冗长边界判断的烂尾项目？** | 按课程主线五步走：定位顽疾 → 固化为 **Automated Checks + Automated Review** → 启动 **棘轮（Ratchet）**（不阻断存量、封杀新增、靠周期清理循环逐步收紧）→ 补测试提覆盖率 → 找 Seam 重构为**深模块**。 |
| **Q14** (`46:52`) `andreasjara` · 13 票 | **Week 2 会讲形式化验证（Lauren 的 Skill / Bend）吗？** | **Week 2 不涵盖**。Matt 遗憾开班前没来得及实测，现场展示 **`bend-lang.com`**（用快速证明拦截 AI 犯错，打破传统形式化验证工具太慢的痛点）；明确表示自己尚无生产经验、计划陪产假结束后深挖并出内容，同时力挺 Lauren 的探索。 |

### 主题三：Adam Tornhill *"Code for Machines"* 核心实证速览（`18:18–35:15`）

- **AI 提速反噬定律**：调研 **1,000+** 开源项目采用 AI 后，初期速度 **`+200%`**，但缺陷率飙升最高 **`+41%`**，**仅仅 2 个月后所有提速红利被暴涨的复杂度彻底抹平**（甚至比用 AI 前更慢——*“AI 在自残模式下运转”*）。
- **AI 的代码健康度门槛高于人类**：CodeHealth™（`1.0–10.0` 确定性指标，高健康度带来最高 **`10x`** 提速与 **`15x`** 缺陷风险下降）在 **`9.0` 分**（人类很舒适）时，AI 的破坏/缺陷率已飙升约 **`60%`**（`~0.30 → ~0.45`）；无状态 Agent 需要 **`9.5–10.0`**（因为人类有脑内记忆绕开烂代码，而 Agent 只会顺手模仿眼前凌乱的局部模式）。企业存量代码均分仅 **`5.15`**（垃圾场火灾），必须先做 Agentic 质量抬升。
- **30 万行 C 代码实战（*Street Fighter III: 3rd Strike*）**：花约 **`$4,000`** API Token 把代码推向 CodeHealth 10 → 后续新功能 **AI 缺陷降 `17%`**、**Token 消耗暴降 `45%`**；Agent 自动沉淀出一份含专属引导词（`Action Parameter`、`Uniform Step Table`、`Shared Index Range`）的 **Refactoring Playbook**。
- **Token 经济学铁证**：不健康代码造成 **Java `+45.1%`、C++ `+43.8%`、Python `+35.4%`** 的 Token 浪费；代码洁净度直接等同于软件工厂吞吐量。另：Agent 合并冲突大多源于上帝类与深层嵌套的 **"Bumpy Road" 代码坏味道**（如 `AsyncSSLSocket.cpp`），应按 Git 热点拆分模块。

### 主题四：软件工厂边界、经济账与开发者不可替代性（Q6 · Q7 · Q8 · Q9 · Q12）

| 题号 & 票数 | 核心问题 | Matt 的结论与关键避坑 |
| :--- | :--- | :--- |
| **Q6** (`15:52`) `motakka.` · 19 票 | **如何做 Token 经济学优化与各阶段模型选型？** | 在周期任务上跑 **A/B Testing Factory Loop**：并行起 Branch A（Opus）与 Branch B（Sonnet）→ 交由 **LLM Judge**（或人类）择优仅呈现胜出 PR，并把胜负记录落盘为项目专属 Eval 数据集。前期耗 `2x` Token，换来“哪一步换便宜模型一样稳”的铁证。 |
| **Q7** (`35:18`) `Nate M` · 17 票 | **老板问：有 Agentic Coding 为啥还要程序员？** | **全自主黑灯工厂（Dark Factory）跑不通**——核心在于代码库修改是**有状态（Stateful）**的，今天 Agent 写进库里的代码明天直接变成下一个 Agent 的 Prompt；只要缺陷率非零，一次错误变更就是自我复制的 Prompt 投毒，终将把仓库拖向熵增崩溃。人类有三大长期不可替代角色：**① 拯救代码库防熵增**；**② 构建、维护并掌舵软件工厂**；**③ 喂料工厂并打磨令人愉悦（Delightful）的产品**（AI 只满足 Spec，人类创造产品壁垒）。 |
| **Q8** (`37:30`) `Sam` · 16 票 | **软件工厂适用于基础设施层（Terraform / AWS CDK）吗？** | **完全适用**（Matt 亲用过 AWS CDK）。通用判据：**只要 Agent 能改代码、能执行、能观测运行输出**的领域都适配工厂——连 Matt 自己用 **Remotion**（React 代码生成视频）做的视频管线也适用。 |
| **Q9** (`38:34`) `pheroh` · 16 票 | **像 JEV 这样的超快分类器适合放进工厂或 Code Review 吗？** | **适合前端实时低延迟 UX**（搜索推荐过滤、自动补全、结果排序，即 `text -> Jev -> JSON` 的 System 1 分类器），**不适合 Code Review**——JEV 既不能生成判断理由文本、也不能调工具探索代码库，且后台工厂任务根本不缺亚秒级延迟。 |
| **Q12** (`42:54`) 工厂度量 | **如何衡量自己的软件工厂是否在持续变好？** | **微观别死磕**：单次 `/retro` 微调的孤立收益噪音太大很难归因（A/B Judge 适合模型/Prompt 级对比）；**宏观算总账**：对比引入 AI 前后的 **DORA 指标**（`dora.dev`）、任务吞吐速度、**缺陷率 / Bug 数量**以及确定性代码健康度指标。 |

- **最容易漏掉的隐形细节 / 金句**：
  - *"Leading words are essentially the whole game."*（引导词几乎就是写 Skill 的全部胜负手——从推特上捡来的一个冷门工业标准词 `ASD-STE100`，就能用两行 Prompt 替代几百字“请说人话”指令。）
  - 哪怕不买 CodeScene 的闭源商业指标，把 **Lint + 圈复杂度 + CRAP 分数（复杂度 × 测试覆盖率）+ 确定性检查**叠起来，照样能吃到“降缺陷 + 省 40% Token”的双重红利。

---

## 🧠 核心脉络与深度拆解

### 1. 班务同步与问答机制（`00:00–03:49`）
- Matt 在前 90 秒将自己的麦克风音量与提前剪辑好的 Adam Tornhill 演讲视频做了电平校准。
- 简短同步 Cohort 005 Week 1 进展：Matt 提到二胎预产期在 29 号（本期训练营 20 号结业），若突发状况导致临时断联，会安排替补答疑场次。
- 演示问答收集流：学员在 Discord `#cohort-005-office-hours` 频道发帖投票，实时同步到 Matt 本地运行的投票看板应用（`http://127.0.0.1:4747`），按票数高低依次作答，中段穿插 10 分钟剪辑版演讲同看。

### 2. 上半场 Q&A（Q1–Q6，`03:50–18:17`）

#### Q1：200 个微服务仓库如何防文档腐烂？（`03:50–05:51`，`Etienne`，31 票）
- **原始痛点**：手工修剪 `README`、`ADRs`、`GLOSSARY`、`CONTRIBUTING` 在单仓可行，但在 200 个分布式仓库里完全不可扩展；提问者同时在测试 CI 里的 AI Review 门禁，用于拦截违背 ADR 的合并。
- **Matt 的三层解法**：
  1. **先砍需求再自动化**：第一反应绝不是给 200 个仓库都铺满自动化脚本，而是先审视哪些文档压根不该存在，能整删的整删、能合并的合并。分布式系统里 200 个服务共享同一套业务领域语言，绝不需要 200 份各自为政的 `GLOSSARY.md`。
  2. **Home Repo 模式（中央主仓）**：把跨仓共享的文档、术语表、Skills 与编排工具集中放在一个中枢仓库（如 `acme/home`），由它统一对接并驱动 `acme/storefront`、`acme/payments-api` 等业务子仓（Matt 引用了自己刚发布的 `aihero.dev/the-home-repo-pattern` 视频与文章）。
  3. **独立周期清理任务（Scheduled Factory Cleanup）**：运行每周一次的后台软件工厂任务，专门扫描 `docs/adr/` 识别已被后续决策推翻的旧 ADR，并开出专门的修剪 PR。
- **关键避坑**：正在交付业务功能的 Implementer Agent 天生倾向于“把文档越写越胖（fatten out）”而不是瘦身，指望顺手清理文档几乎必然失败；把清理拆成独立的周期任务（自动或人工）才可靠。

#### Q2：跨会话大任务：`/wayfinder` vs `/chief-of-staff`（`05:52–08:13`，`bekudno`，28 票）
- **背景**：两者都致力于跨会话保持记忆，提问者想知道它们优劣如何、场景是否互补、未来是否会合并。
- **实测对照**：
  - **`/chief-of-staff`**（此前答疑演示过，**未收入正课**，Matt 本人深度试用了约两周）：运行在一条**永不 `/clear`、持续触发 Compaction 压缩的单会话**中，把记忆持久化到一份**本地 Wiki**，并将具体执行全权派发给子 Agent。初衷是解决日常大量小修小补任务“每次都要手动起 Grilling/Bugfix 会话、用 Wayfinder 又太重”的摩擦。
  - **`/wayfinder`**：已历经大量学员检验，在面对高度复杂、目标模糊的“战争迷雾”大项目时表现稳定（*"feels like a cheat code"*）。
- **坦诚评语**：Matt 很想未来把 Wayfinder 理念融入 Chief of Staff，但当下直言 `/chief-of-staff` 是一次 **「部分失败的实验（partially failing experiment）」**——他原本期待它能像真正的幕僚长一样主动对代码库做战略性思考与治理建议，实际跑下来它仍然只会做被动战术执行。因此**不建议把它当成日常主力工作流**。

#### Q3：编写与迭代高质量 Skill 的实操方法论（`08:13–11:31`，`milkha`，22 票）
- Matt 在 VS Code 中打开官方 `skills` 仓库里的 `writing-for-agents/SKILL.md`（关联其 AI Engineer 大会演讲），拆解写好 Agent 文档的 6 根支柱：
  - **Context Load（上下文常驻负载） vs Cognitive Load（人类认知负荷）**
  - **Information Hierarchy（信息层级）**
  - **Progressive Disclosure（渐进式披露）**
  - **防 Sprawl（膨胀稀释注意力）**
  - **何时拆分文件（When to split）**
  - **Leading Words（引导词）**——Matt 称之为 *“essentially the whole game（几乎就是全部胜负手）”*。
- **什么是 Leading Words？**：利用模型预训练语料中已经具备高密度语义的紧凑概念，以**单个或极短 Token 重复出现**（绝不写大段科普散文），用最少 Token 锚定一整片稳定行为区。
  - 现场拆解 **`/grill-me`**（`09:57–10:33`）：整份技能围绕 `design tree`（设计树）、`rounds`（轮次）、`frontier`（前置条件已定、当下可问的前沿决策集合）、`interview the user relentlessly` 几个词立起骨架。
  - 现场拆解 **`/wait-what`**（`11:02–11:19`）：从 X/Twitter 捡来的航空工业简明技术英语标准 **`ASD-STE100`**，只用一个术语就让 Agent 彻底告别晦涩黑话、输出极度清晰的解释。
- **迭代闭环**：
  1. 从极小的一撮引导词内核起步（来源：自己反复敲的提示词短语、头脑风暴、别人的 Skill、或 X/Twitter 灵感）；
  2. **只有真正在实战中撞见翻车模式时才增补规则**（绝不凭空防御性堆砌）；
  3. 每增补几轮就回过头用力**反压/压缩（crunch/compress）**，删掉无用修饰词，守住极低上下文开销。

#### Q4：Codex/Claude 老爱往文件里塞 `if/else`，设计模式还重要吗？（`11:32–13:24`，`engbizcoder`，20 票）
- **明确结论**：**极其重要**（把视野从单一 SOLID 放大到整体**代码质量**看尤其如此）。而且经典的具名设计模式（如 `Strategy`、`Singleton anti-pattern`）本身就是高杠杆 **Leading Words**，能瞬间唤醒模型预训练里沉淀的架构知识。
- **三层落地强制力**（绝不能只靠口头叮嘱）：
  1. **编码规范 + 自动审查**：将模式要求写入 `CODING_STANDARDS.md`，由 Review Agent 专门抓出 `if/else` 链条漂移；
  2. **代码库结构设计（Path of Least Resistance）**：把现有抽象设计得足够清晰，让 Agent 顺着既有模式扩展比硬塞 `if/else` 更省力；
  3. **确定性 Lint 规则**：在底层叠加静态检查规则，从工具层彻底锁死结构违规。

#### Q5：把安全威胁建模与可观测性焊入 `grill-with-docs -> to-spec -> implement`（`13:25–15:51`，`agent-purin`，19 票）
- **痛点**：安全与监控全靠 Grilling 时人工“恰好想起来”，下游既没写进 Spec 也没落进实现，更没有合并门禁；提问者问 `AGENTS.md` 是不是合适的承接层。
- **Matt 的首尾夹击解法**：
  1. **入口端（Grilling）**：Matt 坦言正在考虑为仓库引入专属 `grill.md` 配置文件；但在当下最直接的落地法（`14:18–14:52` 现场编辑 `course-video-manager/CLAUDE.md` 演示），是在 `AGENTS.md` / `CLAUDE.md` 里添加**按场景限定作用域的二级标题**（避免把安全指令无差别灌进改个按钮颜色的无关会话），或直接魔改本地 Skill：
     ```markdown
     ## Grilling
     When grilling, always consider security if we're grilling about security-sensitive surface.
     ```
  2. **出口端（Merge Gate，`15:00–15:40`）**：`/code-review` 当前并行派生 2 个独立子 Agent 轴——**`Spec`** 与 **`Standards`**。直接为团队定制增加**第 3 个并行子 Agent 轴：`Security`**（可同步覆盖 Observability）。
  - **飞轮效应**：一旦**入口（Grilling）**必问安全、**出口（Code Review）**必审安全，夹在中间的 `to-spec` 与 `implement` 会自然被首尾两端的约束拉齐到位。

#### Q6：Token 经济学与工厂各工序的模型选型（`15:52–18:14`，`motakka.`，19 票）
- Matt 在 Excalidraw 现场画出 **A/B Testing Factory Loop**（以 `Improve Codebase Architecture` 为例）：
  - 对同一个周期性工厂任务（如每周架构重构），同时拉起两个并行分支：**Branch A 跑 Opus**、**Branch B 跑 Sonnet**；
  - 将两边产出同时送入一个 **LLM Judge / 分类器**（早期也可由人类担任裁判），只把胜出者呈现到人工审查队列，并把每轮对战结果沉淀成**本仓库专属的动态 Eval 数据集**。
- **诚实权衡**：实验窗口期确实要花 **2 倍 Token**，但换回的是扎根自家真实代码的实证数据——一旦数据证明某道工序 Sonnet 与 Opus 打成平手，就能毫不心虚地降档省下数量级成本。

> *插曲（`18:15`）*：看到 `Nate M` 的 17 票问题（*"Why do we still need developers with agentic coding?"*），Matt 决定放到演讲同看之后再答——因为接下来的演讲正好为其铺垫了最硬核的实证论据。

---

### 3. 中场高能同看：Adam Tornhill（CodeScene, GOTO Copenhagen）— *"Code for Machines"*（`18:18–35:15`）

> Matt 播放了一段约 10 分钟的精剪演讲片段，并穿插实时暂停点评（于 `27:57–28:18` 在聊天区贴出原 YouTube 链接）。全段信息密度极高，核心数据与工程推论如下：

1. **AI 提速的“两月崩塌曲线”（`19:04–20:14`）**：
   - 追踪 **1,000+ 个开源项目**引入 AI 编码工具后的真实数据：初期交付速度暴涨 **`+200%`**，但同时引入了最高 **`+41%`** 的额外缺陷。
   - **仅过 2 个月，暴涨的代码复杂度就把初期提速红利全部清零**，项目整体交付速度甚至跌至引入 AI 之前。Adam 尖锐指出：*“AI 在自残模式下运转（AI operates in a self-harm mode）”*——它生成的烂代码反过来绊死了未来的自己。
2. **CodeHealth™ 与确定性质量度量（`20:14–24:32`）**：
   - CodeScene 提出的 `1.0–10.0` 确定性静态代码健康度指标（已提供 MCP Server）。实证表明健康代码库可实现最高 **`10x` 开发提速**与 **`15x` 缺陷风险下降**。
   - Matt 点评（`23:32–24:32`）：即便不用商业版 CodeScene，CodeHealth 在工程本质上等价于 **Lint 规则 + 圈复杂度（Cyclomatic Complexity）+ CRAP 分数（复杂度与测试覆盖率联动指标）** 的综合治理。
3. **反直觉核心发现：AI 对代码健康度的要求高于人类（`22:42–26:40`）**：
   - 出自论文 *Code for Machines*（*AI-Ready Code: How Code Health Determines AI Performance*）：
     - 在 **CodeHealth `9.0`**（对人类工程师来说已经相当整洁、干活很顺手）的代码上，AI 的改坏率/缺陷风险已暴增约 **`60%`**（`~0.30 → ~0.45`）。
     - Coding Agent 必须站在 **`9.5–10.0`** 的健康度区间才能稳定输出。
   - **根因**：人类拥有长期脑内记忆，能记住“这块代码虽然丑但别碰第 40 行”；而**无状态 Agent 每次开窗只看眼前代码，且极易照葫芦画瓢复制局部坏模式**。
4. **企业级遗留代码库瓶颈（`26:44–27:30`）**：
   - 真实企业存量代码库的平均 CodeHealth 仅有 **`5.15`**（妥妥的垃圾场火灾）——不先用 Agentic 方式把健康度抬上去，直接上马 AI 工厂注定事倍功半。
5. ***Street Fighter III: 3rd Strike* 30 万行 C 代码抬升与「重构剧本」（`28:05–30:40`）**：
   - 用约 **`$4,000`** 的 API Token，让 Agent 将约 30 万行 C 语言遗留源码向 CodeHealth 10 抬升。
   - 抬升完成后再做后续功能开发：**AI 诱发缺陷下降 `17%`**，且 **Token 消耗直接省下 `45%`**。
   - **极有启发的副产物**：Agent 在重构中自发沉淀了一份 **Refactoring Playbook** Markdown 文档（本质上是仓库专属、自生长的重构 Skill），里面凝练出一批项目级 **Leading Words**，例如：
     - **`Action Parameter`**（用 C 函数指针落地的策略模式）
     - **`Uniform Step Table`**（统一分步表）
     - **`Shared Index Range`**（共享索引区间）
6. **健康代码的 Token 经济学（`30:40–32:10`）**：
   - 不健康代码对不同语言造成的额外 Token 浪费实测：**Java `+45.1%`**、**C++ `+43.8%`**、**Python `+35.4%`**。
   - 换算成软件工厂视角：**提升代码健康度直接省下 `40–45%` Token 账单**，并同步拉高工厂吞吐上限。
7. **合并冲突与 Git 热点（`32:10–35:15`）**：
   - 多 Agent 并行开发频发 Merge Conflict，病根往往不是 Git 本身，而是**上帝类（God classes）**与层层深嵌套的 **"Bumpy Road" 代码坏味道**（以 `AsyncSSLSocket.cpp` 为例）迫使多路修改撞在同一个文件里；跟踪 Git 作者修改热点是切分深模块的绝佳指南。
   - **Matt 总结（`34:25–35:15`）**：不要陷入“非买某个工具不可”的误区——持续叠加密集、快速、确定性的质量检查与架构约束，就是把质量变成速度与成本优势的通用路径。

---

### 4. 下半场 Q&A（Q7–Q14，`35:18–48:35`）

#### Q7：“老板问：有了 Agentic Coding，为什么我们还需要开发者？”（`35:18–37:28`，`Nate M`，17 票）
- **提问诉求**：不想拿“人类懂代码库”或“程序员转产品/测试”这种立刻会被老板一句“AI 也能干”顶回来的弱论点，想要结构性硬核理由。
- **Matt 的三层破题**：
  1. **业界现实**：无论是 Matt 自己还是他敬重的业内一线实践者，**至今没有任何人跑通真正的“全自主黑灯工厂（Lights-off Dark Factory）”**。
  2. **结构性死穴——有状态代码库投毒（Stateful Mutation / Poisoning）**：
     - 软件工程不是单次无状态问答，而是**有状态演进**：Agent 今天生成的每一行代码、每一条规范改动，明天都会进入下一个 Agent 的上下文窗口。
     - 哪怕未来模型再聪明，只要缺陷率与错误变异率**非零**，一次糟糕的架构偏移或误导性规则就会像**自我复制的 Prompt Injection**，在无人干预的闭环里不断放大，最终把整个仓库拖进不可逆的软件熵增（恰好呼应前段演讲的“两月崩塌曲线”）。
  3. **人类工程师的 3 个不可替代工位**：
     - **拯救代码库（Save the codebase）**：守住底线、遏制熵增与自我投毒，让灯一直亮着；
     - **建设、维护并掌舵工厂（Build, maintain & steer the factory）**：设计反馈闭环、执行 `/retro`、校准确定性检查与审核红线；
     - **喂料工厂并成就产品（Feed the factory & save the app）**：Agent 擅长写出“勉强满足 Spec”的合格代码，但真正能打造出**令人愉悦（delightful）、有人味、贴合真实用户心智的伟大产品**的，依然是高品味的人类工程师——这会成为越来越稀缺的护城河。

#### Q8：基础设施即代码（Terraform / AWS CDK）能用软件工厂吗？（`37:30–38:34`，`Sam`，16 票）
- **回答**：**绝对可以**（Matt 本人实战用过 AWS CDK）。IaC 本质就是可执行、可验证的代码。
- **普适判据**：任何满足 **“Agent 能编辑代码 → 能运行它 → 能检验运行输出”** 三步闭环的领域，都天然适配软件工厂。Matt 举了一个跨界反例佐证：他自己的视频制作管线用 **Remotion**（用 React 写视频），因为视频变成了代码并可运行校验，所以视频制作也能跑进软件工厂。

#### Q9：像 JEV 这样的超快分类器适合用在工厂或 Code Review 吗？（`38:34–40:46`，`pheroh`，16 票）
- Matt 在白板画出 `text -> Jev -> JSON`，将其定位为 **“System 1” 超快分类器**。
- **适用场景**：对延迟极度敏感的实时应用 UX（如推荐搜索筛选条件、自动补全、搜索结果重排），或对一段**已经生成完毕的现成文本**做廉价分类。
- **为什么不适合 Code Review**：
  1. JEV **无法生成自由文本**——而 Code Review 必须给出结论、依据与具体修改细节；
  2. JEV **无法调用工具（Tool Calls）**去翻看仓库上下文、查调用链与校验 Spec，Code Review 必须跑在完整的 Coding Harness 里；
  3. 后台运行的软件工厂工序对延迟不敏感，完全不需要亚秒级分类器。

#### Q10：以后是不是把代码当纯黑盒，只要外部行为对且 Agent 好改就行？（`40:47–41:39`，`Tim L`，16 票）
- **反问破局**：*“如果彻底当黑盒不看代码，你怎么知道内部代码质量到底好不好？”*
- **务实平衡**：不需要人类逐行审查每一份 Diff，但必须坚持两条硬纪律：
  1. 人工必审全部 **One-Way Doors（单向门）**；
  2. 对 **Two-Way Doors（双向门）** 做**抽样审查（Sampling）**，专门抓反复出现的反模式，反向抬升代码库健康度。

#### Q11：如何重构一个高速 Vibe-coded、满是冗长边界判断的烂尾项目？（`41:40–42:53`，`Denys Medynskyi`，15 票）
- **标准抢救路线图**（直接对应课程主线模块 3–6）：
  1. 明确当前最痛的坏味道与缺陷；
  2. 将它们转化为 **Automated Checks + Automated Review**；
  3. 引入 **棘轮机制（Ratchet System）**：不对历史存量违规一刀切报红，先封杀新增违规，再靠周期清理循环把规则一步步拧紧；
  4. 补齐行为测试、拉升覆盖率；
  5. 切出清晰 **Seam（接缝）**，把混乱逻辑重构收拢为易于测试的 **Deep Modules（深模块）**。

#### Q12：如何量化追踪软件工厂是否在持续变好？（`42:54–44:41`）
- **微观陷阱**：单次 `/retro` 改了半句话或加了一条小规则，很难在充满噪音的真实研发中单独归因收益（A/B Judge 适用于模型切换或大 Prompt 改版，不适合每个微调）。
- **宏观算总账**：打开 `dora.dev/guides/dora-metrics/`（屏幕演示），建议从整体维度对比引入 AI 工厂前后的 **DORA 指标**、任务完成速度/交付吞吐、**缺陷率 / Bug 数量**，以及确定性代码健康度趋势。

#### Q13：团队如何统一共享 Agent 配置/技能/会话，并坚持“先自建学习再采购”防锁死？（`44:42–46:51`）
- **共享配置与工具**：直接采用 **Home Repo 模式**（`acme/home` 统一维护 Skills、规范、工作流并向目标仓库提 PR），天然跨 Claude Code / Codex / OpenCode 等任意 Harness，零厂商锁定。
- **共享会话与跨团队复盘**：把团队内**每一条 Agent 会话记录**统一持久化到中央存储——例如 Matt 商业合伙人 Joel 的做法是全部归档进一个 **S3 Bucket**，让后续的 `/retro` Agent 和工程师能跨工具、跨时间批量挖掘摩擦点与成功范式。

#### Q14：Week 2 会讲形式化验证（Lauren 的 `/create-formal-verification-skill` / Bend）吗？（`46:52–48:35`，`andreasjara`，13 票）
- Matt 在浏览器打开 **`bend-lang.com`**（页面标语：*"a fast language that blocks AI mistakes via proof"*，展示 `laws.bend` 经确定性编译校验）。
- **坦诚答复**：**Week 2 不会讲**。Matt 坦言自己有些懊恼没在开班前腾出时间实测形式化验证；他指出传统形式化验证工具普遍极慢，而 Bend 胜在速度快；但出于课程严谨性，自己从未在生产中用过就不会硬讲，计划陪产假归来后深入研究并发布内容，同时高度认可 Lauren 在这方面的探索。

### 5. 收尾与后续预告（`48:35–49:30`）
- 预告 Week 2 即将开启（周一无 Office Hours，下一场训练营直播在周五）。
- 推荐下周一（11 月 16 日 `04:20 UTC`）与 **Pi** 维护者 **Mario 和 Armin** 的联合直播，聚焦代码质量与自动化检查。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中真实架构图与配置片段还原

#### （1）Q6 / 工厂 A/B 裁判评测闭环（Excalidraw 现场白板还原）

```mermaid
flowchart LR
    T["Recurring Factory Job (e.g., Improve Codebase Architecture)"] --> A["Branch A (Opus)"]
    T --> B["Branch B (Sonnet)"]
    A --> J["LLM Judge / Human Classifier"]
    B --> J
    J --> W["Surface Winner PR Only"]
    J --> E["Append Result to Repo-Specific Eval Dataset"]
```

#### （2）Q5 / `CLAUDE.md` 作用域限定写法（`14:18–14:52` 现场编辑 `course-video-manager/CLAUDE.md`）

```markdown
## Grilling

When grilling, always consider security if we're grilling about security-sensitive surface.
```

> **设计意图**：把安全检查限定在 `## Grilling` 小节与 `security-sensitive surface` 条件下，既防止无关任务被安全清单污染上下文（降低 Context Load），又能配合 `/code-review` 新增第 3 个 `Security` 子 Agent 轴形成首尾呼应。

#### （3）Q3 / 极简引导词 Skill 原文实证（`/wait-what` 与 `/grill-me` → `grilling`）

```markdown
# skills/productivity/wait-what/SKILL.md（全文仅 1 段，核心引导词：ASD-STE100）
Wait, I don't understand where you've got to here. Re-pitch that: give me a little
bit of context, talk in ASD-STE100 Simplified Technical English, and use the
ubiquitous language from `GLOSSARY.md` (follow `GLOSSARY-MAP.md` to the right one
if the repo has more than one).
```

```markdown
# skills/productivity/grilling/SKILL.md（核心引导词节选）
Interview the user relentlessly until you reach a shared understanding.
Map this as a **design tree**: every decision branches into the decisions that hang off it.
Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are
already settled...
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新 `main` 分支：
- **🔥 重大演进：`chief-of-staff` 已正式更名为 `skills/in-progress/ea`（Executive Assistant）**（见 `.changeset/rename-chief-of-staff-to-ea.md`）：
  - 本场 Q2 中 Matt 把 `/chief-of-staff` 称为“部分失败的实验”；最新官方仓将它重新定位并改名为 **`/ea`**，放弃“强行让它像幕僚长一样主动做战略规划”的执念，转而务实聚焦 **Delegate（清上下文派发子 Agent）+ Remember（共享 Markdown Wiki）+ After friction（遇摩擦主动提议改善环境）** 三板斧；
  - 并在 `Procedures` 中内建了 **1/5 子 Agent 会话自动触发 `/retro`** 的闭环，同时加入了极其关键的防腐铁律 **`### Write history, not the present`**（每条记录必须带日期与 `repo@commit` 戳，绝不写“当前/目前”，直接呼应下一场 [OH-P07](./OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md) 关于代码 Wiki 易腐烂的警示）。
- **`writing-for-agents`（原 `writing-great-skills`）已固化完整体系**：
  - 除课中提到的 *Context Load vs Cognitive Load*、*Information Hierarchy*、*Progressive Disclosure*、*Sprawl*、*Leading Words* 外，最新 `skills/productivity/writing-for-agents/SKILL.md` 还细化了 **Negation 反模式**（“别想大象”反而把禁止项拉进上下文，必须正向表达目标行为）、**Completion Criteria 防过早收工（Premature Completion）**，以及逐句删废话的 **No-op Test（空操作检验）**；Skill 专属机制（frontmatter、触发方式）已按渐进披露拆入同目录 `SKILL-MECHANICS.md`。
- **`/code-review` 核心仓仍保持双轴简洁设计**：
  - 最新 `skills/engineering/code-review/SKILL.md` 依然坚持 **`Standards` + `Spec`** 双子 Agent 并行（附 12 条 Fowler 坏味道基线），并未硬编码 `Security` 为第 3 轴。符合 Q5 中 Matt 的建议：**通用核心保持克制，对安全/可观测有强诉求的团队直接在自家仓库 Fork 扩展第 3 轴，或在 `CODING_STANDARDS.md` + 确定性安全检查中补充**。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。下表仅沉淀本场答疑新增的承重方法论词汇。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Home Repo Pattern（中央主仓模式）** | 将跨多仓库共享的领域术语表、Skills、Agent 配置与编排脚本收拢在单一中央仓库（如 `acme/home`），统一驱动多个业务仓库并天然规避 Harness 厂商锁死的组织模式。 | 在 200 个仓库各自复制维护文档、绑死单一工具全局目录 |
| **Leading Words（引导词）** | 借用模型预训练中已有高密度语义的紧凑词（如 `design tree`、`frontier`、`tight`、`ASD-STE100`），以单 Token 反复锚定大范围行为空间，取代冗长散文解释。 | 长篇解释模型已知常识、自造无预训练先验的黑话 |
| **Stateful Codebase Poisoning（有状态代码库投毒）** | 全自主“黑灯工厂（Dark Factory）”必然失效的结构性机制：Agent 今日写入仓库的代码明天直接成为下游 Agent 的 Prompt，非零缺陷率会像自我复制的提示词注入般加速熵增。 | 把代码生成当成单次无状态问答 |
| **CodeHealth™ & AI Quality Bar（代码健康度与 AI 质量红线）** | CodeScene 的确定性代码质量分（`1.0–10.0`）；人类在 `9.0` 分可正常工作，但无状态 Agent 在 `9.0` 分破坏率已飙升约 `60%`，须达 `9.5–10.0` 方能稳态输出并省下 `40–45%` Token。 | 按人类记忆容忍度评判 AI 代码库健康度 |
| **A/B Testing Factory Loop（工厂 A/B 裁判评测试验）** | 对周期性工厂任务并行派发不同模型分支（如 Opus vs Sonnet），由 LLM Judge 或人类择优合入并沉淀为本仓专属 Eval 数据集，以实证驱动模型降档省成本。 | 凭感觉盲猜降档模型、盲信通用公开榜单 |
| **Refactoring Playbook（重构剧本）** | 在大规模遗留库质量抬升中由 Agent 沉淀的项目专属 Markdown 指南，用领域重构引导词（如 `Action Parameter`、`Uniform Step Table`）固化可复用重构手法。 | 每次重构都让 Agent 从零探索手法 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **代码健康度 = 缺陷防线 + Token 印钞机**：对 AI 而言，代码整洁度不是洁癖，而是硬核吞吐指标——把健康度推过 `9.5` 红线，既能避开“AI 两月提速崩塌”，还能直接砍掉 **`40–45%`** 的 Token 账单。
2. **用“有状态投毒”回答为什么需要人类**：全自动黑灯工厂不是“模型再升级一代就成了”，而是有状态系统在非零错误率下的结构性熵增难题；人类工程师的价值聚焦在**护代码库、建工厂、做有品味的产品**。
3. **写 Skill 做减法，写防线做首尾夹击**：Skill 靠 **Leading Words + 真实翻车补丁 + 反复反压**；安全/可观测等横切关注点不必塞满每个提示词，只需掐住 **`Grilling`（入口）+ `Code Review`（出口第 3 轴）** 即可牵引整条管线对齐。

### 可直接复用的操作清单 / Prompt 模板
- [ ] **给你的 `AGENTS.md` / `CLAUDE.md` 加上作用域限定的安全/观测 Grilling 钩子**（避免无差别污染日常上下文）：
  ```markdown
  ## Grilling
  When grilling about security-sensitive surfaces (auth, payments, permissions, external webhooks), always ask for a brief threat model and observability signals before finalizing decisions.
  ```
- [ ] **用 `writing-for-agents` 给现有臃肿 Skill / `AGENTS.md` 做一次引导词压缩**：
  ```text
  /writing-for-agents Audit <path/to/SKILL.md or AGENTS.md>.
  1. Flag every no-op sentence the model already obeys by default.
  2. Replace multi-sentence explanations with compact pretrained leading words.
  3. Convert negative prohibitions ("don't ...") into positive target behaviors unless it is a hard guardrail.
  4. Move branch-only reference behind a clearly worded context pointer.
  ```
- [ ] **在周期性维护任务上跑 2 周模型 A/B 试验**：为周级架构改进或棘轮任务并行跑 Opus 与 Sonnet，记录 LLM Judge 与人工采纳率，拿本仓库实证数据决定是否全量切 Sonnet。
- [ ] **多仓库团队立刻落地两件低成本基建**：建一个跨 Harness 的中央 `home` 仓库托管共享 Skills 与 `GLOSSARY.md`；把团队 Agent 会话日志统一归档进 S3（或对象存储）为 `/retro` 留存一手语料。

---

## 🔍 批判性思考 & 时效性提醒

- **关于 CodeScene / CodeHealth™ 数据的商业语境与可迁移性**：
  Adam Tornhill 是 CodeScene 创始人，演讲引用数据自然服务于其核心产品 CodeHealth™；不过他背后的核心论断（**无状态 Agent 极易复制局部坏模式、高复杂度文件同时放大缺陷率与 Token 消耗**）与本课程模块 4–5（深模块、`5,000` Token 单文件上限、`dependency-cruiser`、`oxlint`）高度同构。中小团队无需立刻采购商业 SaaS，用免费的 **圈复杂度检查 + 单文件 Token 上限 + 变异测试 + 依赖边界检查** 就能复刻 80% 以上收益。
- **关于 A/B Testing Factory Loop 的隐性成本**：
  在探索期内并行跑双分支确实耗 `2x` Token，且 **LLM Judge 本身存在偏好偏差**（例如偏爱更长、注释更多的 Diff）。实操中建议前 5–10 轮用**盲评 + 人类终审**校准 Judge 判准，且仅在每月调用高频、总账单大的周期性工厂任务上做 A/B，切忌给低频手工任务强上 A/B 过度工程化。
- **关于 S3 统一存团队会话的安全与隐私红线**：
  把全员 Agent 会话自动上传至中央 S3 Bucket 极利好跨团队 `/retro`，但本地会话日志里极容易残留意外打印的 `.env` 密钥、客户 PII 或临时凭据。落地前必须前置**脱敏管道（Secret Scrubbing）**与最小读取权限控制，否则等于在云端造了一个高价值凭证蜜罐。
- **关于 `chief-of-staff` → `ea` 与形式化验证的时效性**：
  Matt 在本场称 `chief-of-staff` 为“部分失败的实验”，但官方仓库已将其迭代重命名为 `skills/in-progress/ea` 并补齐了带 Commit 戳的 Wiki 机制；而 Bend / 形式化验证仍处于早期前沿探索阶段，日常 Web/CRUD 业务切勿盲目追新，优先把确定性类型系统（TypeScript / Effect）与行为测试闭环做扎实。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- [mattpocock/skills — `skills/productivity/grilling/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) · [`wait-what/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/wait-what/SKILL.md)
- [mattpocock/skills — `skills/in-progress/ea/SKILL.md`（原 `chief-of-staff`）](https://github.com/mattpocock/skills/blob/main/skills/in-progress/ea/SKILL.md)
- [mattpocock/skills — `skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)
- 课中提及外部资源：[The Home Repo Pattern (`aihero.dev`)](https://www.aihero.dev/the-home-repo-pattern) · [DORA Metrics Guide (`dora.dev`)](https://dora.dev/guides/dora-metrics/) · [Bend Language (`bend-lang.com`)](https://bend-lang.com/) · Adam Tornhill（CodeScene / GOTO Copenhagen）*Code for Machines*
- 上一场答疑：[OH-P05 - Day 1, Afternoon: Office Hours（第 1 天下午答疑实录）](./OH-P05-day1-afternoon-office-hours-第1天下午答疑实录.md)
- 下一场答疑：[OH-P07 - Day 2, Afternoon: Office Hours（第 2 天下午答疑实录）](./OH-P07-day2-afternoon-office-hours-第2天下午答疑实录.md)
- 后续答疑：[OH-P08 - Day 3, Morning: Office Hours（第 3 天上午答疑实录）](./OH-P08-day3-morning-office-hours-第3天上午答疑实录.md)
