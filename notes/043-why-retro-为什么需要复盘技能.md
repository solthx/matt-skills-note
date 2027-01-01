# 043 - Why Retro（为什么需要复盘技能）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `043 Why Retro.mp4` |
| **视频时长** | `03:17` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/retro`, `writing-for-agents`, `npm run cherry-pick add-retro-skill` |
| **前置 / 关联课次** | 上一课：[042 Testing Out The Code Review Skill Solution（试用代码审查技能实战解答）](./042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md) ｜ 下一课：[044 Trying Out Retro（试用复盘技能练习）](./044-trying-out-retro-试用复盘技能练习.md) ｜ [045 Trying Out Retro Solution](./045-trying-out-retro-solution-试用复盘技能实战解答.md) |
| **一句话结论（TL;DR）** | 人工 Code Review 的终极杠杆不是“把这份 PR 修好”，而是第三维度 **Make It Matter（永远不要对 Agent 留第二次同样的评论）**；通过 `/retro` 翻查本地会话日志、把人类评审意见反向喂给确定性检查与 `CODING_STANDARDS.md`，打破“Agent 默默忍受糟糕环境（Agents suffer in silence）”的死循环。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本课全长 `03:17`，结构极其清晰：**PPT 概念拆解（Human Review 第三维度 + 三层反馈闭环）+ 终端执行一行 `cherry-pick` 安装 Skill + 滚屏通读 `.agents/skills/retro/SKILL.md` 的六大改进分类**。
- 全片没有任何实操 Demo、报错排雷或人机问答，所有核心金句、分层模型与 `retro/SKILL.md` 的完整设计（含官方最新源码补全的第七大类 **Information access** 与上下文压力分工原理）均已 100% 无损收录在下文。
- 看完本笔记即可直接跳过原视频，直奔 [045 Trying Out Retro Solution](./045-trying-out-retro-solution-试用复盘技能实战解答.md) 看 `/retro` 真正翻查 6 个会话日志、把评论变成规则与品牌类型的硬核实操。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么可跳过 |
| :--- | :--- | :--- |
| `00:00–01:15` | Human Review 第三维度（Make It Matter）、“永不留两次相同评论”铁律、三层反馈架构 | 纯幻灯片理念讲解，下文已完整提炼并画成架构流图 |
| `01:16–01:31` | 用 `npm run cherry-pick add-retro-skill` 安装 `retro` Skill（保留 PR `#34` 改动） | 单条课程仓库命令，无额外画面信息 |
| `01:31–03:17` | 通读 `retro/SKILL.md` 6 大改进类目 + “Agents suffer in silence” 结语 | 下文不仅完整还原全部类目，还补齐了最新官方源码的第 7 类与架构原理 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60 秒读完这一节，即可拿走这 3 分多钟概念课的全部精髓。

- **背景与要解决的问题**：在 `042` 跑完双轴 `/code-review` 后，PR `#34` 已经准备好进入人工审查（Human Review）。但如果你只把人工审查当成“挑出当前 PR 的毛病然后改完合并”，下一个 PR 你还会看到 Agent 犯一模一样的错。
- **核心观点与判断法则**：
  1. **Human Review 的第三个维度——Make It Matter**：在 **Speed（审查更快）** 和 **Priority（把精力花在重要 PR 上）** 之外，人工审查必须承担第三项使命——**把人类的评审评论转化为对“造代码的系统”本身的改进**。
  2. **黄金铁律**：**“你永远不应该被迫留第二次同样的评论（You should never have to leave the same comment twice）。”** 每次人工抓到 Agent 的毛病，都要把教训固化进上游系统。
  3. **三层验证闭环**：`Automated Checks`（确定性检查） → `Automated Review`（LLM-as-a-judge） → `Human Review`（人工审查）不是单向流水线；**Human Review 必须反向滋养 Automated Review（补规范）和 Automated Checks（补工具护栏）**。
  4. **`retro` 的本质是「改造环境，而非改本次业务代码」**：它翻查本地磁盘上 Coding Harness 持久化的会话日志（支持单次或批量如最近 25 次会话），围绕 **Navigation、Automated checks、Coding standards、Global `AGENTS.md`、Tool economy、No-ops**（以及最新官方版新增的 **Information access**）共 7 大类目输出改进建议。
  5. **规则归属的刚性分诊**：先对违规分类——**机械性违规（Mechanical：固定语法、禁用 API、导入形态、文件位置）一律做成确定性检查（Lint/Hook/CI）**，绝不靠写文档碰运气；只有工具无法替代的**真正主观判断（Judgement calls）**才写入 `CODING_STANDARDS.md` 供审查 Agent 读取。
- **最容易漏掉的金句与隐形细节**：**“Agents suffer in silence（Agent 会在糟糕的环境里默默忍受，从不向你抱怨）。”** 人类开发遇到糟糕的脚本、缺失的导航或破损的 Linter 会在群里吐槽，但 Agent 只会悄悄多花 20 次工具调用、烧掉几万 token 绕路干活。定期跑 `/retro` 翻看它的真实日志，往往会让你震惊于自己的仓库环境有多糟。

---

## 🧠 核心脉络与深度拆解

### 1. Human Review 的第三透镜与「永不留两遍评」铁律（`00:00–01:01`）
在前面课次中，我们从两个维度优化人工代码审查：
- **Speed**：让审查动作本身更快（靠 `/pr`、`/code-review` 提前修好杂病）；
- **Priority**：减少在琐碎 PR 上的耗时，把注意力投向高风险 PR（靠 `Merge Danger` 与爆炸半径）。

本课正式补齐第三块拼图：
- **Make It Matter（让审查产生复利）**：*“Take human review comments and use them to improve the system.”*

当你打开 GitHub 的 `Files changed`（如 PR `#34` 的 17 个改动文件）时，视角要从“帮这份 PR 擦屁股”切换到**“寻找模式（patterns）”**：
- 哪些做法是你欣赏的、希望 Agent 以后继续保持？
- 哪些反模式是你讨厌的、希望以后永远别再看到？
- **核心信条**：**You should never have to leave the same comment twice.** 如果同一个问题在 PR `#34`、`#35`、`#36` 里反复出现，错的不是模型笨，而是你的反馈闭环断了。

### 2. 三层验证架构的反向闭环（`01:01–01:15`）
```text
┌───────────────────────────────────────────────────────────────────────┐
│                    Human Review（人工审查：最高成本）                   │
│                    “不单看代码对错，更审视造代码的系统”                  │
└───────────────┬───────────────────────────────────────┬───────────────┘
                │ 沉淀主观判断规则                        │ 沉淀机械确定性规则
                ▼                                       ▼
┌───────────────────────────────┐       ┌───────────────────────────────┐
│ Automated Review (LLM-judge)  │       │ Automated Checks (Deterministic)│
│ CODING_STANDARDS.md / Skills  │       │ Lint / Typecheck / Hooks / CI │
└───────────────────────────────┘       └───────────────────────────────┘
```
- 本模块（`043–045`）先聚焦 **Human Review → 反向升级 Automated Review（如 `CODING_STANDARDS.md`）**；后续模块（模块 5 `058` 起）会系统深入 **Automated Checks** 与 **Navigation** 建设。

### 3. 安装 `retro` 技能与 `cherry-pick` 细节（`01:16–01:31`）
- Matt 在 VS Code 终端运行：
  ```bash
  npm run cherry-pick add-retro-skill
  ```
  （底层执行 `ai-hero-cli cherry-pick --branch=live-run-through --upstream=... add-retro-skill`，合入 commit `2c4c4df`，新增 `.agents/skills/retro/SKILL.md` 与 `.agents/skills/retro/agents/openai.yaml`。）
- **为什么用 `cherry-pick` 而不是 `npm run reset add-retro-skill`？** 因为 `reset` 会重置工作区并抹掉你在 `042` 刚刚辛苦修好的 PR `#34` 分支（`pr/seed-bookmarks-notes-diff`）改动，而 `cherry-pick` 能无损叠加新技能。

### 4. 拆解 `retro/SKILL.md` 的诊断框架（`01:31–02:34`）
`retro/SKILL.md` 的元数据特意标注了 **`disable-model-invocation: true`**——复盘必须由人类主动触发，且开篇第一句就锚定职责：*“You are suggesting improvements to the coding agent's **environment** to improve future runs.”*

执行步骤高度结构化：
1. **先加载 `writing-for-agents` Skill**：确保所有对 `AGENTS.md`、`CODING_STANDARDS.md` 或 Skill 的修改建议都遵循面向 Agent 的高信噪比写作规范。
2. **读取原始一手日志（Primary Sources）**：扫描本地磁盘上 Coding Harness 持久化的会话日志文件（默认复盘当前会话，也可指定历史会话或批量如 *"look at my last 25 sessions"*）。
3. **沿着改进类目逐项排查（视频滚动展示了前 6 类，最新官方版共 7 类）**：
   1. **Navigation（导航效率）**：Agent 找对文件花了多久？是否存在隐蔽跨文件依赖？加一条 **Navigation Pointer（导航指针）** 能否大幅提速？
   2. **Automated checks（自动化检查与护栏）**：Agent 犯的错能否被 Lint / 类型 / 测试 / 文件系统 Linter 挡住？**必须先读仓库已有的 check 命令与 CI 配置**——如果检查早已存在但未接入或静默失效，发现“它没接上”本身就是最高价值成果，切忌重复造轮子。更硬核的红线：**“没有护栏（无 pre-commit hook 且无 CI 跑 lint/typecheck/test）的仓库本身就是一项缺陷——`an un-linted repo is a standing missed opportunity, not a neutral default`。”**
   3. **Coding standards（编码规范分诊）**：
      - 先分类：**机械性违规（Mechanical）**（固定语法、禁用 API、导入形式、文件放置）→ **一律做确定性检查**（Linter 自定义规则 / pre-commit hook / CI，哪个最便宜用哪个），*Default to building the check over writing the rule*。
      - 只有工具无法替代的**真正主观判断（Genuine judgement calls）**（跨文件一致性、“贴合周边代码风格”）→ 才写入 `CODING_STANDARDS.md` 交给审查 Agent。
   4. **Global `AGENTS.md`（全局指令瘦身）**：当仓库或用户全局的 `AGENTS.md` / `CLAUDE.md` 过于臃肿时，把里面的规范指令外迁到 `CODING_STANDARDS.md` 或自动化检查中。
   5. **Tool economy（工具调用经济性）**：是否存在昂贵低效的工具调用？自定义 CLI / MCP 是否严重浪费 token？
   6. **No-ops（空转无效指令）**：找出 Steering 文件里写了一大堆、但实际上根本没有改变 Agent 行为的废话条目，果断删除。
   7. **Information access（信息可达性，最新官方源码第 7 类）**：Agent 是否因缺关键信息而盲猜？例如通过 `tee` 把 dev server 日志落盘，或赋予第三方服务的只读权限。

### 5. 为什么必须看原始日志？——“Agents Suffer in Silence”（`02:24–03:17`）
- 人类工程师在难用的代码库里工作半小时就会抱怨文档烂、脚本跑不通、目录找不到；但 **Coding Agent 永远默默忍受**——它会悄悄多发 15 次 `grep`、绕过坏掉的 Prettier、反复试错，最后仍礼貌地告诉你 *"Done!"*。
- 只有让 `/retro` 深入本地会话日志，看到 Agent 实际看到了什么、在哪卡了壳、哪些指令被无视了，你才会直观意识到当前 Agent 环境的真实短板——Matt 坦言，定期跑 `/retro` 让他震惊于自己原本以为不错的环境里竟藏着如此多低垂果实。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中安装命令与多会话复盘示例 Prompt

```bash
# 课程仓库无损叠加 retro 技能（保留当前分支修改）
npm run cherry-pick add-retro-skill
```

```text
# 课中提及的跨历史批量复盘用法（02:24）
/retro look at my last 25 sessions to see if you can find improvements
```

### 2. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 最新的 `skills/engineering/retro/SKILL.md` 与 `docs/engineering/retro.md`，除完全一致的核心理念外，官方源码还揭示了视频因篇幅未滚动到底部的**三大关键架构设计**：

1. **新增第 7 大类——`Information access`**：
   - 视频 `02:05` 画面停在第 6 项 `No-ops`，而最新 `SKILL.md` 第 23 行已补齐第 7 项 **Information access**（`Teeing dev server logs, readonly access to third-party services`），把“信息盲区”正式纳入复盘视野。
2. **`## Reference` 揭示的「上下文压力分工定律（Implementation vs Review）」**：
   - 官方 `SKILL.md` 底部明确阐明了为什么规范必须写进 `CODING_STANDARDS.md` 而不是 `AGENTS.md` / `CLAUDE.md`：
     - **Implementer（实现 Agent）**承受**最大上下文压力**（要探索代码、写实现、调报错）；
     - **Reviewer（审查 Agent）**承受**最小上下文压力**（只拿一个 diff，无需探索、通常无需调试）。
     - 因此：**编码规范的执法人是 Reviewer，不是 Implementer！** `AGENTS.md`/`CLAUDE.md` 会被塞进每一次会话（无论是否相关），应极度克制，几乎只放 **Navigation Pointers**；`CODING_STANDARDS.md` 仅在审查时读取，若超过 `1,000` 行则进一步通过导航指针拆分到 `docs/`。
3. **官方坦诚的边界与自省（`docs/engineering/retro.md`）**：
   - **`retro` 不是记忆系统（Not a memory system）**：它不负责“记住上次发生了什么”，而是**改造环境让错误无法再发生**。
   - **只提议、不擅改**：严格 human-in-the-loop，防止自动装上的 hook 误伤正常改动。
   - **无法淘汰旧的 Lint 规则**：`retro` 能提议删除 Steering 文档里的 No-op 废话，但因为只看近期会话，无法判断上个月加的某条 Lint 规则是否开始频繁误报——确定性检查的修剪仍需人类定期把关。
   - **防“编造万金油建议”机制**：模型干完活后容易遗忘中途的挣扎、为了填满 7 个类目硬编泛泛建议。官方硬要求：**任何无法溯源到日志中某个具体卡壳瞬间的建议，直接丢弃**；严重度排序也只作初稿参考。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Make It Matter（让审查产生复利）** | 人工 Code Review 的第三透镜（与 `Speed`、`Priority` 并列）：将评审意见反馈并固化进自动化检查与审查规范，实现“永不对 Agent 留两次相同评论”。 | 单纯改完当前 PR 就合并 |
| **Retrospective / `/retro`（环境复盘技能）** | 仅由用户显式触发（`disable-model-invocation: true`）的只提议型技能，通过审计本地会话日志提出对 Agent **工作环境**（导航、护栏、规范、工具、信息源）的改进方案，而非直接改业务代码。 | `Memory System`, `Auto-fixer` |
| **Mechanical Violation vs Judgement Call（机械违规 vs 主观判断）** | `/retro` 分配防线的核心分诊标准：固定语法/禁用 API/文件位置等机械违规一律落入确定性检查（Lint/Hook/CI）；跨文件一致性等工具无法判定的主观判断才写入 `CODING_STANDARDS.md`。 | 把所有约束全堆进 `CLAUDE.md` |
| **Navigation Pointer（导航指针）** | 写入 `AGENTS.md`/`CLAUDE.md`（或超千行 `CODING_STANDARDS.md`）中的超短路径指引，指向真正的深层文档或关键模块，减少 Agent 摸索耗时同时避免全量污染上下文。 | 把完整规范正文塞进 `AGENTS.md` |
| **No-ops（空转指令）** | `AGENTS.md` 等 Steering 文件中看似正确、实则对 Agent 行为毫无实际影响的冗余条目，只会稀释注意力并白烧 token，应经 `/retro` 识别并剔除。 | — |
| **Agents Suffer in Silence（Agent 静默受苦）** | Coding Agent 不会主动抱怨糟糕的仓库脚手架、缺失护栏或破损工具，只会默默多发工具调用绕路；因此必须定期用 `/retro` 读原始会话日志暴露环境短板。 | 假设“任务成功 = 环境健康” |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **不要把 `CLAUDE.md` / `AGENTS.md` 当“错题本”**：Agent 反复犯错时，最差劲的反应是往 `CLAUDE.md` 里加一句 *"NEVER do X"*——那会膨胀所有会话的上下文并稀释其他指令权重。正确路径是：**能变检查变检查（Lint/Type/CI），变不了检查进 `CODING_STANDARDS.md` 交给 Reviewer**。
2. **顺利的会话没必要跑 `/retro`**：官方建议只在**磕磕绊绊、比预期艰难、或人工评审揪出一堆坏习惯**的会话后运行 `/retro`；一帆风顺的会话强行复盘只会催生一堆多余规则。
3. **无护栏的仓库不是“中性默认状态”，而是现成缺陷**：如果仓库连最基本的 pre-commit 或 CI（lint/typecheck/test）都没有，再精妙的 Prompt 工程都是在流沙上盖楼。

### 可直接复用的操作清单
- [ ] 在团队评审文化中建立新共识：每次人工 PR Review 发现重复性问题，除了改代码，顺手标记它是 **Check（该写检查）** 还是 **Standard（该写审查规范）**。
- [ ] 定期检查仓库的 `AGENTS.md` / `CLAUDE.md`：把其中属于编码规范的内容迁移到 `CODING_STANDARDS.md`，只保留极简的 **Navigation Pointers**，让 `AGENTS.md` 越用越短而非越长。
- [ ] 遇到一次特别费劲的 Coding Session（或攒了 5–10 个真实 PR 后），按上下文状态二选一启动复盘：
  - 仍在 Smart Zone：直接在当前会话末尾执行 `/retro`；
  - 已接近或跌入 Dumb Zone：先 `/clear`，再指向历史日志执行：
  ```text
  /retro 审查上一次开发 <功能/PR> 的会话日志（以及相关 PR 评论）。每条建议必须指向日志中的具体瞬间，严格区分应做确定性检查的机械违规与应写入 CODING_STANDARDS.md 的主观判断，只列方案不要直接修改文件。
  ```

---

## 🔍 批判性思考 & 时效性提醒

- **“不要为了跑 `/retro` 而给每个小项目过度武装”**：
  如果一个一次性脚本仓库只活 3 天，去折腾自定义 ESLint 规则、`CODING_STANDARDS.md` 和 CI 流水线纯属负优化。`/retro` 的复利取决于**未来还会在这个仓库里跑多少次 Agent 会话**——长期迭代的主力工程仓库复利极高，一次性原型直接跳过。
- **警惕“规则只增不减”的熵增陷阱**：
  官方 `docs/engineering/retro.md` 自己都点出了 `/retro` 最大的软肋：它极擅长提议“加检查、加规范”，却几乎无法替你淘汰上个月已经过时或误报率飙升的旧检查。**实操建议**：把 `014`/`016` 的 Pruning 习惯延伸过来——每新增 5 条规则或检查，定期做一次反向审计（课程后续 `059 Pruning CODING_STANDARDS.md` 就会专门解决规范膨胀问题）。
- **“上下文压力分工”会随着模型变强而过时吗？**
  即便前沿模型上下文窗口越来越大，“有效注意力被无关指令稀释（Context Rot / Dumb Zone）”的物理规律短期内不会消失。把探索实现（高压力）与规范审查（低压力）解耦，用确定性工具拦截机械错误，本质上是软件工程的**关注点分离**，对人类团队与 AI 工厂同样长期有效。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- [mattpocock/skills — `docs/engineering/retro.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/retro.md)
- [mattpocock/skills — `skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)
- 上一课：[042 - Testing Out The Code Review Skill Solution（试用代码审查技能实战解答）](./042-testing-out-the-code-review-skill-solution-试用代码审查技能实战解答.md)
- 下一课：[044 - Trying Out Retro（试用复盘技能练习）](./044-trying-out-retro-试用复盘技能练习.md)
