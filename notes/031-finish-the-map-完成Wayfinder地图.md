# 031 - Finish The Map（完成 Wayfinder 地图：清点剩余 3 票与收官迷雾规则）

| 元信息 | 内容 |
| :--- | :--- |
| **所属系列** | Matt Pocock — *Software Factories for Real Engineers* |
| **原视频文件** | `031 Finish The Map.mp4` |
| **视频时长** | `00:55` |
| **观看推荐** | `🟢 看笔记即可` |
| **关联 Skills / 命令** | `/wayfinder`, `npm run reset` |
| **前置 / 关联课次** | 上一课：[030 Prototype Ticket Solution](./030-prototype-ticket-solution-原型工单实战解答.md) ｜ 下一课：[032 Finish The Map Solution](./032-finish-the-map-solution-完成Wayfinder地图实战解答.md) |
| **一句话结论（TL;DR）** | 55 秒的收官练习布置短片：展示地图 `#12` 已推进至 `6 / 9`，点名剩余 3 张子票（`#18` 渠道、`#19` Feed UI 原型、`#20` 偏好［被 `#18` 阻塞］）与最后必须扫空 `Not yet specified` 战争迷雾的硬要求，并强调开干前用 `npm run reset` 清净本地原型代码以免污染后续会话。 |

---

## 🎬 观看建议与评语

> **结论**：`🟢 看笔记即可`

**面向高频 Coding Agent 工程师的评语**：
- 全片仅 `00:55`，是纯粹的**练习衔接与进度快照**，不含任何新方法论、现场交互或排障演示。
- 看完本笔记（30 秒）即可 **100% 跳过原片**，直接进入下一课 [032 Finish The Map Solution](./032-finish-the-map-solution-完成Wayfinder地图实战解答.md) 观看 12 分钟高能收官实战。

### 定向跳看指南（按需）

| 时间戳 | 片段内容 | 为什么值得看 / 跳过理由 |
| :--- | :--- | :--- |
| `00:00–00:30` | 展示 GitHub Issue `#12`（`6 / 9` 已关闭）及剩余 3 张子票与阻塞图标 | **可跳过**：完整 9 票状态表已还原在下文 |
| `00:31–00:55` | 终端执行 `npm run reset` 清掉本地 Knock 原型代码，准备从 `#18` 开始收官 | **可跳过**：命令与执行意图一句话已说清 |

---

## ⚡ 无损精华总结（替代看视频版）

> **适合人群**：没时间看原视频的读者——花 30 秒读完这一节，即可拿走这 55 秒视频的全部核心信息量。

- **背景与要解决的问题**：Knock 技术探针 `#21` 结案后，Wayfinder 地图 `#12` 已完成 `6 / 9` 张决策票，进入最后的“收口清图”冲刺阶段——要把剩余 3 张子票与全部战争迷雾彻底扫空，为下一课汇总成最终 PRD/Spec 铺路。
- **核心观点与判断法则**：
  1. **剩余 Frontier 与依赖结构清晰可见**：
     - `#18`（*Which channels does each Notification go out on?*，`grilling`）—— **Open & Unblocked**，作为起手票；
     - `#19`（*What does the Notification Feed look like in Cadence?*，`prototype`）—— **Open & Unblocked**；
     - `#20`（*How do Notification preferences work in Cadence?*，`grilling`）—— GitHub 原生子 Issue 列表显示**红色 Blocked 图标**，必须等 `#18` 敲定投递渠道后才解锁。
  2. **“子票全关”不等于“地图完成”**：Matt 明确指出，做完 `#18`、`#19`、`#20` 后，还必须对地图的 **`Not yet specified`（战争迷雾）** 做最后一次清扫，把残余迷雾全部转清，才算真正到达 `Writing the PRD` 的交接边界。
  3. **进入下一张票前先清净本地工作区**：跑完 `#21` 原型后，Matt 在动手处理 `#18` 前先在终端运行 `npm run reset`（确保本地回到 `remove-knock-spike` 干净态，没有抛弃型原型代码残留在工作目录中），防止下游会话读代码时把原型误当生产代码。
- **关键启动链路**：`核对 #12 进度（6/9）` → `本地执行 npm run reset 清理原型残留` → `打开 Claude Code 跑 /wayfinder #18` → `依次扫清 #18 / #19 / #20 与剩余迷雾`。
- **最容易漏掉的隐形细节**：在真实项目中没有课程脚本 `npm run reset` 时，等价动作是**确保原型分支已 push 后，切回干净的 `main` 并清理未跟踪的临时脚本（如向导脚本 `scripts/prototype-knock-wizard.sh`）**——这是防止“原型代码偷偷混入主线”的最后一道机械防线。

---

## 🧠 核心脉络与深度拆解

### 1. 地图 `#12` 当前全景快照（`00:00–00:30`）

截至本课开始，GitHub Issue **`#12`（`Wayfinder: In-app notifications for Cadence`，标签 `wayfinder:map`）** 的 9 张子工单状态如下：

| 状态 | 票号 | 工单标题 | 类型 / 依赖状态 |
| :---: | :---: | :--- | :--- |
| ✅ Closed | `#15` | *Which Notifications does Cadence send, and to whom?* | `grilling`（已定通知目录） |
| ✅ Closed | `#13` | *Which hosted notification vendor fits Cadence?* | `research`（已选型调研） |
| ✅ Closed | `#14` | *How far can web push reach without a native app?* | `research`（已调研 Web Push 边界） |
| ✅ Closed | `#16` | *Pick the notification vendor* | `grilling`（暂定 Knock + 设验证门槛） |
| ✅ Closed | `#17` | *Sign up for the notification vendor and provision dev keys* | `task`（已配 `.env` 密钥） |
| ✅ Closed | `#21` | *Does Knock hold up against Cadence?* | `prototype`（技术探针通过，存 `prototype/knock-spike`） |
| 🟢 Open | `#18` | *Which channels does each Notification go out on?* | `grilling`（**Frontier**，未阻塞，本轮首张） |
| 🟢 Open | `#19` | *What does the Notification Feed look like in Cadence?* | `prototype`（**Frontier**，未阻塞，视觉交互原型） |
| 🔴 Blocked | `#20` | *How do Notification preferences work in Cadence?* | `grilling`（被 `#18` 阻塞，待渠道定案解锁） |

同时地图底部的 **`Out of scope`** 锚定了四条硬边界（原生移动 App 与原生推送、自建通知服务、自研投递基础设施、SMS/Slack 等聊天渠道），上方紧接的终局提示行写着：`Writing the PRD: bringing the decisions together into the final spec issue.`

### 2. 收官准备：清理本地工作区再进下一轮（`00:31–00:55`）

- 画面切回 VS Code 终端（背后浏览器还开着上一课的 `http://localhost:5199/prototype/knock`），Matt 先运行 `npm run reset` 将仓库恢复到剥离了 Knock 探针代码的干净状态，再打开 Claude Code 从 `#18` 启动 `/wayfinder`。
- 这一步体现了 Wayfinder 极强的工作区卫生习惯：**上一张原型票的代码只属于 `prototype/<name>` 分支，绝对不能留在本地工作树里进入下一张 Grilling 票的上下文视野**，否则下一会话的 Agent 扫描 `app/routes/` 时极易把 `/prototype/knock` 误判为已上线代码。

---

## 💻 关键内容 / 代码 / Prompt 对比

### 课中真实示例：清场命令与收官顺序

```bash
# 1. 清理本地工作区，确保 remove-knock-spike 后无原型残留
npm run reset

# 2. 在 Claude Code 中按 Frontier 顺序逐张推进（每张票独立会话 /clear）
#    #18 (Channels grilling) -> 解锁 #20
#    #19 (Notification Feed UI prototype)
#    #20 (Preferences grilling)
#    #12 (Final pass on "Not yet specified" fog)
```

### 与 `mattpocock/skills` 最新官方源码对照

对照 `skills/engineering/wayfinder/SKILL.md` 的 *Work through the map* 第 2 步：
- **完全一致的地图终止条件**：官方源码明确规定——*"Otherwise take the first frontier ticket in order; **if none remain, ask the user how to turn Not yet specified into tickets: the map isn't done until it's empty.**"* 这正是 Matt 反复强调“即使全部子票都关了，只要 `Not yet specified` 里还有迷雾，地图就没完成”的规则出处。
- **GitHub 原生依赖边的直观价值**：官方 `wayfinder/SKILL.md` 强调优先使用 Issue Tracker 的原生 Blocking 关系（而非靠正文文字手写依赖），本课 `00:22` 画面里 `#20` 左侧鲜明的红色 Blocked 图标正是这一设计的最佳体现——人类甚至不用点开地图正文，扫一眼子 Issue 列表就能一眼认出 Frontier 在哪。

---

## 📖 本课中英核心术语对照

> 全系列汇总见 [GLOSSARY.md](../GLOSSARY.md)。

| 英文术语 | 中文释义（课程语境） | 应避免混用（`_Avoid_`） |
| :--- | :--- | :--- |
| **Fog Mop-Up（终局迷雾清扫）** | 当 Wayfinder 地图所有既有子工单全部关闭后，针对 `Not yet specified` 残余条目发起的收官清零轮次；只有迷雾彻底为空，地图才具备交接给 `/to-spec` 的完成条件。 | 以为子票全关就可以直接写代码 |
| **Workspace Hygiene（工作区洁净度）** | 在原型工单与下一张决策工单之间切回干净主干、清除抛弃代码与临时向导脚本的操作纪律，防止后续会话将一次性原型误读为生产实现。 | 顶着未清理的脏分支继续跑新会话 |

---

## ✅ 核心 Takeaways & 可直接复用的操作清单

### 核心认知
1. **地图是否收官看“迷雾清空”而非“列表清零”**：子票全部打勾只是阶段节点，必须回头扫空 `Not yet specified` 里的每一条隐含细节（如用户同步、异常处理、测试策略）才能算完图。
2. **原型结束必清工作区**：把原型推送到独立分支后，务必把本地切回干净 `main` 再开下一张票，绝不让草稿代码污染后续会话的代码库检索结果。

### 可直接复用的操作清单
- [ ] 在真实项目结束 `wayfinder:prototype` 会话后，养成机械收尾习惯：`git push origin prototype/<slug>` → `git checkout main` → `git status` 确认无临时向导脚本或残留文件。
- [ ] 当地图 Open 子票数归零时，不要急着跑 `/to-spec`，先检查父 Issue 的 `## Not yet specified` 是否彻底清空。

---

## 🔍 批判性思考 & 时效性提醒

- **关于课程里的 `npm run reset` 与真实工作流的差异**：课程仓库提供 `npm run reset` 是为了方便学员跳过中间步骤直达检查点；在真实生产仓库中切忌养成依赖 `reset --hard` 丢弃改动的手感，正确的肌肉记忆是 **先确认 `prototype/<name>` 分支已 Commit 并 Push 远端作为 Primary Source，再安全切换分支**（或者借助 `git worktree` 把原型隔离在独立目录中，彻底省去反复切分支和重启依赖的成本）。

---

## 🔗 延伸参考

- [mattpocock/skills — `skills/engineering/wayfinder/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md)
- [mattpocock/skills — `docs/engineering/wayfinder.md`](https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md)
- 上一课：[030 - Prototype Ticket Solution（原型工单实战解答）](./030-prototype-ticket-solution-原型工单实战解答.md)
- 下一课：[032 - Finish The Map Solution（完成 Wayfinder 地图实战解答）](./032-finish-the-map-solution-完成Wayfinder地图实战解答.md)
