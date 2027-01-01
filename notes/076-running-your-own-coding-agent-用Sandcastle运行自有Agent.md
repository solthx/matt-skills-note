# 076 - Running Your Own Coding Agent（用 Sandcastle 运行自有 Agent）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `076 Running Your Own Coding Agent.mp4` |
| **视频时长** | `03:51` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `@ai-hero/sandcastle`（`.sandcastle/agent-workflows/shared/common.ts`）、`npm run cherry-pick`、`npm run reset`、`sandcastle.claudeCode` / `sandcastle.codex` / `sandcastle.pi` |
| **前置 / 关联课次** | 上一课：[075 Setting Up Secrets And Permissions](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) ｜ 下一课：[077 Your First Implementer](./077-your-first-implementer-你的第一个自动实现者.md) |
| **一句话结论（TL;DR）** | 拆解如何在工厂里一键替换底层 Agent Harness、模型与计费方式：通过单点配置 `.sandcastle/agent-workflows/shared/common.ts`（覆盖 13 处工作流引用）配合四步替换模板（定环境变量 → 改 `common.ts` → 改 5 个 YAML 的 CLI 安装 → 改 YAML Secret 映射），并牢记后续课程改用 **`npm run cherry-pick`** 而非 `npm run reset` 保住自定义配置。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- Matt 在片头 10 秒就明确说明：**如果你用 Claude 订阅 + Claude Code（已在 `075` 配好 `CLAUDE_CODE_OAUTH_TOKEN`），本课可以直接跳过。**
- 即便你要切换到 Anthropic API Key、OpenAI Codex、Copilot、OpenCode 或 Pi，整段 3 分 51 秒视频本质是一份结构极清晰的 4 步配置手册，外加一个极关键的防丢坑提醒（`npm run reset` 会抹掉你的自定义配置，后续必须改用 `npm run cherry-pick`）。阅读本文档不仅能 100% 拿走全部精确改动点与 `agent-implement.yml` 完整执行骨架，还额外附带了 **`@ai-hero/sandcastle v0.21.0` 最新 API 变更预警**（如 Codex 现已标准使用 `CODEX_API_KEY` 且新增 `approvalsReviewer: "auto_review"`），比直接看原片更防踩坑。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–01:08` | 展示单点文件 `.sandcastle/agent-workflows/shared/common.ts`（13 处引用）与支持的 Harness | 源码原文已完整还原在下方，看笔记即可 |
| `01:09–01:36` | 配方 1：Claude Code 从订阅 OAuth 切为 `ANTHROPIC_API_KEY`（6 文件 18 处替换） | 精确清单已在下文表格列出，看笔记即可 |
| `01:37–02:28` | 配方 2：从 Claude Code 切为 OpenAI Codex（5 文件 6 处 CLI 安装替换）+ 通用 4 步法则 | 看笔记即可（并请务必留意下文最新 Sandcastle `CODEX_API_KEY` 变化） |
| `02:53–03:51` | **`npm run reset` vs. `npm run cherry-pick`** 保配置对比 + 最终核对清单 | 关键规则一句话已说透，看笔记即可 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可掌握工厂切换任意 Coding Agent 的全套配方与防抹除纪律。

- **背景与要解决的问题**：[075](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) 默认按“Claude 订阅 + `CLAUDE_CODE_OAUTH_TOKEN`”配置了工厂；本课面向希望改用 **Anthropic API Key**、**OpenAI Codex** 或其他 Harness（Copilot / OpenCode / Pi / 自研 Provider）的工程师，给出标准替换流程。
- **核心观点与判断法则**：
  1. **单点抽象（Single Source of Truth）**：所有工厂脚本（`explore`、`build`、`decompose`/spec、`implement`、`review`、`update-branch` 共 **13 处引用**）都统一调用 `.sandcastle/agent-workflows/shared/common.ts` 导出的 `claudeAgent()`，修改这一个文件即可同步切换全部工作流的 Harness、模型与必需环境变量校验。
  2. **跨 Harness 切换的通用 4 步模板（`02:14`）**：
     1. 查明目标 Harness / 模型提供商所需的环境变量名；
     2. 在 `.sandcastle/agent-workflows/shared/common.ts` 切换 Sandcastle Harness 工厂函数（如 `sandcastle.claudeCode` → `sandcastle.codex` / `sandcastle.pi`）；
     3. 全局替换 5 个 `.github/workflows/agent-*.yml` 中的全局 CLI 安装步骤（共 **6 处**：`agent-implement-spec.yml` 有 2 处，其余 4 个各 1 处）；
     4. 全局替换 5 个 YAML 与 `common.ts` 中的 Secret 环境变量名（共 **18 处**），并在 GitHub Repository Secrets 录入对应新密钥。
  3. **默认跳过权限审批 + 可选 AI 审批模式（`00:44` 源码注释）**：Sandcastle 默认跳过 Agent 的交互权限确认（以跑通全自动 `AFK`）；在 `common.ts` 中给 Claude Code 传入 `permissionMode: "auto"` 可改为由 AI 介导审批工具调用（*注：最新 Sandcastle 已不再限于 Claude，Codex 现亦支持 `approvalsReviewer: "auto_review"`*）。
  4. **防配置丢失铁律（`02:53–03:29`）**：只要你改了 `common.ts` 和工作流 YAML，后续跟进新课**严禁再跑 `npm run reset`**（会直接抹除全部本地修改重置回 Claude 默认配置），必须改用 **`npm run cherry-pick`** 将新课变更挑拣叠加到当前分支，若遇合并冲突直接丢给本地 Coding Agent 解决即可。
- **最容易漏掉的隐形细节**：
  - 在 `agent-implement.yml` 的执行流水线中（`01:57`–`02:05`），Sandcastle 跑完 `Build the ticket` 步骤后紧跟一道确定性守门步骤——**`Check the agent committed`**（运行 `git rev-list --count "$BASE..HEAD"`，若 `commits -eq 0` 直接抛 `::error::The agent finished without committing anything...` 失败退出），专门兜住“Agent 跑完了全程却忘了 commit”的静默空转坑！
  - **版本时效预警**：视频中 Matt 演示 Codex 时写的环境变量是 `OPENAI_API_KEY`，但在最新官方 `@ai-hero/sandcastle v0.21.0` 文档中，Codex Provider 标准登录变量已统一为 **`CODEX_API_KEY`**——动手前务必以所安装 Sandcastle 版本的文档/类型定义为准。

---

## 🧠 核心脉络与深度拆解

### 1. 中枢配置 `.sandcastle/agent-workflows/shared/common.ts` 剖析（`00:25–01:08`）
- 整个课程工厂虽有 5 个 GitHub Actions YAML 与多个 `.sandcastle/agent-workflows/*` 子目录（`explore`、`build`、`decompose`/spec、`implement`、`review`、`update-branch`），但全部 **13 处引用**都收敛到 `shared/common.ts` 里的同一个工厂函数 `claudeAgent()`。
- **设计意图**：把“用哪个模型、走哪家 Harness、缺环境变量时立刻报错（`required(...)`）”全部集中在一处，避免在 5 个工作流脚本里散落硬编码导致改漏。
- **Sandcastle 内置支持的 Harness（`00:56–01:08`）**：视频提及 **Copilot**、**Claude Code**（`sandcastle.claudeCode`）、**Codex**（`sandcastle.codex`）、**OpenCode** 和 **Pi**（`sandcastle.pi`）；若使用小众或自研 Harness，Sandcastle 开放了自定义 Agent Provider 接口，也欢迎向官方提 PR。

### 2. 两条高频替换配方实操（`01:09–02:28`）

#### 配方 A：仍用 Claude Code，但从个人订阅（OAuth）切为按量付费 API Key（`01:09–01:36`）
只需改密钥名，**无需修改 CLI 安装步骤**：
1. 修改 `.sandcastle/agent-workflows/shared/common.ts`：`CLAUDE_CODE_OAUTH_TOKEN: required("CLAUDE_CODE_OAUTH_TOKEN")` → `ANTHROPIC_API_KEY: required("ANTHROPIC_API_KEY")`。
2. 全局搜索 `CLAUDE_CODE_OAUTH_TOKEN`（视频 `01:22` 精确命中 **6 个文件共 18 处**：`agent-explore.yml` 3 处、`agent-implement-spec.yml` 5 处、`agent-implement.yml` 3 处、`agent-review.yml` 3 处、`agent-update-branch.yml` 3 处、`common.ts` 1 处），全部替换为 `ANTHROPIC_API_KEY`（YAML 中为 `ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}`）。
3. 在 GitHub 仓库 `Settings → Secrets and variables → Actions` 新增 `ANTHROPIC_API_KEY` 替代 `CLAUDE_CODE_OAUTH_TOKEN`。

#### 配方 B：将整个工厂从 Claude Code 切换为 OpenAI Codex（`01:37–02:13`）
1. 修改 `common.ts`：把 `sandcastle.claudeCode("claude-opus-5-5", ...)` 换为 `sandcastle.codex("<desired-model>", { env: { OPENAI_API_KEY: required("OPENAI_API_KEY") } })`（*注意对照下方最新 Sandcastle v0.21.0 的 `CODEX_API_KEY` 变更说明*）。
2. 全局搜索 `npm install -g @anthropic-ai/claude-code`（视频 `01:57` 精确命中 **5 个文件共 6 处**：`agent-implement-spec.yml` 2 处，其余 4 个 `agent-*.yml` 各 1 处），全部替换为 `npm install -g @openai/codex`。
3. 将全部 YAML 中 Agent 步骤的 `CLAUDE_CODE_OAUTH_TOKEN: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}` 替换为 `OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}`（如 `agent-implement.yml` 的 `Build the ticket` 步骤）。
4. 在 GitHub Repository Secrets 新增 `OPENAI_API_KEY`。

### 3. 透视 `agent-implement.yml` 的完整远程执行骨架（`01:57–02:05` 屏幕代码）
在演示替换步骤时，视频完整露出了 `agent-implement.yml` 的关键执行链条，极其值得学习：
1. **依赖初始化**：`Setup Node.js 22` → `npm ci`
2. **安装 Harness CLI**：`npm install -g @anthropic-ai/claude-code`（或 `@openai/codex`）
3. **一次性测试数据库就绪**：`npm run db:migrate` → `npm run db:seed`（给远程 Agent 准备好可立即实测的本地环境）
4. **切出隔离分支与机器人身份**：`git config user.name "agent-factory[bot]"`、`git config user.email "agent-factory[bot]@..."`、`git checkout -b "$BRANCH"`
5. **调用 Sandcastle 启动 Agent（`Build the ticket`）**：仅向该步注入模型密钥（无 `FACTORY_PAT`），执行 `npx tsx .sandcastle/agent-workflows/implement/implement.ts`
6. **提交存在性硬核验（`Check the agent committed`）**：跑 `git rev-list --count "$BASE..HEAD"`，如果 `commits -eq 0` 直接输出 `::error::The agent finished without committing anything...` 中止流程，绝不推空分支开空 PR。

### 4. 保护你的自定义工厂配置：`reset` vs. `cherry-pick`（`02:53–03:51`）
- 课程前 75 节学员习惯了每课跑 `npm run reset <branch>` 切换到最新练习起点，但 `reset` 会**销毁工作区与当前分支的所有自定义改动**，把你辛辛苦苦改好的 Codex/API Key 配置瞬间洗回 Claude OAuth。
- 从本课起，只要你偏离了默认 Claude 订阅配置，就必须改用 **`npm run cherry-pick`**，将新课提交增量挑拣到你的自定义分支之上；遇到零星冲突时，直接让本地 Coding Agent 帮忙解决即可。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中 `.sandcastle/agent-workflows/shared/common.ts` 原文（`00:44` 帧）

```ts
// The one agent every factory workflow runs. It authenticates with a Claude
// subscription. To bill the API instead, pass ANTHROPIC_API_KEY here and in
// the workflow's env in place of CLAUDE_CODE_OAUTH_TOKEN.
//
// Sandcastle runs every agent with its permission checks skipped, so it can
// use any tool. Claude Code also accepts `permissionMode: "auto"` here for
// AI-mediated approvals instead (Claude only; other agents don't offer it).
export const claudeAgent = () =>
  sandcastle.claudeCode("claude-opus-5-5", {
    env: {
      CLAUDE_CODE_OAUTH_TOKEN: required("CLAUDE_CODE_OAUTH_TOKEN"),
    },
  });
```

### 2. `agent-implement.yml` 的 Agent 调用与提交兜底步骤（`02:05` 帧）

```yaml
- name: Build the ticket
  env:
    CLAUDE_CODE_OAUTH_TOKEN: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}
  run: npx tsx .sandcastle/agent-workflows/implement/implement.ts

# 紧接在后的防御性检查：确保 Agent 真正产出了 commit（git rev-list --count "$BASE..HEAD"）
# 若 commits -eq 0 则直接报错中断，避免继续推送空分支或打开无效 PR
```

### 3. 主流配置映射速查表（课程视频 vs. 最新 `@ai-hero/sandcastle v0.21.0` 官方源码对照）

对照 [`mattpocock/sandcastle`](https://github.com/mattpocock/sandcastle) 最新 `v0.21.0` 的 `agent-providers.md`、`agent-provider-api.md` 与 `environment-variables.md`：

| Harness 工厂函数 | 底层无头执行命令（v0.21.0） | 全局安装包 | 认证环境变量（注意最新变更！） | AI 自动审批 / 预算护栏（v0.21.0 新增） |
| :--- | :--- | :--- | :--- | :--- |
| `claudeCode(model, opts)` | `claude --print`（Prompt 走 stdin） | `@anthropic-ai/claude-code` | `CLAUDE_CODE_OAUTH_TOKEN`（订阅）或 `ANTHROPIC_API_KEY`（API） | `permissionMode: "auto"`、`effort`、`maxBudgetUsd`、`maxTurns`、`config`（强类型 `ClaudeCodeConfig`） |
| `codex(model, opts)` | `codex exec ... -` | `@openai/codex` | 视频用 `OPENAI_API_KEY`；**v0.21.0 官方文档标准变量为 `CODEX_API_KEY`** | **现已支持 `approvalsReviewer: "auto_review"`**（不再是 Claude 独享！）、`effort`、`config`（`CodexConfig`） |
| `copilot(model, opts)` | `copilot` | GitHub Copilot CLI | **`COPILOT_GITHUB_TOKEN`**（优先级高于 `GH_TOKEN`/`GITHUB_TOKEN`，防与 Issue Tracker 令牌冲突） | 需勾选 `Copilot Requests` 权限 |
| `cursor(model, opts)` | `agent --print` | Cursor CLI | `CURSOR_API_KEY` | v0.21.0 原生内置 |
| `opencode(model, opts)` | `opencode run` | OpenCode CLI | `OPENCODE_API_KEY` | 支持 `config`（`OpenCodeConfig`，经 `OPENCODE_CONFIG_CONTENT` 传入） |
| `pi(model, opts)` | `pi -p` | Pi CLI | `ANTHROPIC_API_KEY`（可按 provider 配置） | 视频 `01:06` 已现身，v0.21.0 完整支持 |
| `vibe(model, opts)` | `vibe -p` | Mistral Vibe CLI | `MISTRAL_API_KEY` | v0.21.0 原生内置 |

**特别值得关注的 3 项最新源码演进**：
1. **Codex 审批模式追平 Claude**：课程 `common.ts` 注释写着 `"Claude only; other agents don't offer it"`，但最新 Sandcastle 中 `codex()` 已经支持 `approvalsReviewer: "auto_review"`，在 `noSandbox()` 下同样可以不用完全裸奔。
2. **新增预算与轮次熔断护栏**：最新 `ClaudeCodeOptions` 内置了 **`maxBudgetUsd`** 与 **`maxTurns`**，甚至支持通过函数式 **`extraArgs: () => [...]`** 在多轮迭代间动态读取剩余预算，防止 AFK 远程工厂陷入死循环把 API 余额一夜烧穿。
3. **跨 Provider `env` 兼容性**：最新 `ClaudeCodeOptions` 依然保留 `env?: Record<string, string>`，与本课 `common.ts` 写法兼容；但 Codex / Copilot 等新版本的默认环境变量命名建议对照自己 `package.json` 锁定的 `@ai-hero/sandcastle` 版本核实一遍。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Central Agent Config (`common.ts`)** | 工厂脚本的单一 Agent 工厂配置模块（`.sandcastle/agent-workflows/shared/common.ts`），集中管理 Harness、模型名、权限模式与必需环境变量校验，被全部工作流统一引用。 | 在每个工作流脚本里各自硬编码模型与 CLI |
| **Agent Harness（Agent 驾驶舱 / 外壳）** | 包裹大模型 API、负责工具调用循环、文件编辑与终端执行的 CLI 运行时（如 Claude Code、Codex、OpenCode、Copilot、Pi）。 | 把模型本身（如 Opus 5.5）与执行外壳（Claude Code）混为一谈 |
| **`permissionMode: "auto"` / `approvalsReviewer: "auto_review"`** | 替代 `--dangerously-skip-permissions` 的 AI 介导工具审批机制，在无容器沙箱（`noSandbox()`）下为自主 Agent 提供额外一道命令安全复核。 | 误以为只能二选一：人工弹窗确认或彻底无审批裸奔 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **将 Agent 选型收敛到一个 `common.ts` 是多工作流工厂的标配设计**：模型每几个月就换代一次，把 Harness 与模型锁死在 5 个独立脚本里会迅速沦为维护灾难。
2. **工作流里务必加上“Agent 产出后置校验”（如 `git rev-list --count "$BASE..HEAD"`）**：远程 Agent 静默退出、只解释不改代码、或改了文件忘记 `git commit` 都是高频偶发故障，靠 5 行 Shell 门禁就能拦截空转。
3. **跨 Harness 切换时，不仅要改代码，更要核对三处外围配对**：① CI 里的全局 `npm install -g` 包名、② YAML 里每个 Agent Step 的 `env:` 注入、③ GitHub Repository Secrets 键名——漏掉任何一处都会在运行时炸雷。

### 切换自有 Agent 的 4 步核对清单
- [ ] **Step 1 确认环境变量**：核对当前所用 `@ai-hero/sandcastle` 版本的官方文档，确认精确的环境变量名（如 `ANTHROPIC_API_KEY`、`CODEX_API_KEY` / `OPENAI_API_KEY`、`COPILOT_GITHUB_TOKEN`）。
- [ ] **Step 2 更新 `common.ts`**：切换 Harness 函数、目标模型名及 `required("<ENV_VAR>")`，同时按需配置 `effort`、`maxBudgetUsd` / `maxTurns`（强烈建议 API 计费用户设硬预算上限！）。
- [ ] **Step 3 批量更新全部 5 个 `.github/workflows/agent-*.yml`**：
  - 全局检查并替换 `npm install -g @anthropic-ai/claude-code`（共 6 处，别漏了 `agent-implement-spec.yml` 里的第 2 处）；
  - 全局搜索 `CLAUDE_CODE_OAUTH_TOKEN` 确认 **0 处残留**，全部替换为新 Secret 映射。
- [ ] **Step 4 更新 Secrets & 切换课程同步命令**：在 GitHub Repository Secrets 中录入新密钥（保留 `FACTORY_PAT`）；之后跟进新课一律用 `npm run cherry-pick` 替代 `npm run reset`。

---

## 🔍 批判性思考 & 时效性提醒

- **API Key 计费跑 AFK 工厂的“爆账单”硬防线**：
  - 用个人订阅 OAuth（`CLAUDE_CODE_OAUTH_TOKEN`）跑失控最多撞上官方限流停机；但一旦切到按量计费的 `ANTHROPIC_API_KEY` 或 `OPENAI_API_KEY` / `CODEX_API_KEY`，如果某个远程 Agent 陷入“改代码 → 测试红 → 再改”的死循环，几小时内就可能烧掉几十甚至上百美元。
  - **实战强烈建议**：API Key 用户务必同时在两层设熔断——（1）在模型厂商控制台设置月度/单 Key 消费硬顶；（2）在 Sandcastle 配置里启用 **`maxBudgetUsd`**、**`maxTurns`** 以及 GitHub Actions Job 级 **`timeout-minutes`**（例如单张实现票限 `25–30` 分钟）。
- **警惕不同 Harness 行为差异导致 Prompt 退化**：
  - 虽然 Sandcastle 屏蔽了 CLI 调用语法，但不同 Harness 对 `CLAUDE.md` vs `AGENTS.md`、`.claude/skills/` vs `.agents/skills/` 的自动发现路径以及工具默认行为并不完全一致。切到 Codex / OpenCode / Pi 后，务必按下一课 [077](./077-your-first-implementer-你的第一个自动实现者.md) 的方式在 GitHub Actions 里完整跟读首次运行的日志，确认它确实读到了项目技能与测试命令。
- **YAML 重复的工程取舍**：
  - 本课能看到修改一次安装命令要在 5 个 YAML 里改 6 处——在真实生产仓库中，可以把“安装 Node + 安装 Agent CLI + 迁移/Seed 测试库”封装成仓库内局部 **Composite Action**（如 `.github/actions/setup-factory-agent/action.yml`），以后换 Harness 连 YAML 都只需改 **1 处**！

---

## 🔗 延伸参考

- 上一课：[075 - Setting Up Secrets And Permissions（配置密钥与最小权限）](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md)
- 下一课：[077 - Your First Implementer（你的第一个自动实现者）](./077-your-first-implementer-你的第一个自动实现者.md)
- [Sandcastle Agent Providers 官方清单 — `agent-providers.md`](https://github.com/mattpocock/sandcastle/blob/main/docs/guide/agent-providers.md)
- [Sandcastle Agent Provider API（含 `maxBudgetUsd` / `approvalsReviewer`）— `agent-provider-api.md`](https://github.com/mattpocock/sandcastle/blob/main/docs/guide/agent-provider-api.md)
- [Sandcastle Codex 官方配置指南 — `guide-codex.md`](https://github.com/mattpocock/sandcastle/blob/main/docs/guide/guide-codex.md)
