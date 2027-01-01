# 085 - Chaining The Whole Factory（串联整条软件工厂流水线）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `085 Chaining The Whole Factory.mp4` |
| **视频时长** | `04:07` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `npm run cherry-pick`（`chain-factory-end-to-end`）, `agent-intake.yml`, `agent-explore.yml`, `agent-implement.yml`, `FACTORY_PAT`, `explorePlanSchema` |
| **前置 / 关联课次** | 上一课：[084 Explore Before You Commit Solution（自动探索阶段实战解答）](./084-explore-before-you-commit-solution-自动探索阶段实战解答.md) ｜ 下一课：[086 Chaining The Whole Factory Solution（串联整条软件工厂实战解答）](./086-chaining-the-whole-factory-solution-串联整条软件工厂实战解答.md) |
| **一句话结论（TL;DR）** | 消除软件工厂最后两处人工接力断点，把流水线贯通成 **`Intake → Explore → Implement → Review`** 全自动链路：用 `agent-intake.yml` 在进单时自动打标 `agent:explore`，在探索阶段引入带“单向门 + 犹豫即非简单”红线的三元裁决枚举（`easy-call` / `needs-a-human` / `blocked`）决定是否直通 `Implement`，并在 `agent-implement.yml` 末尾用 `FACTORY_PAT`（且刻意不写 `|| true` 防静默断链）自动贴 `agent:review` 唤醒审查——完整端到端实跑见 `086`。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长 `04:07`，是一节极其紧凑的**串联架构拆解 + 练习布题短片**：通过 `npm run cherry-pick` 拉入 `chain-factory-end-to-end` 提交（6 个文件、`+178 -20`），快速走读三段核心接线代码（`explore/prompt.md` 三元 Verdict + `plan-schema.ts` + `agent-explore.yml` 分流、`agent-implement.yml` 链尾交棒与 `FACTORY_PAT` 暗坑、`agent-intake.yml` 自动进单），最后在 Cadence 里提了一张故意偏主观的 `"Landing Page"` 工单准备开跑。
- 全片不含任何实际工作流跑完后的结果展示，而全部关键代码片段、安全注释和工单原文已 100% 完整收录在下文。读完这篇笔记直接跳过原片，把时间留给高潮迭起的 [086 Chaining The Whole Factory Solution](./086-chaining-the-whole-factory-solution-串联整条软件工厂实战解答.md)！

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–00:50` | 指出当前剩余的 3 处人工接力断点，展示本课要自动化的两跳（`Explore → Implement` 与 `Implement → Review`） | 架构图与逻辑已完整还原 |
| `00:50–01:05` | `npm run cherry-pick` 挑选 `chain-factory-end-to-end`（`17b43b8`）并提醒 `git push` 上 `main` | 单条命令与注意点已记录 |
| `01:05–02:36` | `explore/prompt.md` 三元 Verdict 标签（`easy-call` / `needs-a-human` / `blocked`）+ `plan-schema.ts` + `agent-explore.yml` 校验分流 | 完整原文与 Schema 已完整贴出 |
| `02:37–03:03` | `agent-implement.yml` 链尾用 `FACTORY_PAT` 贴 `agent:review` 与刻意省略 `|| true` 的 Fail-Loud 注释 | 关键 YAML 原文与两处暗坑已完整提取 |
| `03:04–04:07` | `agent-intake.yml` 自动接单 + 在 Cadence 提 `"Landing Page"` 练习工单 | 原文已还原，直接去 `086` 看全链路实战跑出的惊艳结果 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60–90 秒读完这一节，即可掌握整条软件工厂无缝串联的全部工程设计与防坑细节。

- **背景与要解决的问题**：到 `084` 为止，工厂各个单站都已跑通，但人类仍要手动介入三处接力——① 探索完手动挑单贴 `agent:implement`；② 实现完开出 Draft PR 手动贴 `agent:review`；③ 审查完手动决定 `Merge`。反复人工“点下一步”让工厂失去了真正的自主吞吐感。
- **核心观点与判断法则**：
  1. **三段接线打通 `Intake → Explore → Implement → Review`（人类只驻守决策与合并）**：
     - **第 0 跳（`Intake → Explore`）**：新增 `.github/workflows/agent-intake.yml`，用户通过应用内 `Send feedback` 提交的新 Issue 自动获贴 `agent:explore`；
     - **第 1 跳（`Explore → Implement`）**：`Explore` 升级为带路由能力的智能闸门——为每张票输出三元结构化裁决枚举（`tag`），仅 `easy-call` 自动摘除 `agent:in-progress` 并贴上 `agent:implement` 直通实施；
     - **第 2 跳（`Implement → Review`）**：`agent-implement.yml` 开出 Draft PR 后立即自动创建并贴上 `agent:review` 标签，无缝唤醒独立审查 Agent。
  2. **Explore 三元裁决体系（Verdict Tags）与硬安全红线**：
     - **`easy-call`**：正确改法一目了然、团队无人会异议、你愿意它不经你手直接合入 → **直通 `agent:implement`**；
     - **`needs-a-human`**：需要先做某项决策（迁移、命名、策略、权衡），或工单诉求本身不成立 → **暂停交人**；
     - **`blocked`**：卡在仓库外部依赖，或只能由提单人补充的信息 → **暂停等待**；
     - **红线法则（The Weighing Rule）**：**任何单向门（One-way door）一律判为 `needs-a-human` 或 `blocked`；只要 Agent 自己在权衡利弊，那个“权衡”本身就是答案——它绝不是 `easy-call`！**
  3. **代码层双保险校验**：不仅在 `plan-schema.ts` 用 `z.enum(["easy-call", "needs-a-human", "blocked"])` 锁死模型输出，在 `agent-explore.yml` 的 `apply` Job 里还用 `jq` 再次断言每个 `tag` 合法才允许分支放行。
  4. **GitHub Actions 链式接力的两个隐蔽死坑（`agent-implement.yml` 源码注释精华）**：
     - **死坑 1：误用默认 `GITHUB_TOKEN` 会制造“静默假绿”**——GitHub Actions 刻意不让 `GITHUB_TOKEN` 触发下游 `pull_request: [labeled]` 工作流；标签确实贴上了、Implement Job 也是绿的，但 Reviewer **永远不会醒来**！因此 **`Explore → Implement`** 和 **`Implement → Review`** 两跳都必须使用 **`secrets.FACTORY_PAT`**；
     - **死坑 2：链尾交棒绝不能加 `|| true`（Fail-Loud Handoff）**——如果最后一步贴 `agent:review` 失败，必须让当前 Actions 运行立刻变红报警，绝不允许吞错显示绿灯导致链条悄无声息中断。
- **最容易漏掉的隐形细节**：① 在你自己的仓库里，`easy-call` 与 `needs-a-human` 的界线高度依赖团队口味——Matt 建议直接按仓库特性微调 `prompt.md` 措辞，并补 2–3 条本仓库专属的 **Few-shot 示例**；② `cherry-pick` 完工作流文件后**一定要 `git push` 上 `main`**，否则 GitHub Actions 跑的还是旧主干上的旧工作流。

---

## 🧠 核心脉络与深度拆解

### 1. 从“人工点按钮的半自动单站”到“端到端自驱流水线”（`00:00–01:05`）

此前工厂卡在三个手动断点：

```mermaid
flowchart LR
    In["Send feedback\n(agent-intake.yml 自动打标)"]
    --> E["Explore\n(只读探索 + 三元 Verdict)"]
    E -->|"tag == easy-call\n(FACTORY_PAT 自动打标)"| I["Implement\n(写代码 + 测试 + Draft PR)"]
    E -->|"needs-a-human / blocked"| A["Approve (HITL)\n人类拍板 / 补信息"]
    A -.->|"人工贴 agent:implement"| I
    I -->|"FACTORY_PAT 自动贴 agent:review\n(Fail-Loud 无 || true)"| R["Review\n(冷启动双轴审查 + 自动修复)"]
    R -->|"转 Ready for Review"| M["Merge (HITL)\n人类纯决策审查 & 合入"]
```

- 通过 `npm run cherry-pick`（底层调用 `ai-hero-cli cherry-pick --branch=live-run-through --upstream=https://github.com/ai-hero-dev/cohort-005-project.git`）拉入 `chain-factory-end-to-end`（上游提交 `17b43b8`，6 文件 `+178 -20`，新增 `.github/workflows/agent-intake.yml`），再 `git push` 推送至 `main` 即可上线整条串联链。
- 体验跃迁：当你在 QA 某个功能时顺手发现一个无关的小 Bug，只需点开 `Send feedback` 提一句反馈继续干自己的活；后台工厂就会自动完成 **进单 → 探索验真 →（若是 `easy-call`）编码测试开 Draft PR → 独立审查修复并标为 Ready**，等你回头时已经躺着一份干净的 PR 等你审阅合并！

### 2. `Explore → Implement` 自动分流：为什么需要“犹豫即非简单”法则（`01:05–02:36`）

把 `Approve` 自动化（跳过人工拍板直接放行 `Implement`）是整条工厂最危险的油门之一。Matt 没有给模型一个模糊的“简单就做、复杂就问”，而是靠三层机制把风险锁死：

1. **高分辨力的三元定义（`explore/prompt.md` Step 4 `VERDICT`）**：
   - `easy-call`：用极高标准定义——*"the right change is clear, nobody would disagree with any decision in it, and you would be happy for the pull request to land without you."*（不是“写起来代码少”，而是“**决策无争议**”！）
   - `needs-a-human`：只要存在需要人拍板的事（migration、命名、业务策略、设计权衡），**或者原始诉求根本不成立**，全部归这里。
   - `blocked`：依赖仓库外部条件，或只能由提单人补充的信息。
2. **铁律兜底（Line 25）**：
   > *"A one-way door takes `needs-a-human` or `blocked`. If you are weighing it up, that weighing is the answer: it is not an easy call."*
   
   这句元认知指令极其精妙——LLM 在拿不准时天生倾向讨好用户、选一个方案硬干；把**“只要你在权衡，权衡本身就证明它不是 `easy-call`”**写进规则，能把边界模糊的票稳定拦在人工审查门前（下一课 `086` 的 `"Landing Page"` 就立刻精准触发了这条防线！）。
3. **Zod Schema + `jq` 双重硬校验**：`plan-schema.ts` 新增必填枚举 `tag`，下游 `agent-explore.yml` 的 `apply` Job 再用 `jq` 二次校验标签全在白名单内，确保任何模型越界输出都不会误触发 `agent:implement`。

### 3. `Implement → Review` 链尾接力与两大静默故障防线（`02:37–03:03`）

在 `.github/workflows/agent-implement.yml` 中，刚开完 Draft PR（产出 `steps.pr.outputs.url`）后紧接 `Hand the pull request to the reviewer` 步骤，直接给该 PR 打上 `agent:review`。这里藏着两条在真实生产搭建 GitHub Actions 工厂时几乎人人必踩的血泪教训：

1. **为什么两处跨 Workflow 接力都必须用 `FACTORY_PAT`**：
   - GitHub Actions 平台机制：用内置 `GITHUB_TOKEN` 执行的 `gh issue edit --add-label agent:implement` 或 `gh pr edit --add-label agent:review`，**API 调用会返回 `200 OK`，标签也会成功挂在单子上，但下游监听 `issues: [labeled]` / `pull_request: [labeled]` 的 Workflow 会被静默屏蔽、永远不启动！**
   - 这种“标签上了、上游全绿、下游装死”的静默断链极难排查；必须用拥有最小 6 权限的单仓 `secrets.FACTORY_PAT`（详见 [075](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md)）。
2. **为什么链尾步骤刻意禁止 `|| true`**：
   - 很多工程师写 CI Shell 习惯性给非核心辅助命令顺手加 `|| true` 防报错；但在串联工厂里，链尾贴标不是辅助步骤，而是**整条流水线的接力棒**。一旦失败必须立刻标红报警，让人类知道“工厂卡死在最后一跳”。

### 4. 自动进单（`agent-intake.yml`）与 `"Landing Page"` 实测靶标（`03:04–04:07`）

- 新增的 `.github/workflows/agent-intake.yml` 在新反馈 Issue 创建时自动附加 `agent:explore`，省去人工进 GitHub 贴第一个标签的动作。
- Matt 在 Cadence（`Marcus Johnson · Instructor` 身份）点开 `Send feedback`，提交了一张极富生活气息的主观设计吐槽单（Title: `Landing Page`，吐槽居中对齐太土、看起来像半成品），作为下一课端到端全链路验活的靶标。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. `explore/prompt.md` 新增 Step 4 `VERDICT` 与 `plan-schema.ts` 演进

```markdown
# .sandcastle/agent-workflows/explore/prompt.md (lines 20-28)
4. VERDICT. Give each issue one tag. The workflow branches on it.
  - `easy-call`: the right change is clear, nobody would disagree with any
    decision in it, and you would be happy for the pull request to land
    without you. It goes straight to the implementer.
  - `needs-a-human`: somebody has to decide something first (a migration,
    a name, a policy, a trade), or the issue's claims did not hold up.
  - `blocked`: waiting on something outside this repository, or on
    information only the reporter has.
  A one-way door takes `needs-a-human` or `blocked`. If you are weighing it
  up, that weighing is the answer: it is not an easy call.
```

```ts
// .sandcastle/agent-workflows/explore/plan-schema.ts
export const explorePlanSchema = z.strictObject({
  issues: z.array(
    z.strictObject({
      number: z.number().int(),
      tag: z.enum(["easy-call", "needs-a-human", "blocked"]),
      duplicate_of: z.number().int().optional(),
      comment: z.string().min(1),
    })
  ),
});
```

### 2. `agent-implement.yml` 链尾交棒关键片段（Lines 279–294）

```yaml
- name: Hand the pull request to the reviewer
  id: handoff
  env:
    # The other hop that needs FACTORY_PAT. agent-review.yml triggers
    # on `pull_request: [labeled]`, and a label applied with the
    # built-in token starts no workflow. With GITHUB_TOKEN the label
    # lands, the run goes green, and the reviewer never wakes.
    GH_TOKEN: ${{ secrets.FACTORY_PAT }}
    PR_URL: ${{ steps.pr.outputs.url }}
  run: |
    set -euo pipefail
    gh label create "agent:review" --color 5319E7 \
      --description "Ask the review workflow to read this pull request..." --force
    # No `|| true` here, on purpose. If this fails, the chain has
    # stopped at its last hop, and a red run says so. A green run ...
    gh pr edit "$PR_URL" --add-label "agent:review"
```

### 3. 本课提交的 `"Landing Page"` 测试工单原文

```text
Title: Landing Page

What happened?:
I don't really like the current design of the landing page. I think it could use a little bit more left align. I think the center align is kind of cheesy and overall just doesn't grab attention and looks pretty half finished.
```

### 4. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 中的 [`skills/engineering/triage/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/triage/SKILL.md)、[`docs/engineering/triage.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/triage.md) 与 [`skills/engineering/pr/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md)：
- **三元 Verdict 精准补齐了 `/triage` 的 `blocked` 状态呼声**：官方 `docs/engineering/triage.md` 坦言，`/triage` 原本的 5 状态（`needs-triage`、`needs-info`、`ready-for-agent`、`ready-for-human`、`wontfix`）收到的最多社区反馈就是缺少 `blocked` 状态（见官方 issue `#139` / `#297`）。本课工厂版 `explore` 精简为面向自动路由的 3 态枚举——`easy-call`（直通自动 `ready-for-agent`）、`needs-a-human`（停靠人工决策/重烤）、`blocked`（仓外或提单人阻塞）——直接落地了更贴合 AFK 流水线的轻量分流机。
- **One-Way Door 从“合并守门”前移为“立项守门”**：原本只在 `pr/SKILL.md` 里用于评估 `Merge Danger` 的单向门/双向门判据，在本课被前移到 `Explore → Implement` 闸口：凡涉及单向门的工单连自动实施都不放行，彻底避免烧完 10 分钟实现 Token 才在合并前发现架构走偏。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Explore Verdict Tags（探索裁决标签：`easy-call` / `needs-a-human` / `blocked`）** | 驱动 `Explore → Implement` 自动分流的三元结构化枚举（经 Zod `explorePlanSchema` 与 `jq` 双重校验）：明确无争议的双向门直通 `easy-call` 自动实施；需人类拍板、涉及单向门或原诉求不成立的停在 `needs-a-human`；依赖外部信息/仓外条件的标为 `blocked`。 | 让 LLM 自由文本决定是否放行、单向门自动直通 Implement |
| **The Weighing Rule（犹豫即非简单裁决法则）** | `Explore` 阶段放行自动实施的硬红线（*"If you are weighing it up, that weighing is the answer: it is not an easy call."*）：任何单向门变更或连 Agent 自己都在权衡利弊的决策，一律判为 `needs-a-human` 而非 `easy-call`，宁可多问人一步、绝不擅自越界。 | 拿不准时先猜一个方案直接写代码 |
| **Fail-Loud Handoff（显式报错接力 / 禁 `|| true` 吞错）** | 多工作流链式衔接（如 `agent-implement.yml` 用 `FACTORY_PAT` 给 PR 贴 `agent:review`）时的可靠性原则：刻意省略 `|| true` 等静默吞错写法，确保交接失败立即让上游 Actions 变红报警，绝不让流水线“假绿断链”。 | 用 `GITHUB_TOKEN` 贴下游触发标签、在链尾加 `|| true` 掩盖交接失败 |
| **Automated Intake（自动化进单触发 / `agent-intake.yml`）** | 挂在问题入口处（如应用内 `Send feedback` 表单）的轻量触发工作流，新 Issue 一创建即自动贴上 `agent:explore`，将 `Intake → Explore → Implement → Review` 贯通为无需人工点按钮的端到端软件工厂。 | 每提一张单都由人手动贴 `explore` 标签 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **决定工单能否直通自动实施的不是“代码行数”，而是“决策共识度 + 可逆性”**：改 5 行但涉及命名/策略/单向门迁移的票必须 `needs-a-human`；改 100 行但改法唯一且属双向门的清晰 Bug 才配 `easy-call`。
2. **用 `The Weighing Rule` 反向利用 LLM 的犹豫**：别要求模型“尽量判断清楚”，直接告诉它“只要你在权衡，权衡本身就意味着不是 `easy-call`”，能极大压低高风险误放行率。
3. **跨 GitHub Actions 接力只有两条铁律**：必须走 `FACTORY_PAT`（或 GitHub App Token）而非默认 `GITHUB_TOKEN`；链尾交棒绝不吞错（禁止 `|| true`）。

### 可直接复用的操作清单
- [ ] 在你的 `Explore` Prompt 中加入三元裁决（`easy-call` / `needs-a-human` / `blocked`）与 **The Weighing Rule**，并配合仓库专属的 2–3 个正反 Few-shot 示例微调放行门槛。
- [ ] 同时在 **模型输出 Schema（Zod `z.enum`）** 和 **外层确定性脚本（`jq` 白名单校验）** 两处锁死裁决标签合法性。
- [ ] 排查你所有跨 Workflow 接力的步骤：确认全部注入了 `FACTORY_PAT`（或 GitHub App Token）且移除了掩盖故障的 `|| true`。
- [ ] 切记：每次改动 `.github/workflows/*.yml` 后，必须推到默认分支 `main` 后再测试事件串联！

---

## 🔍 批判性思考 & 时效性提醒

- **公开仓库严禁裸开 `agent-intake.yml`！**
  一旦接入 `agent-intake.yml`（新 Issue 创建即自动贴 `agent:explore`），原本在 [075](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md) 里靠“只有 `Triage`+ 协作者才能贴标签”挡住外人白嫖的门禁就会被**自动进单绕过**！因此若你的仓库是 Public 仓库，启用 `agent-intake.yml` 的**硬前提**必须满足以下至少一条：① 在 GitHub Settings 把 Issues 创建权限锁死为 `Collaborators only`（见 `075`）；或 ② 在 `agent-intake.yml` 的 `if:` 条件里显式校验 `github.event.issue.author_association` 仅放行 `OWNER` / `MEMBER` / `COLLABORATOR`，防止公网陌生人每发一条垃圾 Issue 就刷爆你的模型账单。
- **单向防死循环的隐藏安全保障**：
  由于用了 `FACTORY_PAT` 打破 GitHub 默认的防递归保护，设计串联状态机时必须确保**流程是有向无环图（DAG）**——`Intake → Explore → Implement → Review` 每步单向递进且每次先摘除触发标签再换入 `agent:in-progress`；绝不要轻易把 `Review` 失败自动回贴 `agent:implement` 形成无上限死循环，否则一个顽固 Bug 一夜之间就能把账单烧穿（若要做重试，必须在评论或元数据里硬设 `max_retries <= 1` 熔断上限）。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/triage/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/triage/SKILL.md)
- [mattpocock/skills — `docs/engineering/triage.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/triage.md)
- [mattpocock/skills — `skills/engineering/pr/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md)
- 上一课：[084 - Explore Before You Commit Solution（自动探索阶段实战解答）](./084-explore-before-you-commit-solution-自动探索阶段实战解答.md)
- 下一课：[086 - Chaining The Whole Factory Solution（串联整条软件工厂实战解答）](./086-chaining-the-whole-factory-solution-串联整条软件工厂实战解答.md)
- 相关回顾：[075 - Setting Up Secrets And Permissions（配置密钥与最小权限）](./075-setting-up-secrets-and-permissions-配置密钥与最小权限.md)
