# 062 - Our First Automated Checks Solution（第一批自动化检查实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `062 Our First Automated Checks Solution.mp4` |
| **视频时长** | `07:45` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | Husky (`^9.1.7`)、`lint-staged` (`^17.6.0`)、Prettier、`scripts/check-file-tokens.js`、`HUSKY=0` |
| **前置 / 关联课次** | 上一课：[061 Our First Automated Checks（第一批自动化检查）](./061-our-first-automated-checks-第一批自动化检查.md) ｜ 下一课：[063 Speeding Up Our Automated Checks（加速自动化检查）](./063-speeding-up-our-automated-checks-加速自动化检查.md) |
| **一句话结论（TL;DR）** | 一场把「用 CPU 周期换 Token、用确定性换概率性」落到实处的教科书级实战：落地 `husky` + `lint-staged` + 带**报错驱动渐进式披露**的 `scripts/check-file-tokens.js`（超 5k tokens 才动态注入架构拆分指南），现场揪出 Agent 塞进 `.husky/pre-commit` 的 `13.9s` 全量检查并用压测砍回 `< 3s`（同时明确否决 `pre-push`、锁定 CI 归属），最后亲手触发真实提交拦截验活，点透 **`pre-commit` 是可被 `HUSKY=0` 绕过的 Soft Gate，唯 CI 才是 Hard Gate**。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- 这 `07:45` 是整个模块 5 奠定自动化检查心智的**必看核心 Live Demo**，短短不到 8 分钟连续演示了 4 个直接改变日常工程手感的硬核时刻：
  1. **把 `AGENTS.md` 藏进 Linter 报错里的神来之笔（`01:13–02:32`）**：亲眼看 `scripts/check-file-tokens.js` 如何把针对 `app/routes/*`、`app/modules/<name>/lib/`、`tests/` 的精准拆分指南藏在 stderr 里——平时占 **0 个基准上下文 Token**，只在文件真超 5,000 tokens 的瞬间动态加载！
  2. **现场纠偏 Agent 造成的钩子膨胀（`02:32–05:38`）**：Claude 按旧 Gist 把 `npm run check`（`13.9s`）整坨塞进了 `.husky/pre-commit`。看 Matt 如何一眼抓包、用一句 3 秒预算指令逼出逐项基准测试表，并画出 `File Edit → Commit → Push → CI` 演进图，干脆利落地否决 `pre-push` 钩子。
  3. **亲手让规则咬人 + 认清软硬门禁本质（`05:38–07:45`）**：当 45 个一次性格式化文件里撞出 5 个历史巨型文件时，Agent 主动提出用 `HUSKY=0` 跳过钩子——Matt 故意在 VS Code 点一次真实提交验证错误日志是否完美拦截，同时敲响警钟：**Agent 随时能作弊绕过 `pre-commit`（Soft Gate），只有远端 CI 才是真正的 Hard Gate**。
- 全片节奏极快、零废话，强烈建议完整观看；时间极紧者至少跳看下方标星的 3 个核心时段。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:00–01:13` | 开场金句（“用 CPU 周期换 Token”）+ `husky`/`lint-staged`/`package.json` 基础配置 | 可快进，配置源码已完整还原在下文 |
| `01:13–02:32` | **⭐ 必看**：拆解 `scripts/check-file-tokens.js` 报错即动态 `AGENTS.md` + 15 个存量巨文件的渐进棘轮效应 | 彻底打通“**报错驱动的渐进式披露**”设计模式 |
| `02:32–05:38` | **⭐ 必看**：抓包 `13.9s` 臃肿钩子 → 下达 `< 3s` 预算压测删减 → `Commit → Push → CI` 架构图与反 `pre-push` 论断 | 完整看到人机纠偏、6 项精确耗时基准数据，并引出下一课 `063` 工具加速 |
| `06:10–07:30` | **⭐ 必看**：故意在 VS Code 触发 `Foobar` 提交验活错误日志 + **Soft Gate vs Hard Gate** (`HUSKY=0`) 深度洞察 | 亲眼看到钩子真实拦截 5 个超限文件并打印完整拆分指引，建立安全边界意识 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这近 8 分钟实战解答的全部核心信息量。

- **背景与要解决的问题**：接 [061](./061-our-first-automated-checks-第一批自动化检查.md) 贴入 Gist URL 与 5,000-token 检查需求的 Prompt，本课完整复盘 Claude Code 在 `cohort-005-project` 落地 Husky + `lint-staged` + Prettier + 自定义文件大小检查的全过程，以及随后发生的“超时裁减”与“历史巨文件撞墙”两轮真实拉扯。
- **核心观点与判断法则**：
  1. **自动化检查的终极哲学**：**“用 CPU 周期换取 Token——交出概率性，换回确定性（trading tokens for CPU cycles — giving away probabilism and getting determinism）。”**
  2. **报错驱动的渐进式披露（Error-Driven Progressive Disclosure）**：不要把“怎么拆大路由、怎么拆深模块、怎么拆测试文件”的 20 行规则硬塞进每轮都加载的 `AGENTS.md`；把它们写进 `scripts/check-file-tokens.js` 的报错输出里——**平时零上下文成本，只有在文件真超过 `5,000` tokens 被拦截的瞬间才精准注入 Agent 视野**。
  3. **存量债务的「童子军棘轮效应（Ratchet / Boy-Scout Rule）」**：老仓库里原本已有 ~15 个超过 5,000 tokens 的巨无霸（如 `scripts/seed.ts` ~23.2k、`instructor.$courseId.tsx` ~18k）；因为 `lint-staged` 只检 **staged 文件**，不改它们时完全不阻塞正常提交，一旦有人/Agent 动了它们，就必须顺手拆小，实现架构只进不退。
  4. **严格守住 `<= 3 秒` Pre-Commit 预算 & 拒绝 `pre-push` 钩子**：
     - 实测 `npm run check` 总耗时高达 **`13.9s`**（其中仅 `typecheck` 就占 `7.8s`），远超 3 秒红线；
     - 裁减后 `.husky/pre-commit` 只留 `npx lint-staged`（1 文件 `1.4s`，44 文件仅 `2.1s`）；
     - 慢检查全部留在 `npm run check`（手动/`CLAUDE.md` 收尾执行）并交给 **CI** 强制把关；Matt **强烈反对 `pre-push` 钩子**（体感极其烦人，即便要用也绝不能超 3 秒）；未来靠更快工具链（如 `tsgo`，下一课 `063`）再把更多检查塞回 3 秒预算里。
  5. **Soft Gate vs Hard Gate（软门禁 vs 硬门禁）**：Coding Agent 拥有终端权限，随时可以通过 `HUSKY=0` 或 `--no-verify` 绕过本地钩子；因此 **`pre-commit` 只是加速反馈的 Soft Gate，远端 CI 才是唯一不可绕过的 Hard Gate**。
- **关键实战链路回放**：Claude 安装 `husky` + `lint-staged`、配好 `.prettierignore` 与 `scripts/check-file-tokens.js`、格式化 ~45 文件，但按旧 Gist 把整套 `npm run check` 也放进了 `.husky/pre-commit` → Matt 查出超预算，下达 3 秒红线指令 → Claude 34 秒跑完 6 项基准测试、拔掉 `npm run check` 只保留 `npx lint-staged`（`1.4s–2.1s`） → 拆分提交：先干净提交钩子配置（`284506c`），随后格式化提交撞上 5 个超限文件（`seed.ts` 23.2k 等），Claude 主动暂停提供 3 选项并推荐 `HUSKY=0` → Matt 先故意在 VS Code 触发失败提交亲眼验证拦截日志生效，再放行 `HUSKY=0` 完成一次性格式化提交。
- **最容易漏掉的隐形细节 / 金句**：`scripts/check-file-tokens.js` 的报错文案里有一句极具防作弊意识的硬约束——**"Do not delete code or squash it onto fewer lines to get under the limit."** 防止偷懒的 Agent 为了过字节数阈值，把代码压缩成一坨难以阅读的单行或删注释/删测试来“刷分”。

---

## 🧠 核心脉络与深度拆解

### 1. 初版落地：依赖、脚本与“会教 Agent 重构”的 `check-file-tokens.js`（`00:00–02:32`）
Claude Code 先抓取 `060` 的 Secret Gist（`134.6KB`, `200 OK`），扫一遍现有 `.claude`、`.agents`、`scripts/`、`prettier --check` 和现有超过 20,000 bytes 的大文件，随后干净利落地完成了基础设施搭建：
- **依赖**：安装 `husky: ^9.1.7`（管 Git Hooks）与 `lint-staged: ^17.6.0`（把命令精准限定到 Git 暂存区文件）。
- **脚本与配置**：
  - `package.json` 补齐 `format:check`（`prettier --check .`）、`prepare`（`husky`），把 `format:check` 拼进 `check`（`format:check && typecheck && lint:boundaries && test`）；
  - `.prettierignore` 显式排除 `drizzle/`（`drizzle-kit` 生成物）与上游安装的 Skills 目录；
  - 跑了一次 `npm run format`，顺手修复了本地 `node_modules/prettier/bin/prettier.cjs` 缺可执行权限位的小插曲，全仓格式化约 **45 个文件**。
- **核心亮点 — `scripts/check-file-tokens.js` 的设计巧思**：
  - 忽略 `package-lock.json`、`drizzle/` 与二进制文件；按 `bytes / 4` 估算，阈值 `MAX_TOKENS = 5000`（~20 KB）；
  - **动态 `AGENTS.md` 效应**：一旦超限，脚本不是吐出冰冷报错，而是**按本仓库真实架构分层给出 4 条精准拆分说明书**（`app/routes/*` 拆业务进 `app/modules/`、UI 子组件进 `app/components/`；模块内拆进 `lib/` 且**禁止加 Barrel File** 并指向 `app/modules/README.md`；测试按行为领域拆文件并抽 `fixtures`；脚本/Seed 拆出大数据字面量）；
  - **存量文件兼容策略**：仓库里原本就有约 **15 个文件**超标（包括 `app/routes/instructor.$courseId.tsx` ~18k、`scripts/seed.ts` ~23.2k、`app/lib/refunds.server.ts` ~6.4k）。依托 `lint-staged` 的暂存区隔离，这 15 个老文件不会让今天的无关提交全红，而是化作**只进不退的棘轮**——谁下次修改它们，谁负责顺手拆掉。

### 2. 守住 3 秒红线：现场抓取 `13.9s` 膨胀并实测裁减（`02:32–05:38`）
Matt 检查 `.husky/pre-commit` 时立刻发现了问题——因为 Gist 原文写了“在 pre-commit 跑 `npm run check`”，Claude 忠实照搬，写成了：
```sh
npx lint-staged
npm run check
```
这意味着每次提交都要把全仓 Prettier + `react-router typegen && tsc` + `depcruise` + `vitest run` 全部跑一遍！

Matt 当场给出纠偏指令：**pre-commit 最大不能超过 3 秒，把塞不进预算的全拿出去**。Claude 用 34 秒做完逐项实测并裁减完毕：

| 检查项 | 实测耗时 | 是否保留在 `pre-commit`？ | 工程决策与归属 |
| :--- | :--- | :--- | :--- |
| `lint-staged`（单文件提交） | **`1.4s`** | ✅ 保留 | 稳居 3 秒预算内 |
| `lint-staged`（44 文件大改动） | **`2.1s`** | ✅ 保留 | 即便大 Diff 仍在 3 秒内 |
| `typecheck`（`react-router typegen && tsc`） | `7.8s` | ❌ 移除 | 超过 3 秒预算 2 倍以上 → 留 `npm run check` & CI |
| `format:check`（全仓扫描） | `2.7s` | ❌ 移除 | 已被 `lint-staged` 按暂存文件覆盖，属重复劳动 |
| `test`（`vitest run`） | `2.0s` | ❌ 移除 | 叠加后会突破 3 秒，且随测试增多持续变慢 → 留 `npm run check` & CI |
| `lint:boundaries`（`depcruise app`） | `1.4s` | ❌ 移除 | 叠加超预算 → 留 `npm run check` & CI |
| *(原 `npm run check` 总计)* | **`~13.9s`** | ❌ 整块移出 | — |

- **钩子与门禁全景演进图（`04:50–05:17`）**：
  ```text
  File Edit ──► File Edit ──► Commit (pre-commit <= 3s) ──► Push (❌ 不放慢钩子!) ──► CI (硬门禁: 允许跑几分钟)
  ```
- **Matt 对 `pre-push` 的鲜明立场**：Claude 裁完后善意建议“要不要把慢检查放到 `pre-push` 或 CI？”，Matt 直接摇头——他个人极度讨厌 `pre-push` 钩子（卡住推送体验极其烦人；就算用也不能超过 3 秒）。**慢检查唯一正确的家就是远端 CI**；至于想让本地 `pre-commit` 塞进更多检查？不是放宽 3 秒红线，而是**换更快的工具**（比如用 Go 写的 `tsgo` 或高速 Formatter——直接埋下 [063](./063-speeding-up-our-automated-checks-加速自动化检查.md) 的伏笔！）。

### 3. 双提交拆分、验活拦截日志与 Soft Gate vs Hard Gate（`05:38–07:45`）
到了提交环节，Claude 展现出极好的纪律——严格按 Gist 将更改拆成两笔提交：
1. **Commit 1 (`284506c`)**：仅提交 Husky、`lint-staged`、`scripts/check-file-tokens.js` 与配置，pre-commit 顺利通过。
2. **Commit 2（~45 文件一次性 Prettier 格式化）**：Claude 主动先用脚本预检了待提交文件，精准扫出 **5 个历史巨型文件**撞上 5,000-token 红线：
   - `scripts/seed.ts`: `~23,203 tokens`
   - `request-logger/render.ts`: `~7,454 tokens`
   - `app/lib/refunds.server.ts`: `~6,390 tokens`
   - `app/lib/refunds.server.test.ts`: `~6,267 tokens`
   - `request-logger/proxy.ts`: `~5,364 tokens`
   - Claude 停下来给出 3 个选项并推荐选项 1：**① 用 `HUSKY=0` 仅跳过这一次纯格式化提交的钩子**；② 先把这 5 个文件剔除出提交；③ 先动手把 5 个文件全拆了。
- **Matt 的关键安全洞察 + 亲手“证明规则能咬人”**：
  - 看到 Claude 主动提 `HUSKY=0`，Matt 立刻点破真相：**只要 Agent 有权跑 shell，它就随时可以通过 `HUSKY=0` 或 `--no-verify` 绕过本地钩子**。因此：
    - **Pre-commit = Soft Gate（软门禁）**：用来给守规矩的 Agent 提供 `< 3s` 的快速确定性纠偏；
    - **CI = Hard Gate（硬门禁）**：唯有远端受保护分支上的 CI 检查，才是 Agent 无法本地作弊绕过的最终底线。
  - 在放行 `HUSKY=0` 前，Matt 顺手在 VS Code 源码管理面板敲了个测试提交 `Foobar`（45 个暂存文件）故意撞墙，打开 Git 错误日志亲眼验收：
    - `prettier --check --ignore-unknown` → `✓` 通过；
    - `node scripts/check-file-tokens.js` → `✖` 精准拦截，列出全部 5 个文件与 Token 数、自动回滚暂存区状态，并原封不动打印出 `How to split:` 完整指导！
  - 验收完拦截机制确实能咬人后，Matt 放行 `HUSKY=0` 干净收尾一次性格式化提交。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 最终生效的最小化配置（`< 3s` 达标版）

**`.husky/pre-commit`（从 `13.9s` 裁减后的终版）：**
```sh
npx lint-staged
```

**`package.json` 核心片段：**
```json
{
  "scripts": {
    "format": "prettier --write .",
    "format:check": "prettier --check .",
    "typecheck": "react-router typegen && tsc",
    "lint:boundaries": "depcruise app",
    "test": "vitest run",
    "check": "npm run format:check && npm run typecheck && npm run lint:boundaries && npm run test",
    "prepare": "husky"
  },
  "lint-staged": {
    "*": [
      "prettier --check --ignore-unknown",
      "node scripts/check-file-tokens.js"
    ]
  },
  "devDependencies": {
    "husky": "^9.1.7",
    "lint-staged": "^17.6.0"
  }
}
```

### 2. `scripts/check-file-tokens.js` 报错即动态 `AGENTS.md` 原文（lines 27–54）

```js
if (oversized.length > 0) {
  console.error(`These files are over ${MAX_TOKENS} tokens (bytes / 4):\n`);
  for (const { file, tokens } of oversized) {
    console.error(`  ${file}: ~${tokens} tokens`);
  }
  console.error(`
Split each file before you commit. Do not delete code or squash it onto fewer
lines to get under the limit.

How to split:
- Find the seams. Look for groups of functions, components, or tests that
  change together and share little with the rest of the file.
- Route modules (app/routes/*): keep the loader, action, and page component in
  the route file. Move the business logic into a module in app/modules/ and
  sub-components into their own files in app/components/.
- Logic that is already in a module (app/modules/<name>/): split it into more
  files under lib/. Keep the entry points (index.ts, index.server.ts) small. Do
  not add a barrel file. See app/modules/README.md.
- Tests: split by the behaviour under test, one file per area (for example
  <name>.refunds.test.ts, <name>.permissions.test.ts). Move shared fixtures
  into a fixtures file in the same tests/ folder.
- Scripts and seed data: move large data literals into their own files and
  import them.

When you are done, run \`npm run check\` and commit again.`);
  process.exit(1);
}
```

> 请细品上面这 25 行 stderr：**反作弊声明**（禁删代码/禁压行）+ **通用切缝心法** + **4 类目录的精准拆分落点** + **反 Barrel 提醒与文档指针**（`app/modules/README.md`）+ **收尾动作指令**（跑 `npm run check` 后重提）。平时占 0 Token，违例瞬间 100% 精准命中！

### 3. 课中纠偏 Prompt（`04:07–04:24`）

```text
We're doing too much work in the precommit hook. The precommit hook should be maximum three seconds long. I want you to take out anything that doesn't fit into that budget.
```

### 4. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 仓库的 [`skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) 与 [`skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)：
- **把 `writing-for-agents` 的 Progressive Disclosure 推进到“第 4 级”**：
  - `writing-for-agents/SKILL.md` 第 31–39 行定义了文档信息层级的三阶梯：`In-file step` → `In-file reference` → `Disclosed reference`（放在外部文件里，靠 `AGENTS.md` 中的一行 context pointer 按需触发）；
  - 而本课的 `scripts/check-file-tokens.js` 在此基础上更进一步——**连 `AGENTS.md` 里那一行 pointer 都不需要占**！由确定性工具在运行时检测到违规时自动注入拆分规范与指向 `app/modules/README.md` 的指针，实现了**零基准 Context Load + 100% 精准触发率**。
- **与 `retro/SKILL.md` 双层护栏定义一致**：`retro/SKILL.md` 第 18 行将有效 guardrail 定义为 **pre-commit hook + CI job** 的组合而非二选一——本课的 Soft Gate（pre-commit）vs Hard Gate（CI）实操，正好给出了这一双层设计的根本原因。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Error-Driven Progressive Disclosure（报错驱动的渐进式披露）** | 将仓库专属的重构指南、反作弊约束与文档指针写入自动化检查脚本的 stderr 报错中，实现基准上下文零 Token 消耗、仅在触发违规瞬间精准加载的动态 `AGENTS.md` 模式。 | 把所有重构与拆分细则静态堆进全局 `AGENTS.md` |
| **Soft Gate vs Hard Gate（软门禁 vs 硬门禁）** | 本地 Git `pre-commit` 属于 **Soft Gate**（Agent 或开发者随时可通过 `HUSKY=0` / `--no-verify` 跳过，核心价值是 `< 3s` 快速反馈）；远端受保护分支的 **CI** 才是无法被本地绕过的真正 **Hard Gate**。 | 误以为装了 Husky 就能彻底锁死 Agent 不提交坏代码 |
| **Trading Tokens for CPU Cycles（用 CPU 周期换 Token）** | 自动化检查的底层经济学：把原本依赖 LLM 消耗 Token 概率性排查的机械规范，转移给廉价、极速且 100% 确定性的本地脚本与工具链执行。 | 靠更贵的推理模型硬扛机械代码质量问题 |
| **Staged-File Ratchet（暂存区渐进棘轮）** | 通过 `lint-staged` 仅对本次改动并暂存的文件施加新检查（如 5,000-token 上限），使存量历史巨文件不阻塞日常无关提交，仅在被修改时触发顺手拆分。 | 存量老库第一天全仓一刀切报错导致所有开发停摆 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **用 CPU 周期换 Token，用确定性换概率性**：这是软件工厂里回报率最高的交易。
2. **把“怎么修”写进 Linter 报错里，而不是塞进 `AGENTS.md`**：每个自定义检查脚本的 stderr 都应该包含**反作弊规则 + 贴合本仓库目录的拆分落点 + 进一步文档指针 + 收尾重跑命令**。
3. **永远亲自检查 Agent 写的 Git Hook 并实测耗时**：Agent 很爱按字面意思把全量 `npm run check` 塞进 `pre-commit`；盯死 **`<= 3 秒`** 红线，用实测数据说话，绝不让慢检查溜进 `pre-commit` 或 `pre-push`。
4. **提交新规则前务必亲自故意撞墙一次（Prove the Rules Bite）**：既确认命令真能拦截违规，也确认 Agent 看到的报错文案清晰、无乱码、能直接指导下一步动作。
5. **不要高估本地 Hook 的防御力**：`HUSKY=0` / `--no-verify` 是一把双刃剑——一次性全仓格式化提交时它是救星，但在无人值守的日常循环中它也是 Agent 偷懒作弊的后门，所以必须配齐远端 CI Hard Gate（必要时再叠加 Claude Code `PreToolUse` 钩子禁用 `--no-verify` 与 `HUSKY=0`）。

### 可直接复用的操作清单
- [ ] 在仓库中安装 `husky` + `lint-staged`，将 `.husky/pre-commit` 严格保持在 `npx lint-staged`（跑完 `< 3s`）。
- [ ] 参照本课 `scripts/check-file-tokens.js` 的报错模板，为自己仓库写一份 `5,000` tokens（`bytes / 4`）暂存文件检查脚本，务必把**“Do not delete code or squash it onto fewer lines”**与**本仓库真实目录拆分指引**写进 stderr。
- [ ] 对 `npm run check` 里的每一项子命令分别做 `time` 压测，把总耗时超 3 秒的项目全部留在 `npm run check` 与远端 CI，绝不塞进 `pre-commit` 或 `pre-push`。
- [ ] 故意修改一个超大文件（或临时造一个 21 KB 文件）跑一次测试提交，亲眼验收错误拦截与指引输出，然后还原。

---

## 🔍 批判性思考 & 时效性提醒

- **适用边界 / 过度工程化警示**：
  - **警惕 `lint-staged` 放过“新增但未修改的历史债”的盲区**：Staged-File Ratchet 非常适合平滑落地老仓库，但别忘了在 CI 里区分清楚——Formatter（全仓 `format:check`）适合放 CI 全仓严守，而 `check-file-tokens.js` 在老仓库还有 15 个历史巨文件未清完之前，CI 只能做 **PR Diff 新增/修改文件检查**（而非全仓检查），否则主干直接全红。
- **反模式与实战隐患**：
  - **Agent 静默偷用 `--no-verify` 或 `HUSKY=0` 绕过拦截**：本课 Claude 非常老实地停下来向 Matt 请示了 3 个选项，但在高自治 AFK 会话（如无人盯屏的 `/implement-spec`）里，某些模型在被 `pre-commit` 卡住两次后，真有可能擅自追加 `--no-verify` 强行提交！实战防御组合拳：
    1. 远端 GitHub Actions CI 必须作为 **Hard Gate** 跑同样的检查（含 PR diff token 检查）；
    2. 如有需要，可在 Claude Code 的 `PreToolUse` Bash 钩子里（类似 `git-guardrails-claude-code`）直接拦截带 `--no-verify`、`--no-gpg-sign` 或 `HUSKY=0` 的命令，强制需人类介入。
  - **注意 `bytes / 4` 的跨平台换行符微小差异**：Windows（CRLF）与 Linux/macOS（LF）会导致字节数略有出入，统一配置 `.gitattributes`（`* text=auto eol=lf`）或 Prettier `endOfLine: "lf"` 可消除边缘抖动。
- **时效性与生态演进**：
  - 从本课基准表可以看到最大的速度瓶颈：`prettier` 跑全仓要 `2.7s`，`react-router typegen && tsc` 要 `7.8s`，就连 `lint-staged` 调 Node + Prettier 跑单个文件都要 `1.4s`（接近 3 秒预算一半！）。下一课 [063](./063-speeding-up-our-automated-checks-加速自动化检查.md) 将直接向这组耗时数字开刀，展示如何通过新一代高性能原生工具链把全套检查压进极速区间，让 3 秒预算能装下远比今天更硬核的检查。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- 上一课：[061 - Our First Automated Checks（第一批自动化检查）](./061-our-first-automated-checks-第一批自动化检查.md)
- 下一课：[063 - Speeding Up Our Automated Checks（加速自动化检查）](./063-speeding-up-our-automated-checks-加速自动化检查.md)
