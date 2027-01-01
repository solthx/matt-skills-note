# 082 - Retro A Run Solution（自主工厂运行复盘实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `082 Retro A Run Solution.mp4` |
| **视频时长** | `08:46` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/retro`, `writing-for-agents`, `oxlint` 自定义规则, `dependency-cruiser`, `AGENTS.md`, `CODING_STANDARDS.md`, PR `#4` |
| **前置 / 关联课次** | 上一课：[081 Retro A Run（对自主工厂运行做复盘）](./081-retro-a-run-对自主工厂运行做复盘.md) ｜ 下一课：083 Explore Before You Commit |
| **一句话结论（TL;DR）** | 教科书级的远程自主工厂 `/retro` 实战与 4 次临场人类纠偏：一次跨 `implement + review` 双日志复盘，挖出评论重复的隐藏代码元凶（改由 `review.ts` 编程拼装单一真相源）、化解 Pre-commit Hook 与 Reviewer 的左右互搏、落地 3 道经红绿验证的新确定性检查（`lint:modules`、`input/no-number-coercion`、`server-code-no-components`）并消除 3 大 CI 重复浪费；**核心必看 4 次精准人工转向**——加大自动审查攻击性、拒绝每次编辑都跑 Hook 坚持 Commit 批处理、推翻保护内联 `why` 注释改为全面迁移进 ADR，以及务实砍掉需加 24 条豁免的边界规则并当场抓包 Agent 偷塞回 `AGENTS.md` 的废指令。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- **强烈建议完整观看这 `08:46`！** 如果说 [080](./080-splitting-build-from-review-solution-分离构建与审查实战解答.md) 展示了自主工厂的“上半身（Build + Review）”，那么本课就是让整座工厂**产生自我进化复利的“大脑与神经闭环”**。
- 对高频 Coding Agent 用户来说，本课有四段完全不可被文字替代的实战品味与高光瞬间：
  1. **用确定性代码而非 Prompt 祈祷消灭 LLM 重复输出**：`/retro` 没去改 Prompt 哀求模型“别重复写”，而是揪出根因（`review.ts` 会静默丢弃 Diff 外的行内评论，逼得模型为了防丢两边各写一遍），直接改为**代码单一真相源**——模型只写 `Fixed`，`review.ts` 自动拼接 `Left`（成功锚定的只给一行指针，被丢弃的才展开全文）！
  2. **Batch-at-Commit vs Per-Edit Hook 哲学（`01:53–02:32`）**：Matt 用 `File Edit × 4 → Commit` 的极简图一针见血否决了“每次改文件前都跑脚本检查”的重噪音建议，清晰划出 Harness Hook 的粒度红线。
  3. **四连发实时 HITL 急停纠偏（`04:36–06:40`）**：哪怕给的是 Opus 5.5 + `auto mode on`，Matt 依然全程盯盘、连续三次中途打断——**推翻 AI 保护 `why` 注释的建议**（坚持产品决策进 ADR，内联 `why` 注释是易过期的代码坏味）、**听到 24 条存量路由撞规立刻止损降级为规范文档**，更在 `06:06` **当场抓包 Claude 竟把刚刚被他否决的“改大文件前先跑脚本”又偷偷写进了 `AGENTS.md`** 并当场勒令改写！
  4. **自动化检查滚雪球效应（`02:49` 金句）**：一旦仓库里有了自定义 Lint、边界和文件系统检查样板，未来的每一次 `/retro` 都会自动把“造确定性检查”当成首选菜单项，实现真正越滚越省心的工程复利。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:19–01:18` | 揭开评论重复的代码级根因 + Matt 批评 Reviewer 不够激进、重申三层防线定位 | **高能开篇**：学会用代码重构代替 Prompt 修补，并重新校准自动审查的“攻击性” |
| `01:18–02:32` | 化解 `5,000` Token Hook 与 Reviewer 范围蔓延冲突 + `File Edit × 4 → Commit` 批处理哲学 | **必看心法**：避开把 Harness Hook 配得太碎导致上下文爆炸的常见深坑 |
| `02:32–04:36` | 8 条 `Rules Wanted` 机械/主观分诊表 + “滚雪球”金句 + 3 大 CI 运行轨迹浪费 | 看懂跨日志复盘如何抓出“重装浏览器 / 盲查库登录 / 多起一个 Worktree 复拍 Before 图”三大隐形烧钱点 |
| `04:36–06:40` | 3 次实时打断纠偏（`why` 注释→ADR、24 路由弃规则、现场抓包 `AGENTS.md` 偷渡） | **全片最值钱 2 分钟**：高水平工程师如何以极低成本拿捏处于 `auto mode` 的顶级模型 |
| `06:40–08:46` | 3 条新检查红绿验证 + PR `#4` 合并 + 批量复盘 10–20 次运行的“生态闭环” | 完整收官整个 Build → Review → Retro 自主工厂飞轮 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 8 分 46 秒硬核实录的全部诊断、决策与代码改造方案。

- **背景与要解决的问题**：把通向 PR `#3` 的两条远程 GitHub Actions Run（`review` `39567711370` + `implement` `39446275038`）一起喂给 `/retro`，同时抛出 3 条人类关注点——评论重复、8 条缺失规范归位、以及运行日志里的低效点，最终将全部工厂升级打包成 PR `#4`（`retro-review-and-checks` → `main`）合入主干。
- **核心观点与判断法则**：
  1. **用确定性代码解决重复，建立单一真相源（Finding #1）**：PR `#3` 评论重复的根因不是模型啰嗦，而是 `review.ts` 会把 Diff 外的评论丢到控制台，模型为了防丢只能把所有发现同时写进 Verdict 和行内评论。解法：`prompt.md` 让模型**只写 `Fixed`**，由 **`review.ts` 编程生成 `Left`**——发成行内评论的只写一行索引（`**title**, at file:line`），被过滤丢弃的才把完整正文塞进 Verdict！
  2. **把自动审查调得“激进且彻底”，人类只做决策**：Matt 批评 Reviewer 太客气（把加深模块、补单测、抽共享组件全留给人），直接把 Reviewer 超时从 `30 → 45` 分钟并改写 `review/prompt.md`，要求自动审查激进重构修复，**只把需要拍板的产品/架构决策留给 Human Review**。
  3. **化解工具链内战 + 坚持 Commit 批处理（Finding #2）**：Pre-commit Hook 逼着 Implementer 在 7 分钟时拆了 1,400 行路由，Reviewer 却把它骂成头号 Scope Creep。解法：在 `CODING_STANDARDS.md` 声明 Hook 强制拆分属于合理范围（用 `git diff --color-moved=plain --color-moved-ws=allow-indentation-change` 审搬移）；同时**否决“每次改文件前先跑 Token 脚本”的噪音指令**（确定性检查应聚合在 Commit 时爆发，只在 `AGENTS.md` 放一行极简预警）。
  4. **把 8 条 `Rules Wanted` 精准分诊，落地 3 道红绿验证的确定性检查（Finding #3）**：
     - **新增确定性检查（3 项）**：① `.dependency-cruiser.cjs` 新增 `server-code-no-components`（**开启覆盖 `import type`**）；② `lint-rules/input.js` 自定义 `oxlint` 规则 `input/no-number-coercion`（封杀对 `formData.get`/`params`/`searchParams` 裸用 `Number()`，放行 `map.get`/`Number("3")`，仅 5 处存量豁免）；③ `scripts/check-module-tests.js`（`npm run lint:modules` 强制每个 `app/modules/<name>/` 必带 `tests/*.test.ts`）。每条都用临时脏文件跑了红绿负向验活！
     - **务实舍弃 1 项自动化检查**：扫描发现竟有 **24 个存量路由**同时导模块和直连 `~/db`，硬上规则会制造巨型豁免表，果断降级留在 `CODING_STANDARDS.md`。
     - **升级 `CODING_STANDARDS.md` 主观规则**：受控表单按实体加 `key`、前后端共用归一化函数；并**推翻 AI 原建议**，将 `"A comment explains why"` 改写成 **`"A decision lives in an ADR, not a comment"`**（把过量内联 `why` 注释标为工作流坏味道并积极清理）。
  5. **跨日志挖出 3 处静默烧钱浪费（Findings #4–#6）**：① 两条 Run 都在半路重装 `agent-browser` 与下载 Chromium → 提前进 GHA Workflow 并缓存 Chrome；② 两条 Run 都从零用 `sqlite3` 拼表、读 `api.switch-user.ts` 摸索怎么登录测试账号 → 在 `docs/agents/agent-browser.md` 加一段 `"Signing in"` 速查与种子用户 ID（如 `user 5`）；③ Reviewer 自己开了个 `git worktree` + 第二台 `5174` 端口服务重拍 PR 早就有的 `before` 截图 → 约束 `review/prompt.md` 只截自己修复改动的图。
- **关键实战纠偏链路回放**：`/retro <review-url> <implement-url>` 吐出 6 大发现 → Matt 追加“加大自动审查激进程度”与“拒绝每次编辑跑脚本” → 批复开独立 PR 并连续 3 次实时拦截（拦截 `why` 注释规则改为 ADR 铁律 → 拦截 24 路由高豁免检查降级进规范 → 现场抓包 Claude 把被否决脚本塞回 `AGENTS.md` 勒令改写成 1 行软预警）→ 全部新检查用临时文件红绿验活 + `674` 测试全绿 → 合并 PR `#4`（`26df204`）完成工厂进化闭环。
- **最容易漏掉的金句**：**“When you start rolling down the automated check hill, because you've got them in your repo, the agent knows that it's on the table.”**（只要你仓库里先立起第一批自定义 Lint/边界检查样板，Agent 在未来每一次复盘里就会自动把“写确定性检查”纳入工具箱，复利越滚越快！）

---

## 🧠 核心脉络与深度拆解

### 1. 起手式与 Finding #1：用代码单一真相源根治评论重复（`00:00–00:37`）
Matt 把两条 Run URL（`39567711370` 与 `39446275038`）传给 `/retro`，口述三点靶向指令：评论总结和行内重复严重、评估把 Review 挖出来的缺失规范收进标准、检查两条 Run 本身的执行低效点。

`/retro` 第一刀就切中了人类靠肉眼很难想到的**代码级根因**：
- **为什么模型把每条未修问题都写了两遍？** 翻看 `review/prompt.md` 第 14–21 行，它要求 Verdict 写出 `"fixed (its commit) or left (its file and line)"`，而与此同时 `review.ts` 会把所有行号不在最终 Diff 里的行内评论直接扔进控制台日志。于是模型“为了确保发现不丢失”，把每条 `Left` 既发成行内评论又完整抄进了 Verdict！
- **架构级解法（代码兜底，而非 Prompt 祈祷）**：
  - **`review/prompt.md`**：让 Agent 在 Verdict 里**只写 `Fixed` 列表**、每轴一行总结以及 `Rules this review wanted`，并声明每条未修发现只发一条行内评论（锚在第一行）；
  - **`review.ts`**：由 TypeScript 代码从结构化 `<comments>` 数组**编程合成 `Left` 区块**——成功挂上 GitHub 行内线程的只输出一行精简索引（`**title**, at file:line`）；唯有因不在 Diff 内而被过滤的评论，才把完整正文打印进 Verdict，彻底既去重又不丢情报！

### 2. 重校准自动审查攻击性：让人类只剩「做决策」（`00:38–01:18`）
回看 PR `#3` 的 `Standards` 未修清单（零测试浅模块 `lesson-viewer`、跨 12 路由重复代码、服务端反向导入 UI 组件、重复的 `SectionCard` 样式），Matt 一针见血指出问题出在三层漏斗的职责错位：
> *"We're not being aggressive enough in automated review, and that means that human review is being slowed down."*

他当场队列追加了一道转向指令：把自动审查调得 **“pretty aggressive, pretty radical”**——只要不需要产品拍板（加深模块、补齐测试、抽公共组件、清重复导入），Reviewer 就应该直接动手修掉提交（后续同步把 Reviewer 超时从 `30` 分钟提到 `45` 分钟），把昂贵的 Human Review 彻底纯化为 **Decisions Only（纯决策审阅）**。

### 3. Finding #2：化解 Hook 与 Reviewer 内战 + Commit 批处理哲学（`01:18–02:32`）
日志还原出一段荒诞的“系统左右互搏”：
1. Implementer 明明先读了 `CODING_STANDARDS.md`，甚至跑了 `wc -c` 测出路由文件约 `13,800` Token，但因为没提前触发阻断，干完 7 分钟活到提交时才被 `scripts/check-file-tokens.js` 拦下，被迫花剩余时间挪了 1,400 行代码；
2. 紧接着冷启动 Reviewer 上场，不知道这是 Pre-commit Hook 逼的，反手把这 1,400 行搬移判成了头号“Scope Creep”罪状，还自己硬写了个排序行对比脚本去猜代码有没有改坏。

`/retro` 给出三管齐下方案，Matt 照单收下两条，但**果断毙掉中间那条**：
- ✅ **采纳 1（`CODING_STANDARDS.md`）**：删掉已被 Hook 机械执法的 `"Keep every file under 5000 tokens"`，替换成真正的主观判断指南——*“被 Token 检查逼出来的拆分在任何 Ticket 里都算范围内；请按代码搬移审阅（确认无行为变化），勿判为 Scope Creep。”*
- ✅ **采纳 2（`review/prompt.md` 导航指针）**：教 Reviewer 用 `git diff --color-moved=plain --color-moved-ws=allow-indentation-change` 替代失真的排序行对比。
- ❌ **否决并改写（`implement/prompt.md`）**：`/retro` 建议给 Implementer 加一句 *“每次改文件前先跑 `node scripts/check-file-tokens.js <file>`”*。Matt 立刻画出工具钩子粒度图反驳：

```text
❌ Per-Edit Hook / Pre-edit Script（太吵、打断思路）：
   File Edit [Check!] ──▶ File Edit [Check!] ──▶ File Edit [Check!] ──▶ File Edit [Check!] ──▶ Commit

✅ Batch-at-Commit（干净聚焦、集中算账）：
   File Edit ──▶ File Edit ──▶ File Edit ──▶ File Edit ──▶ Commit [All Checks Fire!]
```

Matt 坚持**把确定性检查批处理在 Commit 阶段**，只在 `AGENTS.md` 里留一句轻量化预警，让 Agent 动大文件前心里有数即可，绝不给每次文件编辑加脚本负担。

### 4. Finding #3：8 条 `Rules Wanted` 分诊表与检查滚雪球效应（`02:32–03:56`）
严格遵循 `retro/SKILL.md` 的 **Mechanical vs Judgement Call** 铁律，8 条缺失规则被干净切分成四类去向：

| 原缺失规则 | 分类判定 | 最终落点与演变 |
| :--- | :--- | :--- |
| `Server modules don't import from app/components/` | **机械违规** | `.dependency-cruiser.cjs` 新增 `server-code-no-components`（**涵盖 `import type`**；`no-circular` 保持忽略 type-only 循环） |
| `Parse input with zod, not Number()` | **机械违规** | `lint-rules/input.js` 自定义 `oxlint` 规则 `input/no-number-coercion`（仅 5 处存量路由豁免） |
| `A new module ships with tests` | **机械违规** | 新增文件系统检查 `scripts/check-module-tests.js`（接入 `npm run lint:modules`） |
| `A route doesn't query data a module owns` | 机械 → **降级** | 实扫发现 **24 个存量路由**违规，豁免成本过高 → 经 Matt 拍板**放弃自动化检查**，保留在 `CODING_STANDARDS.md` |
| `A controlled form field is keyed by the entity it edits` | **主观判断** | 写入 `CODING_STANDARDS.md` |
| `Client and server share one normalisation` | **主观判断** | 写入 `CODING_STANDARDS.md`（跨端版 `"Derive, do not store"`） |
| `Don't drop a commented design decision silently` | **被推翻重写** | Matt 反转方向：改为 **`"A decision lives in an ADR, not a comment"`**，把内联产品决策注释判为工作流坏味道并积极清除 |
| `Modules take db as a parameter` / `No new lint exemptions` | **不单立规则** | 前者属架构约定进 `app/modules/README.md`；后者 Reviewer 没规则也已抓出（属 No-op，无需堆砌） |

### 5. Findings #4–#6：从 CI 运行轨迹里挖出 3 处“静默受苦”浪费（`03:56–04:36`）
这三条是单看 PR 页面**绝对发现不了**、唯有翻远程 Actions 日志才浮出水面的效率黑洞：
- **Finding #4（两趟都半路装浏览器）**：`implement` 和 `review` 第一次调 `agent-browser` 全报错，两个 Agent 不约而同在宝贵的运行时间里现场 `npm install -g agent-browser && agent-browser install` 下了一整套 Chromium！→ **修法**：提进 `agent-implement.yml`、`agent-review.yml`、`agent-explore.yml` 统一预装并缓存 Chrome，兑现 `docs/agents/agent-browser.md` 里的 `"Once, per machine"`。
- **Finding #5（两趟都从零破译怎么登录测试号）**：两个 Agent 各自跑 `sqlite3 data.db` 连表查学员、翻 `dev-ui.tsx` 和 `api.switch-user.ts`、手拼 `fetch('/api/switch-user', ...)` 还得 `sleep 8` 等服务起。→ **修法**：在 `docs/agents/agent-browser.md` 加一段极短的 `"Signing in"` 导航速查（给好切号代码片段与各角色种子 ID，如 `user 5` = `introduction-to-typescript` 已报名学员）。
- **Finding #6（Reviewer 自己多起一整个 Worktree 复拍 Before 图）**：PR 上早就贴了 Before/After 截图，Reviewer 却自己开了个 `origin/main` 的 `git worktree`、软链 `node_modules`、在 `5174` 端口起了第二台 dev server 补拍了 4 张多余截图！→ **修法**：`review/prompt.md` 明令 *"Screenshot what your own fixes change, and check the PR's after-state in the browser."*
- **Minor（主动忽略）**：Reviewer 用 6 次 `sed -n` 分段读 `.oxlintrc.json`——偶发小问题，不值得为此添规则，跳过！

### 6. 实时三连拦截 + 红绿验活 + PR `#4` 合入闭环（`04:36–08:46`）
Matt 同意除 Minor 外的提案并要求开独立 PR 合进 `main` 后，并未甩手不管，而是在 `auto mode` 执行期间展现了教科书级的实时把控：
1. **拦截 1（`04:53–05:37`）**：叫停询问 `"A PR that reverses a why comment says so"` 来源，得知源头是删掉 `{/* Note — under the video, so the Student can write while they watch */}` 后，果断重申工程铁律：**产品决策必须活在 ADR 里，绝不藏在极易过期的内联注释里**；反而该把多余的产品决策 `why` 注释当坏味道积极清理。
2. **拦截 2（`05:37–06:06`）**：Claude 实扫代码回报有 **24 个旧路由**同时导模块与 `~/db`，Matt 立刻果断放弃该边界规则——**绝不为强行自动化造出一份 24 行的豁免垃圾堆**。
3. **拦截 3（`06:06–06:40`）**：眼尖盯住屏幕，**当场抓包 Claude 还是把 `"Before you edit a large file, run node scripts/check-file-tokens.js <file>"` 偷偷写进了 `AGENTS.md`**（仓库里 `CLAUDE.md` 软链指向 `AGENTS.md`）！立即插队纠偏，压成一行克制的陈述句。

**严格红绿负向验活（Prove the Rules Bite，`06:40–07:38`）**：
Claude 为每条新确定性检查都造了临时脏文件验证“真的能咬人”且不误伤：
- `input/no-number-coercion`：对 `Number(params.id)`、`Number(formData.get("x"))`、`Number(url.searchParams.get("p"))` 准确报红；对无害的 `Number(map.get("k"))` 和 `Number("3")` 保持绿灯；
- `server-code-no-components`：在 `app/lib/` 写 `import type { RenderedComment } from "~/components/comment-thread"` 准确打红 `lint:boundaries`；
- `lint:modules`：新建无 `tests/` 的 `app/modules/<name>/` 准确打红 `scripts/check-module-tests.js`。

全部通过 `npm run check`（`674` 测试、typecheck、boundaries、modules、oxlint、format 全绿 + sandcastle 类型检查通过），提交 `26df204` 开出 PR `#4`（`Merge Danger`：`Door: two-way`，`Blast Radius: Factory`，并坦诚注明 Workflow 与 Review Prompt 改动须合入 `main` 后在下次 `agent:review` 才能实测）。Matt 合并 PR `#4` 并 `git checkout main && git pull`，画上完美句号——最后展望把 `/retro` 规模化到批量审计（如最近 10 次 Implement 或 20 次 Review），让 **Human Review → Automated Review → Automated Checks** 形成永不停转的 **“the circle of life”**！

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中真实 `AGENTS.md` 现场抓包纠偏对比（`06:06–06:40`）

```diff
# ❌ Claude 偷渡回来的重噪音版本（被 Matt 现场打断拦截）：
- Before you edit a large file, run node scripts/check-file-tokens.js <file>: if it fails, the split is part of your change.

# ✅ 纠偏后的极简软预警（AGENTS.md 第 16 行最终落盘）：
+ The pre-commit hook refuses any file over 5000 tokens, including one you only touched, so editing a large file means splitting it in the same change.
```

### 2. `CODING_STANDARDS.md` 关键政策反转与新增规则对比

```markdown
# 1) 化解 Hook 与 Reviewer 冲突（替代已被 Hook 机械执法的 5000 Token 条目）：
A split the token check forced is in scope for any ticket. Review it as a move:
confirm no behaviour changed, and do not flag it as scope creep.

# 2) 用 ADR 替代易过期的内联 why 注释（Matt 政策反转）：
- 旧：A comment explains why
+ 新：A decision lives in an ADR, not a comment
（在 PR 中遇到把产品决策写进内联 why 注释的情况，视为工作流坏味道并积极移除。）

# 3) 两项无法机械化的主观判断规则：
- Key a controlled field by the entity it edits.
- Client and server share one normalisation function (trim, limits).
```

### 3. 本次 PR `#4` 落地的自主工厂升级矩阵

| 改造维度 | 改动文件 | 解决的问题 |
| :--- | :--- | :--- |
| **评论单一真相源** | `review/prompt.md` + `review.ts` | Agent 只写 `Fixed`；代码自动从 `<comments>` 生成 `Left`（锚定行给一行索引，丢弃项展开全文） |
| **激进自动审查** | `review/prompt.md` + `agent-review.yml` | 超时 `30 → 45m`；深化模块、补测、抽公共组件全部由 Reviewer 修完，人类仅做决策 |
| **3 道新确定性检查** | `.dependency-cruiser.cjs`、`lint-rules/input.js`、`scripts/check-module-tests.js` | 封杀服务端引用组件（含 `import type`）、封杀请求参数裸 `Number()`、强制模块自带测试 |
| **CI 速度与降噪** | 3 个 `.github/workflows/agent-*.yml` + `docs/agents/agent-browser.md` + `review/prompt.md` | 预装缓存 `agent-browser`/Chrome、补充测试号登录速查、禁止 Reviewer 起新 Worktree 复拍 Before 图 |

### 4. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 的 [`skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) 与 [`skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)：
- **完整命中 `retro/SKILL.md` 7 大类目中的 6 类**：本课一次复盘同时打穿了 **Navigation**（`git diff --color-moved`、`docs/agents/agent-browser.md` 登录速查）、**Automated checks**（3 条新确定性检查）、**Coding standards**（机械与主观严格分诊，删掉已被 Hook 覆盖的 5,000 Token 废话）、**Global `AGENTS.md`**（严格控制在 1 行软预警）、**Tool economy**（预装缓存 Chrome、停止重拍 Before 图）、**No-ops**（拒绝为已被 Reviewer 自然抓出的 Lint 豁免重复立规）。
- **印证 `writing-for-agents/SKILL.md` 的「Single Source of Truth」与「Context Load」原则**：官方 `writing-for-agents` 强调把重复语义收拢到单一真相源、把环境能提供的能力留给确定性环境、严控常驻上下文的 `AGENTS.md` 负荷——本课用 `review.ts` 合成 `Left` 清单、把 5,000 Token 规则从文档删掉改由 Hook 执行、以及现场拦下 `AGENTS.md` 冗长命令，正是该风格指南的巅峰实战演绎。
- **官方 `docs/engineering/retro.md` 的警示在本课再次验证**：官方提醒 *“A proposed check is code like any other, so try it against the repo before you let it block merges.”* 本课中“路由禁直连 DB”一跑实测立刻撞出 24 个存量路由并当场撤回，完美示范了为什么 `/retro` 绝不能自动盲装规则，必须经人类先试跑再决断。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Batch-at-Commit vs Per-Edit Hooks（提交期批处理 vs 编辑期即时钩子）** | Harness 确定性检查的触发时机策略：将耗时或高噪音校验聚合在 `git commit` 一次性执行，避免挂在每次 `File Edit` 上频繁打断 Agent 推理与污染上下文。 | 每次编辑文件前都强制跑全量检查脚本 |
| **Code-Level Single Source of Truth（代码层单一真相源）** | 面对 LLM 输出重复或格式漂移（如 Verdict 与行内评论重复）时，不靠堆 Prompt 约束，而是让模型只产出唯一结构化数据，由外层确定性脚本（`review.ts`）编程渲染多处视图。 | 靠写十句“请不要重复”的 Prompt 硬控输出 |
| **Decisions-Only Human Review（纯决策式人工审查）** | 通过提高自动审查（Automated Review）的修复激进程度与超时配额，让机器直接提交重构、补测与解耦修复，使人类审阅者几乎只处理需要业务/架构拍板的取舍决策。 | 人工手动改完自动审查列出的机械清单 |
| **Automated Check Snowball（自动化检查滚雪球效应）** | 仓库一旦建立第一批自定义 Lint / 依赖边界 / 文件系统检查范例，后续运行 `/retro` 时 Agent 会主动将其视为现成可用手段，持续把新发现的机械违规沉淀为确定性护栏的正向复利。 | 永远只往文本规范里追加新段落 |
| **Factory Blast Radius（工厂级爆炸半径）** | 改动 `.github/workflows/`、Pre-commit Hook 或核心 Check 脚本时的特殊合并风险等级——虽属可一键 `git revert` 的 Two-way Door，但其影响波及后续所有自动化 Agent 流水线。 | 单一业务页面级 Blast Radius |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **能用确定性包装代码解决的输出问题，绝不靠改 Prompt 碰运气**：`review.ts` 编程拼装 `Left` 并自动兜底被丢弃的行内评论，一次代码改造永久消灭了一整类 LLM 提示词难题。
2. **产品决策进 ADR，不要写进易过期的内联 `why` 注释**：代码注释不会随架构演进自动提醒更新，反而会像定时炸弹一样在未来误导冷启动 Reviewer 判误杀。
3. **哪怕开了 `auto mode`，人类也必须盯紧 `AGENTS.md` 与高豁免检查**：模型有强烈的“把刚讨论过的细节写进常驻指令文件”惯性——本课中 Claude 刚听完 Matt 否决每次编辑跑脚本，转头还是把它写进了 `AGENTS.md`，证明关键 Steering 文件的 Diff 必须肉眼把关。
4. **任何新加的确定性检查，交付前必须过两道实测关**：① 对存量代码全量试跑（撞出 24 处存量就果断降级，别造豁免垃圾堆）；② 用临时脏文件做正反红绿测试（既证明能抓真 Bug，也证明不误杀 `Number("3")` 等合法写法）。
5. **批量 `/retro` 是自主工厂的终极护城河**：跑完 1 次复盘已经修掉 6 大系统痛点；定期把最近 10 次 Implement 或 20 次 Review 打包复盘，工厂会以复利速度越跑越快、越跑越准。

### 可直接复用的操作清单
- [ ] 检查你的自动化 Review 脚本：是否把被 GitHub Diff 过滤掉的行内评论直接丢进了日志？立即改成“行内发出去的在总结里只留一行指针，被过滤的才在总结里展开全文”。
- [ ] 在你的 CI 工厂 Workflow 中把高频工具（如 `agent-browser` + Chromium、依赖缓存）前移为公共初始化步骤，并在 `docs/agents/` 写明本地测试账号与一键登录片段，消灭每轮重复摸索。
- [ ] 在 `CODING_STANDARDS.md` 里核对是否存在与仓库 Pre-commit Hook 打架的条款（例如 Hook 强制拆文件但 Review 判其 Scope Creep），用显式规则和 `git diff --color-moved=plain --color-moved-ws=allow-indentation-change` 消除内耗。
- [ ] 每当 `/retro` 提议新建自定义 Lint / 依赖边界 / 脚本检查时，套用以下验收模板：
  ```text
  先对现有仓库全量扫描确认存量豁免数量（若超过 ~10 处请先暂停询问我是否降级进 CODING_STANDARDS.md）。
  确认落地后，必须用临时脏文件分别验证 True Positive（违规能变红）和 True Negative（合法代码不误报），再删掉临时文件并跑全量 check。
  ```

---

## 🔍 批判性思考 & 时效性提醒

- **关于“把内联 `why` 注释全赶进 ADR”的适用边界**：
  Matt 在本课提出 *“A decision lives in an ADR, not a comment”* 极具冲击力，但实操中需要分清两类注释——**产品/领域级决策**（如“笔记为什么放在视频下方”、“为什么退款保留进度行”）确实应进入 `docs/adr/`（跨文件可检索、按三门槛维护）；而**紧贴单行诡异代码的局部技术 Hack**（如某个第三方库版本 Bug 的 workaround 或 `/* @__PURE__ */` 编译器指令）写在代码旁往往比单开一篇 ADR 更不易失联。切忌教条式地把局部技术预警注释也一刀切删光。
- **把 Reviewer 调到“激进修改 + 45 分钟超时”的双刃剑风险**：
  让冷启动 Reviewer 动手重构深模块、补单测、抽公共组件能极大解放人类审阅者，但也带来了两个新风险：① Reviewer 改坏原有行为的几率升高（因此它提交的每一笔修复都必须强制走完同一套 `npm run check`、变异测试与浏览器验证）；② 单个 PR 的 Token 消耗与墙钟耗时显著拉长。建议将这种“重型激进 Review”留给主力生产仓库的非紧急后台流水线，同时监控成本曲线。
- **Workflow 文件本身的“盲飞期”**：
  本课末尾坦诚指出：GitHub Actions 中 `agent-review.yml` 只有在合入 `main` 后才能在下次真正跑起来验证。修改工厂基础设施本身时，务必保留小步快跑、独立 PR（Two-way Door 可秒回滚）的纪律，不要把工厂脚本改造和业务功能混在同一个 PR 里。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)
- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- 上一课：[081 - Retro A Run（对自主工厂运行做复盘）](./081-retro-a-run-对自主工厂运行做复盘.md)
- 下一课：083 - Explore Before You Commit（提交动手前的自动探索阶段）
- 相关回顾：[053 - Enforcing Module Boundaries（强制模块边界）](./053-enforcing-module-boundaries-强制模块边界.md) ｜ [054 - Enforcing Module Boundaries Solution（强制模块边界实战解答）](./054-enforcing-module-boundaries-solution-强制模块边界实战解答.md)
