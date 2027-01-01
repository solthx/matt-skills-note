# 070 - Diagnosing Bugs Solution（系统化 Bug 诊断实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `070 Diagnosing Bugs Solution.mp4` |
| **视频时长** | `02:47` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `/diagnosing-bugs`、Playwright + System Chrome、`.dependency-cruiser.cjs`（`lint:boundaries`） |
| **前置 / 关联课次** | 上一课：[069 Diagnosing Bugs](./069-diagnosing-bugs-系统化Bug诊断循环.md) ｜ 下一课：[071 Verifying Frontend Apps](./071-verifying-frontend-apps-前端应用自动化验证.md) |
| **一句话结论（TL;DR）** | 仅耗时 `1m 43s`、消耗 `31.3k`（`3.0%`）上下文：Claude Code 借 Playwright 复用系统 Chrome 抓到 `promisify is not a function` 水合崩溃，揪出 `dev-ui-seed-count.ts` 把 `better-sqlite3` 服务端代码拽入前端 Bundle 的根因，并在删文件修复后顺手往 `.dependency-cruiser.cjs` 加上 `components-no-db-connection` 边界规则从架构层封杀整类 Bug。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 全片不到 3 分钟，是 Matt 回放 Claude Code 已跑完的一轮诊断实录（非漫长拉扯）。核心根因链路、Prompt 原文与 `.dependency-cruiser.cjs` 防回归护栏通过本笔记已可 **100% 精准吸收**。
- 之所以给到 `🟡` 而非 `🟢`，是因为 **`00:38–02:18` 这一分四十秒非常直观地粉碎了两个常见误解**：（1）“Agent 不会修复杂全栈 Bug”——真相往往只是它看不到浏览器 Console；（2）“跑浏览器复现一定很费时间/爆上下文”——整轮端到端诊断 + 修复 + 边界规则红绿验证只花了 **`1m 43s` 和 `31.3k`（`3.0%`）上下文**。想看一眼最终验证表与终端节奏的话，定向跳看中间 100 秒即可。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:38` | 展示实际 Prompt、解释为何指定 `localhost:5175` 及显式加上 `"diagnosing bugs"` | 跳过即可，完整 Prompt 与触发细节已摘录在下文 |
| `00:38–01:36` | Playwright 复用系统 Chrome 抓 Console 报错 + 根因链解释 + `/tmp/dbg-loop/` 红绿闭环 | **建议跳看**：感受 Agent 拿到 `promisify is not a function` 后瞬间串起全栈因果的干脆节奏 |
| `01:36–02:18` | `users.length` 修复 + `.dependency-cruiser.cjs` 新增 `components-no-db-connection` 规则并跑红绿验证 + 最终检验表（`31.3k` / `1m 43s`） | **建议跳看**：看高质量交付的收尾标准——不仅修点，更用静态架构规则封杀面，并坦诚说明间接导入局限 |
| `02:18–02:47` | 总结“修不好 Bug 多半是缺数据源”与回归护栏复利 | 纯口播总结，看笔记即可 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 60–90 秒读完这一节，即可拿走完整破案链路、具体报错、代码修复与架构防回归策略。

- **背景与要解决的问题**：接续 [069 Diagnosing Bugs](./069-diagnosing-bugs-系统化Bug诊断循环.md) 的埋雷故障——DevUI 上方 `"Switch user"` 与左下角 Dark Mode 点击无响应，而下方 `"PPP country"` 下拉框正常，`npm run dev` 日志空空如也。
- **核心观点与判断法则**：
  1. **“Agent 不会修 Bug”几乎总是数据源缺失问题**：一旦把浏览器 Console 接给 Agent，它吞吐日志并关联源码的速度远超人类——本例从诊断到落地防回归规则全程仅 **`1m 43s`、`31.3k` tokens（`3.0%` 上下文）**。
  2. **巧用系统 Chrome 规避下载耗时**：Claude Code 发现本地已有缓存/系统 Chrome，主动选择复用系统 Chrome 而非现场下载 Playwright 浏览器二进制，直接把 Phase 1 闭环提速到秒级。
  3. **把临时复现脚本放仓库外（`/tmp/dbg-loop/`）**：干净隔离工作区，避免污染 `git status` 或误提交脏脚本。
  4. **最高级的回归防护不是写一个脆弱单测，而是加一条静态架构边界规则**：针对“前端组件误导入服务端 DB 连接”这类架构越界，补一条 `.dependency-cruiser.cjs` 规则（`components-no-db-connection`）并同样执行红→绿验证，成本最低、覆盖整类 Bug。
- **关键实战链路回放**：
  `输入症状 + 提示连 localhost:5175 浏览器 Console（并显式点名 diagnosing bugs）`
  → `Playwright 调系统 Chrome 抓到 util/fs externalized 警告 + [pageerror] promisify is not a function`
  → `定位 commit 7df5f44 新增的 dev-ui-seed-count.ts 导入 ~/db（better-sqlite3）污染客户端 Bundle，导致 React 水合前崩溃（故 useState 交互全死，纯服务端 <Form> 幸存）`
  → `在 /tmp/dbg-loop/ 写 Playwright 红灯脚本锁定两个失效按钮`
  → `改 dev-ui.tsx 直接读已传入的 users.length 并删掉 dev-ui-seed-count.ts`
  → `在 .dependency-cruiser.cjs 增加 components-no-db-connection 规则（放行 schema.ts 纯类型导入）并验证红→绿`
  → `双浏览器断言 + lint:boundaries + Typecheck + 661/661 测试全绿收尾`。
- **最容易漏掉的隐形细节**：
  1. Matt 第一次没写 `"diagnosing bugs"` 时 Skill **没有自动触发**，第二次为保证演示生效才显式把词写进 Prompt——说明 model-invoked 并非 100% 稳定，关键场景值得显式点名。
  2. Agent 交付末尾主动提示了一个真实盲区：`components-no-db-connection` 只能拦住 `app/components/` **直接**导入 DB 连接，如果组件经由某个中间模块间接导入 `app/db/index.ts`，该单跳规则仍可能被绕过。

---

## 🧠 核心脉络与深度拆解

### 1. Prompt 设计与触发实情（`00:00–00:38`）
- **两个容易踩的小细节**：
  1. **显式写明真实端口**：项目 `npm run dev` 默认端口是 `5173`，但因 `5173`/`5174` 被占，当前服务跑在 `localhost:5175`。直接在 Prompt 告知精确 URL，省去 Agent 盲猜端口或另起重复 Dev Server 的时间。
  2. **显式点名 Skill 关键词**：由于首轮运行中 `diagnosing-bugs` 未被模型自主唤起，Matt 在演示 Prompt 里顺手补上了 `"diagnosing bugs"` 字样以稳妥激活整套 6 阶段纪律。

### 2. 打通数据源 → 30 秒剥出全栈根因（`00:38–01:36`）
- **Phase 1 实战提速技巧**：Agent 检查 Playwright 环境后，直接决策 **`"Use the system Chrome instead of downloading."`**，免去数百 MB 浏览器下载等待，立刻打开 `http://localhost:5175` 监听 `console` 与 `pageerror`。
- **一眼定案的浏览器 Console 证据**：
  ```text
  [console.warning] Module "util" has been externalized for browser compatibility...
  [console.warning] Module "fs" has been externalized for browser compatibility...
  [pageerror] promisify is not a function
  ```
- **完整因果链还原（解释所有不对称症状）**：
  - 历史提交 `7df5f44`（`"dev-ui-user-count"`）新增了 `app/components/dev-ui-seed-count.ts`，并被客户端组件 `dev-ui.tsx` 导入。
  - `dev-ui-seed-count.ts` 通过 `~/db` 查询数据库，顺带拉进了 `app/db/index.ts` 与 `better-sqlite3`——里面包含纯 Node 服务端依赖（`fs`、`util.promisify`）。
  - Vite 打包客户端 Bundle 时把 `util`/`fs` 外部化为空壳，浏览器加载后执行到 `promisify(...)` 直接抛出未捕获异常，**阻断了 React Hydration（水合）**。
  - 于是所有表面怪象严丝合缝地得到解释：
    - **上方下拉框（`"Switch user"`）**：依赖 React `useState` 状态切换，未完成水合 → **点击无反应**；
    - **下方下拉框（`"PPP country"`）**：普通 `<Form>` 直接向服务端提交（渐进增强，不依赖前端 JS）→ **照常工作**；
    - **左下角 Dark Mode 开关**：纯客户端 JS 控制 → **点击无反应**。
- **红绿复现闭环落盘**：Agent 在仓库外的 `/tmp/dbg-loop/` 目录写出 Playwright 脚本，分别点击 `"Switch user"` 与 Dark Mode 开关并断言实际效果（菜单是否展开、主题是否切换），确认修改前稳定变红。

### 3. 极简修复 + 架构级边界护栏（`01:36–02:47`）
- **业务修复（减法大于加法）**：
  - 检查两个渲染 `DevUI` 的 loader 后发现，它们早就把全部 `44` 名用户通过 `users` prop 传给了组件！
  - 因此根本不需要额外查库：直接把 `app/components/dev-ui.tsx` 中的数量改成 `users.length`，整文件删除 `app/components/dev-ui-seed-count.ts`。
- **架构级回归护栏（`.dependency-cruiser.cjs`）**：
  - 比起写一个只测 `DevUI` 的浅层单测，Agent 选择在项目的依赖边界检查器 `.dependency-cruiser.cjs`（`lint:boundaries`）中新增 **`components-no-db-connection`** 规则：
    - **禁止**：`app/components/` 下任何代码产生指向 `app/db`（数据库连接 `app/db/index.ts` 或 `better-sqlite3`）的**运行时导入**；
    - **精确放行**：允许对 `schema.ts` 的**纯类型导入（type-only imports）**——因为侧边栏组件合法引用了其中的 `UserRole` 枚举类型，避免误伤正常代码。
  - **对规则本身也做红绿测试**：Agent 先验证 `lint:boundaries` 在有 Bug 的代码上精准变红（`fails on dev-ui-seed-count.ts -> app/db/index.ts`），修复后变绿（`passes`）——确保护栏真的咬得住。
- **全套验收结果（`1m 43s` · `31.3k` tokens / `3.0%` 上下文）**：
  - 两个浏览器 Playwright 复现项全绿（`44 users listed`、暗黑模式正常切换、零 Console 报错）；
  - `lint:boundaries` 通过；
  - Typecheck 与单元测试全绿（`661/661`）；
  - `test:mutation` 无可变异目标（本次未改动 `app/lib`、`app/modules` 或 `request-...`）；
  - 诚实备注残留边界风险：当前规则捕获直接导入，若经由非服务端后缀的中间模块间接引入 DB 连接仍可能漏网。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中真实 Prompt 原文（`00:22`）

```text
There is a strange bug happening in the front end of the application, which is that the top selector in the Dev UI selector doesn't work, but the bottom one does. Also, the dark mode [toggle doesn't work]. My suspicion is that you don't have access to the data that would help you solve this, so see if you can connect to the browser console first. Dev server is running on localhost:5175
```
> 注：因首跑未自动唤起技能，Matt 在实际提交演示版时补充了 `"diagnosing bugs"` 触发词。

### 2. Claude Code 最终交付验收表（`02:12` / `02:34` 帧还原）

| 检查项 | Before（修复前红灯） | After（修复后绿灯） |
| :--- | :--- | :--- |
| `Browser: click "Switch user"` | `error, no menu` | `no errors, 44 users listed` |
| `Browser: click dark mode toggle` | `error, stays light` | `dark mode toggle works` |
| `lint:boundaries`（`components-no-db-connection`） | `fails on dev-ui-seed-count.ts -> app/db/index.ts` | `passes` |
| Typecheck & Tests | — | `both pass (661/661)` |
| `test:mutation` | — | 无匹配路径（未触及 `app/lib` / `app/modules`） |

### 3. 与 `mattpocock/skills` 最新官方源码对照

对照 `github.com/mattpocock/skills` 的 `skills/engineering/diagnosing-bugs/SKILL.md` 与 `docs/engineering/diagnosing-bugs.md`：
- **高度一致的实战表现**：
  - 严格先造 `/tmp/dbg-loop/` 独立红灯闭环再查根因（Phase 1–2）；
  - 修复后不仅过新护栏，还重跑原始 Playwright 双症状闭环，并清理临时脚本（Phase 5–6）；
  - Phase 5 没有机械写一个测“点击下拉框”的低价值假单测，而是选在最稳固的接缝——`lint:boundaries` 依赖边界层——锁死整类“客户端误引服务端 DB”回归。
- **口播与最新官方源码的细微出入（值得注意）**：
  - 视频结尾（`02:35–02:47`）Matt 口头称赞 `diagnosing-bugs` “内置了类似 retro 的步骤所以自动加了 `lint:boundaries` 规则”；
  - 但在最新官方 `docs/engineering/diagnosing-bugs.md` 中，**`diagnosing-bugs` 明确不自动调用 `/retro`**（因为 `/retro` 是 `disable-model-invocation: true` 的用户触发技能），官方推荐流程是：**先用 `diagnosing-bugs` 修好并加上回归测试/护栏，然后在同一会话趁上下文热乎再手动跑一次 `/retro`**，追问“还有什么环境改造能让这类 Bug 永远不会再发生”（例如顺手把 `components-no-db-connection` 升级成递归传递依赖检查，或强制服务端文件一律带 `.server.ts` 后缀）。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Architectural Regression Guard（架构级回归护栏）** | 针对分层/跨环境越界类缺陷（如前端组件导入服务端 DB），用静态边界规则（如 `dependency-cruiser`）在构建/检查阶段封杀整类问题，而非仅补单点测试。 | `Spot-Fix Only`, 靠文档口头约定边界 |
| **Hydration Crash（水合崩溃）** | SSR 渲染出静态 HTML 后，浏览器端 JS Bundle 因运行时报错（如 `promisify is not a function`）提前中断，导致原生 `<Form>` 仍可用而所有 React 客户端事件集体瘫痪的典型全栈故障。 | 笼统称“前端白屏”或“接口报错” |
| **Type-Only Import Exemption（纯类型导入豁免）** | 依赖边界规则中专门放行 `import type`（编译期即擦除、不拉入运行时代码）的例外配置，如允许 UI 组件引用 `schema.ts` 的 `UserRole` 枚举而不放行 `app/db/index.ts`。 | 一刀切封杀整个目录导入 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **给 Agent 接对数据源，比换更贵模型更能提效**：本课只花了 `3.0%` 上下文和不到 2 分钟就端掉一个隐蔽的 SSR 水合崩溃；下次觉得 Agent“修 Bug 很蠢”，先自查它到底能不能看到真实报错日志。
2. **修点更要防面，且防面规则也要红绿验证**：新增一条 Lint / `dependency-cruiser` 边界规则时，务必像写 TDD 一样**先在坏代码上看着它报错变红，再在好代码上看着它变绿**，杜绝写出永远不命中的“空气规则”。
3. **警惕 Agent 诚实披露的“单跳盲区”**：像 `components-no-db-connection` 无法拦住中间模块转手导入 DB 这种提示，正是接下来顺手跑一次 `/retro` 把防线做透的绝佳入口。

### 可直接复用的操作清单 / Prompt 模板
- [ ] 在全栈项目（React Router / Remix / Next.js）中配置依赖边界检查（如 `dependency-cruiser`），显式阻断 `components/` 到 `db/` 或纯服务端 SDK 的运行时依赖，并精确豁免 `import type`。
- [ ] 引导 Agent 做本地浏览器复现时，明确提示其优先复用系统 Chrome、脚本写进 `/tmp/`，省去下载浏览器与清理仓库的摩擦。
- [ ] 修完跨边界 Bug 后，趁上下文还在同一会话执行 `/retro`，把“本次为什么没早发现（如缺浏览器数据源 / 缺传递边界检查）”沉淀回 `AGENTS.md` 或 CI 检查。

```text
请用 diagnosing-bugs 技能排查这个故障：
- 现象：<具体外在表现>
- 本地服务：http://localhost:<PORT>
- 建议数据源：请直接用本地系统 Chrome（无需重新下载浏览器）连接浏览器 console / network 复现，将临时脚本放在 /tmp/dbg-loop/ 下。
- 修复后除了重跑原始复现闭环，请检查是否能在静态检查/边界规则（如 lint:boundaries）层锁死整类回归，并对新规则做红→绿验证。
```

---

## 🔍 批判性思考 & 时效性提醒

- **关于 Agent 自己指出的“间接导入漏洞”**：
  - 本课 `components-no-db-connection` 只拦了 `app/components/` → `app/db` 的直接边；如果将来有人建一个 `app/utils/stats.ts` 导了 `app/db/index.ts`，再被 `app/components/` 引用，该规则会静默失效。
  - 在 React Router v7 / Vite 生态里，更彻底的双重防线是：（1）强制所有服务端 DB/密钥模块使用 `.server.ts` 命名约定并靠构建插件（如 `vite-env-only` / React Router 的 `.server` 剥离）在打包期直接报错；（2）在 `dependency-cruiser` 里配置 `reachable`（传递可达性）规则而非仅限单跳 `from`/`to`，一次性堵死任意深度的间接泄漏。
- **Playwright 临时写脚本 vs 下一课的 `agent-browser`**：
  - 注意对比本课与 [071](./071-verifying-frontend-apps-前端应用自动化验证.md)：本课因为仓库尚未配置专用浏览器工具，Agent 临场手写了 `/tmp/dbg-loop/` 下的 Playwright 脚本。这种方式能应急，但每次会话都要重新摸索启动参数与等待策略；下一课引入 `agent-browser` + `docs/agents/agent-browser.md` 后，浏览器操作才真正从“每次即兴造轮子”升级为稳定、低 Token 的常驻基础设施。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/diagnosing-bugs/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md)
- [mattpocock/skills — `docs/engineering/diagnosing-bugs.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/diagnosing-bugs.md)
- 上一课：[069 - Diagnosing Bugs（系统化 Bug 诊断循环）](./069-diagnosing-bugs-系统化Bug诊断循环.md)
- 下一课：[071 - Verifying Frontend Apps（前端应用自动化验证）](./071-verifying-frontend-apps-前端应用自动化验证.md)
