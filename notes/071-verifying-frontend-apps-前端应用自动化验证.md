# 071 - Verifying Frontend Apps（前端应用自动化验证）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `071 Verifying Frontend Apps.mp4` |
| **视频时长** | `03:01` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `vercel-labs/agent-browser`、`AGENTS.md` → `docs/agents/agent-browser.md`、`/pr`、`npm run reset agent-browser` |
| **前置 / 关联课次** | 上一课：[070 Diagnosing Bugs Solution](./070-diagnosing-bugs-solution-系统化Bug诊断实战解答.md) ｜ 下一课：[072 Verifying Frontend Apps Solution](./072-verifying-frontend-apps-solution-前端应用自动化验证实战解答.md) |
| **一句话结论（TL;DR）** | 用 `vercel-labs/agent-browser` 给 Coding Agent 装上“眼睛”（Matt 体感堪比一次**模型代际升级**），并通过 **`AGENTS.md` 导航指针 → 仓库本地 `docs/agents/agent-browser.md`** 沉淀项目专属踩坑经验（React 水合滞后于 `networkidle`、Vite 首次加载重优化重载）与铁律：**“验证看 DOM 拿是/非答案，截图留作 PR 视觉证据；问页面，不要问人。”** |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 本节为 **3 分钟工具引入 + 文档架构讲解 + 作业布置短片**，没有 Agent 实跑过程（完整实跑与 GitHub PR `#49` 前后截图呈现都在下一课 [072 Verifying Frontend Apps Solution](./072-verifying-frontend-apps-solution-前端应用自动化验证实战解答.md)）。
- 屏幕展示的 `agent-browser` 全部 Quick Start 命令、`AGENTS.md` 指针原文、`docs/agents/agent-browser.md` 的两条血泪踩坑规则以及 DevUI 交互瑕疵，**本笔记均已逐字逐句完整还原**，花 3 分钟精读本文比看视频更高效、更方便直接复制进自己的仓库。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:20` | 运行 `npm run reset agent-browser` 及依赖安装、DB 迁移/种子初始化 | 纯环境准备，跳过即可 |
| `00:20–01:12` | 浏览 `vercel-labs/agent-browser` README 命令与“堪比模型升级”的体验评价 | 所有核心命令与原话已在下方完整摘录，跳过即可 |
| `01:12–01:47` | 展示 `AGENTS.md` 指针 → `docs/agents/agent-browser.md` 原文与两条避坑经验 | 原文与设计意图已完整还原，看笔记比定格看屏更清晰 |
| `01:47–03:01` | 演示 DevUI 选人后不自动收起、点外部不关闭两个交互 Bug 并布置带前后截图 PR 作业 | 可跳过；仅想看 15 秒界面演示可跳看 `01:54–02:18` |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60–90 秒读完这一节，即可拿走 `agent-browser` 选型理由、仓库文档指针模式、两条实战暗坑与练习目标。

- **背景与要解决的问题**：单测和 `typecheck` 永远看不见真实的页面交互体验（比如弹出菜单选中后忘关闭、点击外部区域关不掉）。靠人类肉眼点测再口述返工极低效，必须让 Coding Agent 能自己打开真实浏览器操作并验证前端改动。
- **核心观点与判断法则**：
  1. **给前端 Agent 装上 `agent-browser`，体感堪比“模型升级”**：`vercel-labs/agent-browser`（Apache-2.0）是一个极薄的 CLI 浏览器封装（自动检测 Chrome/Brave/Playwright/Puppeteer 或下载 Chrome for Testing，守护进程不依赖 Playwright 或 Node.js），用无障碍树引用（`@e2`）和语义选择器操控页面，让 Agent 瞬间拥有**“眼睛”和“用户同理心（User Empathy）”**。
  2. **用 `AGENTS.md` 指针指向仓库内 `docs/agents/agent-browser.md`，胜过通用工具文档**：工具官方 README 不知道你的应用有何怪癖；在仓库里放一份专属指南，既像 Skill 一样被按需加载，又能成为每次浏览器会话翻车后的 **Retro 经验沉淀池**。
  3. **两条核心验证铁律**：
     - **DOM 判真伪，截图作证据**：*"A screenshot is pixels. To verify a fix you need a yes or a no, so read the DOM."*
     - **问页面，不问人**：*"Ask the page, do not ask the person. A change you have not looked at is a change you are reporting on trust."*
  4. **React/Vite 本地自测的两大高频暗坑（直接抄进你项目的文档）**：
     - **水合滞后于 `networkidle`**：按钮在 SSR HTML 里已经出现，但 React 还没绑上 `onClick`，首击会静默吞掉 → **轮询点击结果并在未生效时重试，别写死 `sleep`**。
     - **Vite 首次加载重优化重载**：全新检出首次访问时，Vite 发现未预打包依赖后会在响应结束瞬间触发整页刷新 → **先做一次抛弃式预热加载把重载吸收掉，再跑正式断言闭环**。
- **实战练习目标**：在 `npm run reset agent-browser` 环境里，DevUI（`DEVUI · 44 USERS`）的 `"Switch user"` 选人面板存在两个交互 Bug——选中新用户（如 `Emma Wilson` → `Marcus Johnson`）后面板不收起，且点击面板外部也关不掉。要求让 Agent 修复并开 PR，同时在 PR 正文附上**修改前后的截图证据（Before/After Screenshots）**，一举逼出自我验证并极大减轻人类 Review 负担。
- **最容易漏掉的隐形细节**：不要指望仅靠 `screenshot` 让视觉模型“看图猜对错”——像素截图容易误判且耗 Token，**先读 DOM 拿到明确布尔值，再用截图打包进 PR 给人类看**，才是稳定又省钱的黄金组合。

---

## 🧠 核心脉络与深度拆解

### 1. 环境初始化与 `vercel-labs/agent-browser`（`00:00–01:12`）
- **环境准备**：执行 `npm run reset agent-browser` 后跑 `npm install && npm run db:migrate && npm run db:seed`（灌入 `44` 用户含 1 admin / 3 instructors / 40 students、`5` 分类、`5` 课程、`17` 模块、`59` 课节、`66` 报名、`61` 购买、`3` 团队并同步至 Knock）。
- **为什么是 `agent-browser`（而不是重型 MCP 或每次手写 Playwright 脚本）？**
  - **薄 CLI、低摩擦**：`https://github.com/vercel-labs/agent-browser`（Apache-2.0）通过标准终端命令驱动真实浏览器，自动探测系统已有 Chrome / Brave / Playwright / Puppeteer 或安装 Chrome for Testing，其后台守护进程不强绑定 Playwright 或 Node.js。
  - **无障碍树元素引用（`@e2`）**：`agent-browser snapshot` 返回紧凑的 Accessibility Tree 并为可交互节点编号（`@e1`、`@e2`、`@e3`），Agent 无需吞下几万 Token 的原始 HTML 就能精准点击、输入和取值，也同时兼容 CSS 选择器（`#submit`）与 ARIA 角色查找（`find role button click --name "Submit"`）。
  - **惊人的质量跃迁**：Matt 分享自己在最近一个真实项目里刚接上 `agent-browser`，前端改动质量就出现“离谱级别的大跳升”，体感就像**直接升级了一代底层大模型**。

### 2. 仓库文档模式：`AGENTS.md` 导航指针 → `docs/agents/agent-browser.md`（`01:12–01:47`）
- **两层解耦设计**（呼应之前 `043` 讲过的 **Navigation Pointer** 原则）：
  - 在根目录 `AGENTS.md` 中只放短短 3 句话说明“什么时候该用 `agent-browser`”并指向 `docs/agents/agent-browser.md`，既不挤占全局上下文，又能像 Skill 触发描述一样在涉及前端校验时被 Agent 精准点开。
- **为什么仓库内文档比通用 Skill/README 更强？**
  - 每个前端应用都有独特的框架脾气（登录态注入、Dev Server 端口、SSR 水合节奏、Vite 预构建刷新、测试账号）。把这些经验写进仓库自带的 `docs/agents/agent-browser.md`，并在每次浏览器验证踩坑后通过 `/retro` 持续追加，能让整个团队（以及未来所有新会话的 Agent）**再也不在同一处绊倒两次**。
- **文档中的两条硬核避坑条目（实战含金量极高）**：
  1. **Hydration lags `"networkidle"`**：SSR 页面到达 `networkidle` 时 DOM 按钮虽已可见，但 React 事件委托尚未挂载，第一时间触发 `click` 会变成静默空操作。正确策略不是盲目加大固定 `sleep`，而是**轮询点击的预期 DOM 副作用，未发生则重击**。
  2. **Vite re-optimizes on the first load**：全新目录或清理缓存后的首次页面请求，Vite 往往在响应完毕后才完成依赖预打包并强制刷新整页，极易把刚发起的测试脚本打断。正确策略是**先执行一次丢弃式冷加载把刷新吃掉，再开始正式验证循环**。

### 3. 目标交互 Bug 与「PR 视觉证据」闭环（`01:47–03:01`）
- **为什么这类 Bug 单靠读代码极难发现？**
  - 在 `DEVUI · 44 USERS` 面板中点开 `"Switch user"` 并切换用户（如从 `Emma Wilson (Student)` 切到 `Marcus Johnson (Instructor)`），用户身份确实切成功了，单测也不会报错——但**选人列表浮层依然僵在屏幕上不关闭**，甚至**点击面板之外的页面空白处也关不掉**，只能再次点击 `"Switch user"` 按钮手动合上。
  - 只有像真实用户一样在浏览器里点一下，这种微妙的交互别扭感才会瞬间暴露。这就是浏览器验证赋予 Agent 的**用户同理心**。
- **把自验证与 PR 证据绑在一起**：
  - 练习特意要求让 Agent **修 Bug + 创建 PR + 在 PR 正文贴 Before/After 截图作为证据**。
  - 这是一石二鸟的工程杠杆：一方面把“必须真跑浏览器自测”变成了产出 PR 的刚性前提，杜绝 Agent 靠“我改完应该好了”交差；另一方面人类审阅 PR 时扫一眼前后截图就能建立高置信度，大幅提升 Human Review Speed。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. `agent-browser` 核心 CLI 命令速查（`00:36` 帧还原）

```bash
# 一次性机器级安装（摘自 docs/agents/agent-browser.md）
npm install -g agent-browser
agent-browser install

# 日常交互与验证闭环
agent-browser open example.com
agent-browser snapshot                          # 输出带 @e2 等引用的无障碍树
agent-browser click @e2
agent-browser fill @e3 "test@example.com"
agent-browser get text @e1
agent-browser screenshot page.png
agent-browser close

# 也支持传统 CSS 选择器与 ARIA 语义角色定位
agent-browser click "#submit"
agent-browser find role button click --name "Submit"
```

### 2. 课中真实 `AGENTS.md` 与 `docs/agents/agent-browser.md` 原文还原（`00:46`–`01:47` 帧）

**`AGENTS.md`（短导航指针）：**
```markdown
### About agent-browser

agent-browser lets you drive a real browser through the app from the terminal: open a page, click, and read the DOM back. Use it to check a change that `typecheck` and `test` cannot see, and to answer a question about the page yourself rather than asking the person you are working for. See `docs/agents/agent-browser.md`.
```

**`docs/agents/agent-browser.md`（核心段落）：**
```markdown
## Once, per machine
npm install -g agent-browser
agent-browser install

## Asking your own question
- Start `npm run dev` first (`http://localhost:5173` default, or the printed port).
- A screenshot is pixels. To verify a fix you need a yes or a no, so read the DOM.
- **Ask the page, do not ask the person.** A change you have not looked at is a change you are reporting on trust.

## Two things that will bite you
1. **Hydration lags "networkidle"**: The button exists in server HTML before React attaches `onClick`, so the first click can be a silent no-op -> poll for the click's effect and click again rather than fixed sleep.
2. **Vite re-optimizes on the first load**: On a fresh checkout, the first page load discovers unbundled dependencies and triggers a full-page reload shortly after response finishes -> absorb it once against a throwaway load before the real loop.
```

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 全部工程技能目录：
- **刻意不打包通用 `agent-browser` Skill**：最新 `mattpocock/skills/skills/engineering/` 中并没有内置 `agent-browser` 技能，因为前端运行方式、启动命令、认证态与框架怪癖高度绑定具体仓库——Matt 刻意示范了**“通用工具放 CLI + 项目专属用法放 `AGENTS.md` → `docs/agents/<tool>.md`”** 的分层实践，而不是什么都往全局 Skill 里塞。
- **与 `skills/engineering/pr/SKILL.md` 的无缝咬合**：最新版 `pr/SKILL.md` 的 `### Evidence` 节明确将证据分档——
  - **S-tier**：视觉类改动且环境就绪时的 **Before / After 截图**；
  - **A-tier**：执行类证据（测试结果、控制台输出）。
  本课正是把 `pr` 技能的 S-tier 证据标准真正落地到日常前端开发流中。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **agent-browser（Agent 浏览器 CLI）** | `vercel-labs/agent-browser` 提供的轻量 CLI 浏览器操控工具，借无障碍树引用（`@e2`）与语义选择器让 Agent 低 Token 消耗地驱动真实页面、读 DOM 与截图。 | `Blind Frontend Editing`, 全量 DOM 灌上下文 |
| **DOM Assertion vs Pixel Screenshot（DOM 确定性断言 vs 像素截图）** | 前端验证的双重分工：Agent 自检必须读取 DOM 获得明确的“是/否”判定，像素截图仅作为向人类审阅者汇报的 PR 视觉证据。 | 只靠视觉模型看图猜是否修好 |
| **Hydration Lag（水合滞后）** | SSR HTML 渲染完毕（甚至触发 `networkidle`）与客户端 JS 真正挂载事件监听之间的时间窗口，期间点击按钮会被静默吞掉。 | 固定写死长 `sleep` 蒙混过关 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **没有“眼睛”的前端 Agent 是在凭信任交差**：*"A change you have not looked at is a change you are reporting on trust."* 给前端仓库接通 CLI 浏览器自测，是投入产出比最高的工程环境投资之一。
2. **DOM 给机器看，截图给人看**：机器验证要确定性的布尔答案（读 DOM 节点/文本/数量），人类评审要一秒看懂的直观画面（PR 前后截图表），各司其职。
3. **把工具怪癖写进仓库级活文档**：`AGENTS.md` 挂指针 + `docs/agents/agent-browser.md` 记暗坑，比贴一份通用工具说明书更能防止 Agent 在 Hydration、Vite 热重优化、登录 Cookie 上反复翻车。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 在本地开发机安装 `agent-browser`（`npm install -g agent-browser && agent-browser install`），或选用等效的 CLI 无障碍树浏览器工具。
- [ ] 在项目根目录 `AGENTS.md` 新增 3 行导航指针，并创建 `docs/agents/agent-browser.md`，写清：① 启动命令与端口、② 本地免登录/测试账号切换方法、③ 框架专属坑（Hydration 重试、Vite 冷加载预热、端口冲突等）。
- [ ] 要求 Agent 在所有可见 UI 改动 PR 中同时附上 DOM 断言结果与 Before/After 截图。

```markdown
# 可直接复制进你项目 AGENTS.md 的精简指针模板
### Frontend Verification (`agent-browser`)
Use `agent-browser` from the terminal to open the running app, click through UI changes, and assert on the DOM whenever `typecheck` and unit tests cannot verify the behaviour. Ask the page, do not ask the user. Read `docs/agents/agent-browser.md` first for local dev server URL, auth setup, and known framework quirks.
```

---

## 🔍 批判性思考 & 时效性提醒

- **CLI 浏览器工具（`agent-browser`）vs Playwright MCP**：
  - 早期不少团队直接挂载完整的 Playwright MCP，常导致单次页面快照塞入数万 Token 甚至挤爆上下文。`agent-browser` 代表的 **CLI + 精简无障碍树引用（`@e2`）** 路线胜在按需调用、零常驻 Schema 占用、且极易被 Bash 循环与脚本组合（下一课 `072` 整场跑完仅耗 `43.3k` / `4.0%` 上下文就是明证）。如果你的团队已有 Playwright MCP 或内置浏览器子 Agent，核心原则完全相通：**限制返回体积、优先 DOM 确定性断言、沉淀项目级 quirks 文档**。
- **需要认证或复杂后端依赖的前端项目怎么落地？**
  - 本课 Cadence 之所以丝滑，很大程度归功于它自带免密切换 44 名用户的 **DevUI**！如果你的项目强依赖第三方 OAuth（如 Google/SSO）且本地没有快捷切号机制，直接上 `agent-browser` 会卡死在登录墙前——应优先补齐**仅限开发态的 Seed 数据 + 免密身份切换入口**（或注入测试 Session Cookie 脚本）并写进 `docs/agents/agent-browser.md`。
- **何时不必启动真实浏览器？**
  - 纯函数计算、服务端模块重构、已有高覆盖率组件单测的纯文案替换不必次次拉起浏览器；把真实浏览器验证聚焦在**交互状态机、浮层/焦点管理、布局样式、跨路由导航与端到端表单流**上。

---

## 🔗 延伸参考

- [vercel-labs/agent-browser（GitHub 开源仓库，Apache-2.0）](https://github.com/vercel-labs/agent-browser)
- [mattpocock/skills — `skills/engineering/pr/SKILL.md`（S-tier 截图证据标准）](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md)
- 上一课：[070 - Diagnosing Bugs Solution（系统化 Bug 诊断实战解答）](./070-diagnosing-bugs-solution-系统化Bug诊断实战解答.md)
- 下一课：[072 - Verifying Frontend Apps Solution（前端应用自动化验证实战解答）](./072-verifying-frontend-apps-solution-前端应用自动化验证实战解答.md)
