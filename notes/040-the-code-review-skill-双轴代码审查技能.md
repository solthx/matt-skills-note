# 040 - The `/code-review` Skill（双轴代码审查技能）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `040 The _code-review Skill.mp4` |
| **视频时长** | `03:12` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/code-review`（`.agents/skills/code-review/SKILL.md`）、`/implement`、`AGENTS.md`、`CODING_STANDARDS.md` |
| **前置 / 关联课次** | 上一课：[039 Running The PR Skill Solution](./039-running-the-pr-skill-solution-运行PR技能实战解答.md) ｜ 下一课：041 Testing Out The Code Review Skill |
| **一句话结论（TL;DR）** | 揭示 Automated Review 的核心架构秘诀：别指望 `/implement` 一次把代码写完美——通过把 **`/implement → AGENTS.md`（先跑通 / Make it work）** 与 **`/code-review → CODING_STANDARDS.md`（再打磨 / Make it good）** 拆进两个上下文窗口，让双轴并行子 Agent（**Standards 规范轴 + Spec 需求轴**）在满格干净上下文里盯着 Diff 精审，以极低 Token 成本把烂代码拦在 Human Review 之前。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课是一节 **3 分 12 秒的高密度概念与架构剖析课**，负责拆解 Automated Review 的经济学原理、上下文窗口对比、`/code-review` 双轴并行设计，以及极具启发性的 `AGENTS.md` vs `CODING_STANDARDS.md` 拆分哲学。
- 全片没有运行 `/code-review` 的 Live Demo（真实执行在下一课 `041–042`），屏幕画面全部为 3 张 Excalidraw 架构图与打开只读文件（`.agents/skills/code-review/SKILL.md` 前 14 行及 `CODING_STANDARDS.md` 3 条规则）。
- 本笔记不仅 100% 还原了视频全部图示与源码片段，还结合 `mattpocock/skills` 最新仓库补全了视频里尚未展开的 **12 条 Fowler 代码坏味道基线、禁合并防遮蔽规则，以及 Claude Code 同名冲突与 50+ 子 Agent 递归雪崩等生产级大坑**——直接读本笔记信息量远超原片，**可直接跳过视频**。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:34` | 三阶段质量流水线复盘：为何 Automated Review 严重被低估 | 管道图与核心论点已完整还原 |
| `00:35–01:36` | 上下文进度条对比（`/implement` vs `/code-review`）与子 Agent 干净窗口机制 | 上下文预算对比逻辑已用 Mermaid 图与分点拆解无损还原 |
| `01:36–02:21` | 浏览 `code-review/SKILL.md` 双轴架构与 `CODING_STANDARDS.md` 三条示例规则 | 完整源码原文与最新官方 12 条 Smell Baseline 已附于下文 |
| `02:22–03:12` | **`AGENTS.md` vs `CODING_STANDARDS.md` 拆分哲学（Make it work vs Make it good）** | 金句与底层设计意图已完整提炼，实操直接看 `041` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走本课全部工程架构判断与最新官方源码避坑指南。

- **背景与要解决的问题**：上一课 PR `#34` 暴露了一堆本不该流到人类眼前的烂代码（隐私违约、零测试、N+1、注释撒谎）。绝大多数团队严重低估了 **Automated Review（LLM-as-a-Judge）**，要么直接让人类硬审半成品（*"reviewing crap code"*），要么妄图往实现会话里硬塞上百条规范指望 Agent 一次写完美。
- **核心观点与判断法则**：
  1. **为什么 `/implement` 不可能一次做到完美？** 实现会话身兼三职——**探索代码库 + 编写功能 + 反复 Debug**，上下文早已被搜索输出和报错塞满，没有余量同时遵守一大堆打磨规范。
  2. **把 Review 拆进独立上下文窗口的红利**：`/code-review` 从**干净上下文窗口**起步，直接拿着 **Git Diff** 精准定位变更，省去了全库探索与从零造文件的巨量开销，因此腾出了**大片空闲上下文**——你可以毫不吝啬地给它塞满密集的编码规范、反模式清单与细致检查指令。实际执行时，在 `/implement` 会话里调用 `/code-review` 会通过 **Subagent** 现场起一个干净上下文。
  3. **双轴并行子 Agent 架构（Two-Axis Parallel Sub-agents）**：`/code-review` 针对 `HEAD` 与指定基准点（Commit / Branch / Tag / Merge-base）之间的 Diff，**同时拉起两个互不污染上下文的并行子 Agent**：
     - **Standards 轴（是否写对了 / Built right?）**：对照仓库文档（如 `CODING_STANDARDS.md`）+ 最新官方内置的 12 条 Fowler 代码坏味道基线审查；
     - **Spec 轴（是否做对了 / Right thing?）**：对照原始 Issue / PRD / Spec 审查漏做、做错与私自加戏（Scope Creep）。
  4. **反直觉黄金法则——把 `CODING_STANDARDS.md` 藏起来不给 `/implement` 看**：
     - 多数开发者习惯把编码规范全塞进 `AGENTS.md`，让每个 Agent 无差别加载；
     - Matt 的设计刻意**物理隔离两份指令文件**：**`/implement` → `AGENTS.md`**，**`/code-review` → `CODING_STANDARDS.md`**。
     - **核心金句（`02:48–02:54`）**：**"`/implement` 负责把功能做出来（make it work），`/code-review` 负责把代码改漂亮（make it good）。"**
  5. **最新官方仓库必知 3 项演进与暗坑**：① Standards 轴内置 **12 条 Fowler Code Smells**（仓库文档永远覆盖基线，Smell 仅为启发式判断）；② 严禁合并或跨轴重排两个子 Agent 的报告（防止一轴全绿掩盖另一轴翻车）；③ 生产避坑：**与 Claude Code 内置 `/code-review` 撞名**（推荐 `disableBundledSkills: true`）、**子 Agent 递归调用 `/code-review` 炸出 50+ Agent 的已知 Bug**、以及**无收敛保证（绝不要循环跑直到零报错）**。
- **最容易漏掉的隐形细节**：`CODING_STANDARDS.md` 里的三条示范规则（`throw data(...)` 代替返回错误对象、Zod 解析不可信输入并禁用 `as string`、禁用 `any` 与 `!`）都是前沿模型“状态好时本来就会遵守”的常识——Matt 点破关键：**Automated Review 的定位不是教模型写代码，而是充当防止模型状态波动的“额外防线（extra line of defense）”**。

---

## 🧠 核心脉络与深度拆解

### 1. Automated Review 在三阶段流水线中的定位（`00:00–00:34`）
紧承 [036](./036-the-three-kinds-of-review-三种代码评审层级.md) 的三层刹车模型，Matt 指出 **Automated Review（LLM-as-a-Judge）是业界最被低估、Token 性价比最高的一层**：
- `Automated Checks` 守住确定性底线；
- `Automated Review` 在人类介入前把代码质量大幅拉高；
- `Human Review` 接收到的应当是**“已经尽可能打磨到极致的代码（as good as it can possibly be）”**，绝不把昂贵的人类工程师时间浪费在审阅低级烂代码上。

### 2. 上下文经济学：为什么要拆开 `/implement` 与 `/code-review`？（`00:35–01:36`）

很多工程师的第一反应是：“为什么不直接让写代码的 Agent 第一遍就把代码写对？” Matt 用一张双会话上下文占用对比图给出了解答：

```mermaid
flowchart LR
    subgraph Impl["/implement 会话上下文（重负载）"]
        direction LR
        I1["系统/AGENTS.md"] --- I2["大量代码库探索"] --- I3["大段功能实现与多轮 Debug"] --- I4["所剩无几的余量"]
    end
    subgraph Rev["/code-review 子 Agent 干净上下文（轻探索、重规则）"]
        direction LR
        R1["系统"] --- R2["窄 Diff 定位"] --- R3["聚焦审查"] --- R4["超大空闲上下文预算 -> 塞满 CODING_STANDARDS.md 与反模式检查"]
    end
    Impl -->|"传入固定基准点 Diff，派生独立 Subagent"| Rev
```

1. **`/implement` 负荷已经饱和（`00:46–00:56`）**：它同时要探索未知代码库、规划并编写新文件、排查测试与编译报错，再把所有代码品味与规范压给它，注意力会被严重稀释。
2. **Diff 天然免除了“探索税”（`00:56–01:21`）**：清空上下文后直接拿着 Diff 审阅，Review Agent 不必全仓乱翻，Diff 像手术探针一样直接把它指到改动点，也不需要承担从零写新功能的重活。
3. **重装审查指令的空间（`01:10–01:21`）**：省下的巨大上下文窗口，正好用来装载极高密度的审查规则（*"really load up the code review with a lot of instructions"*）。
4. **单会话内无痛衔接（`01:21–01:36`）**：实战里可以在 `/implement` 跑完后直接唤起 `/code-review`，它会自动在独立 **Subagent** 里用全新上下文窗口执行审查。

### 3. 解剖 `.agents/skills/code-review/SKILL.md` 双轴并行设计（`01:36–01:58`）
针对用户指定的基准点（Commit SHA、分支名、Tag、`main` 或 `merge-base`）到 `HEAD` 的全部改动，Skill 同时拉起两个**并行子 Agent**，确保双方互不污染上下文：

| 审查轴 | 核心灵魂拷问 | 依据来源 | 重点抓什么 |
| :--- | :--- | :--- | :--- |
| **Axis 1 — Standards（规范轴）** | **Is it built right?**（写得对不对？） | `CODING_STANDARDS.md`、`CONTRIBUTING.md` 等仓库规范（最新仓库附带 12 条 Fowler Smell 基线） | 违反硬规范的代码行（附文件与规则出处）、启发式代码坏味道（跳过 Linter 已检查项） |
| **Axis 2 — Spec（需求轴）** | **Is it the right thing?**（做的东西对不对？） | 关联 Issue / PRD / Spec 文档 | ① 漏做或残缺的需求；② 未要求却私自加戏（Scope Creep）；③ 看似做了但实现错误（逐条引用 Spec 原句） |

- **为什么双轴必须隔离且绝不合并排名？**（见官方 `SKILL.md` *Why two axes*）：
  - 代码完美遵守所有规范，但写错了需求 → **Standards 通过，Spec 失败**；
  - 代码精准满足了 Issue，却把仓库约定砸得稀烂 → **Spec 通过，Standards 失败**。
  - 一旦把两轴融合成单一综合打分，及格的那一轴就会把翻车的那一轴掩盖掉。

### 4. 反直觉的指令拆分：`AGENTS.md` vs `CODING_STANDARDS.md`（`01:58–03:12`）

```mermaid
flowchart LR
    A["/implement（Make it work：专心跑通粗糙草稿）"] --> B["AGENTS.md（项目导航、命令与核心约束）"]
    C["/code-review（Make it good：严格按标准打磨抛光）"] --> D["CODING_STANDARDS.md（高密度代码品味与防御规范）"]
```

- **破除“全塞进 `AGENTS.md`”的默认惯性（`02:22–02:48`）**：多数人把每一条代码规范都堆进全局 `AGENTS.md`，结果每个做探索、写原型、修 Bug 的 Agent 每次启动都要背负沉重规则税。
- **Matt 的有意隐藏策略**：把 `CODING_STANDARDS.md` **对 `/implement` 隐藏**，只让 `/code-review` 读取它：
  - `/implement` 轻装上阵，快速产出能跑通的 **Rough Draft（粗稿）**；
  - `/code-review` 随后入场，手握完整的 `CODING_STANDARDS.md` 逐条打磨抛光；
  - 每次人工评审抓出新坑，只需把新规则追加到 `CODING_STANDARDS.md`（并在未来通过模块 5 的 Pruning 保持精炼），Automated Review 就会越用越强。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中展示的 `CODING_STANDARDS.md` 三条示范规则（`01:58–02:21` 原文还原）

```markdown
## Fail with a thrown response, not a return value

A loader or an action that cannot continue throws. It does not return an error shape for the component to unpack.

```ts
if (!course) throw data("Course not found", { status: 404 });
```

The route then has one success path. A returned error shape gives every component a second path to forget about.

## Parse untrusted input with a schema

Form data, search parameters and request bodies get a zod schema before the values reach any query. Do not read `formData.get("x") as string`. The cast is a lie the type checker believes.

## Do not write `any`, and do not write `!`

Both switch the type checker off at the exact point you are least sure. If a value can be missing, narrow it with a check. If you cannot name the type, the shape is wrong - fix the shape.
```

> 欣赏一下 Matt 写规范的文风：每一条都极其短小精悍，既有**不可妥协的红线**，又用一句话讲透**背后的架构理由（Why）**——例如 *"The cast is a lie the type checker believes."* 与 *"Both switch the type checker off at the exact point you are least sure."*——这种带原理的短句对 LLM 的遵循度远高于干巴巴的“禁止使用 X”。

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版本的 `skills/engineering/code-review/SKILL.md`（90 行）与 `docs/engineering/code-review.md`（102 行），最新官方源码在视频展示的基础之上沉淀了**四大重磅升级与四个必看避坑点**：

#### 四大机制升级
1. **前置快速失败校验（Step 1）**：在派生任何子 Agent 之前，先执行 `git rev-parse <fixed-point>` 验证引用合法性，并用 `git diff --merge-base <fixed-point>` + `git ls-files --others --exclude-standard`（覆盖已提交、暂存、未暂存与未追踪新文件）确认 Diff 非空，防止输错分支名白跑两个子 Agent。
2. **Spec 来源 4 级查找链（Step 2）**：① Commit 信息里的 Issue 引用（`#123`、`Closes #45`、`!67`，通过 `docs/agents/issue-tracker.md` 拉取）→ ② 用户传参路径 → ③ `docs/`、`specs/`、`.scratch/` 下匹配分支或功能名的文件 → ④ 直接询问用户（若确实无 Spec，Spec 子 Agent 直接跳过并报告 `"no spec available"`，严禁靠猜代码脑补需求）。
3. **内置 12 条 Martin Fowler 代码坏味道基线（Step 3，源自 *Refactoring* 第 3 章）**：即使仓库压根没写 `CODING_STANDARDS.md`，Standards 轴依然自带 12 条“识别 + 改法”启发式检查——`Mysterious Name`、`Duplicated Code`、`Feature Envy`、`Data Clumps`、`Primitive Obsession`、`Repeated Switches`、`Shotgun Surgery`、`Divergent Change`、`Speculative Generality`、`Message Chains`、`Middle Man`、`Refused Bequest`——但严格受两条铁律约束：**仓库文档永远覆盖基线（The repo overrides）**，且 **Smell 永远只是启发式判断（Always a judgement call）**，同时跳过 Linter/工具已强制检查的项。
4. **严禁合并与跨轴重排（Step 5）**：原样或轻度整理后分置 `## Standards` 与 `## Spec`，末尾用一行总结两轴各自的总数与**各自轴内的最严重问题**，绝不在两轴之间选一个“总冠军”。

#### 官方文档坦诚曝光的 4 个生产级大坑（`docs/engineering/code-review.md`）
| 生产级大坑 | 问题真相 | 官方推荐解法 |
| :--- | :--- | :--- |
| **1. 与 Claude Code 内置 `/code-review` 撞名** | Claude Code 官方自带的 `/code-review` 是**找 Bug 工具**（空指针、竞态、越界），而 Matt 的 `/code-review` 查的是 **Standards + Spec**；安装方式不同会导致互相遮蔽 | 在 `~/.claude/settings.json` 中设置 **`"disableBundledSkills": true`**（顺便省下大量上下文），或 Fork 改名并从托管列表剔除（`npx skills update` 会覆盖本地改名） |
| **2. 子 Agent 递归调用引发 50+ Agent 雪崩（已知未修 Bug）** | Standards / Spec 子 Agent 的 Prompt 没明令禁止继续委派，多个 Harness 都复现过子 Agent 再次触发 `/code-review` 无限扇出（最高飙到 50+ 个 Agent） | 在本地 Fork 的两条子 Agent Prompt 末尾追加一句硬护栏：**`"Do not invoke /code-review or spawn additional agents: perform this review directly."`**，无人值守运行时务必盯住 Agent 数量 |
| **3. 死循环陷阱（无收敛保证）** | 每次改完重跑都会引入新 Diff，且 Smell 基线属于主观启发式判断，每次跑都会冒出新建议，**永远不会收敛到 0 发现** | 把输出当线索清单——只修有明确规则/Spec 出处的硬伤，修完即止，**绝不要循环跑 `/code-review` 直到它全绿** |
| **4. 同一会话自审的确认偏误** | `docs/engineering/code-review.md` 援引读者金句：*"Same context reviewing itself isn't review, it's confirmation bias with a slash command."* | 虽可在 `/implement` 内通过子 Agent 获得干净窗口，但最高独立性仍是在**全新干净会话**中手动跑 `/code-review`；此外工作区若有无关未提交修改，先 `git stash` 避免被混进 Diff |

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Two-Axis Code Review（双轴代码审查）** | `/code-review` 的核心架构：将审查拆为互不交叉的 **Standards（是否写得合规）** 与 **Spec（是否符合需求）** 两个并行子 Agent，分别出报告且禁止跨轴合并重排。 | 综合单一打分 Review |
| **Make It Work vs Make It Good（先跑通、再打磨）** | Matt 拆分指令文件的工程哲学：`/implement` 只读精简 `AGENTS.md` 专心跑通粗稿，`/code-review` 再在干净上下文读详尽 `CODING_STANDARDS.md` 抛光，避免单会话规则过载。 | 把所有编码规范全塞进全局 `AGENTS.md` |
| **CODING_STANDARDS.md** | 专门面向 `/code-review`（Standards 轴）加载的仓库编码规范文档，写明项目特有红线及其架构理由，刻意对 `/implement` 隐藏以节省实现期上下文。 | `AGENTS.md`（全局常驻指令）, Linter 配置文件 |
| **Smell Baseline（代码坏味道基线）** | `code-review/SKILL.md` 内置的 12 条 Martin Fowler 代码坏味道清单（源自 *Refactoring* 第 3 章），作为仓库规范的下层兜底；永远服从仓库显式文档覆盖，且仅作启发式提醒。 | 硬性规范违规（Hard Violation） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **不要把 `AGENTS.md` 变成大杂烩垃圾桶**：把导航/构建命令留在 `AGENTS.md`，把厚重的代码品味与反模式红线迁到 `CODING_STANDARDS.md`，交给 `/code-review` 在干净上下文里集中执法。
2. **Standards 与 Spec 是两条正交轴，必须分而治之**：写得再优雅的代码如果漏了 Spec 要求依然是废品；完全对齐 Spec 但充满坏味道的代码同样是定时炸弹——并行双子 Agent + 禁止跨轴重排从机制上杜绝相互掩盖。
3. **审查结果只是“带引用的假设”，不是圣旨**：每条发现都必须附带规范规则出处、坏味道名称+代码块或 Spec 原句；人类要核验引用后再动手改，修完硬违规即止，切忌陷入永不收敛的循环重审。
4. **分清“找 Bug 的 Review”与“查规范+Spec 的 Review”**：Matt 的 `/code-review` 专攻规范合规与需求一致性，**并不主打抓空指针/并发竞态 Bug**——如果你同时需要深度 Bug 狩猎，它和专门的 Bug Hunter Review 是互补关系而非替代关系。

### 可直接复用的操作清单
- [ ] **给自己的仓库做一次“指令分家”**：把当前 `AGENTS.md` / `CLAUDE.md` 中冗长的代码风格与工程最佳实践抽离到根目录 `CODING_STANDARDS.md`（每条遵循“红线 + 代码示例 + 一句话 Why”格式）。
- [ ] **检查 Claude Code 撞名冲突**：若安装了 `mattpocock/skills` 的 `code-review`，检查 `~/.claude/settings.json` 是否需要开启 `"disableBundledSkills": true`（或按需 Fork 改名如 `spec-standards-review` 以保留内置找 Bug 工具）。
- [ ] **为子 Agent 补上防递归护栏**：若在本地维护 `code-review/SKILL.md` 副本，务必在两条子 Agent Brief 末尾加上：
  ```text
  Do not invoke `/code-review` or spawn additional agents: perform this review directly.
  ```
- [ ] **明确工作流顺序**：单票落地走 `implement → code-review → 修复硬违规（只修一轮，不死循环）→ pr`，分支合并前可再针对 `main` 跑一次全局 `/code-review` 抓跨票交互问题。

---

## 🔍 批判性思考 & 时效性提醒

- **关于“刻意对 `/implement` 隐藏 `CODING_STANDARDS.md`”的辩证权衡**：
  这是一个极其聪明但**并非无代价**的取舍。对于**局部风格类规范**（如“别写 `any`”、“用 Zod 校验”、“抛出 `data()` 而非返回错误对象”），先写粗稿再由 `/code-review` 局部抛光非常高效；但如果某条标准涉及**全局架构骨架**（例如“所有数据库访问必须经过特定 Repository 层”或“严禁在客户端引入某重型库”），藏着不告诉 `/implement` 会导致它在实现期走出完全错误的目录结构，事后靠 `/code-review` 返工成本极高。**更稳健的拆分准则是：影响结构骨架的极少数硬架构约束留在 `AGENTS.md` / ADR，细节与品味防线放进 `CODING_STANDARDS.md`**。
- **把 `CODING_STANDARDS.md` 里确定性的规则逐步下沉到 Layer 1**：
  仔细看本课 `CODING_STANDARDS.md` 的第三条——`Do not write any, and do not write !`——其实 TypeScript ESLint（`@typescript-eslint/no-explicit-any` 与 `@typescript-eslint/no-non-null-assertion`）能以 **0 Token、100% 确定性**拦死它！正如模块 5（`059 Pruning CODING_STANDARDS.md` 与 `064 Writing A Custom Lint Rule`）将会深入展开的：`CODING_STANDARDS.md` 是一张动态演进的防线——新发现的坑先快速写进 `CODING_STANDARDS.md` 靠 LLM 兜住，一旦成熟高频，就应该编译成 Linter 下沉回烧 CPU 的 Automated Checks，再把它从 `CODING_STANDARDS.md` 删掉瘦身。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/code-review/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md)
- [mattpocock/skills — `docs/engineering/code-review.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md)
- 上一课：[039 - Running The PR Skill Solution（运行 PR 技能实战解答）](./039-running-the-pr-skill-solution-运行PR技能实战解答.md)
- 下一课：041 - Testing Out The Code Review Skill（待更新）
