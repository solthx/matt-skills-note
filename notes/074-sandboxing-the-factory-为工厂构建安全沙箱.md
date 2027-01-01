# 074 - Sandboxing The Factory（为工厂构建安全沙箱）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `074 Sandboxing The Factory.mp4` |
| **视频时长** | `04:30` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `@ai-hero/sandcastle`（`sandcastle.run()`）、GitHub Actions、`docker()` / `podman()` / `vercel()` / `noSandbox()` |
| **前置 / 关联课次** | 上一课：[073 Our Factory's Goal](./073-our-factorys-goal-软件工厂的目标与信任阶梯.md) ｜ 下一课：[075 Setting Up Secrets And Permissions](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) |
| **一句话结论（TL;DR）** | 确立「**本地跑 `HITL`、远程沙箱跑 `AFK`**」的工厂基础设施铁律：用 `1 server = 1 bot` 一次性解决本地多 Agent 的资源争抢、整机爆炸半径和团队无法共享三大瓶颈，并选用“公开仓库免费 + 原生贴近 Issues/PRs”的 **GitHub Actions** 搭配 TypeScript 编排库 **Sandcastle（`@ai-hero/sandcastle`）** 落地。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全部内容为 Excalidraw 架构对比图、GitHub Actions 官网页面与 `@ai-hero/sandcastle` README 导览，没有实操调试或现场踩坑演示。
- 笔记已完整还原 Local vs. Remote 三维度架构图、GitHub Actions 选型理由、视频内展示的 Sandcastle API 示例代码，并额外对照了 **`mattpocock/sandcastle` 最新 `v0.21.0` 官方源码**（相比视频录制时已从 4 种沙箱扩至 11 种、从 3 种 Agent 扩至 7 种）。直接读笔记即可 100% 吸收并获得比原片更前沿的选型视野。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:53` | 回顾 073 目标流水线 + **Local (`HITL`) vs. Remote (`AFK`)** 核心分工 | 纯架构定调，看笔记即可 |
| `00:53–02:03` | 远程沙箱三大优势图解（资源扩展 / 故障隔离 / 团队共享池） | 对比图非常清晰，但逻辑已完整文字+图解还原，可跳过 |
| `02:03–03:07` | 云端托管选型（EC2 / K8s / Daytona / E2B / Vercel）与课程选用 **GitHub Actions** 的理由 | 纯选型说明，看笔记即可 |
| `03:07–04:30` | **Sandcastle（`@ai-hero/sandcastle`）** README 速览、内置 Provider 与代码示例 | README 原文与最新 `v0.21.0` 演进已在下文完整对照，可直接跳至 075 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60–90 秒读完这一节，即可拿走远程工厂架构决策依据与 Sandcastle 核心用法。

- **背景与要解决的问题**：接续 [073](./073-our-factorys-goal-软件工厂的目标与信任阶梯.md)，当我们沿着 Trust Ladder 同时运行十几个甚至几十个自主 Agent 时，全部塞在一台开发笔记本本地运行会在资源、安全和协作三方面彻底崩盘。
- **核心观点与判断法则**：
  1. **Local vs. Remote 黄金分工**：
     - **Local（本地电脑）**：*"Agents run on your computer. Great for HITL."* — 适合原型探索与高频人机问答，随时打断纠偏。
     - **Remote（远程沙箱）**：*"Agents run in remote sandboxes. Great for AFK."* — 适合无人值守流水线并发吞吐。
  2. **远程沙箱（`1 server = 1 bot`）完胜本地多开（`1 laptop = 8 bots`）的三大理由**：
     - **资源弹性扩展（Resource Scaling）**：免去 8 个 Agent 在单机抢 CPU、折腾复杂 `git worktree` 管理的噩梦；远程沙箱按需拉起、任务结束即销毁。
     - **爆炸半径与安全隔离（Blast Radius & Isolation）**：远程单沙箱里某个 Agent 发疯/误删环境，仅毁掉那 1 台临时服务器；本地一个失控 Agent 可能直接搞崩宿主机环境，并连带毁掉其余 7 个并发 Agent 的进行中工作。
     - **团队级共享基础设施（Team Collaboration）**：本地环境永远绑定在单个开发者笔记本上（`1 person → 1 laptop → 8 bots`），极难复用；远程沙箱池（`6 people → shared pool of servers`）让全团队共享、观察、协作并共同演进同一套工厂流水线。
  3. **基础设施无关，但本课首选 GitHub Actions**：
     - 理论上任意远程算力都行：原生云（AWS **EC2**、**Kubernetes**）或托管沙箱平台（**Daytona**、**E2B**、**Vercel `@vercel/sandbox`**）。
     - 课程采用 **GitHub Actions** 的三大务实考量：（1）**公开仓库完全免费且不限时长**，学生无需额外注册付费第三方服务；（2）每个阶段（`Explore / Approve / Implement / Review / Merge`）直接对应一个 `server = bot` 的 Action Runner，把输出/工件传给下一站；（3）**天然贴近代码与数据真相源**——Specs、Tickets（Issues）与 PRs 本来就住在 GitHub 里。Matt 本人在开源项目（尤其是 Sandcastle 自身）重度使用这套方案。
  4. **用 Sandcastle（`@ai-hero/sandcastle`）屏蔽底层 Agent CLI 与沙箱差异**：
     - 一套 TypeScript 编排库，用统一的 `sandcastle.run()` 调用不同 Coding Agent CLI（视频展示了 **Claude Code**、**OpenCode**、**Codex**），按配置的分支策略在沙箱内运行并将分支提交合并回来。
     - 支持可插拔 Sandbox Provider（视频展示 **Docker**、**Podman**、**Vercel Firecracker microVMs**、自定义 Bind-mount / Isolated Provider，以及显式关闭容器隔离直接跑在宿主上的 **`noSandbox()`**）。
- **最容易漏掉的隐形细节**：为什么在 GitHub Actions 里用 Sandcastle 往往搭配 `noSandbox()`？因为 GitHub Actions 的一次性临时 Runner VM **本身就已经是一层用完即毁的远程隔离边界**，再用 TypeScript 层的 Sandcastle 只负责统一驱动不同 Agent CLI（`claudeCode` / `codex` 等）与提示词/会话管理，无需在 Runner 里套娃 Docker！

---

## 🧠 核心脉络与深度拆解

### 1. 本地多开为何撑不住软件工厂（`00:00–00:53`）
- 回顾 [073](./073-our-factorys-goal-软件工厂的目标与信任阶梯.md) 的终极流水线：`Explore [AFK] → Approve [AFK] → Implement [AFK] → Review [AFK] → Merge [AFK / HITL]`。
- 当你在笔记本上尝试同时拉起 8–10 个本地 Agent 时，立刻撞上三堵墙：
  1. **宿主机算力耗尽**：同时跑多套 dev server、TypeScript 类型检查、测试套件与构建流程，笔记本风扇起飞卡死。
  2. **宿主机 OS 安全风险**：给 AFK Agent 放开权限以减少人工审批时，一旦它执行破坏性命令，直接危及你的个人文件、SSH 密钥与全局环境。
  3. **`git worktree` 运维复杂度爆炸**：跨十几个分支同时维护隔离工作树、清理脏状态与依赖目录极易出错。
- **架构劈分（`00:44`）**：不要试图用一种运行环境包打天下——**本地留给 `HITL`（强交互、原型、Grilling）**，**远程沙箱专攻 `AFK`（无人值守工厂流水线）**。

### 2. 远程沙箱的三维架构对比（`00:53–02:03`）

```text
维度一：资源与并发模型（01:06）
  Local :  [ 1 Laptop ] ═══► Bot1, Bot2, ..., Bot8（争抢 CPU/内存 + 复杂 worktree）
  Remote:  [ Server 1 = Bot 1 ]  [ Server 2 = Bot 2 ]  ...  [ Server N = Bot N ]（按需创建，用完即焚）

维度二：故障爆炸半径（01:28）
  Local :  Bot3 失控 ─► 整台 Laptop 变红崩溃 ─► 波及全部 8 个并发任务 + 本地环境损坏
  Remote:  Bot3 失控 ─► 仅 Server 3 变红销毁 ─► 其余 N-1 个 Bot 零感知继续执行

维度三：团队协作杠杆（01:35）
  Local :  1 人 ──► 1 台私人电脑 ──► 8 个私有 Bot（配置不可共享、过程黑盒）
  Remote:  6 人 ──► 共享远程沙箱池（1 server = 1 bot）（人人可触发、可观测、可提 PR 一起进化工厂）
```

### 3. 远程承载平台选型与 GitHub Actions 工厂形态（`02:03–03:07`）
- **两类主流远程承载**：
  - **自建云原生设施**：AWS **EC2** 实例、**Kubernetes** 集群（高度可控、适合已有运维体系的企业私有部署）。
  - **专业托管沙箱平台**：**Daytona**、**E2B**、**Vercel（`@vercel/sandbox`）**（毫秒/秒级冷启动 Firecracker microVM，专攻 Agent 沙箱体验）。
- **课程选定 GitHub Actions 的深层逻辑（`02:21–03:07`）**：
  - **零门槛**：对所有 Public 仓库完全免费（无限 Runner 用量），无需学员绑定信用卡注册第三方沙箱 SaaS。
  - **天然事件总线 + 工件托管**：流水线中每一个节点（`Explore` / `Approve` / `Implement` / `Review` / `Merge`）都映射为一个独立的 GitHub Action（即一台一次性 `server = bot`）；上游节点把结果写回 GitHub Issue 评论、分支或 PR，顺手打上 Label 即可无缝触发下一节点，完美贴合本身就存放在 GitHub 的 Specs 与 Tickets。
  - **经生产开源实战验证**：Matt 强调这并非教学玩具——他自己在开源仓库（尤其是 **Sandcastle** 本身）就是拿这套 GitHub Actions 工厂高频运转的。

### 4. Sandcastle（`@ai-hero/sandcastle`）：TypeScript 统一 Agent 编排层（`03:07–03:52`）
- **为什么不直接在 YAML 里硬写裸 CLI 命令？**
  - 不同 Coding Agent（Claude Code、Codex、OpenCode 等）的非交互参数、标准输入格式、权限跳过标志、分支提交策略和会话抓取方式各不相同。
  - **Sandcastle** 作为一层轻量 TypeScript 抽象，让你只需一次 `sandcastle.run()` 即可：
    1. 以统一接口切换底层 Agent CLI；
    2. 声明式注入沙箱隔离策略（本地容器、云端 microVM 或 `noSandbox()`）；
    3. 自动处理分支策略并在任务结束后把分支上的提交合回目标分支。
- **视频展示的 5 种 Sandbox 模式（`03:18` & `03:32`）**：
  - `docker()`（`@ai-hero/sandcastle/sandboxes/docker`）：通过 Docker Desktop 挂载本地目录运行（最常见本地隔离方案）。
  - `podman()`（`@ai-hero/sandcastle/sandboxes/podman`）：Docker 的无 Root（Rootless）挂载容器替代方案。
  - `vercel()`（`@vercel/sandbox`）：基于云端 **Firecracker microVMs** 的强隔离远端沙箱（底层走 `createIsolatedSandboxProvider`）。
  - 自定义 Provider：`createBindMountSandboxProvider`（本地挂载型）或 `createIsolatedSandboxProvider`（远程强隔离型）。
  - `noSandbox()`：显式选择关闭容器隔离，直接在当前宿主机/Runner 上运行 Agent。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中展示的 Sandcastle 启动命令与 JS API（`03:32` 帧原文）

```bash
cp .sandcastle/.env.example .sandcastle/.env
npx tsx .sandcastle/main.ts
```

```ts
// 4. Run the agent via the JS API
import { run, claudeCode } from "@ai-hero/sandcastle";
import { docker } from "@ai-hero/sandcastle/sandboxes/docker";

await run({
  agent: claudeCode("claude-opus-4-8"),
  sandbox: docker(), // or podman(), vercel(), or your own provider
  promptFile: ".sandcastle/prompt.md",
});
```

### 2. 与 `mattpocock/sandcastle`（`@ai-hero/sandcastle v0.21.0`）及 `mattpocock/skills` 最新官方源码对照

对照 `https://github.com/mattpocock/sandcastle`（`v0.21.0`）最新文档与 `mattpocock/skills` 源码，发现该库在录制课程后经历了大幅演进：

- **高度一致的核心理念**：
  - 依然围绕“Agent Provider + Sandbox Provider + Prompt + Branch Strategy”四要素组织 `run()`。
  - 官方 `guide-no-sandbox.md` 明确强调：**只有在宿主机本身已经构成一次性安全边界（如 CI Runner）时才使用 `noSandbox()`**；否则应打开沙箱或配合 Agent 自身的自动审批模式。
- **官方最新仓库已经大幅扩展与演进的细节**：
  1. **Sandbox Provider 从 4 种跃升至 11 种（4 大类别）**：
     - **Native OS 沙箱（新增，零容器 Daemon、免构建镜像）**：Linux 的 **`bwrap`**（Bubblewrap，`@ai-hero/sandcastle/sandboxes/bwrap`）与 macOS 的 **`seatbelt`**（`@ai-hero/sandcastle/sandboxes/seatbelt`），直接只读复用宿主机工具。
     - **Bind-mount 容器**：`docker`、`podman`（配备 `npx sandcastle docker build-image` / `remove-image` 管理镜像）。
     - **Isolated 云端隔离沙箱（新增 5 家）**：在 `vercel` 之外，现已原生内置 **`e2b`**、**`modal`**、**`sprites`（Fly.io）**、**`daytona`**、**`cloudflare`**。
     - **无沙箱直跑**：`no-sandbox`（`@ai-hero/sandcastle/sandboxes/no-sandbox`）。
  2. **Agent Provider 从 3 种扩至 7 种**：除课中提到的 `claudeCode()`、`codex()`、`opencode()` 外，现已原生支持 **`copilot()`**（GitHub Copilot CLI）、**`cursor()`**、**`pi()`** 与 **`vibe()`**（Mistral Vibe），并支持 `plan.resume()` 会话续跑与分叉（Session Fork）。
  3. **脚手架体验升级**：新增 `npx @ai-hero/sandcastle init` 一键生成 `.sandcastle/` 目录、Dockerfile 与 `.env.example`。
  4. **补充印证本地多开的隐藏暗坑（来自 `mattpocock/skills/docs/engineering/implement.md`）**：官方 FAQ 记录了一起真实事故——在单机并发跑多个本地 `/implement` 时发生 `git commit --amend` 覆盖他人提交与错分支提交，**而且即便切了多个 `git worktree`，Git 的 `refs/stash` 依然是跨 worktree 全局共享的**。这从底层进一步佐证了为什么高并发 `AFK` 必须上远程 `1 server = 1 bot` 沙箱。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Remote Sandbox (`1 server = 1 bot`)** | 专供 `AFK` Agent 使用的一次性隔离远程执行环境（如 GitHub Actions Runner、E2B、Vercel Firecracker microVM），实现资源弹性、故障爆炸半径隔离与团队共享。 | 在单台开发机上裸开多窗口并发 |
| **Sandcastle (`@ai-hero/sandcastle`)** | Matt Pocock 开源的 TypeScript Coding Agent 编排库，以统一 `run()` 接口解耦不同 Agent CLI、沙箱隔离层与 Git 分支合并策略。 | 硬编码单个厂商 CLI 的 Shell 脚本 |
| **Bind-Mount vs. Isolated vs. Native Sandbox** | Sandcastle 沙箱隔离谱系：Bind-mount（Docker/Podman 挂载宿主机目录）、Isolated（云端 Firecracker microVM 彻底脱离宿主机）与最新 Native OS（Linux Bubblewrap / macOS Seatbelt 零镜像进程级沙箱）。 | 将所有隔离统称为“套个 Docker” |
| **`noSandbox()`** | Sandcastle 显式关闭容器层的直跑模式，仅推荐在宿主机本身已是临时隔离边界（如一次性 GitHub Actions Runner VM）时使用。 | 在主力个人电脑上无防护裸奔 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **不要拿“远程沙箱”替代“本地开发”**：本地负责高密度的 `HITL`（Grilling、原型交互、即时排障），远程负责可复制的 `AFK` 吞吐（自动实现、独立审查、定时巡检），二者互补而非互斥。
2. **远程沙箱的隐形红利往往是“团队协同”**：比起省下笔记本 CPU，把工作流搬进共享的 GitHub Actions / 沙箱池，让全团队都能看见 Agent 怎么干活、共同给 Prompt 和护栏提 PR，才是组织级复利的起点。
3. **先把编排逻辑放进 TypeScript（如 Sandcastle），别锁死在某一家 CLI**：模型与 Harness 更迭极快，用一层轻量编排库把 `agent` 和 `sandbox` 参数化，换模型或从 GitHub Actions 迁到 E2B/Modal 都只需改几行配置。

### 可直接复用的选型操作清单
- [ ] **评估你的当前目标场景**：
  - 公开开源项目 / 零成本试跑软件工厂 → 首选 **GitHub Actions + Sandcastle（`noSandbox()`）**；
  - 私有企业仓库且想在本地笔记本低风险试跑 AFK 循环 → 优先试 Sandcastle 原生 OS 沙箱（macOS `seatbelt()` / Linux `bwrap()`）或 `docker()` / `podman()`；
  - 需要秒级冷启动、高并发私有商业工厂 → 评估 **E2B / Daytona / Modal / Vercel Sandbox / Cloudflare Sandboxes**。
- [ ] **切忌把两类密钥混放**：若采用远程托管沙箱（E2B/Vercel 等），记住 Sandcastle 官方铁律——**平台自身的控制面密钥只放宿主机环境变量，绝不写进 `.sandcastle/.env`**，防止沙箱内的 Agent 读走你云平台账号的控制权。

---

## 🔍 批判性思考 & 时效性提醒

- **GitHub Actions 作为工厂底座的真实短板（课程未完全展开，生产落地必看）**：
  - **私有仓库计费与并发配额**：GitHub Actions 仅对 **Public 仓库免费无限**；私有仓库按分钟计费且有免费额度与并发 Job 上限，高频跑长耗时 Agent 任务（尤其是带浏览器测试的循环）时，费用和排队延迟可能很快超过专用云沙箱或自托管 Runner（Self-hosted Runner）。
  - **冷启动与无常驻缓存痛点**：每次 GitHub Actions 都要重新 `npm ci`、安装 Agent CLI、迁移并 Seed 数据库，单次冷启动动辄 1–2 分钟；若追求交互感极强的秒级响应工厂，E2B / Modal / Fly.io Sprites 这类支持快照恢复（Snapshot Resume）的 microVM 平台优势明显。
  - **安全模型差异**：公开仓库虽然免费，但必须严防外部陌生人触发 workflow 偷走密钥或白嫖 Token（详见下一课 [075](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) 的权限收紧与 Token 隔离架构）。
- **时效性提醒**：
  - 视频 `03:32` 演示的模型名 `"claude-opus-4-8"` 属于演示版本占位，且视频内 Sandcastle 仅展示 4 种沙箱；实际落地时务必以 [`mattpocock/sandcastle`](https://github.com/mattpocock/sandcastle) 最新版本为准（如本地开发优先考察零镜像的 `bwrap`/`seatbelt`，云端评估完整的 6 家 Isolated Providers）。

---

## 🔗 延伸参考

- 上一课：[073 - Our Factory's Goal（软件工厂的目标与信任阶梯）](./073-our-factorys-goal-软件工厂的目标与信任阶梯.md)
- 下一课：[075 - Setting Up Secrets And Permissions（配置密钥与最小权限）](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md)
- [Sandcastle 官方仓库 — `mattpocock/sandcastle` (`@ai-hero/sandcastle`)](https://github.com/mattpocock/sandcastle)
- [Sandcastle Sandbox Providers 官方文档](https://github.com/mattpocock/sandcastle/blob/main/docs/guide/sandbox-providers.md)
- [Sandcastle `noSandbox()` 使用与安全边界指南](https://github.com/mattpocock/sandcastle/blob/main/docs/guide/guide-no-sandbox.md)
