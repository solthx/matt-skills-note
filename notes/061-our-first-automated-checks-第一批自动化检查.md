# 061 - Our First Automated Checks（第一批自动化检查）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `061 Our First Automated Checks.mp4` |
| **视频时长** | `04:02` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/clear`、Husky (`pre-commit`)、`lint-staged`、Prettier、自定义 Token 计数脚本（`bytes / 4`） |
| **前置 / 关联课次** | 上一课：[060 Pruning CODING_STANDARDS.md Solution（实战解答）](./060-pruning-coding-standards-solution-精简编码规范文档实战解答.md) ｜ 下一课：[062 Our First Automated Checks Solution（第一批自动化检查实战解答）](./062-our-first-automated-checks-solution-第一批自动化检查实战解答.md) |
| **一句话结论（TL;DR）** | 确立给 Coding Agent 搭建第一批自动化检查的三条反直觉工程决策：**① 代码质量检查放 `pre-commit` 而非逐文件编辑钩子（避免重构中间态狂喷噪声耗 Token）**；**② 打破“只有现成 Linter 才算检查”的思维，手写 Matt 几乎所有仓库必配的「单文件 `<= 5,000` tokens（`bytes / 4`）自定义脚本」且报错必带拆分指南**；**③ 严守 `pre-commit` 总耗时 `< 3 秒` 的延迟铁预算**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长 `04:02`，本质是一节**高含金量架构决策讲解 + 练习起手 Prompt 布置短片**。视频内容由四块组成：回顾 `060` 产出的 Secret Gist、用一条时间轴图示讲透「为什么选 `pre-commit` 而非 `per-edit` 钩子」、引出自定义 `5,000` Token 文件大小脚本、以及 `/clear` 后输入 Prompt（并未执行，真正落地执行、脚本源码、耗时压测与 `HUSKY=0` 软硬门禁实演全在下一课 [062](./062-our-first-automated-checks-solution-第一批自动化检查实战解答.md)）。
- 对高频使用 Claude Code / Codex 的工程师而言，本笔记已无损还原全部理念、时间轴逻辑与完整 Prompt 原文，**看完即可直接跳过原视频**，把视频观看时间留给含金量拉满的实战课 [062](./062-our-first-automated-checks-solution-第一批自动化检查实战解答.md)。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:10` | 快速回顾 `060` 产出的 Secret Gist（`lint-rules-plan.md`） | 计划要点已完整收录在下文 |
| `00:11–01:28` | `File Edit × 4 → Commit` 时间轴：为何 **Pre-Commit Hook** 碾压 **Per-Edit Hook** | 核心推理在下文已用文字与图示 100% 还原；仅想听 Matt 1 分钟口播强调可跳看 |
| `01:28–02:51` | 跳出现成 Linter 思维：引入「单文件 `<= 5,000` tokens」自定义检查脚本 | 失效机理（`10k` 大文件迫使 Agent 盲目 `grep`）与三大验收目标已完整拆解 |
| `02:51–04:02` | `/clear` 后输入精确 Prompt + 抛出 **`< 3 秒` pre-commit 耗时红线** | 完整 Prompt 原文已逐字抄录在下文，直接跳转 `062` 看落地效果更高效 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走这 4 分钟核心设计与练习布置的全部信息量。

- **背景与要解决的问题**：接 [060](./060-pruning-coding-standards-solution-精简编码规范文档实战解答.md) 存好的 Secret Gist（`lint-rules-plan.md`），仓库当时“零 ESLint、零 pre-commit、零 CI”，且 37 个文件未过 Prettier。本课决定先落地第一批自动化检查（Prettier + 一个超实用自定义检查），并把 ESLint 留给后续课次。
- **核心观点与判断法则**：
  1. **为什么代码质量检查应该跑在 `pre-commit`，而不是 `per-edit`（每次编辑文件）钩子**：
     - 很多 Coding Harness 支持在 Agent 每次修改文件后触发钩子，但在跨文件大规模重构时，Agent 连续做几十次中间态编辑，**它自己心里很清楚当前文件暂时是半残状态**；
     - 每改一次就跑一遍检查，既拖慢节奏，又把大量无意义的中间态报错塞进上下文烧 Token；
     - 相反，指示 Agent 在完成一个逻辑单元后提交，把检查收口在 **Git `pre-commit` 钩子**，才能在正确时机一次性交付高信噪比反馈。
  2. **打破“只有 ESLint 才叫自动化检查”的刻板印象**：
     - Linter 本质上只是一个**读取代码并做出确定性判断的 CLI 脚本**——你可以用几十行 Node/Bash 脚本检查任何对你代码库重要的结构不变量。
  3. **Matt 几乎每个仓库都必装的自定义检查：暂存文件 `<= 5,000` Tokens 上限**：
     - **病根**：随着项目长大，Agent 极容易写出 `10,000` token 级别的巨型文件；当文件大到无法舒适地整篇读入上下文时，Agent 会被迫退化为用 `grep` 做局部碎片搜索来**盲猜**文件内部结构，质量断崖式下跌；
     - **解法**：只扫 **staged（已暂存）** 文件，用极低成本的 **`bytes / 4`** 估算 Token 数（免去引入沉重 Tokenizer 依赖），超过 `5,000` tokens 直接报错；
     - **关键设计**：报错不能只甩一句 `File too big`，而必须**直接输出给 Agent 看的“如何拆分该文件”的行动指南**。
  4. **Pre-commit 延迟铁预算：严格 `< 3 秒`**：
     - 绝不能让 pre-commit 钩子慢到拖垮人机迭代节奏；如果 Agent 把耗时更长的检查塞了进去，必须毫不留情地让它裁掉。
- **最容易漏掉的隐形细节 / 金句**：单文件 `5,000` token 限制**不是为了人类可读性，而是为了保护 Agent 的「整文件读取能力（whole-file read）」**——一旦文件超过舒适读取阈值，Agent 从“读全文理解架构”退化成“靠 `grep` 盲人摸象”，Bug 率和重复造轮子概率就会飙升。

---

## 🧠 核心脉络与深度拆解

### 1. 承接 Gist 路线图：先把 Prettier 护栏接通，ESLint 往后放（`00:00–00:10`）
Matt 打开 `060` 存好的 Secret Gist（`https://gist.github.com/mattpocock/9ccd6319bb565428e01ceeaa9fbd0514`，`lint-rules-plan.md`）：
- Gist 头部记录着仓库当时赤裸裸的现状：*"The repo had no ESLint, no pre-commit hook and no CI when this was written."*
- 既定 4 步路线中，第一步就是 **Prettier + Pre-commit Guardrail**：
  - `.prettierrc` 早就在仓库里定义了 6 条格式规则（2 空格、分号、80 字符折行、尾逗号、双引号、去尾空格与末尾换行），只是从未接线，导致 `app/` 中已有 **37 个文件**不合规；
  - 方案：加 `format:check` 与 `format` 脚本 → 跑一次 `npm run format` 并**单独提交**（避免把格式 Diff 和功能代码混成一团）→ 接入 Husky `pre-commit`；
  - Gist 第 2 节的整套 ESLint 生态（`typescript-eslint`、`react-hooks`、`jsx-a11y`、`simple-import-sort`、`@vitest/eslint-plugin`、`sonarjs` 等）则有意延迟到后续课次逐步装配。

### 2. 触发时机之争：为什么 Pre-Commit Hook 完胜 Per-Edit Hook（`00:10–01:28`）
课程用一条极其直观的工程时间轴对比两种挂钩策略：

```text
❌ Per-Edit Hook（每次工具编辑文件后立刻触发）
[File Edit] ──► (报半成品错! 烧Token) ──► [File Edit] ──► (又报半成品错!) ──► [File Edit] ──► [Commit]

✅ Pre-Commit Hook（逻辑单元完成、发起提交时批量触发）
[File Edit] ──► [File Edit] ──► [File Edit] ──► [File Edit] ──► [Commit] ──► 统一执行快检（< 3s）
```

- **逐编辑钩子（`PostToolUse` / per-edit hook）的三大硬伤**：
  1. **拖慢速度（Slower）**：每次改 3 行代码都冷启动一次 Linter/Formatter；
  2. **高噪声（Noisy）**：做跨文件重构时，你先改完 A 文件的导出签名、还没来得及改 B 文件的调用方，钩子就急着跳出来报错；
  3. **低 Token 效率（Token-inefficient）**：Agent 自己已经知道代码处于重构中途，往上下文里硬塞中间态报错纯属干扰注意力。
- **Pre-Commit 钩子的胜出逻辑**：
  - 提交点天然对应一个“逻辑完整的最小交付单元”；在这里把所有暂存文件的检查打包执行，才能在**恰当时机送达恰当反馈（right information at the right time）**。

### 3. 超越现成 Linter：自定义 `5,000` Token 单文件守卫（`01:28–02:51`）
这是本课最具启发性的思维升级：**不要把 Automated Checks 狭隘地等同于 ESLint / Prettier**。任何读取代码并输出确定性退出码的 CLI 脚本，都是你的定制 Linter。

- **为什么是 `5,000` Tokens（而非固定行数）？**
  - 文件对 Agent 造成的实际压力不是“行数”，而是 **Token 占用**（同样 400 行，密集 JSON/长 JSX 与稀疏空行代码消耗天差地别）；
  - 当一个文件膨胀到 `10,000` tokens 以上，Agent 不敢也不愿把它整篇读进上下文，只好不断发起 `grep` 局部搜片段，极易漏看同一文件里的既有 helper 或隐含状态；
  - 把红线卡在 `5,000` tokens（用超廉价的 `bytes / 4` 约等于 `~20 KB`），既不引入沉重的 `tiktoken` 依赖，又能把每个文件稳稳锁在 Agent 一眼看完的舒适区内。
- **本课布置给 Agent 的三个明确目标**：
  1. 配置好 Husky `pre-commit` 钩子；
  2. 接通 Prettier 并在 `pre-commit` 里检查格式；
  3. 编写一个自定义脚本，扫描所有 **staged 文件**，凡超过 `5,000` tokens 即报错并输出**拆分指导文案**。

### 4. Prompt 构造要点与 `3 秒` 延迟预算（`02:51–04:02`）
Matt 先 `/clear` 清空旧会话，直接把 `060` 存好的 Gist URL 贴进全新 Claude Code 会话作为起点，并在 Prompt 里同时钉死三个细节：
1. **廉价计算公式**：明确告诉 Agent 用 `bytes / 4` 估算即可，防止它自作聪明去装一堆重型 Tokenizer 包；
2. **报错即指南**：要求脚本超限时不仅报错退出，还要告诉未来的 Agent **怎么拆分这个文件**；
3. **严格 `< 3 秒` 预算**：向读者强调验收红线——pre-commit 跑太久会摧毁开发体验，如果 Agent 把耗时长的检查塞进去了，必须果断让它删出去（下一课 `062` 马上就会现场演练如何把 `13.9s` 的钩子砍回 `< 3s`！）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实起手 Prompt 原文（`02:41–03:39`）

> *(注：Matt 在 `03:07` 口播时曾短暂口误说出 "5,500 tokens"，随后在 `03:12–03:23` 实际键入并确认的阈值均为 `5,000` tokens。)*

```text
https://gist.github.com/mattpocock/9ccd6319bb565428e01ceeaa9fbd0514 I want you to create a precommit hook that checks for prettier like we have described in the gist. Also, in this precommit hook, I want you to write a custom script that checks whether the file is over five thousand tokens. If it's over five thousand tokens, we should error and provide some guidance to the agent on how it should split up that file. You can use a cheap calculation to determine the tokens, such as bytes divided by four.
```

### 输入 Gist 关键片段对比（`lint-rules-plan.md`）

```markdown
1. Prettier and the guardrail
- Add "format:check": "prettier --check ." and "format": "prettier --write .".
- Run `npm run format` once and commit it on its own.
- Add `format:check` and `lint` to `npm run check`.
- Add a Husky pre-commit hook that runs `npm run check` (`setup-pre-commit` skill does this).
  Consider a CI workflow that runs the same command.
```

> ⚠️ **暗藏伏笔（下一课 `062` 立刻爆发）**：注意 Gist 原文建议“让 Husky pre-commit 跑全量 `npm run check`”——Claude Code 下一课会老老实实按 Gist 照办，结果把钩子撑到了 `13.9` 秒，逼出 Matt 的 `< 3 秒` 延迟预算实战纠偏！

### 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库全量目录（`skills/engineering/`、`skills/misc/`）：
- **Gist 提到的 `setup-pre-commit` 并不存在于公开 `mattpocock/skills` 仓库**：这也印证了一个务实原则——配置 Husky + `lint-staged` + 几十行自定义检查脚本，本身就是前沿模型拿手好戏，**根本不需要专门维护一个 Skill**，一份清晰的 4 句话 Prompt 就足够稳定落地。
- **区分两类钩子（对照 [`skills/misc/git-guardrails-claude-code/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/misc/git-guardrails-claude-code/SKILL.md)）**：
  - 官方仓库在 `misc/` 里**确实**用到了 Claude Code 的 **`PreToolUse` 钩子**，但它只用于拦截**不可逆的破坏性操作**（`git push`、`git reset --hard`、`git clean -f`、`git branch -D`、`git checkout .`）；
  - 这与本课“不要用每步编辑钩子跑 Linter”并不矛盾，反而形成清晰的钩子分层哲学：**高危破坏拦截用 `PreToolUse` 事前硬拦；代码质量检验用 Git `pre-commit` 在提交边界批量执行**。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Pre-Commit vs Per-Edit Hook（提交前钩子 vs 逐编辑钩子）** | 两种触发代码检查的时机选择：将质量校验挂载在逻辑单元完成时的 Git `pre-commit`（批处理、高信噪比、省 Token），而非 Agent 每次改文件即触发的 `PostToolUse` 钩子（在跨文件重构中间态制造大量无效报错）。 | `PreToolUse` 安全拦截钩子（后者用于阻断 `git push`/`reset --hard` 等破坏命令） |
| **Per-File Token Limit（单文件 5,000 Token 上限检查）** | 通过极廉价计算（`bytes / 4`）限制每个暂存文件不超过 `5,000` tokens（约 20 KB）的自定义确定性脚本，防止生成迫使 Agent 退化为局部 `grep` 盲猜的巨型文件，并在超限时直接打印拆分指导。 | 机械按行数（`max-lines`）全局报错 |
| **3-Second Pre-Commit Budget（Pre-Commit 3 秒延迟预算）** | 本地 `pre-commit` 钩子的严格性能红线：全部检查必须在 3 秒内跑完，确保频繁提交无摩擦；超预算的重型检查应移出本地钩子交由 CI 承担。 | 把全套 `tsc` + 全量单测硬塞进 `pre-commit` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **不要把代码质量检查挂在 Agent 的每次文件编辑钩子上**：重构过程中的中间态天然是不完整的，在 `per-edit` 报错只会浪费时间与上下文 Token；把反馈收口到 `pre-commit` 才是高 Token 效率设计。
2. **自定义 50 行脚本往往比装 10 个通用 ESLint 插件更有杠杆**：尤其是 `<= 5,000` tokens（`bytes / 4`）文件上限检查，直击 Coding Agent 上下文读取上限的核心痛点。
3. **检查脚本的报错文案是给 Agent 读的 UI**：永远不要只输出 `Error: limit exceeded`，而要在 stderr 里写清**触发原因 + 针对本仓库目录结构的拆分建议**。
4. **守住 `3 秒` 延迟预算**：过慢的本地钩子最终只会导致人和 Agent 疯狂敲 `--no-verify` 彻底架空防线。

### 可直接复用的操作清单
- [ ] 检查自己正在用的 Claude Code / Cursor Hooks：如果你在 `PostToolUse`（每次 Edit/Write）里挂了全量 `tsc` 或慢速 ESLint，考虑迁回 Git `pre-commit`（`lint-staged`）。
- [ ] 准备在仓库中落地“格式化检查 + `5,000` token 单文件检查”，可直接复用下方 Prompt 模板（下一课 `062` 将展示完整落地结果与踩坑修正）：

```text
请为本仓库配置基于 Husky + lint-staged 的 Git pre-commit 钩子，满足以下 4 条硬约束：
1. 对暂存文件执行格式化检查（Prettier / Biome / oxfmt，按本仓库已有配置）；
2. 编写一个自定义脚本，按 `bytes / 4` 估算每个暂存文件（排除 lockfile、生成目录与二进制文件）的 Token 数；超过 5,000 tokens 时报错退出，并在 stderr 输出贴合本仓库目录结构的具体拆分指南；
3. 整个 pre-commit 钩子耗时必须严格控制在 3 秒以内（不要把全量 typecheck 或慢速测试塞进 pre-commit）；
4. 如需全仓首次格式化，请将“钩子配置提交”与“一次性格式化提交”严格拆分为两个独立 Commit。
```

---

## 🔍 批判性思考 & 时效性提醒

- **适用边界 / 过度工程化警示**：
  - **哪些文件天然应该豁免 `5,000` token 检查？** 自动生成文件（`package-lock.json`、`pnpm-lock.yaml`、Drizzle/Prisma 迁移与生成的类型文件、OpenAPI 生成客户端、大型静态 SVG/fixture JSON）以及图片/字体等二进制资产，务必在脚本中显式排除，否则第一次跑就会误伤一片。
  - **非 ASCII 代码（如含大量中文文案/i18n 词典的源码）**：`bytes / 4` 对纯英文 TypeScript 代码极其精准（1 token ≈ 3.5–4 bytes），但 UTF-8 中文每字占 3 bytes，在主流 BPE Tokenizer 里约 1–1.5 token/字，`bytes / 4` 反而偏宽松；不过作为防止超大文件的粗粒度工程护栏，这一偏差完全可接受，不必为此引入重型 Tokenizer。
- **反模式与实战隐患**：
  - **Pre-commit 做 `prettier --check` 还是 `prettier --write`？** 本课选用 `--check`（不合规即失败提示），好处是不会在提交瞬间静默篡改暂存区引发意外 Diff；但缺点是 Agent 需要额外多跑一次 `npm run format` 再重提。若你的团队更看重零往返摩擦，也可以在 `lint-staged` 里用 `prettier --write` 自动修格式，但**自定义结构检查（如 5k token）必须保持只读报错**，绝不能自动乱拆文件。
- **时效性与生态演进**：
  - 有人会问：“2026–2027 年的模型上下文窗口已经动辄 200k–1M，为什么还要限制单文件 `5,000` tokens？”答案恰恰来自本系列 [019](./019-the-limits-of-one-session-单次会话的上下文极限.md) 的 **Dumb Zone** 与 **Smart Zone** 理论：标称窗口变大不等于“在 15,000 token 的单文件里编辑不出错”——大文件本身往往意味着高耦合、低内聚，而且绝大多数 Coding Agent 的 Read 工具默认按行数/字节分片截断读取（例如一次读 2,000 行或一定字节上限），把单文件卡在 `<= 5,000` tokens 依然是保证 Agent **一次完整读入、零截断、零盲猜**的高性价比铁律。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/misc/git-guardrails-claude-code/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/misc/git-guardrails-claude-code/SKILL.md)
- 上一课：[060 - Pruning CODING_STANDARDS.md Solution（精简编码规范文档实战解答）](./060-pruning-coding-standards-solution-精简编码规范文档实战解答.md)
- 下一课：[062 - Our First Automated Checks Solution（第一批自动化检查实战解答）](./062-our-first-automated-checks-solution-第一批自动化检查实战解答.md)
