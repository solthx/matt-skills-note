# 069 - Diagnosing Bugs（系统化 Bug 诊断循环）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `069 Diagnosing Bugs.mp4` |
| **视频时长** | `02:13` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/diagnosing-bugs`（model-invoked）、`npm run reset diagnosing-bugs`、`GLOSSARY.md`、`docs/adr/` |
| **前置 / 关联课次** | 上一课：[068 Data Sources](./068-data-sources-为Agent接入数据源.md) ｜ 下一课：[070 Diagnosing Bugs Solution](./070-diagnosing-bugs-solution-系统化Bug诊断实战解答.md) |
| **一句话结论（TL;DR）** | 2 分钟技能引入与实操布题：拆解 `/diagnosing-bugs` 的核心铁律——**在造出「紧致且能变红的反馈闭环（Tight Feedback Loop）」之前，严禁读代码猜根因**，并借 Cadence 埋雷 Bug（DevUI 顶栏下拉框与暗黑模式集体失灵、服务端日志全空、真相藏在浏览器 Console）演示“无数据源则无闭环”的实战卡点。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本节是典型的 **2 分钟练习布置 + Skill 导读短片**，片中尚未运行 Claude Code，真正的 AI 诊断拆解与防回归实战全部在下一课 [070 Diagnosing Bugs Solution](./070-diagnosing-bugs-solution-系统化Bug诊断实战解答.md)。
- 屏幕画面只滚动展示了 `.agents/skills/diagnosing-bugs/SKILL.md` 的前半段（`Redact` + `Phase 1` 前 8 种闭环构造法），以及 30 秒的 DevUI 点击失效现象；**本笔记不仅 100% 还原了课中所有症状与布题条件，还补全了官方仓库最新版 `SKILL.md` 全部 6 个阶段硬门禁与 `docs/` 踩坑注释**，直接看笔记的信息密度远高于看原片。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:16` | 运行 `npm run reset diagnosing-bugs` 切至 `74f8f36` 并打开 `SKILL.md` | 纯环境重置，跳过即可 |
| `00:16–00:35` | 速览 `diagnosing-bugs` 核心信条与 Phase 1 8 种闭环构造顺序 | 完整 6 阶段规范已在下方与官方源码对照展开，跳过即可 |
| `00:35–01:28` | 演示 Cadence 埋雷症状（DevUI 下拉框一好一坏 + Dark Mode 失效 + `npm run dev` 日志空白） | 可跳过；仅想 30 秒直观瞄一眼 UI 表现反差时可快进预览 |
| `01:28–02:13` | 点明报错藏在 Browser Console，布置给 Agent 提 Prompt 的实操规则 | 纯作业布置，看笔记即可完全替代 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走本节全部核心观点、埋雷场景与 `diagnosing-bugs` 完整设计精髓。

- **背景与要解决的问题**：承接 [068 Data Sources](./068-data-sources-为Agent接入数据源.md)“只看文件和测试的 Agent 等于盲人”的论断，本节引入专用排障技能 `diagnosing-bugs`，并构造一个**服务端终端完全静默、真实报错藏在浏览器 Console** 的前端故障，测试如何通过接通数据源让 Agent 独立闭环破案。
- **核心观点与判断法则**：
  1. **Phase 1（造出紧致反馈闭环）就是整个技能的全部**：其余阶段（二分、验证假设、埋点、修复）都只是机械消耗这个闭环。拿到一个能对**当前这个 Bug** 稳定变红、秒级完成、Agent 可无人值守重跑的命令，Bug 就已经修了 90%；没有闭环，再怎么盯着代码看也救不了你。
  2. **闭环质量决定诊断效率**：松散的 30 秒偶发复现几乎等于没闭环；**紧致（Tight）** 的标准是 `Red-capable`（精准断言用户症状，而非“没崩溃”）+ `Deterministic`（每次结果一致）+ `Fast`（秒级而非分钟级）+ `Agent-runnable`（无人值守可重跑）。
  3. **没有正确数据源，就造不出反馈闭环**：`diagnosing-bugs` 技能再严谨，如果报错发生在浏览器 Console 而 Agent 只能看 `npm run dev` 终端日志，它连 Phase 1 都过不去。
  4. **输出脱敏前置（`Redact`）**：展示命令、日志和抓包前必须先用 `<REDACTED>` 替掉所有密钥，闭环脚本应直接读取环境变量，含鉴权头的产物只摘录携带信号的几行。
- **埋雷场景与练习任务**：`npm run reset diagnosing-bugs`（`live-run-through` 分支，commit `74f8f36`）在 Cadence 课程页 `http://localhost:5175/courses/design-systems-with-tailwind` 注入故障：右下角 DevUI 的**底部下拉框（PPP Country）能点开**，但**顶部下拉框（Switch user）点了没反应**，左下角 **Dark Mode 开关点了也没反应**，而 `npm run dev` 日志零异常。练习要求**装作不知道根因**，仅向 Agent 描述表面症状并提示它“去连浏览器 Console 当数据源”，观察它能否自主唤起 `diagnosing-bugs`、搭好复现闭环并完成修复。
- **最容易漏掉的隐形细节**：同一页面上 **PPP Country 下拉框正常**而 **Switch user 与 Dark Mode 同时失效**，这个看似诡异的不对称症状本身就是强线索（纯服务端表单 vs 依赖客户端 JS Hydration 的交互）——这正是 `diagnosing-bugs` 严禁“直接猜代码”、强迫先抓真实运行态信号的原因。

---

## 🧠 核心脉络与深度拆解

### 1. 环境重置与 `diagnosing-bugs` 的设计哲学（`00:00–00:35`）
- **实操起点**：执行 `npm run reset diagnosing-bugs`，将 `cohort-005-project` 重置到 `live-run-through` 分支的 `74f8f36`（`diagnosing-bugs: Add the diagnosing bugs skill`），引入 `.agents/skills/diagnosing-bugs/SKILL.md`。
- **为什么要给 Coding Agent 专门写一个排障 Skill？**
  - 面对 Bug 报告，LLM 的默认本能是**直接读代码 → 脑补一个看似合理的解释 → 立刻改代码**。这种“盯代码猜谜（Staring at code）”在简单拼写错误上偶有奇效，一旦遇上跨边界故障、环境配置、构建产物污染或偶发竞态，就会陷入盲目试错死循环。
  - `diagnosing-bugs` 的全部设计意图就是**加装一道硬门禁**：在拿到一条已经实际跑过、能精准复现用户症状的红灯命令之前，**禁止 Agent 进入任何根因假设**。
- **开场上下文读取与脱敏约束**：
  - 探索代码前先读 `GLOSSARY.md`（若存在）和改动区域相关的 ADR，避免用错误心智模型读代码。
  - **`## Redact` 硬约束**：因为诊断过程会高频展示命令输出、网络请求与日志切片，所有密钥必须先替换为 `<REDACTED>`；循环脚本统一消费环境变量；对带有鉴权 Header 的抓包产物只摘录有效信号行。若脱敏后信息不足以排障，明确停下向人类求助。

### 2. Phase 1：不择手段构造「紧致反馈闭环」（`00:17–00:35`）
- `SKILL.md` 直言：**"This is the skill. Everything else is mechanical."** 要求 Agent 在这一步投入不成比例的精力（*"Be aggressive. Be creative. Refuse to give up."*），按由轻到重、由近到远的梯度尝试构造复现闭环（视频展示前 8 项，最新官方源码补全为 10 项）：
  1. **Failing test**：在能触达 Bug 的最合适接缝写单测 / 集成测试 / E2E 测试。
  2. **Curl / HTTP script**：直接向运行中的开发服务器发请求并断言响应。
  3. **CLI invocation**：喂入固定 Fixture 输入，把 `stdout` 与已知正常快照做 diff。
  4. **Headless browser script**：用 Playwright / Puppeteer 驱动 UI，断言 DOM、Console 或 Network（**正是本课及 070 破局的关键武器**）。
  5. **Replay a captured trace**：把真实网络请求 / Payload / 事件日志落盘，在隔离路径中离线回放。
  6. **Throwaway harness**：拉起系统最小子集（单服务 + Mock 依赖），一个函数调用直击故障路径。
  7. **Property / fuzz loop**：对“偶发算错”类 Bug，跑 1000 组随机输入捕获失效模式。
  8. **Bisection harness**：对两个已知版本/提交/数据集之间出现的回归，自动化“切到状态 X 启动并检查”，交给 `git bisect run`。
  9. **Differential loop**（官方完整版）：同一输入分别跑旧版本与新版本（或两套配置），对比输出差异。
  10. **HITL bash script**（最后兜底，官方完整版）：实在必须人工点击时，用内置 `scripts/hitl-loop.template.sh` 由脚本反向驱动人类操作并回传结构化 `KEY=VALUE` 观测值。

### 3. 埋雷 Bug 现象与「数据源盲区」（`00:35–02:13`）
- **Cadence 页面现场（`http://localhost:5175/courses/design-systems-with-tailwind`）**：
  - 课程主页面渲染与常规浏览完全正常；
  - 右下角 **DevUI** 悬浮面板中，点击**下方下拉框（PPP Country）**可以正常展开选项，但点击**上方下拉框（Switch user）**毫无反应；
  - 左下角侧边栏的 **Dark Mode 开关**点击同样毫无反应。
- **关键反差（数据源断层）**：
  - 切回终端看 `npm run dev`（`react-router dev`，监听 `5175`，`[vite] connected.`）——**没有任何报错或警告日志**。
  - 真正的异常信息藏在浏览器右键 `Inspect` → **Browser Console** 中，而默认状态下的 Claude Code 根本看不到浏览器控制台。
- **练习设计意图**：
  - 不要把你肉眼看到的 Console 报错直接复制粘贴给 Agent（那是把人类降级为“人肉剪贴板中继”）；
  - 相反，只向 Agent **描述终端用户的外在症状**，并明确提示它**“把浏览器 Console 接入成你的数据源”**，让 Agent 自主触发 `diagnosing-bugs`，自己搭起 Playwright/浏览器闭环把真相读出来。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中展示的 `diagnosing-bugs/SKILL.md` 核心原文（`00:11–00:39`）

```markdown
---
name: diagnosing-bugs
description: Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.
---

# Diagnosing Bugs

A discipline for hard bugs. Skip phases only when explicitly justified.

When exploring the codebase, read `GLOSSARY.md` (if it exists) to get a clear mental model of the relevant modules, and check ADRs in the area you're touching.

## Redact

This skill has you show commands, outputs and captured artifacts. **Redact every secret first**: write `<REDACTED>` in its place. Build loops against env vars, so the credential stays in the environment rather than in what you show. Captured artifacts carry auth headers: quote only the lines that carry the signal.

## Phase 1: Build a feedback loop

**This is the skill.** Everything else is mechanical. If you have a **tight** pass/fail signal for the bug (one that goes red on _this_ bug), you will find the cause; bisection, hypothesis-testing, and instrumentation all just consume it. If you don't have one, no amount of staring at code will save you.

Spend disproportionate effort here. **Be aggressive. Be creative. Refuse to give up.**
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/diagnosing-bugs/SKILL.md`、`scripts/hitl-loop.template.sh` 与 `docs/engineering/diagnosing-bugs.md`：

- **完整 6 阶段硬门禁（视频仅展到 Phase 1，源码中后 5 阶段同样环环相扣）**：

| 阶段 | 准入门禁（必须满足方可进入下一阶段） | 核心工程动作 |
| :--- | :--- | :--- |
| **Phase 1: Build a feedback loop** | 贴出**已实际运行过至少一次**的单条命名命令与脱敏红灯输出，满足 `Red-capable` / `Deterministic` / `Fast` / `Agent-runnable` | 10 梯度造闭环；把闭环当产品打磨提速；对偶发 Bug 不求干净复现而求**拉高复现率**（100× 循环、并发加压、注入延时）；彻底造不出就停下向人要环境/HAR/临时埋点许可，**严禁硬猜** |
| **Phase 2: Reproduce + minimise** | 确认复现的是**用户报告的那个故障**（而非旁边撞见的另一个 Bug），且删去任何剩余要素都会让红灯变绿 | 每次只削减一个变量（输入/调用方/配置/数据/步骤）并重跑闭环，缩出最小承重复现用例——直接压缩 Phase 3 假设空间并成为 Phase 5 回归测试雏形 |
| **Phase 3: Hypothesise** | 产出 **3–5 条排序且可证伪的假设**，测试前先展示给用户（不阻塞 AFK） | 强制句式：`"If <X> is the cause, then <changing Y> will make the bug disappear / <changing Z> will make it worse."` 写不出可检验预测的就是感觉（vibe），立刻丢弃 |
| **Phase 4: Instrument** | 每个探针一一对应 Phase 3 某条预测，每次只改一个变量 | 工具优先级：**Debugger / REPL 断点 > 边界定向日志 > 严禁“全打日志再 grep”**；所有临时日志强制带唯一前缀 `[DEBUG-a4f2]`；**性能回归分支**走“先测基线再二分（Measure first, fix second）”，不盲目打日志 |
| **Phase 5: Fix + regression test** | 存在**正确接缝（Correct Seam）**时先写红灯回归测试再修复；不存在则坦诚记录该架构缺陷 | 避免在过浅的单元测试接缝上写“虚假安心测试”；若靠篡改代码强行造红灯，需 `diff` 核实改动生效；修复后必须重跑 Phase 1 **未精简原始闭环** |
| **Phase 6: Cleanup** | 5 项清单全绿方可宣称完成 | 原始复现不再触发、回归测试通过（或缺失接缝已建档）、`grep` 确认所有 `[DEBUG-...]` 清理归零、临时测试脚手架已删除、**Commit / PR 说明中写明最终命中的那条假设** |

- **源码与文档的微妙细节及演进差异**：
  1. **旧名更替**：v1.0.0 将原 `/diagnose` 正式更名为 `/diagnosing-bugs`，任何引用旧名的脚本或快捷指令需同步更新。
  2. **`Redact` 已落地但文档滞后**：视频中的 `SKILL.md` 与最新仓库 `SKILL.md` 均已合入 `## Redact` 密钥脱敏段，但 `docs/engineering/diagnosing-bugs.md` 常见问题里仍保留着旧描述（称 [issue #674](https://github.com/mattpocock/skills/issues/674) 尚未实现）——属于典型的源码领先文档。尽管如此，涉及敏感生产 HAR / 日志时，人类仍应把脱敏当最后防线。
  3. **附带脚本与安全扫描误报**：`diagnosing-bugs` 是整个 `mattpocock/skills` 仓库里唯一附带可执行脚本（`scripts/hitl-loop.template.sh`，约 45 行 `step` / `capture` 交互式读取模板）的 Skill，叠加 `curl` 指令后易触发 Snyk 等静态安全扫描器高危误报。
  4. **邻近技能协作边界**：原始他人报障先走 `/triage`（注意 `/triage` 第 3 步与本技能 Phase 1–2 有浅层重叠，双方文档未互引）；修完后在同一会话手动调用 `/retro` 沉淀防护（`diagnosing-bugs` 不会自动唤起 user-invoked 的 `/retro`）；若 Phase 5 发现缺少好接缝，则交由 `/improve-codebase-architecture` 重构。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Tight Feedback Loop（紧致反馈闭环）** | `diagnosing-bugs` Phase 1 的唯一硬门槛：一条已实际跑过、能对目标症状稳定变红（`Red-capable`）、确定性、秒级且 Agent 可无人值守重跑的验证命令。 | `Staring at Code`, `Flaky Check`, `Didn't Crash` |
| **Falsifiable Hypothesis（可证伪假设）** | Phase 3 要求先列出 3–5 条排序假设并写清 `"If <X>, then <Y>"` 可检验预测的排障纪律，防止单假设锚定效应。 | `Vibe Debugging`, `Single-Hypothesis Anchoring` |
| **Tagged Debug Instrumentation（带标签调试埋点）** | Phase 4 强制为每条临时调试日志打上唯一前缀（如 `[DEBUG-a4f2]`），使清理退化为一次 `grep` 归零核查。 | 无标签 `console.log`, `Log Everything and Grep` |
| **Correct Seam（正确回归接缝）** | 能在真实调用点复现完整故障链路的测试边界；若仅有过浅接缝，应将缺失接缝本身记为架构发现，而非写虚假安心测试。 | `Shallow Unit Test`, `False-Confidence Test` |
| **DevUI** | Cadence 本地开发态右下角悬浮调试面板，内含 `"Switch user"`（客户端 `useState`）与 `"PPP Country"`（服务端 `<Form>`）双选择器。 | `Admin Panel`, `Settings Menu` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **排障能力 = 反馈闭环能力**：决定 Agent 能不能修好难 Bug 的，往往不是模型智商，而是你有没有给它接通能看到真实报错的数据源，并逼它先造出秒级红灯闭环。
2. **先闭环、再最小化、再多假设**：把 Phase 1 到 Phase 6 当作**硬门禁（Gates）**而不是软清单——一旦发现 Agent 还没跑出红灯输出就开始长篇分析代码，立刻打断。
3. **不对称症状是高价值信号**：同类 UI 元素里一个能用、一个彻底瘫痪，极可能指向渲染层/执行边界断裂（如 SSR vs Client Hydration），交给浏览器实跑一眼即破。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 遇到终端日志无异常的前端/全栈诡异故障时，**不要**人肉截屏或零散粘贴一行报错，而是要求 Agent 直接接入对应运行时数据源（浏览器 Console、网络请求或服务端日志）。
- [ ] 调用 `/diagnosing-bugs` 时，检查其第一轮产出是否真的展示了**命名命令 + 红灯输出**；如果它先抛根因猜想，说明纪律已滑坡。
- [ ] 若你的任务涉及高危变更或不想让 Agent 定位后擅自开改，记得显式加上停止门禁（官方 `SKILL.md` 目前仅在 Phase 3 展示假设清单，修改代码前无强制人工暂停，见 [issue #124](https://github.com/mattpocock/skills/issues/124)）。

```text
应用前端出现异常症状：<仅描述外在现象，例如按钮 A 点击无反应、表单 B 却正常提交>。
我的判断是你目前看不到关键运行态报错，请使用 diagnosing-bugs 技能：
1. 先想办法接入浏览器 console（本地服务运行在 http://localhost:<PORT>），构造一个秒级可重复执行的红灯复现闭环；
2. 贴出复现命令与脱敏后的红灯输出后再列出 3-5 个可证伪假设；
3. 定位根因后先向我汇报，确认方案后再修改代码并补齐回归防护。
```

---

## 🔍 批判性思考 & 时效性提醒

- **适用边界与过触发风险（警惕「杀鸡用牛刀」）**：
  - `diagnosing-bugs` 刻意设计得**慢而彻底**，只适合“第一眼看不出来的难 Bug、偶发 Flake、跨提交回归或性能退化”。对于一眼定位的报错或单纯问答，强行跑完 6 阶段会严重拖慢节奏。
  - 官方文档特意警告：在较低激活阈值的模型（如 `GPT-5.6-Sol`，见 [issue #578](https://github.com/mattpocock/skills/issues/578)）上，该 Skill 极易在用户随口问一句“为什么这里慢”时过度触发并硬造无价值 Mock 闭环；反之在 Claude Code 上又可能出现该触发时没触发的情况（下一课 `070` Matt 就亲自踩中，被迫在 Prompt 里明写 `"diagnosing bugs"`）。生产使用建议按模型习惯权衡保留 model-invoked 还是改为仅显式 `/diagnosing-bugs` 触发。
- **Phase 4 → Phase 5 缺少人类拍板闸门**：
  - 默认 `SKILL.md` 允许 Agent 在 AFK 模式下自动选排名第一的假设一路改到收尾；在核心业务或高爆炸半径模块上，最好在 Prompt 里追加“确认根因后停下等我审批再改”。
- **对非确定性 Flake 的实战价值极高**：
  - 多数工程师和 Agent 遇到 1% 概率复现的 Bug 都会放弃或盲猜；`diagnosing-bugs` 提出的“不追求干净复现，而是用循环/并发/延时把复现率硬拉到 50% 以上再开查”是非常稀缺的高阶工程纪律，值得内化进团队排障 SOP。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/diagnosing-bugs/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md)
- [mattpocock/skills — `skills/engineering/diagnosing-bugs/scripts/hitl-loop.template.sh`](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/scripts/hitl-loop.template.sh)
- [mattpocock/skills — `docs/engineering/diagnosing-bugs.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/diagnosing-bugs.md)
- 上一课：[068 - Data Sources（为 Agent 接入数据源）](./068-data-sources-为Agent接入数据源.md)
- 下一课：[070 - Diagnosing Bugs Solution（系统化 Bug 诊断实战解答）](./070-diagnosing-bugs-solution-系统化Bug诊断实战解答.md)
