# 016 - Pruning ADRs（精简 ADR）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `016 Pruning ADRs.mp4` |
| **视频时长** | `01:31` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/grill-with-docs`、`domain-modeling`（`SKILL.md` / `ADR-FORMAT.md`）、`npm run reset`（`seed-adr-pile`） |
| **前置 / 关联课次** | 上一课：[015 Pruning the Glossary Solution](./015-pruning-the-glossary-solution-精简术语表实战解答.md) ｜ 下一课：[017 Pruning ADRs Solution](./017-pruning-adrs-solution-精简ADR实战解答.md) |
| **一句话结论（TL;DR）** | 一节 1 分半的**练习布置短片**：将修剪思维从 `GLOSSARY.md` 延伸到膨胀的 `docs/adr/` 目录，重申 ADR 必须同时满足的「三门槛」，并抛出「直接删除（Delete）vs 标记弃用（Deprecate）」的抉择；全部硬核实战与反转都在下一课 `017`，本视频可直接跳过。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 与 `014 Pruning the Glossary` 一样，本课是标准的 **Problem / Exercise Brief（练习布置）** 短片，全长仅 `01:31`，没有任何人机交互演示、diff 审阅或排坑过程。
- 视频做的全部内容只有四步：① 用一句幽默过渡承接上节（既然精简术语表很爽，那面对“一大堆热气腾腾的 ADR”怎么办）；② 运行 `npm run reset` 选 `seed-adr-pile` 向 `docs/adr/` 注入 11 份预埋 ADR；③ 打开 `domain-modeling/SKILL.md` 复读一遍 ADR 三门槛；④ 抛出删除 vs 弃用的概念，在新会话敲下 `/grill-with-docs` 交由读者动手练习。
- **直接跳过原视频**，花 60 秒扫完下方 11 份预埋文件列表与判断框架，立即进入 [017 Pruning ADRs Solution](./017-pruning-adrs-solution-精简ADR实战解答.md) 看真正的高能博弈即可。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:24` | 承接上节并运行 `npm run reset` 切到 `seed-adr-pile` | 纯课程仓库环境重置操作，11 份 ADR 清单已完整列在下方 |
| `00:24–01:14` | 复读 `domain-modeling/SKILL.md` 的 ADR 三门槛 + 对比 Delete 与 Deprecate | 核心定义与最新官方源码的锋利修正（弃用陷阱）已全量整理在下文 |
| `01:14–01:31` | 打开空会话键入 `/grill-with-docs` 布置练习 | 实操解答全在 `017`，无需单独回看 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——本课本身仅 1 分半，花 60 秒读完以下内容已 100% 覆盖原片信息量。

- **背景与要解决的问题**：经过多轮迭代后，仓库的 `docs/adr/` 往往会像 `GLOSSARY.md` 一样堆积成“一大堆过时或琐碎的 ADR（a huge steaming pile of ADRs）”，污染后续 Coding Agent 的决策上下文。课程通过 `seed-adr-pile` 预埋了 11 份良莠不齐的 ADR（`0001`–`0011`），要求用一次干净的 `/grill-with-docs` 会话完成全面瘦身。
- **核心观点与判断法则**：
  1. **用「ADR 三门槛」逐条过筛（缺一不可）**：只有同时满足 **① 难逆转（Hard to reverse）**、**② 无上下文会令人困惑（Surprising without context）**、**③ 存在真实权衡（Result of a real trade-off）** 的记录才配留在 `docs/adr/`，漏掉任意一条就应该踢掉。
  2. **把“直接删除 ADR”正常化**：Matt 明确表态，整文件删掉不再达标或已失效的 ADR 是 **完全正常的（totally fine）**，没必要出于囤积心理把所有历史文件永远留在目录里。
  3. **Delete vs. Deprecate 的初步区分**：本课先把两种处置手段摆上台面——不该存在的直接删，曾经真实生效后来又改弦更张的可以考虑标记 Deprecate 以保留脉络（**但注意**：在下一课 `017` 和最新官方 `ADR-FORMAT.md` 中，这一判断会被进一步锐化——**留在目录里的 Deprecated/Superseded ADR 对 Agent 是危险陷阱，应直接删除旧文件并把放弃的方案写进新 ADR 的 `Considered Options`**）。
- **本课练习任务**：执行 `npm run reset` 选择 `seed-adr-pile`（载入 `0001`–`0011` 共 11 份 ADR），在 `0%` 上下文的全新会话中运行 `/grill-with-docs`，对照真实代码逐条拿三门槛审计，拍板删除或弃用。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么 `docs/adr/` 同样需要定期 Pruning？（`00:00–00:24`）
- 与 `GLOSSARY.md` 类似，ADR 目录在真实项目里会遭遇两种熵增：
  1. **注水型垃圾 ADR**：团队或 Agent 把毫无门槛的工具/格式偏好（如 `0007` 选 `lucide-react`、`0011` 用 Prettier）也当成架构决策塞进 `docs/adr/`；
  2. **腐烂型过时 ADR**：代码早就演进了（例如换掉了 IP 查询方案、接上了正式邮件服务商），但旧 ADR 还大喇喇地躺在目录里，持续给新开会话的 Coding Agent 注入错误前提。
- 课程通过 `seed-adr-pile` 刻意在 `docs/adr/` 塞入 **11 份混合质量的文件**，涵盖真正的硬核业务不变量（`0001`–`0004`）、核心底层选型（`0005`–`0006`、`0009`）、琐碎偏好（`0007`、`0011`）以及已被代码推翻的过时记录（`0008`、`0010`）。

### 2. 重申三门槛：审计每一份 ADR 的唯一尺子（`00:24–00:44`）
Matt 打开 `.agents/skills/domain-modeling/SKILL.md`（`### Offer ADRs sparingly`），再次把准入红线钉死：
1. **Hard to reverse（难以逆转）**：以后改主意的迁移成本是否足够高？
2. **Surprising without context（无上下文会困惑）**：半年后的读者或失忆的 Agent 看到代码时，会不会纳闷“他们当初为什么这么写”？
3. **The result of a real trade-off（真实权衡的结果）**：当时是否真的存在互相竞争的备选方案，并基于明确理由选了其一？

> 只要三项里有任何一项不成立，这份 ADR 就不该存在（*If any of the three is missing, skip the ADR*）。

### 3. 两种处置方式与练习动作（`00:44–01:31`）
- **方案 A：Delete wholesale（整文件删除）**——打破“文档只能增不能删”的心理惯性。
- **方案 B：Deprecate（标记弃用）**——当某决策曾经有效、后来改成了别的做法，且你仍想保留历史演进脉络时，标记它已不再代表现行代码。
- **练习起手式**：开启一个全新空会话（`0%` context），使用 `/grill-with-docs` 让 Agent 对照代码与三门槛审视全部 11 份 ADR，由工程师逐条拍板去留。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中预埋的 11 份 ADR 清单（`seed-adr-pile`）

运行 `npm run reset` 并选择 `seed-adr-pile` 后，`docs/adr/` 目录包含以下 11 份文件（读者可先试着用三门槛盲猜哪些该删、哪些该留，再对照 `017` 验证）：

```text
docs/adr/
├── 0001-approving-a-refund-request-keeps-progress.md      # 退款保留进度
├── 0002-an-enrollment-ends-at-approval.md                 # 审批瞬间收回 Enrollment
├── 0003-team-licence-refunds-are-all-or-nothing.md        # Team Licence 全额退与冻结
├── 0004-an-enrollment-is-not-tied-to-a-purchase.md        # Enrollment 与 Purchase 解耦
├── 0005-store-money-as-integer-cents.md                   # 金额按整数美分存储
├── 0006-one-sqlite-file-through-drizzle.md                # 单 SQLite + Drizzle 方案
├── 0007-use-lucide-react-for-icons.md                     # ❓ 图标库用 lucide-react
├── 0008-look-up-unknown-countries-with-ip-api.md          # ❓ 未知国家查 ip-api.com
├── 0009-record-the-buyers-country-on-the-purchase.md      # 购买记录固化买家国家
├── 0010-refund-emails-go-to-the-server-log.md             # ❓ 退款邮件打进服务端日志
└── 0011-use-prettier-and-leave-its-settings-alone.md      # ❓ 使用 Prettier 且别改配置
```

### 2. 课中展示的 `domain-modeling/SKILL.md` 核心片段

```markdown
### Offer ADRs sparingly

Only offer to create an ADR when all three are true:

1. **Hard to reverse**: the cost of changing your mind later is meaningful
2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and you picked one for specific reasons

If any of the three is missing, skip the ADR. Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md).
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新版 `skills/engineering/domain-modeling/ADR-FORMAT.md` 与 `SKILL.md`：
- **三门槛条款逐字一致**：`SKILL.md` 中 `### Offer ADRs sparingly` 与视频屏幕所示内容完全一致。
- **「删除 vs 弃用」已被官方源码彻底拍板（重要演进！）**：在本课（`016`）中，Matt 还把 Deprecate 当成与 Delete 并列的可选项介绍给学员思考；但在最新 `ADR-FORMAT.md` 的 `## When a decision changes` 中，官方已直接固化了 `017` 中讨论出的更锋利规则：
  > *"The code says what the app does, and stays the source of truth for it. An ADR adds why. When the code moves on from an ADR, write a new ADR for the new decision, list the old approach in its Considered Options ('we did this, and dropped it, because...'), and **delete the old ADR**. Git keeps it. Also delete any ADR that fails the bar below."*
- **明确列出 7 类合格 ADR 范例**：最新版 `ADR-FORMAT.md` 新增 `### What qualifies`（架构形态、上下文集成模式、高锁定技术栈、边界与“明确不做”的决定、刻意偏离常规的方案、代码中不可见的外部合规/SLA 约束、非显而易见的被拒方案），比视频里仅看三条抽象原则更易落地判断。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **ADR Pruning（ADR 修剪）** | 定期对照真实代码与三门槛审计 `docs/adr/`，清除琐碎、过时或已被推翻的决策文件，保持上下文高信噪比。 | `Doc Cleanup` |
| **Three-Part ADR Test（ADR 三门槛）** | 决定一条记录是否配进 `docs/adr/` 的三条合取条件：`Hard to reverse` ∧ `Surprising without context` ∧ `Result of a real trade-off`。 | 泛泛的“重要决策” |
| **Deprecate vs. Delete（弃用与删除）** | 处理过时 ADR 的两种策略；在 Coding Agent 工作流中，默认优先删除旧文件并用新 ADR 的 `Considered Options` 记录放弃原因，避免弃用文件误导 Agent。 | `Archive Folder`（仍易被 Agent 检索误读） |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **ADR 目录和 `GLOSSARY.md` 一样会腐烂**：只要不定期拿真实代码反查，ADR 目录迟早沦为过时承诺与琐碎规范的堆放处，反向污染 Agent 的判断。
2. **删掉不合格的 ADR 是健康信号，不是破坏历史**：Git 提交历史天然就是最安全的归档系统，没必要让失效文件继续占据工作树。
3. **三门槛必须“全满足”而非“三选一”**：哪怕某个选择做过选型对比（比如 `lucide-react` 对比过 Heroicons 和 Phosphor），只要容易替换且毫无意外感，依然不配占一份 ADR。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 在自己的仓库开启全新空会话，用 `/grill-with-docs` 对现有 `docs/adr/` 做一次全量体检。
- [ ] 要求 Agent **先对照真实代码**核查每份 ADR 是否已经过时，再逐条核对三门槛：

```text
/grill-with-docs 帮我审计 docs/adr/ 下现有的全部 ADR：
1. 先逐一对照当前真实代码，揪出前提已经过时或已被代码推翻的 ADR；
2. 用三门槛（Hard to reverse / Surprising without context / Real trade-off）逐条过筛，挑出不够格的琐碎文档；
3. 先列出逐条处置建议并和我对齐“删除 vs 写新 ADR 替代”的规则，不要直接修改文件。
```

---

## 🔍 批判性思考 & 时效性提醒

- **为什么“传统人类团队的 ADR 不可变教条”在 Agent 时代反而是毒药？**
  传统架构书籍（如 Michael Nygard 的经典 ADR 规范）通常要求旧 ADR **只追加不删除**，通过 `Status: Superseded by 0012` 保留在 `docs/adr/` 里。这套做法在人类浏览 Wiki 时没问题，但对 **Coding Agent** 是一场灾难——Agent 做 `rg`/`glob` 检索目录时，极易把过时 ADR 里的规则当成当前系统约束来执行。因此本课与 `017` 对 ADR 生命周期的“去留重构”，本质上是面向 Agent 检索特性的现代适配。
- **练习设计的教学意图**：Matt 在本课故意保留了 `Delete vs Deprecate` 的开放悬念，让学员先带着直觉去和 `/grill-with-docs` 碰撞，再在下一课 `017` 通过 Claude 的反驳建立深刻体感。如果你已经习惯高频使用 Agent，直接跳过练习看 `017` 即可立刻拿走最终规则。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/domain-modeling/ADR-FORMAT.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/ADR-FORMAT.md)
- [mattpocock/skills — `skills/engineering/domain-modeling/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md)
- 上一课：[015 - Pruning the Glossary Solution（精简术语表实战解答）](./015-pruning-the-glossary-solution-精简术语表实战解答.md)
- 下一课：[017 - Pruning ADRs Solution（精简 ADR 实战解答）](./017-pruning-adrs-solution-精简ADR实战解答.md)
