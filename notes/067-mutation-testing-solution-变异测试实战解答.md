# 067 - Mutation Testing Solution（变异测试实战解答）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `067 Mutation Testing Solution.mp4` |
| **视频时长** | `04:01` |
| **观看推荐** | `🟡 按需跳看片段` |
| **关联 Skills / 命令** | `.claude/skills/mutation-testing/SKILL.md`、`npm run test:mutation`（StrykerJS）、`reports/mutation/mutation.html`、`AGENTS.md`、`npm run check` |
| **前置 / 关联课次** | 上一课：[066 Mutation Testing](./066-mutation-testing-变异测试实战.md) ｜ 下一课：[068 Data Sources](./068-data-sources-为Agent接入数据源.md) |
| **一句话结论（TL;DR）** | 4 分钟极高密度实战：Diff 级变异测试秒抓 `expect(html).toContain("lesson")` 假绿断言（`55.56% → 100%`），紧接着全文件突袭把既有测试套件打回 **`50%`** 原形——一口气曝光 3 个重大盲区与 1 个真实源码 Bug（` ```ts ` 不高亮）；随后将变异分拉升至 **`90%`** 并剥离 7 个无害等价变异体，最终确立“**不当 `100%` 硬门禁、不塞进 `pre-commit`、而是放进 `AGENTS.md` 作为收尾高信号反馈**”的工程落地范式。 |

---

## 🎬 观看建议与评语

> **结论**：`🟡 按需跳看片段`

**面向高频 Coding Agent 工程师的评语**：
- 这是一节**短小精悍、证据冲击力极强的 4 分钟实战解答**。虽然所有的具体变异分、代码 Diff、Agent 分类清单与 `AGENTS.md` 配置均已在本文档 100% 完整还原，但**推荐花 1 分半钟跳看 `00:38–02:18`**：
  1. 亲眼看看 StrykerJS 的 `reports/mutation/mutation.html` 交互视图——3 行 `safeHref` 代码上冒出 9 个绿点、悬停展示具体变异算子与击杀测试名，随后切换到全文件报告时 `SAFE_LINK_PROTOCOLS` 与 `COMMENT_LANGS` 满屏爆红（`50%`）的视觉冲击力，能瞬间帮你建立对变异测试威力的直觉；
  2. 直观感受 Claude Code 仅消耗 **`46.5k`（5.0% 上下文）** 完成两轮扫描、精准区分“真实测试盲区（Real gaps）”与“等价/无害变异（Probably safe to accept）”、甚至顺手挖出源码漏掉 `ts`/`js`/`sh`/`yml` 语言别名的全过程。
- 其余开场指令与结尾 `AGENTS.md` 配置看笔记即可无损吸收。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:37` | 首轮 Prompt + 解释 `mutation-testing` Skill 的按需触发时机 + 单行断言修复 | 可跳过：一句话核心——`toContain("lesson")` 放过了链接降级，改为断言 `href=` |
| `00:38–01:32` | **浏览 `reports/mutation/mutation.html` 交互报告（`55.56% → 100%`）** | **⭐ 推荐跳看**：直观感受 3 行 `safeHref` 代码如何生成 9 个变异体及逐点击杀明细 |
| `01:33–02:55` | **全文件突袭（`50%` 满屏红点）→ Agent 盲区分诊 → 17 个新测试拉到 `90%`** | **⭐ 推荐跳看**：全片高能——看变异测试如何撕碎“644 测试全绿”的虚假安全感，连带揪出 ` ```ts ` 源码 Bug |
| `02:55–04:01` | 7 个无害等价变异体解析 + 阈值哲学（`85%–90%` / 信息输入）+ `AGENTS.md` 落位 | 可跳过：完整对照表与 `AGENTS.md` 原文均已收录于下文 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 4 分钟视频的全部核心信息量。

- **背景与要解决的问题**：接 [066](./066-mutation-testing-变异测试实战.md) 练习，在 Cadence 的 `relative-comment-links` 未暂存分支上，让 Claude Code 跑 `npm run test:mutation` 检验 `safeHref` 新测试，并进一步探查整个 `comment-markdown.server.ts` 存量测试套件的真实含金量，最终敲定变异测试在工程工作流中的落位。
- **核心发现与实战战绩**：
  1. **Diff 级首战（`51s`，`55.56% → 100%`）**：`safeHref` 的 3 行相对链接代码共有 9 个变异体，原本 4 个存活（删掉 `return trimmed`、`if (false)`、`!startsWith("")`、`endsWith("/")`）。根因极度典型——原测试只断言 `expect(html).toContain("lesson")`，而 `safeHref` 拒绝链接时会把 `[lesson](...)` 降级成纯文本 `"lesson"`，导致代码彻底删掉测试照样绿！改为 `expect(html).toContain('href="/courses/x/lessons/1"')` 后立刻 `9/9`（`100%`）击杀。
  2. **全文件突袭（`1m 5s`，暴跌至 `50%`）**：对整个 `app/lib/comment-markdown.server.ts` 跑变异测试，70 个变异体竟然只有 35 个被击杀（31 存活 + 4 无覆盖），撕开既有测试套件的三大假象 + 1 个真实源码 Bug：
     - **标题测试从未走到 `title` 分支**：`[x](https://example.test "a" onmouseover="alert(1)")` 因引号语法非法被解析成了纯文本 + 自动链接，导致第 106 行 `title="..."` 分支从未被真正测试；
     - **高亮测试全是空气 + 挖出源码 Bug**：删空整个 `COMMENT_LANGS` 数组，Shiki 测试照样绿（只检查了纯文本回退里也有的 `"shiki"` 和 `"const"`）；同时顺手暴露真实 Bug——**` ```ts `、`js`、`sh`、`yml` 代码块根本不会高亮**，因为数组里只列了全称 `"typescript"` 等；
     - **名不副实的协议测试**：测试名叫 `"keeps http and https links"`，实际只测了 `https:`，删掉 `"http:"` 或 `"mailto:"` 毫无察觉；
     - 此外还漏测了 Shiki 抛错时的 `<pre><code>` 转义回退与 `&`/`'` 转义细节。
  3. **精准补强与等价变异体分诊（`1m 55s`，`50% → 90%`，`644 → 661` 测试）**：Claude Code 只改测试文件（未擅动业务源码），新增 17 个高质量测试（含 `freshRenderComment()` 用 `vi.resetModules()` 绕过模块级缓存、Mock Shiki 抛错测回退、逐语言校验 `<span style="color:#` 高亮 Token），将变异分拉到 **`90%`（63 击杀 / 6 存活 / 1 无覆盖）**，并清晰论证剩余 7 个均为**无害等价变异体**（如 `catch { return null }` → `catch {}` 返回 `undefined` 行为等价、Shiki 内置 `"text"`/`"plaintext"`、Marked 保证 `text` 非空等）。
  4. **工作流落位与阈值哲学**：
     - **不当 `100%` 死门禁**：因为等价变异体客观存在，硬逼 `100%` 只会制造冗余垃圾测试；Matt 把它定位为给 Agent 的 **Informational Input（信息反馈回路）**，若要设下限建议落在 **`85%–90%`**（CI 里可按需再拉严）；
     - **不放进 `pre-commit`**：太慢会卡死提交节奏；
     - **放进 `AGENTS.md` 的 `## Verification checks` 第 4 步**：在 `typecheck` → `lint:boundaries` → `test` 之后运行 `npm run test:mutation`，让 Agent 在宣告 `app/` 改动完成前自检并主动加固测试。
- **关键实战链路回放**：`Run the test mutation script and fix any surviving mutants.`（`55.56%→100%`）→ 打开 `mutation.html` 核验 9 个绿点 → `Now run the mutation test on that entire file to see what we catch.`（`50%` 爆雷 + Agent 分类 Real gaps vs Safe to accept）→ `Do your best to fix the gaps in the tests.`（`90%`、661 测试全绿、列出 7 个无害存活项并礼貌询问是否补短别名）→ 在 `AGENTS.md` 中落地 4 步验证顺序。
- **最容易漏掉的隐形细节**：整场两轮变异扫描 + 17 个测试补写下来，Claude Code 上下文从 `0` 仅涨到 **`46.5k`（5.0%）**，核心秘诀之一就是 `mutation-testing` Skill 精准设定了触发条件 `Use after npm run test:mutation`（跑完脚本读 JSON 时才加载）以及用 `jq` 过滤掉海量冗余数据。

---

## 🧠 核心脉络与深度拆解

### 1. Diff-Scoped 首战：一行弱断言如何放过 4 个变异体（`00:00–01:33`）
- **起手与 Skill 触发机制（`00:00–00:16`）**：Matt 在干净会话（`0.0%` 上下文，Claude Code `Opus 5.5` + `auto mode`）输入极简指令 `Run the test mutation script and fix any surviving mutants.`。
  - 细节观察：`SKILL.md` 的 `description` 写的是 `Use after npm run test:mutation`，因此它**不会**在启动命令前多余加载，而是精准在执行完脚本、准备解读报告时按需触发。
- **教科书级“假绿测试”解剖（`00:16–00:37`）**：
  - 原测试渲染 `markdown("[lesson](/courses/x/lessons/1)")` 后只断言了 `expect(html).toContain("lesson")`。
  - 问题在于：`comment-markdown.server.ts` 处理非法链接的降级策略本来就是**剥掉 `<a>` 标签、保留纯文本 `"lesson"`**！
  - 因此 Stryker 对 `if (trimmed.startsWith("/") && !trimmed.startsWith("//")) { return trimmed; }` 施加的 4 种致命破坏，全都被这个弱断言放行：
    1. 直接清空 `return trimmed;` 代码块；
    2. 把整个条件改成 `if (false)`；
    3. 把 `!trimmed.startsWith("//")` 改成 `!trimmed.startsWith("")`（恒为 `false`）；
    4. 把 `trimmed.startsWith("/")` 改成 `trimmed.endsWith("/")`。
  - 修复仅改 1 行——把断言换成 `expect(html).toContain('href="/courses/x/lessons/1"')`，重跑后变异分从 **`55.56%`（5/9）飙升至 `100%`（9/9）**，且业务源码零改动，`npm run check`（typecheck + boundary lint + 644 测试）全绿。
- **审阅 `reports/mutation/mutation.html`（`00:38–01:32`）**：
  - 人类无需读原始 JSON，直接浏览器打开 `reports/mutation/mutation.html`（基于 `MutationTestElements` Web Component）。
  - 仅第 71 行这一条 `if` 语句旁边就排着 **9 个绿点**（覆盖 `&&`→`||`、条件布尔反转、`startsWith`→`endsWith`、空串字面量替换等），悬停每个点即可看到具体是哪个测试击杀了它（例如 `StringLiteral Killed (71:26)` 被 `renderComment links downgrades a javascript: link to plain text` 击杀）。

### 2. 全文件突袭：`50%` 变异分撕开既有测试套件的“皇帝新衣”（`01:33–02:55`）
为了展示变异测试对**存量 AI 生成/维护代码**的真实杀伤力，Matt 追问：`Now run the mutation test on that entire file to see what we catch.`（直接向 `npm run test:mutation` 传入完整文件 `app/lib/comment-markdown.server.ts`）。

#### 第一震：70 个变异体只杀了一半（`01:45–02:14`）
耗时 `1m 5s` 后，报告呈现出一幅触目惊心的画面：
- **Mutation Score**：`Of total: 50.00%`（`Of covered: 53.03%`）
- **明细分账**：Killed `35` / **Survived `31`** / **No coverage `4`** / Total `70`
- `SAFE_LINK_PROTOCOLS` 与 `COMMENT_LANGS` 每一行都挂着刺眼的红点。

Claude Code 结合报告自动做出高水准分诊，将 35 个未击杀项清晰拆为 **Real gaps（真盲区）** 与 **Probably safe to accept（可接受等价项）**：

| 发现类别 | 暴露出的惊人真相 | 背后反映的测试通病 |
| :--- | :--- | :--- |
| **1. Link-title 测试形同虚设** | 测试输入 `[x](https://example.test "a" onmouseover="alert(1)")` 因未闭合引号根本不是合法 Markdown 链接，直接输出纯文本 + 自动链接，第 106 行 `title="..."` 渲染逻辑从未被测到 | 测试看似在防 XSS，却连正例（如 `[x](https://example.test 'a"b')` → `title="a&quot;b"`）都没验证 |
| **2. 语法高亮从未真正验证** | 把整个 `COMMENT_LANGS` 删成空数组，Shiki 测试依然全绿——因为它只断言了 `"shiki"` 和 `"const"`，纯文本回退里照样有这两个词！ | **弱断言（Weak Assertion）**：只测了文本存在，没测着色 `<span style="color:#` |
| **🎁 附带真实源码 Bug** | 分析 `COMMENT_LANGS` 时顺手发现：数组只含 `"typescript"`/`"javascript"`/`"bash"`/`"yaml"`，**漏了短别名 `ts`/`js`/`sh`/`yml`**，导致用户在评论写 ` ```ts ` 根本没高亮 | 变异测试逼着 Agent 逐行精读边界条件，附带挖出功能缺陷 |
| **3. 协议白名单“挂羊头卖狗肉”** | 测试用例命名为 `"keeps http and https links"`，里面却**只测了 `https:`**，删掉 `"http:"` 和 `"mailto:"` 毫无反应 | **测试名撒谎**：AI 写测试极易在 `it(...)` 标题里写全覆盖，体内却只测一条路径 |
| **4. 兜底分支与转义漏测** | Shiki 抛异常时的 `<pre><code>` 转义降级从未被测；原始 HTML 对 `&`、`'` 的转义以及链接首尾空格 `trim()` 覆盖不足 | 异常路径与防御逻辑长期处于 `NoCoverage` |

#### 第二震：定向修复跳升至 `90%`，并优雅放过 7 个无害变异体（`02:14–02:55`）
Matt 输入 `Do your best to fix the gaps in the tests.`，Agent 耗时 `1m 55s` 仅修改 `app/lib/comment-markdown.test.ts`（严守边界，**不趁机乱改源码**），新增 **17 个测试**（全仓测试 `644 → 661` 全部通过）：
- **变异分跃升**：**`50%` → `90%`**（`63` killed、`6` survived、`1` NoCoverage）；
- **核心补强技巧**：
  - 定义 `freshRenderComment()`（`vi.resetModules()` + 动态 `import("./comment-markdown.server")`）绕过模块级 `highlighter` 单例缓存，确保每门语言的高亮路径独立受测，并正则断言 `HIGHLIGHTED_TOKEN = /<span style="color:#/;`；
  - 测未知/缺失语言（确认仍是 Shiki `<pre` 块但无着色 Token）；
  - Mock Shiki 抛错，精确断言降级输出为转义后的 `<pre><code>`（Matt 特别强调 `02:32–02:41`：此前整个降级路径完全没测，一旦线上 Shiki 异常就会直接裸奔）；
  - 拆出 `http:`、`https:`、`mailto:` 独立测试、`[lesson](< /courses>)` 空格修剪测试、以及 `&`/`"`/`'` 转义测试。
- **克制的边界意识**：最后 Agent 主动汇报余下 7 个无害变异体，声明“仓库没有代码内标记接受变异体的惯例”，并且**没有擅自修改 `COMMENT_LANGS`**，而是反问用户是否希望顺便加上 `ts`/`js`/`sh`/`yml` 短别名。

### 3. 工程落位与阈值哲学：信息反馈而非死磕 `100%`（`02:55–04:01`）
这一分钟是全片最具架构师经验含金量的总结：
1. **为什么不要把 `100%` 变异分设为硬门禁？**
   - 正如上面剩下的 7 个变异体所示，任何真实项目都存在**等价变异体（Equivalent Mutants）**（例如 `catch { return null }` 改成 `catch {}` 返回 `undefined`，调用方都按 falsy 处理；或库本身内置了 `"text"`/`"plaintext"`）。
   - 如果把 `100%` 设为硬性失败门禁，要么强迫人写一堆毫无价值的“为了杀变异体而测实现细节”的垃圾测试，要么逼人往代码里塞满 Stryker ignore 注释。
   - **Matt 的实用主义路线**：把变异测试当作给 Agent 的 **Informational Input（信息反馈回路）**——让 Agent 看到存活列表、自己判断哪些是真漏洞并补强测试；如果要设自动化下限，**`85%` 或 `90%`** 是更务实的甜点（当然团队也可按需在 CI 里收严到 `100%`）。
2. **应该放在工作流的哪里？**
   - **不要放进 `pre-commit` Hook**：单文件全量就要跑 `1m 5s`，放进 `pre-commit` 会让本地提交慢到令人抓狂；
   - **放进 `AGENTS.md` 的 `## Verification checks` 末位**：排在快速的 `typecheck`、`lint:boundaries`、`test` 之后，作为 Agent 向人类汇报 `app/` 改动完工前的最后一道高信号自检。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 本课 3 条极简高杠杆 Prompts

```text
# Prompt 1（Diff 级变异自检，00:00）
Run the test mutation script and fix any surviving mutants.

# Prompt 2（针对存量关键文件全量摸底，01:28）
Now run the mutation test on that entire file to see what we catch.

# Prompt 3（只补测试盲区，放过等价变异体，02:14）
Do your best to fix the gaps in the tests.
```

### 2. 首轮一击必杀的测试 Diff（`app/lib/comment-markdown.test.ts`）

```diff
   it("allows relative links", async () => {
     const html = await renderComment("[lesson](/courses/x/lessons/1)");
-    expect(html).toContain("lesson");
+    expect(html).toContain('href="/courses/x/lessons/1"');
   });
```

### 3. 全文件修复后保留的 7 个无害等价变异体对照表（`03:02` 帧还原）

| 存活变异体（Mutant） | 为什么无害（无需为了杀它写丑测试） |
| :--- | :--- |
| `catch { return null }` → `catch {}` | 异常分支改为返回 `undefined`，调用方对 `null` 和 `undefined` 处理完全一致 |
| 回退语言 `"text"` → `""` | Shiki 将空字符串 `""` 同样按纯文本渲染，最终 HTML 输出完全一致 |
| 从 `COMMENT_LANGS` 中移除 `"text"` / `"plaintext"`（2 处） | Shiki 运行时默认内置了这两个纯文本语言 |
| 图片逻辑中的 `text ?? ""`（`NoCoverage`） | Marked 的类型定义保证了 `text` 必为 `string`，该空值合并仅作防御性兜底 |
| *(注：表中含 `COMMENT_LANGS` 两处及其他共 7 项：6 `Survived` + 1 `NoCoverage`)* | 强行击杀这些变异体只能靠耦合内部实现或改写无关代码，ROI 为负 |

### 4. `AGENTS.md` 中的最终落地配置（`03:46` 帧还原）

```markdown
## Verification checks

Do these checks in this order before you report a change to `app/` as complete:

1. `npm run typecheck`
2. `npm run lint:boundaries`
3. `npm run test`
4. `npm run test:mutation`

Or run the first three with `npm run check`.
```

### 5. 与 `mattpocock/skills` 最新官方源码对照

- **为何把 `Verification checks` 放进 `AGENTS.md` 而不违反 `/retro` 的瘦身原则？**
  - 官方 `skills/engineering/retro/SKILL.md` 反复强调 `AGENTS.md` 应当极其精简，不要堆放代码风格规则（那些归 `CODING_STANDARDS.md` 供 `/code-review` 读取）。
  - 但本课 `AGENTS.md` 里的 `## Verification checks` 仅有 **8 行命令清单**，且明确了快→慢的梯度顺序（先跑完 1–3，最后跑耗时的 `test:mutation`），属于“告诉实现 Agent 完工前必须拉响哪些确定性防线”的最高杠杆指令，与 `/retro` 提倡的“机械检查优先、精简导航”完全一致。
- **与官方 `skills/engineering/tdd/SKILL.md` 的现实校验**：
  - `tdd/SKILL.md` 要求测试断言必须源自独立真相（不能同义反复）且覆盖真实行为，但 `067` 的全文件突袭证明：即使经过完整开发流程且拥有 **644 个绿灯测试**，像 `toContain("lesson")`、写错语法的 `title` 测试、“名字写 `http and https` 实则只测 `https`”这类 AI 偷懒漏洞仍会悄悄积累。将 Diff-Scoped `test:mutation` 挂在验证链末尾，正好在代码提交前把这类“虚假安全感”拦在门内。
- **上下文经济性典范**：整场两次 Stryker 扫描 + 深度归因 + 17 个新测试仅消耗 **`46.5k`（5.0%）** 上下文，再次验证了 `retro/SKILL.md` 倡导的“把工具用法写进按需触发的本地 Skill + 用 CLI 过滤输出（`jq` / `grep`）”在保护 Smart Zone 上的威力。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Mutation Score（变异分数）** | 被测试套件击杀（或超时/报错检出）的变异体占总变异体的百分比；课程示例经补强从 Diff 级 `55.56% → 100%`、全文件 `50% → 90%`。 | `Test Coverage`（行/分支覆盖率） |
| **Equivalent / Harmless Mutant（等价 / 无害变异体）** | 语法发生改变但对外部可观测行为完全等价、或仅影响内部缓存/冗余防御的存活变异体（如 `catch { return null }` → `catch {}`），不应为了盲目凑 `100%` 而强行编写脆弱测试去击杀。 | `Test Gap`（真正漏测的行为缺陷） |
| **Weak Assertion / False-Green Test（弱断言 / 假绿测试）** | 看似执行了目标代码且全绿，但断言粒度过粗（如仅 `toContain("lesson")` 而非校验 `href`），导致核心逻辑被删改后依然通过的失效测试。 | `Flaky Test`（不稳定测试） |
| **Informational Check vs Hard Gate（信息型反馈检查 vs 硬门禁）** | 将变异测试作为向 Agent 提供高密度盲区清单的“信息输入”（或设 `85%–90%` 务实底线），而非一刀切卡死 `100%` 的工程治理策略。 | 教条式 `100%` 全仓阻断门禁 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **“644 个测试全绿”不代表你的核心模块安全**：对 `comment-markdown.server.ts` 随便一扫就跌到 `50%`，说明人类和 AI 写测试时天然偏爱好写、宽松的断言，还会出现测试名与测试体货不对板的隐蔽腐化。
2. **变异测试不仅查测试漏洞，还能反向挖出真实源码 Bug**：当 Agent 逐一排查为何 `COMMENT_LANGS` 的变异体全活下来时，顺藤摸瓜就抓出了 ` ```ts ` / `js` / `sh` / `yml` 短别名缺失的真实功能 Bug。
3. **快检查在前，慢检查在后；放 `AGENTS.md`，别放 `pre-commit`**：按 `typecheck` → `lint` → `test` → `test:mutation`（Diff-scoped）梯度编排，让 Agent 在收尾自检时吃下高信号反馈，同时不破坏人类本地 commit 的流畅度。
4. **追求 `85%–90%` 的高信噪比，放过等价变异体**：让 Agent 先把存活变异体分成 **Real gaps** 与 **Probably safe to accept** 两栏再动手，既守住测试质量，又杜绝为了冲 `100%` 制造过度耦合的脆弱单测。

### 可直接复用的操作清单
- [ ] 在你的 `AGENTS.md`（或 `CLAUDE.md`）中添加快到慢的 `## Verification checks` 阶梯，把 Diff 级变异测试挂在最后一步，而不要塞进 `pre-commit`。
- [ ] 定期挑选仓库里最关键的 2–3 个存量核心模块（鉴权、计费、安全过滤、数据解析），用下面这套“先分诊、后补测、不动源码”的 Prompt 做一次存量测试体检：
  ```text
  Run the mutation test on `<target-file>` and inspect the surviving mutants from the JSON report.
  Group all Survived / NoCoverage mutants into:
  1. Real test gaps (and note any actual source bugs discovered, without editing source yet)
  2. Equivalent / harmless mutants safe to accept
  Wait for my confirmation, then fix only the real test gaps in the test file.
  ```
- [ ] 审查 Agent 补写的测试时，重点核查是否误改了业务源码，以及是否为了杀变异体去 Mock 内部私有函数（必须守住 `/tdd` 公共接缝底线）。

---

## 🔍 批判性思考 & 时效性提醒

- **警惕 Agent 在“修存活变异体”时走捷径**：
  - 本课 Claude Code 表现极为克制（只改测试文件，遇到 `ts`/`js` 短别名 Bug 主动停下来询问，也没乱加 Stryker ignore 注释）。但在实际生产中，若不加约束地要求“把变异分刷到 100%”，某些模型会走两条歪路：① 偷偷删除业务代码里的防御性分支（如 `text ?? ""`）以减少分母；② 往源码里塞满 `// Stryker disable next-line all`。**实战对策**：Prompt 里明确要求“只改测试文件，遇到疑似源码 Bug 或等价变异体先列清单汇报”。
- **对 `vi.resetModules()` 等隔离手段的测试速度权衡**：
  - 本课为测全 `COMMENT_LANGS` 每一项并绕过模块级缓存，Agent 引入了 `freshRenderComment()`（`vi.resetModules()` + 动态 import），并给十余种语言各写了一条测试。这种写法击杀率极高，但会拖慢该单测文件的冷启动耗时——若后续该文件测试变慢，可考虑把 `COMMENT_LANGS` 做成纯参数化高亮测试或暴露仅限测试/构造器注入的 Highlighter 实例，而非每次都重置模块图。
- **跨语言与工具链现状**：
  - JS/TS 生态的 **StrykerJS** 已原生支持增量模式（`--incremental`）与指定文件/行区间（`--mutate path/to/file.ts:65-81`），非常适合写成自动读取 `git diff` 的薄封装脚本；在 CI 中可对 PR Diff 自动跑变异测试并以 PR 评论输出存活清单（Informational 模式），兼顾团队可见性与研发速度。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/tdd/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md)
- [mattpocock/skills — `skills/engineering/retro/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md)
- 上一课：[066 - Mutation Testing（变异测试实战）](./066-mutation-testing-变异测试实战.md)
- 下一课：[068 - Data Sources（为 Agent 接入数据源）](./068-data-sources-为Agent接入数据源.md)
