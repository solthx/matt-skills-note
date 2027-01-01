# 081 - Retro A Run（对自主工厂运行做复盘）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `081 Retro A Run.mp4` |
| **视频时长** | `01:55` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/retro`, `show-me` skill, `/clear`, GitHub Actions Run Logs |
| **前置 / 关联课次** | 上一课：[080 Splitting Build From Review Solution（分离构建与审查实战解答）](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md) ｜ 下一课：[082 Retro A Run Solution（自主工厂运行复盘实战解答）](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md) |
| **一句话结论（TL;DR）** | 不到 2 分钟的练习破题短片：把 `/retro` 从本地 HITL 会话日志正式拓展到远程 AFK GitHub Actions 运行轨迹——只需 `/clear` 后把通向同一 PR 的 **implement + review 两条 Actions Run URL** 一起喂给 `/retro`，附带人类对“评论文字墙与信息重复”及 `Rules this review wanted` 的批注，即可倒逼工厂自我升级；完整排雷与四次硬核纠偏全在 `082`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长 `01:55`，属于标准的 **Problem / 作业布置短片**：快速指出 PR `#3` 审查评论的“文字墙 + 信息重复”痛点，亮出一张 `Local (HITL)` vs `Remote (AFK)` 对比页，演示如何在 Claude Code 里把两条 GitHub Actions Run URL 拼到 `/retro` 命令后面。
- 全片不含任何实际 `/retro` 输出分析或修改落地，所有输入命令、评判视角与前置清单均已在下文 100% 完整还原。建议**直接跳过原视频**，直接进入含金量爆棚的 [082 Retro A Run Solution](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:33` | 滚屏吐槽 PR `#3` 审查评论文字墙过长、信息多处重复（提及 `show-me` Skill） | 痛点已在 `080` 铺垫完毕，且下文已完整列明 |
| `00:34–01:07` | 展示 GitHub Actions `review` 日志步骤 + `Local (HITL)` vs `Remote (AFK)` 对比页 | 核心概念仅一句话：`/retro` 同样审计远程沙箱日志 |
| `01:07–01:55` | 拼出 `/retro <review-url> <implement-url>` 命令并布置复盘练习 | 完整命令与目标清单已收入下文，直接看 `082` 实战即可 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 45 秒读完这一节，即可拿走这 1 分 55 秒短片的全部信息量并直奔 `082`。

- **背景与要解决的问题**：上一课（`080`）的独立冷启动 Reviewer 抓虫非常猛，但把 PR `#3` 的页面拉到底一看，人类审阅体验却很糟——Verdict 是一整面冗长文字墙，且 Summary / `Left` 区块与代码行内评论大面积重复；同时两条 GitHub Actions 日志里埋着大量“Agent 静默绕路”的效率浪费。
- **核心观点与判断法则**：
  1. **`/retro` 跨越 Local（HITL）与 Remote（AFK）边界**：`/retro` 不只审计本机磁盘上的交互式会话日志，更要直接审计运行在远程沙箱（GitHub Actions）里的完整 AFK 运行轨迹——这是把通用软件工厂打磨成贴合你个人品味的定制流水线的核心武器。
  2. **把整条生产链的所有 Run 一起喂给 `/retro`**：不要只复盘单次运行！通向 PR `#3` 的**上游 `implement` Run** 和**下游 `review` Run** 必须同时作为一手数据源传给 `/retro`，这样才能抓出跨阶段的系统级冲突（例如 `082` 挖出的 Pre-commit Hook vs Reviewer 范围蔓延冲突）。
  3. **三管齐下写复盘 Prompt**：调用 `/retro <url1> <url2>` 时，顺手附带人类的三类观测输入——① **审阅体验吐槽**（如文字墙太厚、可借鉴 `show-me` 精简、总结与行内评论大量重复）；② **Review 主动产出的矿脉**（PR 底部的 `Rules this review wanted and could not find` 8 条清单）；③ **要求审计两条 Run 日志本身的执行低效点**。
- **最容易漏掉的隐形细节**：Matt 提到他其实很喜欢行内评论里的代码锚点链接，反感的是把同一条发现既在行内写一遍、又在顶层 Verdict `Left` 区块里抄一遍——精准区分“保留什么”和“删掉什么”，才能引导 `/retro` 找到真正的单一真相源改造方案。

---

## 🧠 核心脉络与深度拆解

### 1. 用人类审阅体感诊断 PR `#3` 的两大 UX 缺陷（`00:00–00:33`）
Matt 重新滚屏检视 PR `#3`（`4` commits，`22` files，`+1,663 -1,376`）上 Reviewer 留下的双轴 Verdict：
- **痛点一：文字墙过厚（Massive Wall of Text）**：`Standards: CHANGES REQUESTED` 与 `Spec: CHANGES REQUESTED` 篇幅冗长，读起来心累；Matt 联想到前面学过的 **`show-me` Skill**（也是 `pr` Skill 的底层灵感来源），思考如何压缩展示密度。
- **痛点二：多处信息重复**：Matt 喜欢直接挂在代码行上的行内评论链接，但同一条问题在 `Spec` / `Standards` 的 `Left` 汇总区块与代码行内评论之间反复重复，既浪费注意力又稀释真正需要人类拍板的决策。

### 2. 把远程 GitHub Actions 日志变成 `/retro` 的一手审计源（`00:34–01:07`）
切到 GitHub Actions 的 `review` 作业日志（耗时 `6m 21s`），里面完整保留了从 `Transition labels`、`Collect the three primary sources`、`Migrate and seed the database` 到 `Review the pull request`、`Push the review's fixes`、`Post the verdict on the pull request` 的每一步工具调用与思考过程。

Matt 用一张对比页确立了 `/retro` 的全景定位：

| 执行模式 | 运行位置 | 最佳适用场景 | `/retro` 一手数据源 |
| :--- | :--- | :--- | :--- |
| **Local** | 本机电脑（你的终端 / IDE） | **HITL**（Human-in-the-Loop，交互式共创） | 本机 Coding Harness 持久化会话日志（见 [043](./043-why-retro-为什么需要复盘技能.md) / [045](./045-trying-out-retro-solution-试用复盘技能实战解答.md)） |
| **Remote** | 远程隔离沙箱（如 GitHub Actions） | **AFK**（Away From Keyboard，自主工厂流水线） | 远程 CI Run 完整日志 + PR 评论 + `Rules wanted` 清单（本课新增！） |

**核心认知**：在远程 AFK 模式下，人类根本没盯着过程看，“Agents Suffer in Silence（Agent 静默受苦）”的问题会放大十倍——Agent 在 CI 里悄悄多装了三分钟依赖、翻了十次表结构，只要最终退出码是 `0`，你不看日志就永远不知道。让 `/retro` 替你读完这些冗长的 CI 日志，是把工厂跑快、跑省、跑顺的唯一正解。

### 3. 构造跨阶段 `/retro` 指令与练习任务（`01:07–01:55`）
在本地终端（`Claude Code v2.1.305` · `Opus 5.5` · `auto mode on`）先执行 `/clear` 保持干净的 Smart Zone，然后输入：

```text
/retro https://github.com/mattpocock/cohort-005-project-fork-2/actions/runs/39567711370 https://github.com/mattpocock/cohort-005-project-fork-2/actions/runs/39446275038
```

- `39567711370`：下游 `Agent — Review A Pull Request` 运行记录（`6m 24s`）；
- `39446275038`：上游 `Agent — Implement A Ticket` 运行记录（产出分支 `agent/issue-1-39446275038`）。

同时把 PR `#3` 底部 Reviewer 留下的 8 条 `Rules this review wanted and could not find` 纳入复盘视野，完成三步练习：
1. 把通向该 PR 的**全部** Actions Run URL 喂给 `/retro`；
2. 附上你对当前审查体验的批评（去重、瘦身、以及缺失规则归位）；
3. 筛出一份可落地的工厂改进清单，并**真正应用到仓库中**（让后续每一次工厂运行都享受到复利）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 远程工厂复盘起手命令模板

```text
/clear

/retro <review-action-run-url> <implement-action-run-url>
<附上你的 2–3 条高层观察：例如“总结和行内评论信息大量重复”、“PR 底部列出的缺失规则看看哪些能变成自动检查或编码规范”、“顺便检查这两次运行日志里有哪些浪费时间/Token 的低效环节”。>
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 [`skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) 与 [`docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)：
- **通用数据源设计天然兼容远程 CI**：`retro/SKILL.md` 第 2 步写的是 *"Read the primary sources for the session the user specifies. This may mean searching through session logs on this machine."*——它把本地日志表述为“可能之一”，核心要求只是**读用户指定的一手原始记录**。因此在装有 `gh` CLI 的机器上，直接把 GitHub Actions Run URL 传给 `/retro`，Skill 就能无缝调用 `gh run view --log` 拉取全量远程日志并沿 7 大维度（Navigation、Automated checks、Coding standards、Global `AGENTS.md`、Tool economy、No-ops、Information access）完成审计。
- **只提议、不擅改的 HITL 守门依然成立**：哪怕复盘对象是远程 AFK 工厂，`/retro` 本身依然保持 `disable-model-invocation: true` 与 **HITL 只提议**（改工厂规则与 Hook 属于高杠杆战略决策，必须在 `082` 里由人类把关取舍，绝不能全自动无人批准乱加护栏）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Remote Run Retrospective（远程运行复盘）** | 将 `/retro` 从本机会话日志延伸至远程沙箱 / GitHub Actions 运行轨迹的用法：同时喂入通向同一 PR 的多条 CI Run URL（如 implement + review），跨阶段诊断工具低效、规则冲突与缺失护栏。 | 仅复盘单次本地聊天记录 |
| **Local (HITL) vs Remote (AFK)** | 自主软件工厂的双模态分工：本地运行适合人机高频共创（HITL，含 `/retro` 改造工厂本身），远程沙箱适合无人值守流水线执行（AFK，如自动探索、实现与审查）。 | 把所有任务硬塞进远程 CI 或全靠本地手动盯屏 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **用 HITL 调教 AFK**：远程工厂负责低成本无人值守生产（AFK），人类则用本地交互式 `/retro`（HITL）定期检查远程轨迹并升级工厂本身——这才是人机分工的最佳平衡点。
2. **跨阶段打包复盘 > 单阶段孤立复盘**：把 `implement` 与 `review` 两条 Run URL 一起交给 `/retro`，才能揪出单个阶段里根本看不出来的“上下游规则打架”和“两阶段重复干同一件蠢事（如都重装了一遍浏览器、都重查了一遍数据库）”。

### 可直接复用的操作清单
- [ ] 每次跑完一个觉得“别扭、太慢、或审阅输出太吵”的远程工厂 PR 后，收集该 PR 对应的全部 CI Run URL（如 explore / implement / review）。
- [ ] 本地新开干净会话（`/clear`），确保 `gh` CLI 已登录，将全部 Run URL 连同你的 2–3 条主观痛点一起传给 `/retro`。
- [ ] 明确要求复盘同时覆盖三块输入：**CI 运行日志低效点 + PR 审查输出 UX 缺陷 + Reviewer 留下的 `Rules wanted` 清单**。

---

## 🔍 批判性思考 & 时效性提醒

- **远程 CI 日志体量与上下文预算**：
  单条 `implement`（`10m+`）加 `review`（`6m+`）的 GitHub Actions 原始日志动辄数万行，如果直接全量倒进主会话上下文极易把 `/retro` 自己推入 Dumb Zone。现代 Coding Agent（如 Claude Code）通常会将 `gh run view --log` 落到临时文件再分段检索或派发只读子 Agent 提取，实操中若一次批量复盘 10–20 条远程 Run（`082` 结尾提到的进阶用法），更应提醒 Agent **先落盘并用脚本/子 Agent 汇总统计，再做综合诊断**。
- **权限与安全边界**：
  给本地 `/retro` 喂 GitHub Actions URL 时，确保仓库日志本身已开启 GitHub Secrets 掩码，避免任何调试脚本意外把密钥打进 stdout 后又被 `/retro` 读入本地上下文。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)
- 上一课：[080 - Splitting Build From Review Solution（分离构建与审查实战解答）](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md)
- 下一课：[082 - Retro A Run Solution（自主工厂运行复盘实战解答）](./082-retro-a-run-solution-自主工厂运行复盘实战解答.md)
- 前置理论：[043 - Why Retro（为什么需要复盘技能）](./043-why-retro-为什么需要复盘技能.md) ｜ [045 - Trying Out Retro Solution（试用复盘技能实战解答）](./045-trying-out-retro-solution-试用复盘技能实战解答.md)
