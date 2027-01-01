# 027 - Task Ticket（任务型工单与 Wizard 技能）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `027 Task Ticket.mp4` |
| **视频时长** | `01:34` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/wayfinder`, `wizard`（model-invoked skill）, `npm run reset add-wizard-skill` |
| **前置 / 关联课次** | 上一课：[026 Grilling Ticket 2 Solution](./026-grilling-ticket-2-solution-拷问决策工单2实战解答.md) ｜ 下一课：[028 Task Ticket Solution](./028-task-ticket-solution-任务型工单实战解答.md) |
| **一句话结论（TL;DR）** | 一节 1 分半的练习与工具引入短片：明确 Wayfinder 中唯一“动手做事”的 `wayfinder:task` 工单边界（`#17` 注册 Knock 并配置开发密钥），安装并拆解 `wizard`（model-invoked）技能——用固定交互库 `template.sh` 把繁琐的人工控制台操作封装成一次性 Bash 向导，并点出关键硬约束：**绝不能在 Claude Code 的 `!` Bash 模式下运行交互式向导，必须另开独立终端**；完整演示见下一课 `028`，可直接跳过原片。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长仅 `01:34`，属于标准的 **Exercise Brief + 新 Skill 简介**，没有跑出脚本、没有真实交互、也没有踩坑过程。
- 片中仅完成三件事：① 指出 `#12` 地图上已推进到 `4 / 9`，下一张 Frontier 工单是 `wayfinder:task` 类型的 `#17`；② 演示用 `npm run reset add-wizard-skill` 安装 `.agents/skills/wizard/` 并扫读其 `SKILL.md` 简介；③ 布置用 `/wayfinder` 触发 `#17`，并叮嘱必须在新开的独立终端里执行生成的脚本。
- **直接跳过原视频**，读完本笔记对 `wayfinder:task` 与 `wizard` 架构的深度拆解后，重点观看下一课 [028 Task Ticket Solution](./028-task-ticket-solution-任务型工单实战解答.md)（`🔴 必看视频`）的精彩实跑与 4,095 字符截断排障实录。

### 定向跳看指南

| 时间戳 | 片段内容 | 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:13` | 展示 `#12` 地图（`4 / 9` 完成）并切到待认领的 `#17` | 地图进展与 `#17` 工单正文已在下方完整还原 |
| `00:13–01:02` | 运行 `npm run reset add-wizard-skill` 并浏览 `wizard/SKILL.md` | Skill 源码与官方最新演进已在下方完整对照 |
| `01:02–01:34` | 展示 `/wayfinder` 启动命令并提醒必须在独立终端执行向导 | 精确命令与终端踩坑红线已完整收录 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走原片 100% 核心内容外加官方源码设计精髓。

- **背景与要解决的问题**：上一课 `026` 决定先拿 Knock 试跑原型并拆出 `#21` 后，整个地图当前被一张纯人工操作工单卡住——**`#17`（*Sign up for the notification vendor and provision dev keys*，标签 `wayfinder:task`）**。手动去三方后台注册、翻找密钥、核对 `.env` 变量名极度枯燥，尤其是项目涉及 5 个外部服务时更是折磨。
- **核心观点与判断法则**：
  1. **`wayfinder:task` 的唯一合法定位**：它是 Wayfinder 四类工单中唯一“动手做（do）”而非“做决策（decide）”的类型，但存在的前提是**解除后续决策或原型的物理阻塞**（不配好 Knock 开发密钥就没法跑 `#21` 和 `#19`），绝不能借它偷渡正式功能实现。
  2. **`wizard` Skill 的核心思想——“把说明书变成可执行程序”**：由 Agent 生成交互式 Bash 脚本，自动打开对应后台 URL、精确提示点哪里复制什么、盲输入捕获密钥、幂等写入 `.env` 或 GitHub Secrets，并在每步确认、显示剩余阶段数，让人工配置“尽可能无脑省心（as easy and as brainless as possible）”。
  3. **架构解耦——“UX 写死在模板库，Agent 只写 Stages”**：所有交互体验（进度条、清屏、跨平台含 WSL 打开 URL、隐藏输入、`.env` upsert、`gh secret` 写入、收尾汇总）均由固定模板 `template.sh` 预先解决且严禁 Agent 手改；Agent 只负责梳理范围（Scoping）和按依赖顺序编写每个 `stage`。
  4. **Model-Invoked 触发机制与负面约束**：`wizard` 不是必须手敲 `/wizard` 的用户触发型技能，而是靠 `description` 让模型自主判断何时唤起，并显式写入 **`Don't invoke this for steps the agent can perform itself.`** 防止 Agent 把自己能干的活也甩给人类点。
  5. **最关键的终端运行红线**：当 Agent 生成向导脚本后，**绝对不要在 Claude Code 内置的 `!` Bash 模式下执行**（Agent 宿主不支持交互式键盘输入），必须**新开一个独立终端窗口**运行。
- **本课练习任务**：执行 `npm run reset add-wizard-skill` 安装技能，在 Claude Code 提交 `/wayfinder https://github.com/ai-hero-dev/cohort-005-project/issues/17`，然后在独立终端运行生成的向导配齐 `.env`；完整演示见 `028`。

---

## 🧠 核心脉络与深度拆解

### 1. `wayfinder:task` 在四类决策工单中的精确坐标（`00:00–00:13`）

在 `#12` 推进到 `4 / 9` 完成之后，我们首次在课程中正面遭遇 **`wayfinder:task`** 类型工单。对照 Wayfinder 全部四类工单可以立刻看清它的独特角色：

| 工单类型 | 协作模式 | 解决的问题 | 典型产出 |
| :--- | :---: | :--- | :--- |
| `wayfinder:grilling` | HITL | 靠深度对话即可拍板的业务/架构取舍 | 决议评论 + `GLOSSARY.md` / ADR 更新 |
| `wayfinder:prototype` | HITL | 靠嘴说不清、必须眼见为实的 UI 或技术验证 | 链接到原型产物的验证结论 |
| `wayfinder:research` | AFK | 仓库之外的外部事实（文档、API 限制） | `research/<name>` 分支调研报告 |
| **`wayfinder:task`** | **HITL / AFK** | **没什么可决策的，但必须先完成某项前置操作才能继续决策**（注册账号、配密钥、导样本数据） | **操作完成记录 + `.env` 变量名 / 控制台 URL 等事实索引** |

`#17` 正是教科书级 `wayfinder:task`：它已经被 `#16`（选定 Knock）解锁，且同时阻塞 `#19`（Feed UI 原型）与 `#21`（Knock 技术验证原型）。

### 2. `wizard` Skill 拆解：为什么比聊天清单和 README 强一个维度？（`00:13–01:02`）

在没有 `wizard` 之前，当 Coding Agent 撞上一堵“必须人类去三方网页后台点按钮拿密钥”的墙时，通常会出现三种糟糕体验：
1. **往聊天框倒一长串编号步骤**：你一边切浏览器一边切终端，聊天记录一滚就找不到第 4 步要复制哪个变量名；
2. **往 `README.md` 写静态配置指南**：界面一改、环境变量一增就悄悄腐烂，新人照着配踩一地坑；
3. **随手把密钥贴回给 Agent 让它帮你写 `.env`**：敏感凭证直接裸奔进 LLM 上下文窗口和云端日志。

`wizard` 通过 **“固定 UX 库（`template.sh`） + 动态业务 Stages”** 一举解决全部三个痛点：
- **一致性拉满**：`template.sh` 中 `STAGES` 标记之上的 200+ 行 Bash 函数库在每个向导中完全一致（`stage` 清屏防干扰、`open_url` 兼容 macOS/Linux/WSL、`ask_secret` 盲输入防回显、`write_env` 以 `0600` 权限幂等 upsert `.env`、`set_secret`/`set_var` 调 `gh` 写 GitHub Actions 密钥、`finish` 打印成功与跳过汇总），**Agent 绝不允许手改库代码**。
- **Model-Invoked 的边界纪律**：`wizard` 的 frontmatter 没有 `disable-model-invocation: true`，因此当你在 `#17` 运行 `/wayfinder` 时，无需显式指定 `/wizard`，Agent 就能在读完任务需求后自行决定唤起它；同时描述末尾加了铁律 `Don't invoke this for steps the agent can perform itself.`，避免过度工程化。

### 3. 练习触发指令与“独立终端”硬规矩（`01:02–01:34`）

Matt 明确交代执行 `#17` 时的操作顺序：
1. 在 Claude Code 中触发 `/wayfinder https://github.com/ai-hero-dev/cohort-005-project/issues/17`；
2. 等待 Agent 基于 `wizard` Skill 生成交互式 Bash 脚本；
3. **打开一个全新的独立终端窗口运行脚本**——千万不要在 Claude Code 聊天框里敲 `! bash scripts/...`，因为代理宿主里的 `!` Bash 模式并非完整交互式 TTY，会导致提示卡死或交互失效。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中安装命令、工单正文与启动 Prompt

**课程仓库安装 `wizard` Skill：**
```bash
npm run reset add-wizard-skill
# 产出：.agents/skills/wizard/（含 SKILL.md 与 template.sh）
```

**GitHub Issue `#17` 原文：**
```markdown
Title: Sign up for the notification vendor and provision dev keys #17
Labels: wayfinder:task
Parent: Wayfinder: In-app notifications for Cadence #12
Blocked by: #16 Pick the notification vendor (Closed)
Blocking: #19 What does the Notification Feed look like in Cadence?, #21 Does Knock hold up against Cadence?

## Question
Sign up for the chosen vendor on its free tier, create a development environment,
and provision the API keys/secrets needed to trigger Notifications and authenticate
the Notification Feed. Record where the credentials live (e.g. `.env` variable names)
and any dashboard URLs later tickets need.
```

**Claude Code 启动 Prompt（`01:07`）：**
```text
/wayfinder https://github.com/ai-hero-dev/cohort-005-project/issues/17
```

### 2. `wizard/SKILL.md` Frontmatter 原文

```yaml
---
name: wizard
description: Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover. Don't invoke this for steps the agent can perform itself.
---
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `skills/engineering/wizard/SKILL.md`、`template.sh` 与 `docs/engineering/wizard.md`：

- **课程演示与最新源码完全一致的设计**：
  - `SKILL.md` 的 frontmatter 与开头架构定义逐字一致，固定库 `template.sh` 同样以 `# STAGES` 为界严禁手改；
  - **四阶段标准生成流程**：① **Scope**（先读仓库 `.env*`、`docker-compose*`、`.github/workflows/*` 里所有 `secrets.*`/`vars.*` 引用，排出阶段与产出表让用户确认）→ ② **Map**（精确映射点击路径，不知道现行 UI 就查文档或问用户，绝不编造）→ ③ **Author**（复制 `template.sh` 写 `stage`，将所有逻辑包进 `run_wizard()` 让 Bash 提前整文件解析，避免中途修改损坏脚本）→ ④ **Verify & Hand off**（只做静态检查 `bash -n`、`shellcheck` 与变量去向追踪，**Agent 绝不自己端到端执行脚本**）。
- **官方最新仓库演进与补充细节（课中未展开，实战极关键）**：
  1. **已正式毕业**：`wizard` 在 v1.2 已从实验目录 `in-progress/` 晋升至正式目录 `engineering/`。
  2. **曾从 user-invoked 改为 model-invoked**：早期版本需要人手动敲 `/wizard`，官方改为 model-invoked 后，既保留了显式 `/wizard`（Codex 下 `$wizard`）调用，又能让 Agent 在开发半途撞到凭证墙时自动改写向导而非往聊天框倒文字步骤（同时也规避了 Claude 桌面/网页端的 `#693` 隐藏 user-invoked 技能 Bug）。
  3. **默认“阅后即焚（Ephemeral by default）”**：一次性配置或迁移放进临时目录或 `scripts/`，跑完即删；只有需要每个后续接手开发者复用的初始化路径，才值得提交进仓库并从 `README.md` 链接。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Wayfinder Task Ticket (`wayfinder:task`)** | Wayfinder 四类决策工单中唯一负责“动手执行前置人工/脚本动作”的类型，仅用于解除后续决策或原型的阻塞，绝非交付产品的实现工单。 | `Implementation Ticket`, `Feature Task` |
| **Wizard（交互式配置向导脚本）** | 由 `wizard` Skill 基于固定库 `template.sh` 生成的交互式 Bash 脚本，引导人类完成浏览器注册、点选与密钥粘贴，并幂等写入 `.env` 或 GitHub Secrets。 | `Setup Doc`, `CLI Installer` |
| **Model-Invoked Skill（模型自主调用技能）** | 未关闭模型自动触发的 Skill：除人工显式命令外，Agent 会根据 `description` 语义与场景边界自行决定何时加载执行。 | `Slash-only Command` |
| **Ephemeral Script（一次性阅后即焚脚本）** | 专为单次配置、迁移或切换生成的临时向导脚本，验证完成后即从仓库删除，避免在代码库里堆积过期脚手架。 | `Permanent Automation` |
| **Idempotent `.env` Upsert** | 幂等环境变量更新：向导重跑时自动读取 `.env` 中已保存值作为默认项（回车保留）并原地替换目标键，安全支持 `Ctrl-C` 中断续跑。 | `Append-only Env Write` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **把“高摩擦人工操作”工程化，而不是靠意志力硬扛**：与其把 6 个 SaaS 控制台路径贴进聊天框让人手忙脚乱，不如花 1 分钟让 Agent 套用 `template.sh` 生成一次性 Bash 向导。
2. **用“模板库锁死 UX + Agent 只填业务层”大幅提高生成稳定性**：不要每次都让 LLM 从零写彩色终端菜单和 WSL 浏览器检测——把通用交互基础设施沉淀成只读 `template.sh`，让 Agent 专注把业务步骤写准。
3. **死守 `wayfinder:task` 的“解除阻塞”边界**：每当你在 Wayfinder 地图里建一张 `task` 工单，问自己一句“它阻塞了哪张决策/原型工单？”如果答不上来，它就属于下游 `/to-tickets` 阶段的实现工单。

### 可直接复用的操作清单
- [ ] 在自己项目引入交互式配置向导时，直接复用 [`mattpocock/skills/skills/engineering/wizard/`](https://github.com/mattpocock/skills/tree/main/skills/engineering/wizard) 的 `SKILL.md` + `template.sh`。
- [ ] 牢记运行规则：**Agent 生成并静态检查（`bash -n`）向导脚本 → 人类另开独立终端运行 → 回到 Agent 验证结果**，严禁在 Claude Code `!` 模式下执行交互脚本。
- [ ] 在自定义任何 **Model-Invoked Skill** 时，学 `wizard` 在 `description` 末尾写一句**负面触发边界（`Don't invoke this for ...`）**，能大幅减少 Agent 误触发。

---

## 🔍 批判性思考 & 时效性提醒

- **警惕 `wayfinder:task` 成为 Agent“偷跑写生产代码”的后门**：
  官方 `docs/engineering/wayfinder.md` 坦承，Wayfinder 实战中最高频的失控故障就是 Agent 在地图规划阶段忍不住开始写业务代码，而 `wayfinder:task` 恰恰是最容易被误读成“开发工单”的入口。审查地图时，凡是长得像“搭好 XX 功能模块”的 `task` 工单，一律打回重审。
- **`wizard` 尚存的两个官方已知局限（使用前须知）**：
  1. **没有“返回上一步”按键**：填错第 3 步无法在脚本里回退，只能 `Ctrl-C` 重跑——好在 `write_env` 是幂等的，之前填对的步数直接一路按回车即可跳过；
  2. **只能感知本地 `.env`，无法感知三方后台状态**：若你早已在网页建好了账号但本地 `.env` 没留值，向导仍会引导你打开对应网页去复制，不会自动跳过网页操作。
- **何时该把向导“转正”提交进仓库？**
  个人一次性探索/切换（如本课刚决定试跑 Knock，甚至还没过 `#21` 原型验证）坚决**用完即删**；一旦该服务正式定型、且团队每个新人都要走一遍相同配置，就应把向导脚本 `git add` 进仓库并从 `README.md` 挂链——官方原话非常精妙：*an executable README fails visibly when a step goes stale*。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wizard/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/SKILL.md)
- [mattpocock/skills — `skills/engineering/wizard/template.sh`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/template.sh)
- [mattpocock/skills — `docs/engineering/wizard.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wizard.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[026 - Grilling Ticket 2 Solution（拷问决策工单 2 实战解答）](./026-grilling-ticket-2-solution-拷问决策工单2实战解答.md)
- 下一课：[028 - Task Ticket Solution（任务型工单实战解答）](./028-task-ticket-solution-任务型工单实战解答.md)
