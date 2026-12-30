# explainer-video

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 6264 |
| 评估时间 / Evaluated at | 2026-12-25T08:35:00Z |

## 中文

explainer-video 是面向 AI 编程智能体的开源纯代码科普与产品动画视频技能（MIT 许可），包含 132 套确定性 `Three.js`、`WebGL` 与 `Canvas` 视觉模板，复刻 100 余种热门 YouTube 科普与动画频道风格（如 Kurzgesagt、Vox、3Blue1Brown、TED-Ed、Fern 等）及 32 种 SaaS 3D 产品发布与短视频样式。

它帮助 Claude Code、OpenAI Codex、Google Antigravity 与 Cursor 等智能体在本地零付费视频 API 成本下完成成片制作：通过单条提示词选择风格 ID、生成参数化 3D/2D 场景、执行文字重叠与边界自检（`readcheck`），并结合无头 Chromium、FFmpeg、程序化拟音与免费神经配音输出 1080p MP4。

### 主要功能

- 132 套纯代码视觉风格库：覆盖 8 大系列（100+ 知名 YouTube 科普/商业/工程剖面/地理频道视觉语言及 32 套 3D 产品演示与 CLI 短片模板），避免生成式视频模型的文字乱码与数据幻觉。
- 横竖屏原生适配与自动质检：所有模板原生支持 `16:9`（1920×1080）与 `9:16`（1080×1920），内置 `readcheck` 自动检测双画幅下的文字越界与遮挡碰撞。
- 本地零付费 API 音画合成：使用本地无头 Chromium 确定性渲染帧，配合程序化音效（Foley）、时间轴对齐的 `edge-tts` 旁白与字幕以及 FFmpeg 混流导出 `-14 LUFS` 1080p MP4。
- 多智能体一键接入：支持 `npx skills add doorlessai/explainer-video`、Antigravity 插件安装（`agy plugin install .`）及 Claude Code / Codex / Cursor 技能目录软链接。

### 环境要求

- Node.js 与 `npm`、本地无头 Chromium 浏览器运行时，以及 FFmpeg。
- 支持 Agent Skills 的编码智能体环境（Claude Code、Codex、Google Antigravity 或 Cursor）。
- 若使用默认的免费 `edge-tts` 合成配音，运行环境需可联网访问 Microsoft Edge 在线语音服务。

### 使用限制

- 专注于程序化 3D/2D 图形、地图、机械剖面与动态排版，不生成写实真人实拍画面；以角色口型叙事为主的 2D 火柴人剧情片需使用作者的另一独立仓库。
- 默认免费配音链路依赖在线 `edge-tts` 接口，完全离线环境需自行替换本地语音素材。
- 本次为文档复核，未在本地安装或运行上游项目，不构成实机验证。

### 开始使用

1. 运行 `npx skills add doorlessai/explainer-video` 安装技能，或克隆仓库执行 `npm install` 后软链接 `skills/explainer-video`（Antigravity 可运行 `agy plugin install .`）。
2. 在在线画廊或 `styles/<style-id>/STYLE.md` 中挑选视觉风格（如 `kurzgesagt-cosmos`、`vox-halftone`、`llm-transformer-3d` 或 `macbook-3d-showcase`）。
3. 向编码智能体描述主题、时长与画幅（`16:9` 或 `9:16`），由智能体生成场景代码、运行 `readcheck` 校验并在本地渲染导出 1080p MP4。

### 收录与来源

AI 时代任务可用性已依据官方 README、在线模板画廊说明与 GitHub 仓库元数据核对。Star 为 2026-12-25T08:33:30Z 的 GitHub API 快照，数值 6264，达到总 Star ≥ 1,000 准入条件。近期活动：[2026-12-25 · commit](https://github.com/doorlessai/explainer-video/commit/1dbcafc140e554b4c12c551e37104a5e0a74bcdd)（PR #17，时间轴配音特性合并）。本次为文档复核，未在本地安装或运行上游项目；所引提交仅证明复核窗口内有维护活动，不代表实机验证。仓库采用 MIT 许可，许可不作为准入条件。

- [Official README](https://github.com/doorlessai/explainer-video/blob/main/README.md)
- [Live style gallery](https://doorlessai.github.io/explainer-video/)
- [Latest merged commit (PR #17)](https://github.com/doorlessai/explainer-video/commit/1dbcafc140e554b4c12c551e37104a5e0a74bcdd)

## English

`explainer-video` is an open-source (MIT-licensed) AI coding-agent skill packing 132 deterministic `Three.js`, `WebGL`, and `Canvas` templates that recreate 100+ popular YouTube 3D and 2D explainer visual styles (such as Kurzgesagt, Vox, 3Blue1Brown, TED-Ed, and Fern) alongside 32 SaaS 3D launch and short-form templates at zero paid video-API cost.

It enables Claude Code, OpenAI Codex, Google Antigravity, and Cursor to turn a single prompt into a finished 1080p MP4 locally—combining crisp programmatic typography and 3D camera choreography, automated `readcheck` text-overlap QA, procedural Foley audio, timed `edge-tts` narration, and headless Chromium + FFmpeg rendering.

### Features

- 132 deterministic code-driven styles: spans 8 collections covering 100+ YouTube explainer aesthetics (flat vector cosmos, halftone relief maps, 3D math matrices, engineering cutaways, isometric rooms) plus 32 3D product launch and CLI showcase styles.
- Dual-aspect reframing and `readcheck` QA: every template natively supports `16:9` (1920×1080) and `9:16` (1080×1920) with automated text-bounds and collision verification.
- Zero-API-bill local rendering pipeline: renders frames deterministically in local headless Chromium and mixes procedural Foley sound, timed `edge-tts` voiceover, captions, and `-14 LUFS` audio via FFmpeg.
- Multi-agent installation: installs via `npx skills add doorlessai/explainer-video`, `agy plugin install .` for Antigravity, or skill symlinks for Claude Code, Codex, and Cursor.

### Requirements

- Node.js and `npm`, a local headless Chromium runtime, and FFmpeg.
- A skill-compatible AI coding assistant (Claude Code, OpenAI Codex, Google Antigravity, or Cursor).
- Network access is required if using the default `edge-tts` online neural speech service for voiceover generation.

### Limitations

- Designed for programmatic 3D/2D explainers, data graphics, and product showcases rather than photorealistic live-action video; character-driven 2D stick-figure storytelling is maintained in a separate sister repository.
- Default free voiceover synthesis relies on Microsoft's online Edge TTS service unless substituted with local audio files.
- This is a documentation review; the upstream software was not installed or run locally, so it does not constitute runtime validation.

### Getting started

1. Run `npx skills add doorlessai/explainer-video`, or clone the repository, run `npm install`, and link `skills/explainer-video` into your coding agent (or run `agy plugin install .`).
2. Pick a style ID from the live gallery or `styles/<style-id>/STYLE.md` (for example `kurzgesagt-cosmos`, `vox-halftone`, `llm-transformer-3d`, or `saas-spatial-tour`).
3. Prompt your coding agent with your topic, target duration, and aspect ratio (`16:9` or `9:16`) to generate scenes, pass `readcheck` QA, and export a 1080p MP4.

### Review and sources

The documented AI-era task utility was reviewed against the official README, live gallery documentation, and GitHub repository metadata. The Star snapshot at 2026-12-25T08:33:30Z is 6264, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-25 · commit](https://github.com/doorlessai/explainer-video/commit/1dbcafc140e554b4c12c551e37104a5e0a74bcdd) (PR #17). This is a documentation review; the upstream software was not installed or run locally. The cited commit establishes activity within the review window, not runtime validation. Upstream uses the MIT license; licensing is not an admission criterion.

- [Official README](https://github.com/doorlessai/explainer-video/blob/main/README.md)
- [Live style gallery](https://doorlessai.github.io/explainer-video/)
- [Latest merged commit (PR #17)](https://github.com/doorlessai/explainer-video/commit/1dbcafc140e554b4c12c551e37104a5e0a74bcdd)

## Review evidence

本次依据 GitHub 官方仓库文档与 API 快照复核，未在本地安装或运行上游项目。

Reviewed against official GitHub repository documentation and API snapshot; upstream software was not installed or run locally.

- [GitHub activity](https://github.com/doorlessai/explainer-video/commit/1dbcafc140e554b4c12c551e37104a5e0a74bcdd) (2026-12-25T03:18:46Z)
- [Official README](https://github.com/doorlessai/explainer-video/blob/main/README.md)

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
    "id": "explainer-video",
    "name": "explainer-video",
    "repository": "doorlessai/explainer-video",
    "repo_node_id": "R_kgDOWI3rMQ",
    "category": "media",
    "summary": {
      "zh-CN": "面向编程智能体的纯代码动画视频技能，含 132 套 Three.js/Canvas 风格模板、readcheck 自检与本地 1080p MP4 导出。",
      "en": "Coding-agent skill with 132 Three.js/Canvas templates for YouTube-style 3D/2D explainer videos, readcheck layout QA, and local headless Chromium/FFmpeg 1080p MP4 export."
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
        "zh-CN": "提供 npx skills add doorlessai/explainer-video 技能与 132 套 Three.js/Canvas 模板及 readcheck 自动质检套件，供 Claude Code、Codex、Antigravity 与 Cursor 本地生成 1080p 讲解视频。",
        "en": "Provides an installable Agent Skill (npx skills add doorlessai/explainer-video) with 132 Three.js/Canvas templates and automated readcheck overlap QA for coding assistants to render 1080p MP4 explainers locally."
      },
      "source_url": "https://github.com/doorlessai/explainer-video/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/doorlessai/explainer-video/commit/1dbcafc140e554b4c12c551e37104a5e0a74bcdd",
        "occurred_at": "2026-12-25T03:18:46Z",
        "reviewed_at": "2026-12-25T08:35:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的具体合并提交（PR #17），证明近三个日历月复核窗口内持续活跃维护；不代表实机运行验证。",
          "en": "A specific GitHub merge commit (PR #17) establishes active maintenance within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/doorlessai/explainer-video/blob/main/README.md"
      },
      {
        "title": "Live style gallery",
        "url": "https://doorlessai.github.io/explainer-video/"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "ide-plugin",
        "cli"
      ],
      "capabilities": [
        "programmatic-3d-2d-explainer-video",
        "threejs-canvas-style-templates",
        "text-collision-layout-qa",
        "headless-browser-mp4-rendering",
        "tts-voiceover-foley-muxing"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "video",
        "html-css",
        "audio",
        "subtitle-srt"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx skills add doorlessai/explainer-video",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "doorlessai/explainer-video",
    "repo_node_id": "R_kgDOWI3rMQ",
    "stargazers_count": 6264,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T08:33:30Z",
    "source_url": "https://api.github.com/repos/doorlessai/explainer-video"
  }
}
```

</details>
