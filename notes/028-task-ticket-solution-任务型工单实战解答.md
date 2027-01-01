# 028 - Task Ticket Solution（任务型工单实战解答：Wizard 实战与 4,095 字符截断排障）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `028 Task Ticket Solution.mp4` |
| **视频时长** | `05:11` |
| **观看推荐** | `🔴 必看视频` |
| **关联 Skills / 命令** | `/wayfinder`, `wizard`（model-invoked）, `scripts/knock-setup-wizard.sh`, `gh` |
| **前置 / 关联课次** | 上一课：[027 Task Ticket](./027-task-ticket-任务型工单与Wizard技能.md) ｜ 下一课：`029 Prototype Ticket` |
| **一句话结论（TL;DR）** | 一场 5 分钟全程无尿点的 `wayfinder:task` + `wizard` 现场实战：Claude Code 自主触发 `wizard` 并主动抓 Knock 官方文档防编造路径、生成 5 步本地 Bash 向导实现“密钥零进上下文”安全落盘；随后在不读 `.env` 明文的前提下实测验证，一枪抓出 **Linux PTY 规范模式 4,095 字符静默截断 Base64 RSA 私钥**的经典底层暗坑，完成手动绕过与真签 Token 联调后闭环清理。 |

---

## 🎬 观看建议与评语

> **结论**：`🔴 必看视频`

**面向高频 Coding Agent 工程师的评语**：
- 仅 `05:11`，却是**极其罕见的“高密度 + 真实翻车 + 优雅收口”Live Demo**，强烈建议完整观看：
  1. **眼见为实的 Wizard 交互体感（`01:08–03:32`）**：光看 `wizard/SKILL.md` 很容易觉得“不就是写个 Bash 脚本嘛”，但亲眼看左边独立终端清屏跳步、右边浏览器自动精准弹 Knock 控制台、盲输入落盘 `.env`，你会瞬间明白为什么 Matt 说这比往聊天框倒操作清单爽一个量级——而且**密钥全程完全不经过 LLM 上下文**。
  2. **极其真实的底层排障高光（`03:46–04:47`）**：向导跑完明明打印了 `✓ Setup complete`，结果让 Agent 做本地验证时直接揪出一个**纯靠肉眼绝不可能发现的隐蔽 Bug**——Linux/PTY 规范终端单行粘贴上限为 **4,095 字符**，把超长的 Base64 RSA 私钥尾巴给静默截断了！更妙的是看 Matt 如何在“重跑整个向导”和“让 Agent 给手动捷径”之间做务实取舍。
  3. **极佳的工程诚实度示范**：Agent 抓 Knock 文档遇到 `404` 自动换页、对文档确实没写的界面按钮位置坦诚声明“这是我的猜测”、验证 API Key 时特意加一个假 Key 返回 `401` 做负对照——处处都是可直接抄作业的 Agent 工作流细节。

### 定向跳看指南

| 时间戳 | 片段内容 | 为什么值得看 |
| :--- | :--- | :--- |
| `00:00–01:21` | `/wayfinder` 自动触发 `wizard` + 现抓 Knock 官方文档 + 坦诚标注不确定步骤 | 看 Model-Invoked Skill 如何结合实时 Web Fetch 防 UI 路径幻觉 |
| `01:08–03:32` | **必看体验**：左右分屏实跑 5 阶段 `scripts/knock-setup-wizard.sh` 配置 Knock | 直观建立交互式向导与密钥本地隔离的真实体感 |
| `03:46–04:47` | **全场最高能**：不漏明文验证 `.env` → 抓出 **4,095 字符 PTY 截断** → 手动粘贴绕过 + 真签 RS256 Token 调通 Knock | 教科书级的「端到端真验证」救场实录，看一次就能避开未来无数长密钥静默截断坑 |
| `04:47–05:11` | 回写 `#17`（仅记变量名与 URL）、更新 `#12`、删除一次性脚本与总结 | 可略过，结论已完整收录 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 90 秒读完这一节，即可拿走这 5 分钟实战课的全部硬核细节。

- **背景与要解决的问题**：接上一课 `027`，在 Claude Code 执行 `/wayfinder .../issues/17`（`wayfinder:task`），注册 Knock 免费开发账号、配置 4 个本地 `.env` 凭证并打开 Enhanced Security Mode，以解除 `#19` 和 `#21` 的阻塞。
- **核心观点与判断法则**：
  1. **Model-Invoked Skill 存在漏触发风险**：像 `wizard` 这类不靠用户手敲斜杠命令触发的技能，能否精准唤起高度依赖 `SKILL.md` 中 `description` 的细致程度与引导词（leading words）是否贴合当前上下文。
  2. **先查文档、查不到就坦白，绝不编造点击路径**：Claude 自主拉起 `wizard` 后，先抓 Knock 文档核对菜单路径（`/in-app-ui/implementation-guide` 返回 `404`，转抓 `/developer-tools/api-keys` 返回 `200 OK`），对文档未写的“新建 Feed Channel”与“Enhanced Security Mode 开关位置”主动向人类标明“是合理猜测”，耗时 `2m 5s`（`44.2k` tokens / `4.0%` 上下文）生成 `scripts/knock-setup-wizard.sh`。
  3. **本地向导 = 天然的密钥物理隔离**：向导在独立 Bash 终端运行、不连接任何 LLM，粘贴的 API Secret 与 RSA 私钥直接写入 `.gitignore`d 的 `.env`，**从未离开本机、从未发往 Anthropic**。
  4. **“脚本打印成功” ≠ “配置真的能用”——必须做零泄露的端到端实测**：跑完向导后让 Agent 校验本地配置，Agent **不把密钥明文读入上下文**，用真调 `GET /v1/users`（返回 `200`，配假 Key 返回 `401` 做负对照）验通 `KNOCK_SECRET_API_KEY`，却一枪抓出 **`KNOCK_SIGNING_KEY` 载入 RSA 失败**。
  5. **经典底层暗坑——PTY 规范模式 4,095 字符截断**：解码发现私钥只有 `BEGIN PRIVATE KEY` 却没有 `END`，长度卡死在 **`4,095` 字符**——Linux/PTY 单行粘贴受规范缓冲区限制（`4,095` 字符 + 换行），把超长 Base64 私钥静默截断。Agent 虽自动修了脚本，但 Matt 不愿重跑 5 步，改让 Agent 给手动捷径（直接用编辑器贴进 `.env` 或 WSL PowerShell 剪贴板直写），最终复验通过并跑通**真实 RS256 签名 Token 调用 Knock**。
- **关键实战回放**：`/wayfinder #17` → `gh` 读 `#12`/`#16`/`#17` 后自主触发 `wizard` 并现查 Knock 文档生成 5 阶段脚本 → 独立终端 + 浏览器左右分屏跑完 5 阶段落盘 4 个变量 → 回 Claude Code 要求校验 → 验出 `KNOCK_SECRET_API_KEY` 通过（`200/401`）、但 `KNOCK_SIGNING_KEY` 遭 4,095 字符截断 → 要手动捷径直接贴进 `.env` → 复验通过真签 Token 调用 → 回写 `#17` 变量名与 URL（绝不写密钥值）、关闭 `#17`、更新 `#12` 解锁 `#19/#21`、删除一次性向导脚本。
- **最容易漏掉的隐形细节**：实查最新官方 `mattpocock/skills/skills/engineering/wizard/template.sh` 发现，上游 `ask_secret()` **目前仍在使用 `read -rs input`**——这意味着你照搬最新官方 `wizard` 采集 4096-bit RSA 私钥或超长 Base64 JSON 时，依然可能踩中这个 4,095 字符截断坑，**“跑完向导后立刻做端到端真加载校验”** 绝不能省！

---

## 🧠 核心脉络与深度拆解

### 1. Model-Invoked 触发与“拒绝幻觉”的文档核查（`00:00–01:21`）

- **起手与风险提示**：提交 `/wayfinder https://github.com/ai-hero-dev/cohort-005-project/issues/17` 后，Matt 顺口点出所有 model-invoked skill 的真实软肋——如果 `description` 没写清场景触发词，Agent 很可能直接往聊天框吐文字清单而跳过 `wizard`。
- **完整读取上下文**：Agent 先调用 `gh` 拉取 `#12` 地图、`#16` 选型评论（确认目标是 Knock）与 `#17` 依赖边，随即自主识别出这是典型的人工控制台配密钥任务，宣布唤起 `wizard` Skill。
- **主动溯源防编造（Grounded UI Paths）**：
  - Agent 明确汇报意图：*"Checking Knock's docs for the exact dashboard paths so the wizard doesn't make up steps."*
  - 先抓 `docs.knock.app/in-app-ui/implementation-guide` 遇到 `404`，随即改抓 `docs.knock.app/developer-tools/api-keys`（`200 OK`, `2.9KB`）；
  - 复制 `~/.claude/skills/wizard/template.sh` 产出 5 阶段脚本 `scripts/knock-setup-wizard.sh`（全程 `2m 5s`，仅消耗 `44.2k` tokens / `4.0%` 上下文）；
  - **高诚实度收口**：主动提示“文档只说了去哪找 Channel ID、没写怎么建 Channel，所以 Step 2 菜单名是我的最佳猜测，若界面不符告诉我我来改”，同时保持 `#17` 已认领但未关闭，静待人类跑完。

### 2. 左右分屏实跑 5 阶段 Wizard 与安全红利（`01:08–03:32`）

Matt 严格遵守上一课定下的规矩——**不敲 `!` 模式**，而是把屏幕分成「左：独立 Bash 终端 / 右：浏览器」，依次走完 5 个清晰单屏阶段：

| 阶段 | 任务目标 | 交互亮点与关键细节 |
| :---: | :--- | :--- |
| **1/5** | 创建 Knock 账号与开发环境 | 通过 WSL 自动弹出 `dashboard.knock.app`；指导选用免费 Developer 计划（10K/月、免绑卡）、建组织 `cadence-course-platform`、切至 `Development` 环境，并粘贴地址栏 URL 留档 |
| **2/5** | 获取 In-app Feed Channel ID | 引导进 `Settings → Channels and sources`；Knock 已默认建好 `In-app`（`in-app`, `2/2` 环境）频道，直接复制 UUID 粘贴 |
| **3/5** | 复制 Public / Secret API Keys | `Platform → API keys`；复制 `pk_test_...` 与 `sk_test_...`（盲输入 + 前缀校验） |
| **4/5** | 生成 RS256 Application Signing Key | 提示私钥**仅显示一次**，且必须复制**单行 Base64 编码版本**而非 `Advanced` 下的多行 PEM；盲输入采集 |
| **5/5** | 开启 Enhanced Security Mode | 坦诚写明“文档没提开关位置，先在 API keys 或环境设置页找找”；Matt 在 API keys 页顺利找到并打开，按 `y` 确认 |

- **安全机制的价值（`02:03`）**：Matt 专门强调，整个向导是纯本地脚本，**完全没有连向任何 AI 模型**——你输入的 Secret Key 和签名私钥直接进入本地 `.gitignore`d 的 `.env` 文件，实现了彻底的“凭证不入 LLM 上下文”。

### 3. 零泄露端到端验证 + 4,095 字符 PTY 截断排障（`03:46–04:47`）

这一分钟是全课含金量最高的技术转折点：

1. **零泄露验活（`03:46–04:12`）**：
   - Matt 回到 Claude Code 只说了一句：*"Okay, successfully run the wizard. Can you just verify that everything looks good locally?"*
   - Agent 没有 `cat .env` 把密钥打进对话上下文（Matt 也务实补充：*“模型一般知道不该把明文密钥读进上下文，虽然偶尔也会失手，这次做对了”*），而是跑本地校验脚本直接实测：
     - **`KNOCK_SECRET_API_KEY` → ✅**：前缀为 `sk_test_`；真实调用 `GET /v1/users` 返回 `200`，且用故意编造的假 Key 测出 `401`（**负对照测试**，彻底排除接口没鉴权或走 Mock 的假阳性）。
     - **`KNOCK_SIGNING_KEY` → ❌**：无法作为合法 RSA 私钥载入！
2. **一针见血定位 4,095 字符截断根因（`04:12–04:21`）**：
   - Agent 检查长度与解码结果后立刻锁定真相：解码后的 PEM 只有 `BEGIN PRIVATE KEY` 却缺了 `END` 尾巴，字符串长度刚好被卡在 **`4,095` 字符**！
   - **底层机理**：Linux / PTY 终端默认运行在规范模式（Canonical Mode，`MAX_CANON = 4096`，含末尾 `\n`），单行键入或粘贴的字符数硬顶就是 **4,095 字节**；Base64 编码的完整 RSA 私钥轻松超过此上限，导致 `read -rs` 静默丢弃后半截内容却不报任何错。
3. **务实打断重跑，索要手动捷径（`04:21–04:47`）**：
   - Agent 立刻给 `scripts/knock-setup-wizard.sh` 打上补丁（支持长粘贴 + 若长度不是 4 的倍数就报警），并建议重新生成 Signing Key 再重跑向导。
   - **Matt 的工程务实度**：已经跑完 5 步且 `.env` 就在手边，何必再点一轮向导？他直接反问 *"Could you just tell me how to do that step manually?"*。Agent 给出两条绕过 PTY 4KB 缓冲的捷径（用 VS Code 直接编辑 `.env` 粘贴，或用 WSL `powershell.exe Get-Clipboard` 直写文件）。
   - Matt 复制粘贴完让 Agent 复验，Agent 不仅载入 RSA 私钥成功，还**用它实际签发了一个 RS256 Token 调通 Knock API**，彻底收口！

### 4. 闭环记录与阅后即焚（`04:47–05:11`）

校验全绿后，Agent 一气呵成完成收尾：
- 在 GitHub Issue `#17` 评论中记录 **4 个 `.env` 变量名与 Knock 控制台 URL（严禁出现任何密钥值）** 并关闭 `#17`；
- 更新父地图 `#12` 的 `Decisions so far`，正式解除 `#19` 和 `#21` 的阻塞；
- 自动删除一次性脚本 `scripts/knock-setup-wizard.sh`（契合“默认阅后即焚”原则）。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 1. 课中三段关键交互 Prompt 与 WSL 绕过 PTY 限制命令

**① 跑完向导后要求本地验证（`03:46`）：**
```text
Okay, successfully run the wizard. Can you just verify that everything looks good locally?
```

**② 拒绝重跑全部 5 步，索要单步手动捷径（`04:21`）：**
```text
Could you just tell me how to do that step manually?
```

**③ Agent 给出的 WSL 绕过 4,095 字符 PTY 限制剪贴板直写命令（`04:28`）：**
```bash
k=$(powershell.exe -NoProfile -Command Get-Clipboard | tr -d '\r\n'); \
  grep -v '^KNOCK_SIGNING_KEY=' .env > .env.tmp; \
  printf 'KNOCK_SIGNING_KEY=%s\n' "$k" >> .env.tmp; \
  mv .env.tmp .env
```
*(说明：直接通过剪贴板管道写变量，完全绕开终端 PTY 规范输入行缓冲；macOS 可换 `pbpaste`，Linux Wayland/X11 可换 `wl-paste` / `xclip -o -selection clipboard`。)*

**④ 最终落盘 `.env` 的 4 个变量（不含明文值）：**
```dotenv
KNOCK_FEED_CHANNEL_ID=...
KNOCK_PUBLIC_API_KEY=pk_test_...
KNOCK_SECRET_API_KEY=sk_test_...
KNOCK_SIGNING_KEY=LS0t...   # 单行 Base64 编码的 RS256 私钥
```

### 2. 与 `mattpocock/skills` 最新官方源码对照（重要实测发现！）

对照 `github.com/mattpocock/skills` 仓库最新源码 `skills/engineering/wizard/template.sh`（第 129–147 行）：

```bash
# ask_secret KEY "Prompt" is like ask, but input is hidden.
ask_secret() {
  local key="$1" prompt="$2" current input rc=0 existing_rc=0
  current=$(_existing "$key") || existing_rc=$?
  while :; do
    if [[ -n "$current" ]]; then
      printf '  %s%s%s %s[Enter keeps current]%s ' "$BOLD" "$prompt" "$RESET" "$DIM" "$RESET"
    else
      printf '  %s%s%s ' "$BOLD" "$prompt" "$RESET"
    fi
    input=""
    read -rs input || rc=1
    printf '\n'
    ...
```

- **重磅发现——上游模板至今仍存在 4,095 字符截断隐患**：
  最新 `template.sh` 的 `ask_secret()` 依然使用原生 `read -rs input`（Linux 规范输入模式），**尚未合并本课中 Claude 临时写的长粘贴修复或 Base64 长度校验**！因此，凡是在自己项目里使用官方 `wizard` 采集超过 4KB 的密钥（4096-bit RSA 私钥、GCP Service Account JSON 的 Base64 串、多段证书链），都**极易重现本课的静默截断 Bug**。
- **与官方规范高度一致的其他机制**：
  - `docs/engineering/wizard.md` 强调：*“The agent writes a script; it doesn't run it... So the first run is yours, and that run is the test.”*——正是本课中“Agent 生成 → 人类首跑 → 回到 Agent 做真实 API 验活”的闭环逻辑；
  - GitHub Issue 仅记录变量名与控制台 URL、不记密钥值，且一次性向导用完即删，100% 对齐 `wayfinder/SKILL.md` 与 `wizard/SKILL.md`。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **PTY Canonical Line Limit（4,095 字符行缓冲限制）** | Linux / POSIX 伪终端在规范模式（Canonical Mode，`MAX_CANON = 4096`）下单行输入最多接受 4,095 字节 + 1 字节换行符，超长粘贴会被 `read -rs` 静默截断。 | `Bash Variable Limit`（并非 Bash 变量上限） |
| **Secret-Free Verification（零泄露配置验活）** | Agent 不读取/不打印 `.env` 密钥明文进上下文，而是通过脚本在本地读取环境变量、解析格式并真实请求外部 API，仅向上下文回传 `OK / FAIL` 与状态码。 | `Echo Check` |
| **Negative Control Test（负对照测试）** | 验证真实凭据返回 `200` 的同时，故意用伪造凭据请求同一接口并确认返回 `401`，确保鉴权确实生效而非命中开放端点或假阳性 Mock。 | `Smoke Test`（范围更宽） |
| **Enhanced Security Mode（Knock 增强安全模式）** | Knock 的服务端安全开关：启用后前端访问 Notification Feed 必须携带由服务端用 RS256 私钥签发的用户 Token，防止越权偷看他人通知。 | `API Key Auth` |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **配置向导跑完只是“写入完成”，绝不等于“联调就绪”**：永远把**「零明文泄露 + 真解析私钥 + 真发请求 + 假 Key 负对照」**当成所有 `wayfinder:task` 配密钥工单的强制完成标准（Definition of Done）。
2. **凡是超过 4KB 的密钥/证书，永远不要盲信终端单行粘贴**：Base64 编码后的长 RSA 私钥在 Linux/WSL 终端用 `read -rs` 粘贴会被静默腰斩；改用剪贴板管道、文件读取或编辑器直贴更稳妥。
3. **敢于把 Agent 从“完美流程”拉回“最短路径”**：Agent 修完脚本后本能地让你“删掉重跑整个 5 阶段向导”，而工程师一句 *"tell me how to do that step manually"* 10 秒就解决了问题——工具服务于人，别被流程牵着走。
4. **`wizard` 的甜点区在“多服务 / 复杂凭据 / 含后台开关”**：如 Matt 结尾所说，单一简单 Key 没必要大动干戈，但一次配 3–5 个外部服务、或涉及单行 Base64 vs PEM 格式和隐蔽安全开关时，它的省心程度极高。

### 可直接复用的“零泄露 `.env` 端到端校验”Prompt 模板

```text
我已经在本地运行完配置向导并把凭据写入了 `.env`。请你帮我做一次零泄露的端到端本地验证：
1. 绝对不要把 `.env` 的原始密钥值读取或打印到对话上下文中；
2. 写一段临时本地脚本加载 `.env`，逐项检查：
   - 所有必需变量均非空且前缀/格式合法（如果是 Base64/RSA 私钥，实际解析并检查是否存在 4,095 字符终端截断，同时校验头尾完整）；
   - 用真实凭据调一次外部服务只读 API 验证返回 200，并用一个伪造凭据做负对照确认返回 401；
   - 如果涉及签名 Token（如 RS256），实际签发一个测试 Token 并调通对应鉴权接口。
3. 只向我汇报每一项的通过/失败状态、HTTP 状态码与错误原因；全部通过后删除临时校验脚本。
```

---

## 🔍 批判性思考 & 时效性提醒

- **关于“不让密钥进 LLM 上下文”的硬防线建议**：
  Matt 在 `03:57` 非常诚实地补了一句——*"agents know not to read them into context, though they don't always get it right"*。仅靠模型自觉不 `cat .env` 在开发测试环境或许够用，但一旦涉及**生产或高权限密钥**，绝不能只依赖提示词纪律，而必须在 Harness 层加上硬拦截（例如在 Claude Code 的 `.claude/settings.json` 中通过 `permissions.deny` 显式禁止 `Read(.env*)`，且校验脚本强制剥离 stdout 中的任何环境变量值）。
- **如何从根源修补官方 `template.sh` 的 4,095 字符缺陷？**
  如果你打算把 `wizard` 长期沉淀进团队仓库并采集长私钥/证书，建议给 `template.sh` 扩展一个 `ask_long_secret` 辅助函数，有三种成熟修法：
  1. **剪贴板直读**（最丝滑）：提示用户复制后按回车，脚本自动调用 `pbpaste`（macOS）/ `wl-paste` / `xclip` / `powershell.exe Get-Clipboard`（WSL）读入变量；
  2. **非规范模式读入**（纯 POSIX）：临时 `stty -echo -icanon` 逐字节读取直到换行，彻底绕过内核 `N_TTY_BUF_SIZE = 4096` 行缓冲；
  3. **临时文件 / `$EDITOR` 粘贴**：打开 `mktemp`（`0600` 权限）让用户粘贴保存后读入并 `rm -f` 销毁。
- **单向度思考：为什么不让 Agent 直接用 MCP / CLI 自己去配 Knock？**
  很多第三方 SaaS 确实有管理 API 或 CLI（比如 Knock 也有 Management API / CLI），但**首次注册账号、选择免费套餐、生成初始 Management Token 与开启组织级 Enhanced Security Mode** 依然存在“鸡生蛋”的人工冷启动壁垒。`wizard` 瞄准的正是这一层**自动化到达不了的最后一公里**——自动化接管之前，用程序化向导把人类动作的出错率压到最低。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wizard/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/SKILL.md)
- [mattpocock/skills — `skills/engineering/wizard/template.sh`（可核对第 139 行 `read -rs input`）](https://github.com/mattpocock/skills/blob/main/skills/engineering/wizard/template.sh)
- [mattpocock/skills — `docs/engineering/wizard.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wizard.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[027 - Task Ticket（任务型工单与 Wizard 技能）](./027-task-ticket-任务型工单与Wizard技能.md)
- 下一课：`029 Prototype Ticket`（原型型工单）
