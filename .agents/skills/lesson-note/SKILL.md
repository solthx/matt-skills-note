---
name: lesson-note
description: Fetch Matt Pocock "Software Factories for Real Engineers" videos from Google Drive, run quota-efficient audio+keyframe extraction via a flash subagent, cross-check against github.com/mattpocock/skills, write deep-dive Chinese lesson notes, and keep README.md and GLOSSARY.md in sync.
---

# Lesson Note Workflow (`solthx/matt-skills-note`)

为 Matt Pocock 课程 **Software Factories for Real Engineers** 生成高质量、可速刷的中文深度笔记，并在保证高还原度的前提下最大化节省模型配额。

## 1. 课程源与前提

- **Google Drive 课程文件夹**：`(Matt) Software Factories for Real Engineers`
  - Folder ID：`10aJs_C0tRXrpdqxDAhJlhYvrw2pBXB5m`
  - URL：`https://drive.google.com/drive/folders/10aJs_C0tRXrpdqxDAhJlhYvrw2pBXB5m`
- **官方对照源码仓库**：`https://github.com/mattpocock/skills`（通过 `gh api` 读取最新 `SKILL.md` 与 `docs/`）
- **纯粹记录课程笔记**：不绑定外部视频平台链接（如 B 站），只记录课号、英文原题、Drive 原文件名与精确视频时长。
- **公开仓库合规**：本仓库为 Public，**禁止提交**任何 `.mp4`/`.mp3`/原始字幕文件；所有下载的视频和抽取素材必须放到会话 scratch 目录或已被 `.gitignore` 忽略的 `local-sources/` 中。

## 2. 读者画像与「是否推荐看视频」评判标准

- **读者画像**：日常高频使用 Coding Agent（Claude Code / Codex / Cursor 等）的工程师，目标是系统吸收 Matt Pocock 的工程化工作流（`/grill-with-docs`、`/to-spec`、`/wayfinder`、TDD、深浅模块与上下文治理等）。**基础操作与纯作业布置可直接判为跳过。**
- **3 级推荐体系**：
  - `🔴 必看视频`：包含不可替代的 Live Demo、真实人机交互拉扯与纠偏、关键踩坑/Debug 推演或直观工作流演示，仅看文字会损失体感。
  - `🟡 按需跳看片段`：主干概念看笔记即可完全吸收，但其中 1–2 个演示片段值得按精确时间戳（`MM:SS–MM:SS`）定向跳看。
  - `🟢 看笔记即可`：纯概念讲解、作业/练习布置短片（多数非 Solution 的 Problem 短视频）或清单类总结，看完笔记即可直接跳过。

## 3. 保质量 + 省额度标准执行流程（Plan A）

> **会话建议**：每连续总结 **3–5 课** 建议新开一个干净会话，避免主对话长上下文滚雪球消耗配额。

### Step 1：从 Google Drive 下载目标视频到临时目录
1. 确认 `gdrive auth status` 处于登录态，列出目标文件 ID：
   ```bash
   gdrive readonly ls 10aJs_C0tRXrpdqxDAhJlhYvrw2pBXB5m --max 200 --json
   ```
   （若偶发 Drive API 速率限制，等待 10–15 秒重试一次即可。）
2. 将目标课次 `.mp4` 下载到会话 scratch 目录（不要放进仓库被 git 追踪的路径）。

### Step 2：用 `ffmpeg` 提取轻音频 + 场景切换高清关键帧
确保已安装 `ffmpeg`（未安装则运行 `sudo apt-get update -qq && DEBIAN_FRONTEND=noninteractive sudo apt-get install -y -qq ffmpeg`），执行本 Skill 附带的提取脚本：

```bash
python3 .agents/skills/lesson-note/scripts/extract-media.py \
  "<path/to/video.mp4>" "<scratch/extract_NNN>"
```

- 产出：
  - `audio.mp3`：64 kbps 单声道音频（~0.5 MB/分钟，保留 100% 英文口播）
  - `frames/frame_XX_MMmSSs.jpg`：1280px 宽场景变化高清关键帧（文件名自带原视频精确时间戳，自动去重静态画面）
- 对于 < 2 分钟、且体积 < 10 MB 的极短 Problem 视频，可直接读取，或同样走脚本以保持主上下文精简。

### Step 3：派发 `flash` 档位子 Agent 独立拉片提取事实稿
- 每一课（或大课的分段）派发一个**独立上下文的 `flash` 子 Agent**（用户已在流程设计中明确授权使用 `flash` 轻量层提取素材，避免大体积多模态文件留在主会话历史里）。
- 要求子 Agent：
  1. 读取 `audio.mp3` 完整听取 Matt 的全部口播观点、措辞与思考过程；
  2. 浏览 `frames/*.jpg` 读取屏幕上展示的代码、终端输出、Claude Code 问答、`GLOSSARY.md` / `ADR` diff 等完整原文；
  3. **质量兜底**：若某个关键代码或终端快速滚动画面在已有关键帧里被截断，子 Agent 用 `ffmpeg -ss <sec> -i <video.mp4> -vframes 1 -vf scale=1280:-2 <extra.jpg>` 定点补抓 1–2 帧核对，绝不脑补代码；
  4. 向主会话仅返回**高密度结构化事实稿**（含：总时长、按时间线拆分的口播要点、关键代码/Prompt/文件原文、值得跳看的高能时刻时间戳与理由）。

### Step 4：主模型对照官方仓库源码并撰写深度中文笔记
1. 根据本课涉及的 Skills，用 `gh api` 读取 `mattpocock/skills` 对应最新 `SKILL.md`、`docs/` 或格式规范（如 `GLOSSARY-FORMAT.md`、`ADR-FORMAT.md`）。
2. 严格按根目录 [TEMPLATE.md](../../../TEMPLATE.md) 撰写深度延伸版中文笔记（阅读耗时 5–10 分钟）：
   - 保留英文核心术语原文，中文表达干练偏技术博客风格；
   - 必须包含全部 9 个标准模块：顶部元信息、观看建议与评语（含精确时间戳）、**⚡ 无损精华总结（替代看视频版，确保没时间看原片的人 60–90 秒内拿到与看视频等价的全部核心信息量）**、核心脉络与深度拆解、关键代码/Prompt 对比（含最新官方源码对照）、本课中英术语对照、核心 Takeaways 与可复用操作清单、批判性思考与时效性提醒、延伸参考。
3. 文件命名规范（中英文混合）：
   ```text
   notes/NNN-<kebab-case-english-title>-<简短中文标题>.md
   ```
   示例：
   - `notes/013-writing-an-adr-solution-编写ADR实战解答.md`
   - `notes/014-pruning-the-glossary-精简术语表.md`
   - `notes/015-pruning-the-glossary-solution-精简术语表实战解答.md`

### Step 5：同步更新索引与全局术语表并提交
1. 更新根目录 `README.md` 的总览速查表：补齐该课的时长、观看推荐等级、一句话核心结论、笔记相对路径链接，以及阅读/观看进度复选框（`[ ]`）。
2. 将本课新沉淀的领域核心术语增量合并到根目录 `GLOSSARY.md`（保持去重、格式统一、标注首次出现课次）。
3. 检查 `git status` 确认无音视频/临时文件混入，按约定提交并推送到 `main` 分支。
