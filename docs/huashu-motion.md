# huashu-motion

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alchaincyf/huashu-motion](https://github.com/alchaincyf/huashu-motion)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3858 |
| 评估时间 / Evaluated at | 2026-12-25T08:35:00Z |

## 中文

huashu-motion 是面向产品发布宣传片、数据叙事与口播包装的开源智能体动效短片技能与本地导演工具链（主代码与文档采用 MIT 许可；与同作者偏重手绘艺术画风的 [花叔艺术动画](huashu-art-motion.md#中文) `alchaincyf/huashu-art-motion` 为不同仓库）。

它通过 Agent Skills 标准（`npx skills add alchaincyf/huashu-motion`）与配套 `om` CLI（`bin/om`）接入 Claude Code、Codex、WorkBuddy 等智能体：智能体先采集产品页面素材、规划镜头节奏表与 ABC 乐谱配乐，将整片编写为单个确定性 `index.html`（GSAP、Canvas、Three.js、SVG），并在浏览器编辑器 `om studio` 中支持“指哪改哪”帧级批注、自动质检与多实例 Chrome 并行渲染导出。

### 主要功能

- 导演节奏规则与 20 种动效语言：基于真实产品发布片提炼节奏表（3 秒钩子、中段爆发、主高潮前留白）、20 套动效语言与 12 套起始模板，输出纯代码驱动的单文件 `index.html`。
- `om studio` 点帧批注闭环：在浏览器预览界面（支持中文 / English / Español）按 `C` 点击画面任意位置留言，自动把时间戳、场景、光标下元素及源码行号传回智能体（`om inbox --wait` / `om look`）精准修改。
- 配乐先行与节拍对齐（`om sound` / `om music`）：支持智能体编写 ABC 记谱并由本地采样乐器（`om samples build`）或合成器演奏，或按真实音轨的小节线与能量起伏自动剪辑对齐（拒绝超过 6 dB 的突兀跳变），内置 23 种卡点音效与词级配音闪避。
- 并行渲染与交付前自检：利用多 Chrome 实例并行抓帧与 FFmpeg 混流，提供 `om check`（遮挡/裁切文字与动效规则检查）、`om qa --sheet`（单帧闪烁、死帧与缩略图联系表）及 MP4、带透明通道 MOV/WebM、GIF 和分享页导出。

### 环境要求

- Node.js 22+、本地已安装的 Google Chrome / Chromium / Edge 浏览器，以及 FFmpeg（可用 `om doctor` 检查缺失项）。
- 兼容 Agent Skills 标准的编码智能体（如 Claude Code、Codex、WorkBuddy）。
- 可选组件：`om samples build` 首次下载约 55 MB 乐器采样包；Kokoro 本地语音需 `uv` 与 Python 3.12（约 325 MB 模型）；逐词时间对齐需 `whisper-cli`（`brew install whisper-cpp`）。

### 使用限制

- 官方 README 注明目前仅在 macOS 上完成测试；在 Codex 沙箱中启动本地预览与浏览器时需人工批准权限。
- 纯代码绘制画面，不生成真人或实拍镜头（可导入自有素材进行合成包装），且智能体通过乐谱、能量曲线与频谱图检查音频而非直接听音；时长 ≥ 4 秒的影片末尾默认带 1.2 秒角标（可指示智能体关闭）。
- 许可边界：主代码与文档为 MIT，但“豆子花叔”卡通形象（`runtime/clip/lib/toon.js` 及演示片）仅限展示本项目、不按 MIT 授权他用；内置 GSAP 遵循 GSAP Standard License，27 款字体遵循 SIL OFL 1.1，默认曲库（`music-v1`）与按需下载的采样/语音模型各自适用其上游条款（见 `THIRD_PARTY.md`）。
- 本次为文档复核，未在本地安装或运行上游项目，不构成实机验证。

### 开始使用

1. 运行 `npx skills add alchaincyf/huashu-motion` 安装技能，或克隆仓库将 `skills/huashu-motion` 软链接至智能体技能目录并运行 `om doctor` 核对 Node 22+、Chrome 与 FFmpeg。
2. 向智能体发送产品网址、README 或 CSV 数据（例如制作 30 秒产品发布片），从智能体给出的三个关键帧方向中选定方案并打开 `om studio` 预览。
3. 在 `om studio` 中按 `C` 点选画面迭代细节，通过 `om check` 与 `om qa` 验收后执行 `om render` 导出 MP4、透明叠加层或 GIF。

### 收录与来源

AI 时代任务可用性已依据官方 README、发布页与 GitHub 仓库元数据核对。Star 为 2026-12-25T08:33:30Z 的 GitHub API 快照，数值 3858，达到总 Star ≥ 1,000 准入条件。近期活动：[2026-12-10 · commit](https://github.com/alchaincyf/huashu-motion/commit/eae3d7ff7195b03eba2c386e9c5f163696abc28e)。发现渠道包含 X 动效开源工具整理帖（2026-12-20）。本次为文档复核，未在本地安装或运行上游项目；所引提交仅证明复核窗口内有维护活动，不代表实机验证。核心代码与文档为 MIT（角色形象、GSAP、字体与采样资产适用独立条款），许可不作为准入条件。

- [Official README](https://github.com/alchaincyf/huashu-motion/blob/main/README.md)
- [Release v0.2.0](https://github.com/alchaincyf/huashu-motion/releases/tag/v0.2.0)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

## English

`huashu-motion` is an open-source AI coding-agent skill and local `om` CLI toolchain for creating commercial-grade product launch films, data stories, and talking-head motion packages (core code and docs are MIT-licensed; distinct from the author's art-style repository [花叔艺术动画](huashu-art-motion.md#english) `alchaincyf/huashu-art-motion`).

Installed via `npx skills add alchaincyf/huashu-motion`, it guides Claude Code, Codex, WorkBuddy, and other Agent Skills-compatible assistants to grab real product assets, plan beat-locked scene rhythm sheets, compose or cut music on bar lines, author deterministic single-file `index.html` films (GSAP, Canvas, Three.js, SVG), and iterate through point-at-the-frame comments in the `om studio` browser editor before parallel Chrome + FFmpeg export.

### Features

- Director rhythm sheets and 20 motion languages: encodes pacing rules (3-second hook, mid-film burst, pre-peak silence), 20 motion languages, and 12 starter templates into deterministic single-`index.html` code films.
- Point-to-edit browser studio (`om studio`): press `C` on any frame to send timestamp, scene, element under cursor, and source line directly to the agent (`om inbox --wait` / `om look`) with undoable version history.
- Beat-locked scoring and soundtrack arrangement: generates local ABC-notation scores played by sampled instruments (`om samples build`) or synths, or cuts real tracks cleanly along bar lines (`om sound` / `om music`) alongside 23 sound effects and word-timed narration.
- Parallel Chrome rendering and automated QA: renders across multiple local Chrome instances in parallel, runs `om check` (text clipping/overlap and motion rules) and `om qa --sheet` (single-frame pops, dead time, contact sheets), and exports MP4, alpha MOV/WebM, GIF, or share pages.

### Requirements

- Node.js 22+, Google Chrome / Chromium / Edge, and FFmpeg (`om doctor` checks the local setup).
- An Agent Skills-compatible coding assistant (such as Claude Code, Codex, or WorkBuddy).
- Optional downloads on first use: ~55 MB instrument sample pack (`om samples build`), `uv` + Python 3.12 with ~325 MB Kokoro model for local TTS, and `whisper-cli` (`whisper-cpp`) for word-level alignment.

### Limitations

- Upstream notes it has been tested on macOS only so far; running local preview and Chrome inside Codex's sandbox requires approving sandbox prompts.
- Draws everything in code rather than generating photorealistic people or live footage (user footage can be composited), and the agent verifies audio via scores and spectrograms rather than listening directly; films ≥ 4 seconds append a 1.2-second corner credit unless disabled.
- Separate asset terms: while core code and docs are MIT, the "bean Huashu" cartoon character (`runtime/clip/lib/toon.js` and demo films) is reserved for project demonstration only and excluded from MIT reuse; bundled GSAP (GSAP Standard License), 27 bundled fonts (SIL OFL 1.1), default `music-v1` tracks, and on-demand sample/voice models carry separate licenses (`THIRD_PARTY.md`).
- This is a documentation review; the upstream software was not installed or run locally, so it does not constitute runtime validation.

### Getting started

1. Run `npx skills add alchaincyf/huashu-motion` (or clone the repo and link `skills/huashu-motion`), then run `om doctor` to verify Node 22+, Chrome, and FFmpeg.
2. Ask your coding agent to create a product launch film or data story from a URL, repo, or CSV, pick from the three proposed keyframe directions, and open `om studio`.
3. Click frames with `C` in `om studio` to request targeted edits, verify with `om check` and `om qa`, and export via `om render`.

### Review and sources

The documented AI-era task utility was reviewed against the official README, release page, and GitHub repository metadata. The Star snapshot at 2026-12-25T08:33:30Z is 3858, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-10 · commit](https://github.com/alchaincyf/huashu-motion/commit/eae3d7ff7195b03eba2c386e9c5f163696abc28e). Discovered via a 2026-12-20 X roundup of open-source motion tools. This is a documentation review; the upstream software was not installed or run locally. The cited commit establishes activity within the review window, not runtime validation. Core code and documentation use MIT (with separate terms for character art, GSAP, fonts, and audio/model assets); licensing is not an admission criterion.

- [Official README](https://github.com/alchaincyf/huashu-motion/blob/main/README.md)
- [Release v0.2.0](https://github.com/alchaincyf/huashu-motion/releases/tag/v0.2.0)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

## Review evidence

本次依据 GitHub 官方仓库文档、API 快照与公开线索复核，未在本地安装或运行上游项目。

Reviewed against official GitHub repository documentation, API snapshot, and public discovery post; upstream software was not installed or run locally.

- [GitHub activity](https://github.com/alchaincyf/huashu-motion/commit/eae3d7ff7195b03eba2c386e9c5f163696abc28e) (2026-12-10T12:34:04Z)
- [Official README](https://github.com/alchaincyf/huashu-motion/blob/main/README.md)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T08:35:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "huashu-motion",
    "name": "huashu-motion",
    "repository": "alchaincyf/huashu-motion",
    "repo_node_id": "R_kgDOVOW1Yw",
    "category": "media",
    "summary": {
      "zh-CN": "面向产品发布片与节奏编排的动效技能及 om CLI 工具链，支持配乐卡点、om studio 点帧批注、自动质检与多 Chrome 并行渲染 MP4/MOV。",
      "en": "Agent skill and om CLI/studio for beat-locked HTML/GSAP/Three.js product launch films with point-at-frame annotations, visual QA, and parallel Chrome/FFmpeg rendering."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T08:35:00Z",
        "en": "2026-12-25T08:35:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过 npx skills add alchaincyf/huashu-motion 与 om CLI（om studio、om check、om qa、om render）让 Claude Code 或 Codex 制作带节奏表与配乐的单文件 HTML 产品宣传片并导出 MP4。",
        "en": "Equips Claude Code, Codex, and other skill-capable agents via npx skills add alchaincyf/huashu-motion and the om CLI to score, check, interactively edit, and render product launch films to MP4."
      },
      "source_url": "https://github.com/alchaincyf/huashu-motion/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alchaincyf/huashu-motion/commit/eae3d7ff7195b03eba2c386e9c5f163696abc28e",
        "occurred_at": "2026-12-10T12:34:04Z",
        "reviewed_at": "2026-12-25T08:35:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的具体提交，证明近三个日历月复核窗口内存在维护活动；不代表实机运行验证。",
          "en": "A specific GitHub commit establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/alchaincyf/huashu-motion/blob/main/README.md"
      },
      {
        "title": "Release v0.2.0",
        "url": "https://github.com/alchaincyf/huashu-motion/releases/tag/v0.2.0"
      },
      {
        "title": "Discovery post (X)",
        "url": "https://x.com/wuyi_ai/status/2134535268153852140"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "product-launch-film-generation",
        "beat-locked-scene-pacing",
        "point-at-frame-studio-annotation",
        "parallel-chrome-ffmpeg-rendering",
        "automated-visual-flicker-text-qa"
      ],
      "inputs": [
        "natural-language-prompt",
        "url-webpage",
        "sql-tabular-data",
        "audio"
      ],
      "outputs": [
        "video",
        "html-css",
        "image"
      ],
      "platforms": [
        "macos"
      ],
      "callable_entrypoint": "npx skills add alchaincyf/huashu-motion",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable",
        "source-available-components"
      ]
    }
  },
  "snapshot": {
    "full_name": "alchaincyf/huashu-motion",
    "repo_node_id": "R_kgDOVOW1Yw",
    "stargazers_count": 3858,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T08:33:30Z",
    "source_url": "https://api.github.com/repos/alchaincyf/huashu-motion"
  }
}
```

</details>
