# 063 - Speeding Up Our Automated Checks（加速自动化检查）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `063 Speeding Up Our Automated Checks.mp4` |
| **视频时长** | `05:37` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | 刻意不调用 Skill（`/clear` 后直接裸 Prompt）、`typescript@7.0.2`（`npm:` 别名双版本共存）、`@biomejs/biome`、`dependency-cruiser --cache`、`lint-staged --no-stash`、`scripts/pre-commit.sh` |
| **前置 / 关联课次** | 上一课：[062 Our First Automated Checks Solution](./062-our-first-automated-checks-solution-第一批自动化检查实战解答.md) ｜ 下一课：[064 Writing A Custom Lint Rule](./064-writing-a-custom-lint-rule-编写自定义Lint规则.md) |
| **一句话结论（TL;DR）** | 针对 3 秒 pre-commit 预算做“工具链换代 + 并行 + 增量缓存”实证优化：用 Biome（`0.03s`）替换代码 Prettier（`2.6s`）、借 `npm:` 别名双装 TS 5.9 + TS 7（`~8s → 0.2s`，绕过 `depcruise` 静默 0 模块失效暗坑）、`depcruise --cache`（`1.8s → 0.45s`）并修复 `lint-staged` 并行暂存竞态，同时前瞻性地将易膨胀的 Vitest 移出钩子，把 `format + token-limit + typecheck + boundaries` 全量并行压缩至 **`~0.75s`**。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课的核心优化账本（Before/After 实测数据、双版本 TypeScript `npm:` 别名、`lint-staged --no-stash` 竞态修复与移除 Vitest 的战略取舍）**读本笔记即可 100% 拿走**，且没有多轮复杂的人机概念拉扯，因此无需全片精看。
- 不过其中有 **2 分钟实证排坑片段（`02:00–03:57`）** 非常值得跳看：你可以直观看到不套任何重型 Skill、仅靠一条明确带预算约束的裸 Prompt，Agent 如何像严谨的性能工程师一样**先跑双次基线计时 → 发现 `depcruise` 在 TS 7 下静默扫描 `0` 个模块的致命暗坑 → 主动植入假类型错与假越界导入验活缓存 → 解决并行 CPU 争抢与工作区 stash 竞态**。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:50` | 回顾 `062` 耗时表、10 秒检查对 Agent 循环的隐形拖累、三色并行块图示与裸 Prompt | **可跳过**：概念极清晰，看下文「核心脉络」与 Prompt 原文即可 |
| `02:00–03:57` | Agent 跑基线计时、TS 7 与 `depcruise` 静默失效排坑、Biome 迁移、并行 CPU 争抢与 `--cache`/`--incremental`/`--no-stash` 调优 | **建议跳看**：示范 Agent 如何自己做科学压测并植入故障验证工具真的能咬人（Prove the Rules Bite） |
| `04:00–04:35` | 哪怕 Vitest 当前仅 `2.1s` 仍果断将其移出 `pre-commit` 钩子，压至 `~0.75s` | **按需跳看**：体会面对“当前达标但未来必膨胀”检查的前瞻性架构取舍 |
| `04:35–05:37` | Biome 重排触碰 2 个存量超 5,000 Token 大文件、选择 `--no-verify` 提交纯格式化变更 | **可跳过**：与 `062` 相同的 `HUSKY=0`/`--no-verify` 一次性放行处理 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 5 分半视频的全部核心信息量。

- **背景与要解决的问题**：在 `062` 强制执行 `<= 3s` pre-commit 预算后，`typecheck`（`7.8s`）、`lint:boundaries`（`1.4s`）与 `test`（`2.0s`）全被踢出了本地钩子。许多团队觉得“总计不到 10 秒还能忍”，却严重低估了慢检查在高频 Agent 循环里的复利拖累。本课目标是在严守 **3 秒红线** 的前提下，通过**更快工具 + 并行执行 + 增量缓存**把尽可能多的确定性防线重新塞回本地 `pre-commit`。
- **核心观点与判断法则**：
  1. **小而可审的基础设施任务不必上重型 Skill**：Matt 先 `/clear`，不调 `/grill-with-docs` 也不调 `/retro`，只给了一条带明确方向与 3 秒硬预算的简洁 Prompt——产出 diff 小且易审时，直接干就是最优解。
  2. **原生编译工具换代带来数量级提速，但必须防“静默假绿”**：
     - **格式化**：Prettier（`2.6s`）→ **Biome**（`@biomejs/biome@2.5.15`，144 个文件仅 **`28ms / 0.03s`**），仅因 Biome 不支持 Markdown 而保留 Prettier 专检 `.md`。
     - **类型检查**：TypeScript 5.9（`~8s`）→ **TypeScript 7.0.2**（原生编译器，冷启动 `1.2s`，加 `--incremental` 后 **`0.2s`**），移除 TS 7 不再支持的 `tsconfig.json` 中 `"baseUrl": "."`。
     - **致命暗坑**：直接把 `typescript` 升级到 7.0.2 后，`depcruise` 因无法加载 TS 7 API，竟**零报错、静默扫描 `0` 个模块并直接通过**！解决方案是用 npm 包别名**双版本共存**（`"typescript": "^5.9.3"` 供 `depcruise`/`react-router` 调 API，`"typescript-7": "npm:typescript@^7.0.2"` 专供 `typecheck` 直调 `node_modules/typescript-7/bin/tsc`）。
  3. **并行 ≠ 免费午餐，必须配齐缓存与去竞态**：
     - 4 项无缓存并行触发 CPU 争抢，单项全被拖慢到 `~2.9s`、总计 `~3.1s` 超出预算；为 `depcruise` 加 `--cache`（`1.8s → 0.45s`）、为 TS 7 加 `--incremental`（`1.2s → 0.23s`），缓存均落于 `node_modules/.cache`，并**亲手植入假类型错与假边界违规验证缓存能正常报红**；实测 `vitest --pool=threads` 反而更慢，果断弃用。
     - **并行竞态陷阱**：`lint-staged` 默认会 stash 工作区未暂存修改，若与 `tsc`/`vitest` 并行会互相破坏正在读取的文件树！因这里的 `lint-staged` 检查均为只读不写文件，必须加 `--no-stash --no-hide-partially-staged`。
  4. **面向未来的容量预算：哪怕现在 `< 3s`，会随项目膨胀的检查也要提前请出钩子**：含 Vitest 时温缓存并行总耗时已降到 `2.1s`，但 Matt 指出当前快只是因为测试还少，随测试增多必爆 3 秒预算；果断把 Vitest 移回 CI 与 `npm run check`，最终 `scripts/pre-commit.sh` 并行跑 `lint-staged` + `typecheck` + `boundaries` 仅需 **`~0.75s`**！
- **关键实战链路回放**：`/clear` + 3 秒预算优化 Prompt → Agent 双次计时锁定 `tsc ~8s` 瓶颈 → 安装 TS 7 + Biome 抓出 `depcruise` 静默 0 模块失效并改双版本别名 → 并行遇 CPU 争抢（`3.1s`）与 stash 竞态，叠加 `--cache`/`--incremental`/`--no-stash` 压至 `2.1s` → Matt 前瞻性移除 Vitest 压至 **`~0.75s`** → Biome 格式化触碰 2 个旧大文件（含 `13.7k` tokens 的 `request-logger/agents.ts`），选 `--no-verify` 完成一次性纯格式提交 `b94e29f`。
- **最容易漏掉的隐形细节**：Agent 在汇报完 `scripts/pre-commit.sh` 后主动披露了一个容易忽略的语义差异——`lint-staged` 只看暂存区，而并行运行的 `typecheck` 与 `boundaries` 扫的是**整个工作区（含未暂存修改）**；部分暂存提交时需知晓这一边界。

---

## 🧠 核心脉络与深度拆解

### 1. 为什么“10 秒以内”对 Coding Agent 依然太慢（`00:00–01:50`）
- **起点回溯**：承接 `062` 的实测账本——当时因 `typecheck` 单项就占 `7.8s`（超过 3 秒预算两倍多）、`npm run check` 四项合计 `~13.9s`，团队被迫把 `typecheck`、`lint:boundaries` 和 `test` 全从 `.husky/pre-commit` 剥离，只剩 `lint-staged`（`1.4s–2.1s`）。
- **人类感知 vs Agent 循环的错位**：很多工程团队看到“检查不到 10 秒”就觉得可以接受，但 Coding Agent 在多步迭代、频繁小提交与自我验证的循环里会高频撞击这些检查——每次慢几秒，乘以高频循环就是巨大的反馈吞吐损失。
- **两条核心杠杆**：
  1. **纵向提速（Faster Tools + Caching）**：用 Rust/Go 原生工具替代 JS 老工具（Biome 替 Prettier、TypeScript 7 替 TypeScript 5.9），再叠加增量缓存；
  2. **横向并行（Parallelism）**：用三色块串行 vs 并行图示说明，把 3 项独立检查并发执行，可将挂钟时间压至约 `1/3`。
- **克制使用 Skill（`01:40–01:50`）**：Matt 刻意先 `/clear`，不调用任何 Skill 或 `/grill-with-docs`。理由非常务实：**目标明确、改动范围小、最终 diff 一眼能审完**的任务，不需要套用重型规划流程。

### 2. 科学压测、工具换代与「静默假绿」排坑（`01:50–02:55`）
- **先量基线再动手**：Agent 用 `date +%s.%N` 封装了一个 `t()` 计时函数，对每项检查连跑两遍（剔除偶发冷启动噪声），精准定位最大瓶颈为 `tsc ~8s`，随后查询 npm `dist-tags` 确认 `typescript`、`@typescript/native-preview`、`@biomejs/biome`、`oxfmt` 的可用版本。
- **TypeScript 7.0.2（`tsgo`）与 `depcruise` 的隐蔽冲突**：
  - 安装 `typescript@7.0.2` 后，先移除 `tsconfig.json` 中 TS 7 已废弃的 `"baseUrl": "."`（`"~/*": ["./app/*"]` 路径别名无需 `baseUrl` 仍可解析），`tsc` 直接从 `~8s` 暴降到 `~1.2s–1.4s`。
  - **关键排坑（Prove the Rules Bite 的教科书反例）**：Agent 紧接着测试 `depcruise`，发现它**虽然返回退出码 0，但实际无法加载 TS 7 的 JS API，静默扫描了 `0` 个模块**！如果只看 CI 变绿不核查输出，整条架构边界防线就会在无人察觉的情况下彻底瘫痪。
  - **优雅解法（npm Alias 双版本共存）**：保留 `"typescript": "^5.9.3"` 作为默认 `typescript` 包供 `depcruise` 与 `react-router` 调用编译器 API，同时通过 `npm:` 协议安装别名包 `"typescript-7": "npm:typescript@^7.0.2"`，让 `typecheck` 脚本直接执行 `node_modules/typescript-7/bin/tsc`——随后**主动植入一个假类型错误**验证 TS 7 确实能报错拦截。
- **Prettier → Biome 的务实双轨迁移**：
  - 安装 `@biomejs/biome@2.5.15`，按仓库既有 Prettier 风格配置 `biome.json`（只开 formatter，显式关闭 `linter` 和 `assist`，并开启 CSS `tailwindDirectives: true`）。
  - 144 个代码文件检查从 `2.6s` 暴降至 **`28ms`（`0.03s`，提速近 90 倍）**。
  - 因 Biome 与 Prettier 在多行联合类型（`|` 换行位置）等细节上有轻微格式差异，先一次性 `npx biome format --write .` 对齐 10–16 个文件；同时因 Biome 尚不支持格式化 Markdown，保留 Prettier 专责 `*.md`。

### 3. 并行化的真实代价：CPU 争抢、缓存失效检验与 `lint-staged` 竞态（`03:04–03:57`）
- **并行 CPU 争抢**：直接把 4 个检查并发塞进 `scripts/pre-commit.sh` 时，在没有缓存的情况下互相抢占 CPU，每个任务都被拖慢到 `~2.9s`，总耗时 `~3.1s` 反而略微突破 3 秒预算。
- **缓存加持 + 负向验活**：
  - `depcruise` 加 `--cache`：`1.8s → 0.45s`（温缓存）。Agent 同样**没有盲信缓存**，而是故意制造一条边界违规确认 `--cache` 仍能立刻抓出错误，修复后又能正常恢复通过。
  - TS 7 加 `--incremental`：`1.2s → 0.23s`（汇总表记 `0.2s`）。两者的缓存目录统一收纳在 `node_modules/.cache` 下，天然被 `.gitignore` 忽略。
  - 顺手测试了 `vitest --pool=threads`，实测反而变慢，直接放弃恢复默认池配置。
- **消灭隐蔽并发竞态（`--no-stash`）**：
  - `lint-staged` 默认会在运行前 `git stash` 未暂存修改、跑完再还原。在串行钩子里这没问题，但一旦与 `tsc`、`depcruise`、`vitest` **并行执行**，stash 会瞬间改写工作区文件，导致并发读取文件树的检查出现随机误报或漏报！
  - 因为这里挂在 `lint-staged` 下的检查全是只读校验（不自动改写代码），Agent 敏锐地加上了 **`--no-stash --no-hide-partially-staged`**，彻底消灭写-读并发竞争。
  - 最终，全部 4 项并行温缓存耗时压到了 **`2.1s`**，且 `scripts/pre-commit.sh` 采用**静默聚合输出**策略（分别捕获各任务日志，仅打印失败任务的 stdout/stderr，避免全绿时刷屏污染 Agent 上下文）。

### 4. 前瞻性预算治理：为什么现在只要 `2.1s` 也要移除 Vitest（`04:00–05:37`）
- **用未来曲线而非今天快照做决策**：当前 `vitest run` 只花 `2.1s`，单纯是因为遗留代码库才刚开始补测试；随着后续迭代测试量翻倍，Vitest 是唯一必然迅速击穿 3 秒预算的检查（且它是当前 4 项里最慢的木桶短板）。
- **放弃折中，明确分层**：尽管 Agent 提到可以用 `vitest related` 只跑变更相关测试来控时，Matt 仍果断选择在 `pre-commit` 中**彻底移除测试**，维持清晰的管线分工：
  - `File Edit → File Edit → Commit`（`pre-commit` 仅跑确定性、几乎恒定亚秒级的 `lint-staged` + `typecheck` + `boundaries`，小提交实测 **`~0.75s`**）→ `CI`（及本地收尾 `npm run check` 跑完整测试套件）。
  - 同时 Agent 在 `scripts/pre-commit.sh` 文件头写入简短注释，**把“为何不放测试（3 秒预算）”固化成代码内上下文**，防止未来某个热心 Agent 把测试又加回去。
- **纯格式提交与大文件钩子的冲突处理**：由于 Biome 一次性重排触碰了 2 个早已超过 5,000 Token 上限的遗留文件（`app/routes/instructor.$courseId.lessons.$lessonId.tsx` / `quiz.tsx` 与约 `13.7k` tokens 的 `request-logger/agents.ts`），本地钩子拦截提交；Agent 列出 3 选项并推荐纯格式变更走选项 1（`--no-verify`），Matt 拍板 `Do 1` 落盘提交 `b94e29f`。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中裸 Prompt 与关键纠偏 Prompt

**① 开场优化指令（`01:33`，无需任何 Skill）：**
```text
I want you to take a look at the automated checks in our repo that are running pre-commit. I want to look for two opportunities. First, to replace the ones that we have with faster versions, so possibly replacing prettier with biome, maybe going to version seven of TypeScript that runs ten x faster. And then I want you to look at doing more in parallel. Remember that I have a three second budget for the precommit hook. Let's see how much we can squeeze in to that budget.
```

**② 面向未来膨胀的前瞻性删减指令（`04:20`）：**
```text
Remove the test from the precommit hook. They're under two seconds now, but they'll quickly grow to more.
```

### 2. 优化前后性能账本 & 核心配置对比

| 检查项 | 优化前（`062` 基线） | 优化后（`063` 落盘） | 提速机制与关键排坑 |
| :--- | :--- | :--- | :--- |
| **Formatting** | Prettier (`2.6s`) | Biome 代码 **`0.03s`** (`28ms` / 144 文件)；Prettier 仅留给 `.md` | Rust 原生格式化；关闭 Biome linter/assist，开启 `tailwindDirectives` |
| **Typecheck** | TypeScript 5.9 (`~8s`) | TypeScript 7.0.2 (`1.2s` 冷 / **`0.2s`** `--incremental`) | 删 `"baseUrl": "."`；用 `npm:` 别名双装 TS 5.9 + TS 7 防 `depcruise` 静默失效 |
| **Boundaries** | `depcruise` (`1.8s`) | `depcruise --cache` (**`0.45s`**) | 缓存存于 `node_modules/.cache`；主动植入假违规验证缓存有效 |
| **Tests** | `vitest run` (`2.1s`) | 移出 `pre-commit`，留在 `npm run check` & CI | 防止测试增长击穿 3s 预算；实测 `--pool=threads` 更慢已放弃 |
| **Pre-Commit 实测总计** | 仅 `lint-staged` (`1.4s–2.1s`)，其余全被踢出 | **`~0.75s`**（`lint-staged` + `typecheck` + `boundaries` 全并行） | `scripts/pre-commit.sh` 并行执行 + `lint-staged --no-stash --no-hide-partially-staged` |

**双版本 TypeScript 的 `npm:` 别名安装命令（解决 `depcruise` 兼容性暗坑）：**
```bash
npm i -D typescript@^5.9.2 typescript-7@npm:typescript@^7.0.2
```

```json
{
  "devDependencies": {
    "typescript": "^5.9.3",
    "typescript-7": "npm:typescript@^7.0.2"
  },
  "scripts": {
    "typecheck": "react-router typegen && node_modules/typescript-7/bin/tsc --incremental --tsBuildInfoFile node_modules/.cache/tsbuildinfo --noEmit"
  }
}
```

**`biome.json` 关键对齐片段（仅作极速 Formatter，兼容既有 Prettier 与 Tailwind）：**
```json
{
  "formatter": { "enabled": true },
  "javascript": {
    "formatter": {
      "trailingCommas": "es5",
      "semicolons": "always",
      "arrowParentheses": "always"
    }
  },
  "css": {
    "parser": {
      "tailwindDirectives": true
    }
  },
  "linter": { "enabled": false },
  "assist": { "enabled": false }
}
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

虽然本课刻意没有调用任何 Skill，但其底层的“快速紧凑反馈循环”理念与 `github.com/mattpocock/skills` 的最新源码高度同源：
- **`skills/productivity/writing-for-agents/SKILL.md`（Leading words 章节）**：官方源码直接把 **`"fast, deterministic, low-overhead" → tight (a tight loop)`** 列为示范级引导词案例。本课把 `pre-commit` 从无法承载类型/边界检查压缩到 **`0.75s`** 全并行，本质上就是把工程环境打磨成一个真正的 **_tight_ loop**。
- **`skills/engineering/retro/SKILL.md`（`Automated checks` 与 `Tool economy` 章节）**：官方 `retro` 源码特别警示要排查“**已存在但未接线或静默失效（silently broken）的检查**”——本课 Agent 现场抓包 `depcruise` 在 TS 7 下静默扫描 `0` 个模块且零报错，正是“silently broken check”在现实中最凶险的形态。
- **官方最新演进补充**：官方 `docs/engineering/retro.md` 明确提出“把预算与决策理由留在最接近代码的位置而非塞进全局 `AGENTS.md`”——本课把“为何 `pre-commit` 不跑测试（3 秒预算）”直接写成 `scripts/pre-commit.sh` 顶部注释，完美契合 `writing-for-agents` 的 **Co-location（就近共置）** 与 **Single Source of Truth** 原则。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Silent Check Failure（检查静默失效）** | 工具链升级或配置变更后，自动化检查返回退出码 `0` 看似全绿，实则因 API 不兼容扫描了 `0` 个文件（如 `depcruise` 遇 TS 7）；必须通过植入假错误验活。 | `False Positive`（误报是报错，静默失效是彻底漏报） |
| **npm Package Alias（npm 包别名双版本共存）** | 通过 `pkg-alias@npm:pkg@version` 在同一仓库并存同一工具的两个主版本，让高速 CLI（如 `typescript-7`）与依赖旧版 JS API 的生态插件（如 `depcruise`）各取所需。 | 强行锁死旧版本放弃提速 |
| **Parallel Stash Race（并行暂存竞态）** | `lint-staged` 默认的 stash 动作会短暂改写工作区文件树，与并发运行的 `tsc`/`depcruise` 形成读写竞争；只读检查应配 `--no-stash --no-hide-partially-staged`。 | — |
| **Tight Loop（紧凑反馈循环）** | 源自 `writing-for-agents` 核心引导词：指具备“快速、确定性、低开销（fast, deterministic, low-overhead）”特征的本地自动化检查闭环（本课实测 `~0.75s`）。 | `Slow CI Gate` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **自动化检查不是越全越好，而是“在 3 秒红线内塞进最高密度的确定性防线”**：`pre-commit` 只有变慢时才会伤害开发与 Agent 体验；压到 1 秒内后，你可以在每次提交前白嫖格式化 + Token 上限 + 全量类型检查 + 架构边界四道确定性护栏。
2. **工具升级后必须对每道防线重做负向验活**：升级编译器或开启 `--cache` / `--incremental` 后，绝不能只看“全绿”就收工——必须各植入一次假错，亲眼看到 `tsc` 和 `depcruise` 变红拦截，防止像 `depcruise` 0 模块这样的静默假绿。
3. **判断某检查该不该进 `pre-commit`，看它的「未来增长曲线」而非今天的绝对值**：格式、增量类型检查、带缓存边界检查增长平缓；测试套件则随业务线性/超线性膨胀，即便今天只要 2 秒也应提前划归 CI 与 `npm run check`。
4. **并行执行必须检查副作用**：并行脚本里只要有一个工具动了工作区（如 `lint-staged` 默认 stash 或 `--write` 自动修复），就会和并发读取文件的 `tsc`/测试打架；只读并行 + 静默聚错才是稳态做法。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 在自己仓库对所有检查项连跑两遍基线计时，识别最慢瓶颈（通常是 JS 版 `tsc`、Prettier 或 ESLint）。
- [ ] 检查是否可用 Rust/Go 原生工具替代（Biome 替 Prettier、Oxlint 替 ESLint、TypeScript 7/`tsgo` 替 TS 5.x），若周边生态（如 `depcruise`/框架插件）暂不兼容新版 TS API，用 `npm:` 别名双版本共存。
- [ ] 开启增量与文件缓存（`tsc --incremental`、`depcruise --cache`），统一放进 `node_modules/.cache`，并逐项**植入假错误验活**。
- [ ] 用并行 shell 脚本（仅在失败时打印对应任务输出）组织 `pre-commit`，同时给只读 `lint-staged` 加上 `--no-stash --no-hide-partially-staged`。
- [ ] 在 `scripts/pre-commit.sh` 顶部写明“哪些慢检查刻意留在 CI / `npm run check`（例如测试套件）”以防未来 Agent 重复加回。

```text
请先用计时命令对仓库现有所有检查项（format、lint、typecheck、boundaries、test）各跑两遍测出基线耗时。
我们的 pre-commit 硬预算是 <= 3 秒：
1. 评估能否用更快的原生工具（如 Biome、Oxlint、TypeScript 7）及 --incremental / --cache 提速；如果升级破坏了其他工具的 API（如 depcruise），用 npm alias 隔离双版本。
2. 将适合亚秒/秒级运行的检查改为并行执行（仅失败时打印输出），并确保 lint-staged 不因默认 stash 与并行任务发生工作区竞态。
3. 针对每项新工具和缓存，各植入一次临时违规确认确实会报红拦截后再恢复。
4. 随项目增长会变慢的测试套件不要放进 pre-commit，保留在 npm run check 和 CI 中，并在钩子脚本顶部注释说明原因。
```

---

## 🔍 批判性思考 & 时效性提醒

- **部分暂存（Partial Staging）与全工作区检查的语义错位**：
  正如 Agent 在 `04:20` 诚实指出的，`lint-staged` 只校验 staged 变更，但并行运行的 `typecheck` 和 `depcruise` 扫的是**整个工作区（包含 unstaged 文件）**。这在 Coding Agent 一气呵成提交整个切片时几乎无痛；但人类工程师习惯用 `git add -p` 拆分成多个精细 commit 时，如果工作区留有半成品草稿，会被 `typecheck` 误伤拦截（此时只能先 `git stash -k` 或临时绕过）。团队若高频使用部分暂存，需要提前约定这一边界。
- **Biome 与 Prettier 的细微格式分歧与生态演进**：
  本课中 Biome 与 Prettier 仍有 ~10–16 处排版差异（例如多行联合类型的 `|` 位置），且无法格式化 Markdown（截至 Biome v2.5 仍需保留 Prettier 处理 `.md`）。引入 Biome 时应像本课一样将一次性格式化拆成独立 commit（并记录在 `.git-blame-ignore-revs` 中，避免污染 `git blame`）。另外，随着 Oxc 生态（`oxfmt`）与 Biome 对 Markdown 支持的推进，未来有望彻底卸载 Prettier 变成单工具链。
- **TypeScript 7（`tsgo`）与 `depcruise` 双版本共存的时效性**：
  随着 `dependency-cruiser` 与 `react-router` 逐步跟进支持 TypeScript 7 的模块解析/API，课程里的 `typescript` + `typescript-7` 双版本 `npm:` 别名只属于**过渡期工程巧技**——落地前可先实测最新 `depcruise` 是否已原生兼容，兼容后应果断删掉旧版 TS 5.9 依赖以免维护两份版本。同时切记：启用 `tsc --incremental` 时如果切换分支或删改 `tsconfig.json` 偶发陈旧缓存，清掉 `node_modules/.cache` 即可自愈，CI 环境建议始终无缓存冷跑兜底。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`（Leading words: `tight` loop）](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- [mattpocock/skills — `skills/engineering/retro/SKILL.md`（Automated checks & Silently broken checks）](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- 上一课：[062 - Our First Automated Checks Solution（第一批自动化检查实战解答）](./062-our-first-automated-checks-solution-第一批自动化检查实战解答.md)
- 下一课：[064 - Writing A Custom Lint Rule（编写自定义 Lint 规则）](./064-writing-a-custom-lint-rule-编写自定义Lint规则.md)
