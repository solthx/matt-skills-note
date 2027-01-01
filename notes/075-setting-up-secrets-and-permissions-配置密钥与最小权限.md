# 075 - Setting Up Secrets And Permissions（配置密钥与最小权限）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `075 Setting Up Secrets And Permissions.mp4` |
| **视频时长** | `06:07` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `npm run reset add-factory-workflows`、`claude setup-token`、GitHub Fine-grained PAT、`FACTORY_PAT`、`CLAUDE_CODE_OAUTH_TOKEN` |
| **前置 / 关联课次** | 上一课：[074 Sandboxing The Factory](./074-sandboxing-the-factory-为工厂构建安全沙箱.md) ｜ 下一课：[076 Running Your Own Coding Agent](./076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md) |
| **一句话结论（TL;DR）** | 打通 GitHub Actions 软件工厂的认证与权限底座：解释为何必须用 6 项精确权限的单仓 Fine-grained `FACTORY_PAT` 打破默认 `GITHUB_TOKEN` 的“禁止链式触发 Action”封锁，拆解工作流内“Agent 步骤零 GitHub Token + `explore`/`apply` 拆 Job”的纵深防御架构，配齐 1 年期 `CLAUDE_CODE_OAUTH_TOKEN`（防终端换行截断坑），并锁死公开仓库的 `Collaborators only` 防线。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 本课属于**高价值基础设施配置与安全架构实操**。如果你平时经常配置 GitHub Fine-grained PAT 与 Actions Secrets，直接照着下文清单复制 6 项权限并配置 `Collaborators only` 会比看 6 分钟点击录屏快得多。
- 真正值得留意（甚至原片里口播一带而过、藏在屏幕注释里的精华）有两块：**（1）工作流 YAML 里的步级 Token 隔离与诚实威胁模型注释（`00:19–01:31`）**——已在本文完整还原；**（2）`claude setup-token` 的完整 OAuth 流程与超长 Token 终端换行复制暗坑（`03:50–04:40`）**。首次搭建这套工厂时可按需定向跳看以下两个片段。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:55` | `npm run reset add-factory-workflows` 脚手架 5 个 `agent-*.yml` 并搜索 `secrets.` | 看笔记即可（全部 5 个文件名与顶层注释架构已完整还原） |
| `00:56–01:31` | **为何默认 `GITHUB_TOKEN` 不能串起软件工厂**（防死循环封锁 + 默认不可提 PR） | **可按需跳看（~35 秒）**：直观理解 Label 驱动多阶段联动的底层限制 |
| `01:32–03:11` | GitHub UI 一步步创建单仓 Fine-grained PAT（6 项权限）并写入 `FACTORY_PAT` | 熟悉 GitHub 设置的工程师直接照下文表格勾选即可，不熟可照着点 |
| `03:50–04:40` | **`claude setup-token` 生成 1 年期 `CLAUDE_CODE_OAUTH_TOKEN` 与终端换行复制陷阱** | **建议首次配置跳看（~50 秒）**：亲眼看清 `c` 键复制 OAuth URL 与防复制进换行符的细节 |
| `04:40–06:07` | 默认分支 `main` 要求 + `Triage` 标签权限门禁 + 锁死公开仓库 Issues/PRs 仅限协作者 | 关键开关路径已完整记录在清单中，看笔记即可 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可零遗漏配置整套工厂密钥、权限与安全防线。

- **背景与要解决的问题**：运行 `npm run reset add-factory-workflows` 后，仓库新增 5 个 GitHub Actions 工厂工作流（`agent-explore.yml`、`agent-implement.yml`、`agent-implement-spec.yml`、`agent-review.yml`、`agent-update-branch.yml`），它们运行在远程无交互的 Runner 上，必须解决**“怎么安全调用 GitHub API 串联下游 Action”**、**“怎么免交互登录大模型”**以及**“怎么防止外人白嫖/攻击你的公开工厂仓库”**三大问题。
- **核心观点与判断法则**：
  1. **为何不能只用 GitHub Actions 自带的 `GITHUB_TOKEN`**：
     - GitHub 为了防止 Actions 互相触发造成无限死循环，**刻意禁止默认 `GITHUB_TOKEN` 触发另一个 GitHub Action**，且默认不允许它打开 Pull Request。
     - 软件工厂依赖 Label 接力（例如 `agent-implement.yml` 提 PR 并打上 `agent:review` 标签，触发 `agent-review.yml`），因此必须创建一个专属的 Fine-grained Personal Access Token 存入 **`FACTORY_PAT`**。
  2. **`FACTORY_PAT` 的最小权限配方（严格单仓锁定）**：
     - 仓库范围选 **`Only select repositories`**（仅绑定当前工厂仓库，绝不放开全账号）；有效期设 `90 days`。
     - 精确开启 **6 项 Repository permissions**，其余一律 **`No access`**：
       - `Actions`: **Read and write**
       - `Contents`: **Read and write**
       - `Issues`: **Read and write**
       - `Metadata`: **Read-only**（必选默认）
       - `Pull requests`: **Read and write**
       - `Workflows`: **Read and write**（**关键隐形原因**：`agent-update-branch.yml` 注释指出，若主干修改了 `.github/workflows/*`，缺少此权限会导致合并分支时被 GitHub 拒绝！）
  3. **工作流内部的“步级 Token 隔离”与清醒的威胁模型（屏幕 YAML 注释精华）**：
     - `secrets.GITHUB_TOKEN` 通过 job 级 `permissions:` 缩权，且仅用于 `actions/checkout`（配合 **`persist-credentials: false`**，不把凭据写进磁盘 `.git/config`）。
     - `FACTORY_PAT`（以 `GH_TOKEN` 传入）**绝不挂在 Job 级别**，仅注入给真正调 GitHub 的独立步骤（读票、push、提 Draft PR、留评论）；**运行 Agent 的步骤及执行 Agent 所写代码的步骤，环境变量里完全没有 GitHub Token**。
     - `agent-explore.yml` 甚至拆成两个独立 Job：`explore`（只读 Agent 无 GitHub Token）与 `apply`（无 Agent，纯校验 JSON 计划后写评论/关重复单）。
     - **不自欺欺人的安全边界认知**：工作流注释坦诚指出，把 PAT 藏在 Agent 环境变量之外只是**纵深防御（Defense-in-Depth）**，并非硬沙箱墙（因为未隔离的 Agent 与后续 push 步骤共用同一台 Runner）。**真正硬的安全边界是“谁能触达 Agent”**。
  4. **远程模型认证（Claude 订阅版）**：
     - 本地跑 `claude setup-token` 生成 **1 年有效期** 的 `scope=user:inference` OAuth Token（需 Claude 付费订阅），写入仓库 Secret **`CLAUDE_CODE_OAUTH_TOKEN`**。
     - **实操暗坑**：终端里返回的 Token 极长且会自动折行，复制粘贴时务必确认**没有混入多余的换行符**。
  5. **防外人触发与防垃圾污染的双重门禁**：
     - **执行触发门禁**：GitHub 默认只有 **`Triage` 及以上角色** 的协作者才能给 Issue/PR 贴标签，路人无法贴 `agent:implement` 盗刷你的额度。
     - **公开仓库防污染**：在 `Settings → General → Features` 下，把 **Issues** 和 **Pull requests** 的创建权限都收紧为 **`Creation allowed by: Collaborators only`**，防止野路子用户或误配的外部 Agent 往你的演示/公开工厂里灌垃圾单。
     - **生效前提**：GitHub Actions 工厂工作流从**默认分支（`main`）**读取定义，务必将工作流推送至 `main` 后再触发。
- **关键实操链路回放**：
  `npm run reset add-factory-workflows` → `创建单仓 6 权限 Fine-grained PAT 并存为 FACTORY_PAT` → `终端执行 claude setup-token 获取 1 年 OAuth Token 并无换行存入 CLAUDE_CODE_OAUTH_TOKEN` → `确认工作流已推上 main` → `将公开仓库 Issues/PRs 创建权限锁死为 Collaborators only`。

---

## 🧠 核心脉络与深度拆解

### 1. 工厂工作流全景与“步级 Token 隔离”架构（`00:00–00:55`）
执行 `npm run reset add-factory-workflows` 后，仓库在 `.github/workflows/` 下落盘了 5 条完整的自动化工作流，并与 `.sandcastle/agent-workflows/` 中的 TypeScript 编排脚本及 `prompt.md` 一一对应：

| Workflow 文件 | 职责与核心安全设计（据 `00:19` / `00:49` / `00:56` 帧） |
| :--- | :--- |
| `agent-explore.yml` | **双 Job 读写分离**：`explore` Job 仅在前置列单步骤用 `FACTORY_PAT`，Agent 本身只读运行且**零 GitHub Token**；`apply` Job 完全不启动 Agent，仅校验上游产出的结构化计划后再执行评论/关闭重复单 |
| `agent-implement.yml` | 消费单个 Issue（对应 `.sandcastle/agent-workflows/implement/implement.ts` + `prompt.md`），由标签触发，按步隔离 `GH_TOKEN` 后提 Draft PR |
| `agent-implement-spec.yml` | 按队列串联推进整份 Spec 拆分出的多张工单 |
| `agent-review.yml` | 独立于构建者的审查工作流，由 `agent:review` 标签触发 |
| `agent-update-branch.yml` | 将目标基线分支合入 PR（对应 `.sandcastle/agent-workflows/update-branch/update-branch.ts`），显式说明了为何 `FACTORY_PAT` 必须包含 `Workflows: Read and write` |

**深挖 YAML 注释里的三层 Token 隔离设计（`00:49` / `00:56` / `03:12`）**：
1. **`actions/checkout` 不留盘凭据**：显式设置 `persist-credentials: false`，并把默认 `secrets.GITHUB_TOKEN` 在 job 级 `permissions:` 收到最小只读，彻底杜绝 Agent 通过读 `.git/config` 顺走认证头。
2. **`GH_TOKEN` 严格 Step-scoped**：永远不把 `FACTORY_PAT` 放进 Job 顶层 `env:`，只在读 Ticket、推送分支、开 Draft PR、发评论的特定 Step 里单次注入；**Agent 执行 Step 以及任何运行 Agent 生成代码的测试/构建 Step 中，`GH_TOKEN` 均不存在**。
3. **清醒的威胁模型（Threat Model）**：`agent-update-branch.yml` 注释特意提醒工程师不要产生虚假安全感——在同一个 Runner 上，若 Agent 完全被恶意提示词注入（Prompt Injection），它仍有可能污染工作区里的文件或 Git hook 去影响随后的 push 步骤。因此，**隔离环境变量是纵深防御（Defense-in-Depth），真正的安全护城河是“入口准入控制”**：只接受来自协作者的同仓 PR，以及只有 `Triage`+ 权限者才能贴上的触发标签。

### 2. 打破 `GITHUB_TOKEN` 死循环限制：配置 `FACTORY_PAT`（`00:56–03:11`）
- **为什么 `GITHUB_TOKEN` 不够用？**
  - 当流水线走向 `Explore → Approve → Implement → Review → Merge` 自动接力时，一个工作流（例如 `agent-implement`）在结束时打开 PR 或给 PR 贴上 `agent:review` 标签，期望立刻唤起下一个工作流（`agent-review`）。
  - GitHub Actions 平台出于防无限递归保护，**故意让默认 `GITHUB_TOKEN` 触发的事件静默忽略、不再派生新 Workflow**，且默认禁止其创建 PR。
  - 解决办法是签发单仓 Fine-grained PAT 作为 **`FACTORY_PAT`**。

- **Fine-grained PAT 精确配置表（`01:32–02:42`）**：
  - 路径：GitHub 个人头像 → `Settings` → 左侧底部 `Developer settings` → `Personal access tokens` → `Fine-grained tokens` → `Generate new token`
  - 基础字段：`Token name`（如 `cohort-factory-token`）、`Expiration`（`90 days`）、`Repository access` 选 **`Only select repositories`** 并只勾目标仓库。

| Repository Permission | 所需权限级别 | 工程用途说明 |
| :--- | :--- | :--- |
| **Actions** | `Read and write` | 读取/联动工作流运行与工件（Workflows, workflow runs and artifacts） |
| **Contents** | `Read and write` | 推送分支、读写提交与合并代码 |
| **Issues** | `Read and write` | 读取 Issue 详情、写评论、增删状态与触发标签 |
| **Metadata** | `Read-only` | GitHub 强制必需的基础元数据读取 |
| **Pull requests** | `Read and write` | 创建 Draft PR、读写审查评论与标签 |
| **Workflows** | `Read and write` | 允许合并或推送包含 `.github/workflows/*` 变更的基线分支而不被 GitHub 拒绝 |
| *其他全部权限* | `No access` | 严格遵守最小权限原则 |

- **存入仓库密钥（`02:43–03:11`）**：目标仓库 `Settings → Secrets and variables → Actions → Repository secrets → New repository secret`，名称严格大写 **`FACTORY_PAT`**。

### 3. 远程模型认证：`claude setup-token` 与换行陷阱（`03:12–04:40`）
- **本地 vs. 远程认证差异**：本地 `HITL` 跑一次交互式浏览器登录后凭据就持久化在本机；远程一次性 Runner 每次启动都是空白机器，必须靠环境变量透传模型提供商 Token。
- **Claude 订阅用户的标准流程（`03:57–04:40`）**：
  1. 在本地终端运行 **`claude setup-token`**（视频中为 Claude Code `v2.1.301`），提示签发 **1 年有效期（long-lived 1-year）** 的推理授权令牌（`scope=user:inference`，需 Claude 付费订阅）。
  2. 终端输出 OAuth 授权链接，按 `c` 复制链接到浏览器登录授权，将回调授权码粘贴回 `Paste code here if prompted >`。
  3. **避坑重点（`04:17–04:24`）**：生成的 Token 字符串极长，在终端里会被折成多行；直接框选复制极易把**换行符 `\n`** 带进剪贴板，导致远程 Actions 认证静默失败！粘贴进 GitHub Secret **`CLAUDE_CODE_OAUTH_TOKEN`** 前务必清理所有换行与首尾空格。
  - *(若不使用 Claude 订阅、想改用 Anthropic API Key 或 OpenAI Codex 等其他 Agent，直接看下一课 [076](./076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md)。)*

### 4. 默认分支机制与公开仓库防滥用加固（`04:40–06:07`）
- **必须先推 `main`（`04:40–04:56`）**：GitHub Actions 的事件监听（如 `issues: types: [labeled]`）只认**默认分支（`main`）**上的工作流文件；本地 `reset` 出工作流分支后若没推到远端 `main`，贴标签不会有任何反应。
- **两层外人防线（`04:56–06:07`）**：
  1. **原生标签门禁（`Triage`+）**：在公开仓库中，普通只读访客（Base role `Read`）**无权给 Issue/PR 添加标签**，只有具备 `Triage` 或更高角色的仓库协作者才能靠贴 `agent:*` 标签驱动工厂烧 Token。
  2. **主动封堵垃圾单源头（`Settings → General → Features`）**：
     - **`Issues` → `Issue permissions` → `Creation allowed by: Collaborators only`**（`05:40`）
     - **`Pull requests` → `Pull request permissions` → `Creation allowed by: Collaborators only`**（`05:52`）
     - 目的：既避免路人提交垃圾 Issue/恶意 PR 污染学习或演示仓库，也挡住针对公开仓库的自动化扫描/Prompt Injection 试探。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 本课核心终端命令与 Secret 清单

```bash
# 1. 将 5 个软件工厂 GitHub Actions 工作流引入本地仓库
npm run reset add-factory-workflows

# 2. 签发 1 年有效期的 Claude 订阅 OAuth Token（注意剔除终端折行产生的换行符！）
claude setup-token
```

```text
GitHub Repository Secrets（Settings → Secrets and variables → Actions）：
├── FACTORY_PAT              # 单仓 Fine-grained PAT（仅开放 6 项最小权限）
└── CLAUDE_CODE_OAUTH_TOKEN  # 1 年期 Claude 订阅令牌（API Key / 其他 Agent 替换方式见 076）
```

### 2. 与 `mattpocock/sandcastle` 最新官方文档对照

对照 [`mattpocock/sandcastle`](https://github.com/mattpocock/sandcastle) 最新 `docs/guide/environment-variables.md`、`guide-claude-code.md` 与 `guide-no-sandbox.md`：
- **高度一致的设计**：
  - `CLAUDE_CODE_OAUTH_TOKEN` 的签发入口依然是宿主机运行 `claude setup-token`，并且与 `ANTHROPIC_API_KEY` 互斥二选一。
  - 官方文档同样把“限制 Agent 可见的环境变量”作为核心安全原则——明确要求宿主机/沙箱控制面密钥与 Agent 可读的 `.sandcastle/.env` 物理隔离。
- **官方最新文档补充的进阶实践**：
  - **在 `noSandbox()` 模式下如何保护宿主机环境（`guide-no-sandbox.md`）**：文档专门提醒，在 `noSandbox()` 下 Agent 默认能读到整个 Shell 环境变量；若要只在单次运行暴露 GitHub Token，应通过 `noSandbox({ env: { GH_TOKEN: process.env.CI_GH_TOKEN ?? "" } })` 显式透传，并在缺乏外层容器保护时配合 `claudeCode("opus", { permissionMode: "auto" })` 保留 AI 介导的工具审批。
  - **凭据密码管理器集成**：最新 Sandcastle 文档新增了 `docs/guide/password-manager-secrets.md`，支持本地开发阶段把密钥托管在密码管理器中而非明文常驻磁盘 `.env`。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **`FACTORY_PAT`** | 专用于软件工厂的单仓 Fine-grained Personal Access Token（严格 6 项最小权限），用于绕过默认 `GITHUB_TOKEN` 无法链式触发下游 GitHub Actions 与开 PR 的平台限制。 | 使用全账号 Classic PAT，或误以为默认 `GITHUB_TOKEN` 可串联多阶段工作流 |
| **Step-Scoped Token Isolation（步级令牌隔离）** | 工作流内绝不把 `GH_TOKEN`/`FACTORY_PAT` 挂载到 Job 全局环境，而是仅注入给真正调用 GitHub API 的独立步骤，并配合 `persist-credentials: false` 让 Agent 与测试代码步骤零凭据运行。 | Job 顶层全局暴露 `GH_TOKEN` |
| **Explore / Apply Job Split（探索与应用双 Job 拆分）** | `agent-explore.yml` 采用的读写解耦安全模式：`explore` Job 让 Agent 无 GitHub Token 只读分析并输出结构化计划，`apply` Job 不运行任何 Agent、纯校验计划后执行写操作。 | 给探索 Agent 直接发全写权限一边分析一边关单 |
| **`Triage` Role Label Gate（`Triage` 标签准入门禁）** | GitHub 原生权限边界——仅仓库 `Triage` 及以上角色可贴 Label，构成“防止陌生人通过贴 `agent:*` 标签盗用算力与密钥”的真正第一道防线。 | 把安全全部寄托在环境变量隐藏上 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **默认 `GITHUB_TOKEN` 的防递归机制是串联多阶段 Actions 的第一只拦路虎**：只要你的工厂需要“上游 Action 开 PR / 贴标签 → 自动唤起下游 Action”，就必须引入单仓 `FACTORY_PAT`（或生产环境下的 GitHub App Installation Token）。
2. **`Workflows: Read and write` 是最容易漏掉的 1 项权限**：如果不给，一旦 `main` 改过工作流文件，自动合并主干进 PR 的 `agent-update-branch` 就会在 `git push` 时被 GitHub 拒绝。
3. **环境变量隔离只是纵深防御，入口准入才是硬边界**：永远清楚“谁能把文本喂进 Agent 的上下文”——在公开仓库中务必用 `Triage`+ 标签门禁与 `Collaborators only` 双重锁死入口。

### 可直接复用的 5 分钟落地清单
- [ ] **创建单仓 `FACTORY_PAT`**：进入 GitHub `Settings → Developer settings → Fine-grained tokens`，绑定 `Only select repositories`，精确勾选 `Actions (RW)`、`Contents (RW)`、`Issues (RW)`、`Metadata (R)`、`Pull requests (RW)`、`Workflows (RW)`，其余全部 `No access`，保存至仓库 Secret `FACTORY_PAT`。
- [ ] **签发并清洗模型密钥**：本地跑 `claude setup-token`（或按 [076](./076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md) 准备 API Key），**先粘贴到单行文本编辑器确认零换行符**，再保存为 `CLAUDE_CODE_OAUTH_TOKEN`。
- [ ] **审计自己的工作流文件**：检查是否所有 `actions/checkout` 都加了 `persist-credentials: false`，且 `GH_TOKEN` 只出现在独立的 GitHub 调用步骤、从未出现在运行 Agent 或跑单测的 `env:` 里。
- [ ] **收紧公开仓库防线**：进入 `Settings → General → Features`，将 `Issue permissions` 和 `Pull request permissions` 设为 `Collaborators only`（非公开演示/团队内部仓库则确认成员权限最小化）。
- [ ] **同步到默认分支**：确保 `.github/workflows/agent-*.yml` 已推送到 `main`，否则标签触发不会生效。

---

## 🔍 批判性思考 & 时效性提醒

- **个人学习用 `FACTORY_PAT` vs. 团队生产改用 GitHub App**：
  - Fine-grained PAT 绑定在某个具体员工的个人账号下：90 天到期需要手工续期、员工离职即失效，且所有操作在审计日志里都记在该员工名下，甚至允许该 PAT 触发的行为突破某些分支保护配置。
  - **生产升级建议**：一旦软件工厂进入多人团队长期运行，强烈建议把 `FACTORY_PAT` 替换为**专属 GitHub App**（配合官方 `actions/create-github-app-token` 在每个需要调用 GitHub 的 Step 里动态签发 **1 小时短生命周期 Token**）。这样既天然具备独立机器人身份（`your-factory[bot]`）、无 90 天过期烦恼，还能与 Branch Protection / Required Reviewers 干净配合。
- **警惕 `Workflows: Read and write` 的权限放大风险**：
  - 赋予 `Workflows: Read and write` 意味着一旦该 PAT 泄露或被恶意代码利用，攻击者可篡改 `.github/workflows/*.yml` 在下一次触发中直接窃取全部 Repository Secrets。因此，如果企业生产仓库不需要自动执行 `agent-update-branch` 来合入工作流变更，**建议默认关闭 `Workflows` 写权限**，遇到修改工作流的 PR 交由人工 `HITL` 合并，从根本上砍掉“工作流自篡改”攻击面。
- **Claude 订阅 OAuth Token 用于远程 CI 的条款与配额注意**：
  - 使用个人订阅签发的 `CLAUDE_CODE_OAUTH_TOKEN` 跑高频远程工厂容易撞上订阅的滑动窗口限流（Rate Limit），且团队共享或大规模商业自动化应核对 Anthropic 当期服务条款并按需切换为按量计费的 `ANTHROPIC_API_KEY`（具体切换步骤见下一课 [076](./076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md)）。

---

## 🔗 延伸参考

- 上一课：[074 - Sandboxing The Factory（为工厂构建安全沙箱）](./074-sandboxing-the-factory-为工厂构建安全沙箱.md)
- 下一课：[076 - Running Your Own Coding Agent（用 Sandcastle 运行自有 Agent）](./076-running-your-own-coding-agent-用Sandcastle运行自有Agent.md)
- [Sandcastle 环境变量与密钥安全官方文档 — `environment-variables.md`](https://github.com/mattpocock/sandcastle/blob/main/docs/guide/environment-variables.md)
- [GitHub Docs — Triggering a workflow from a workflow (`GITHUB_TOKEN` 限制说明)](https://docs.github.com/en/actions/using-workflows/triggering-a-workflow#triggering-a-workflow-from-a-workflow)
