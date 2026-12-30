# motion-skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[iart-ai/motion-skills](https://github.com/iart-ai/motion-skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3685 |
| 评估时间 / Evaluated at | 2026-12-25T08:35:00Z |

## 中文

motion-skills 是由 iArt 开源的 AI 编程智能体动态图形与视频制作技能集合（MIT 许可），通过本仓库一键安装 10 项核心技能，并统一索引跨 19 个专项扩展包的 56+ 项开源动效技能。

它帮助 Claude Code、Codex、Cursor、Gemini CLI 等 40 余种编码智能体完成动态图形、动态文字排版（kinetic typography）、数据图表动画、代码仓库发布短片、口播 B-roll 叠加层、透明字幕条（lower thirds）、Remotion 视频及纯 Canvas 动画制作，同时提供本地伴侣预览工作台 `npx iart-motion` 与成片帧自检脚本。

### 主要功能

- 内置 10 项带自检脚本的核心技能：包含 `explainer-video`、`repo-launch-video`（从仓库 README 与代码溯源生成发布片）、`chart-animation`、`animated-infographic`、`talking-head-b-roll`、`remotion-video`、`javascript-animation`、`lower-thirds`（透明 WebM/ProRes 4444）、`motion-art-direction` 与 `animation-principles`，每项均附带抽帧、拼联系表与校验 MP4 的 `scripts/` 工具。
- 19 个专项包共 56+ 开源技能体系：按场景细分 TikTok/Reels、YouTube、电商、广告、数据动画、Vox 风格地图、Web 动效、动态排版、WebGL、Manim 数学动画等独立包（`npx skills add iart-ai/<pack>`）。
- 本地伴侣工作台（`npx iart-motion`）：在本地实时预览智能体编写的视频草稿，每次保存生成 Git 标签（`v1`、`v2`…）以便并排对比，支持只读挂载本地代码库（`--context`）及暂停画面点击圈选区域向智能体反馈修改意见。
- 多渠道接入：支持 `npx skills add iart-ai/motion-skills` 与 Claude Code 插件市场命令（`/plugin marketplace add iart-ai/motion-skills`）。

### 环境要求

- Node.js 与 `npx`，以及支持 Agent Skills 的编码智能体（Claude Code、Codex、Cursor、Gemini CLI 等）。
- 具体视频渲染需在本地具备对应技能所调用的前端/视频运行环境（如 React/Remotion、浏览器 Canvas 与 FFmpeg）；纯代码动效短片无需任何第三方 API 密钥。

### 使用限制

- 本仓库直接内置每日从各专项仓同步的 10 项核心技能，其余细分技能需按需从对应的 19 个 `iart-ai/<pack>` 子仓库另行安装。
- 本地工作台 `iart-local` 若启用配音或 AI 生图需自行配置可选的 ElevenLabs / Gemini API 密钥；README 中提及的远程托管 `app.iart.ai/api/mcp` 服务属于付费订阅功能，非本地开源运行所必需。
- 本次为文档复核，未在本地安装或运行上游项目，不构成实机验证。

### 开始使用

1. 运行 `npx skills add iart-ai/motion-skills`（或在 Claude Code 中运行 `/plugin marketplace add iart-ai/motion-skills` 与 `/plugin install motion-skills@motion-skills`）安装核心技能。
2. 如需针对特定领域的扩展包（如动态文字排版、数据图表或 Manim），可按需执行 `npx skills add iart-ai/<pack>`。
3. 在任意工程目录指示智能体调用技能（如 `repo-launch-video` 或 `chart-animation`）渲染 MP4 并利用内置脚本抽帧自检，或运行 `npx iart-motion ~/Videos/launch-video` 开启本地可视化点选反馈工作台。

### 收录与来源

AI 时代任务可用性已依据官方 README 与 GitHub 仓库元数据核对。Star 为 2026-12-25T08:33:30Z 的 GitHub API 快照，数值 3685，达到总 Star ≥ 1,000 准入条件。近期活动：[2026-12-09 · commit](https://github.com/iart-ai/motion-skills/commit/eaa73411fc299ef205c89ada88f0d74f018378d1)。本次为文档复核，未在本地安装或运行上游项目；所引提交仅证明复核窗口内有维护活动，不代表实机验证。仓库采用 MIT 许可，许可不作为准入条件。

- [Official README](https://github.com/iart-ai/motion-skills/blob/master/README.md)
- [Skill pack directory](https://www.iart.ai/skills)
- [Latest commit](https://github.com/iart-ai/motion-skills/commit/eaa73411fc299ef205c89ada88f0d74f018378d1)

## English

`motion-skills` is an open-source (MIT-licensed) collection of motion-graphics and programmatic-video skills by iArt for AI coding agents, installing 10 core skills directly from this repository and indexing 56+ open-source skills across 19 specialized packs.

Compatible with Claude Code, Codex, Cursor, Gemini CLI, and 40+ skill-enabled coding assistants, it teaches agents to build and self-check motion graphics, kinetic typography, animated data charts, repository launch videos, talking-head B-roll overlays, transparent lower thirds, Remotion compositions, and zero-asset JavaScript Canvas films, paired with a local `npx iart-motion` live preview and visual-feedback studio.

### Features

- 10 core skills with verification scripts: bundles `explainer-video`, `repo-launch-video` (tracing on-screen claims to repo files), `chart-animation`, `animated-infographic`, `talking-head-b-roll`, `remotion-video`, `javascript-animation`, `lower-thirds` (WebM alpha / ProRes 4444), `motion-art-direction`, and `animation-principles`, each shipping `scripts/` helpers to freeze frames, tile contact sheets, and probe MP4 output.
- 56+ skills across 19 domain packs: organizes specialized packs (`npx skills add iart-ai/<pack>`) for kinetic typography, data animation, Vox-style editorial maps, WebGL, Manim, TikTok/Reels, YouTube, e-commerce, ads, and B-roll.
- Local companion studio (`npx iart-motion`): previews drafts live next to the coding agent, tracks edits as side-by-side Git tags (`v1`, `v2`, …), accepts read-only `--context` codebase paths, and passes circled click-on-frame feedback directly back to Claude Code or Codex.
- Standard CLI and plugin installation: installs in one line via `npx skills add iart-ai/motion-skills` or through the Claude Code plugin marketplace.

### Requirements

- Node.js and `npx`, plus an Agent Skills-compatible coding assistant (Claude Code, Codex, Cursor, Gemini CLI, etc.).
- Local video/animation toolchains required by the chosen skill (such as React/Remotion, browser Canvas, and FFmpeg); code-only films require zero external API keys.

### Limitations

- Only the 10 core skills are vendored directly in this repository (synced daily from upstream pack repositories); the remaining specialized packs must be installed individually via `npx skills add iart-ai/<pack>`.
- Adding AI voiceover or generated images inside `iart-local` requires optional ElevenLabs or Gemini API keys, and the optional hosted `app.iart.ai/api/mcp` endpoint requires a paid iArt subscription.
- This is a documentation review; the upstream software was not installed or run locally, so it does not constitute runtime validation.

### Getting started

1. Install the core skills with `npx skills add iart-ai/motion-skills` (or `/plugin marketplace add iart-ai/motion-skills` followed by `/plugin install motion-skills@motion-skills` in Claude Code).
2. Optionally add domain packs such as `kinetic-typography-skills`, `data-animation-skills`, or `webgl-animation-skills` via `npx skills add iart-ai/<pack>`.
3. Prompt your coding agent to generate and frame-check an MP4 (for example with `repo-launch-video` or `chart-animation`), or run `npx iart-motion <dir>` for live preview and click-to-mark frame feedback.

### Review and sources

The documented AI-era task utility was reviewed against the official README and GitHub repository metadata. The Star snapshot at 2026-12-25T08:33:30Z is 3685, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-09 · commit](https://github.com/iart-ai/motion-skills/commit/eaa73411fc299ef205c89ada88f0d74f018378d1). This is a documentation review; the upstream software was not installed or run locally. The cited commit establishes activity within the review window, not runtime validation. Upstream uses the MIT license; licensing is not an admission criterion.

- [Official README](https://github.com/iart-ai/motion-skills/blob/master/README.md)
- [Skill pack directory](https://www.iart.ai/skills)
- [Latest commit](https://github.com/iart-ai/motion-skills/commit/eaa73411fc299ef205c89ada88f0d74f018378d1)

## Review evidence

本次依据 GitHub 官方仓库文档与 API 快照复核，未在本地安装或运行上游项目。

Reviewed against official GitHub repository documentation and API snapshot; upstream software was not installed or run locally.

- [GitHub activity](https://github.com/iart-ai/motion-skills/commit/eaa73411fc299ef205c89ada88f0d74f018378d1) (2026-12-09T00:18:38Z)
- [Official README](https://github.com/iart-ai/motion-skills/blob/master/README.md)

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
    "id": "motion-skills",
    "name": "motion-skills",
    "repository": "iart-ai/motion-skills",
    "repo_node_id": "R_kgDOTByR6w",
    "category": "media",
    "summary": {
      "zh-CN": "开源编程智能体动态图形技能集，内置 10 项带抽帧自检脚本的核心技能与 npx iart-motion 本地预览工作台，覆盖讲解短片、动态排版与数据图表动画。",
      "en": "Open-source motion-graphics skill suite and npx iart-motion preview studio enabling coding agents to produce explainers, animated charts, and Remotion videos."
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
        "zh-CN": "通过 npx skills add iart-ai/motion-skills 与 npx iart-motion 本地工作台为 40+ 编码智能体提供带抽帧自检脚本的动态图形、图表动画、透明字幕条及发布短片制作技能。",
        "en": "Installs via npx skills add iart-ai/motion-skills and npx iart-motion across 40+ coding agents, supplying self-verifying skills and frame-check scripts for motion graphics, chart animation, lower thirds, and launch videos."
      },
      "source_url": "https://github.com/iart-ai/motion-skills/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/iart-ai/motion-skills/commit/eaa73411fc299ef205c89ada88f0d74f018378d1",
        "occurred_at": "2026-12-09T00:18:38Z",
        "reviewed_at": "2026-12-25T08:35:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的具体文档与目录提交，证明近三个日历月复核窗口内存在维护活动；不代表实机运行验证。",
          "en": "A specific GitHub documentation commit establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/iart-ai/motion-skills/blob/master/README.md"
      },
      {
        "title": "Skill pack directory",
        "url": "https://www.iart.ai/skills"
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
        "explainer-and-launch-video-skills",
        "kinetic-typography-chart-animation",
        "local-video-preview-studio",
        "contact-sheet-frame-verification"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code",
        "markdown"
      ],
      "outputs": [
        "video",
        "source-code",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "windows",
        "browser"
      ],
      "callable_entrypoint": "npx skills add iart-ai/motion-skills",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "iart-ai/motion-skills",
    "repo_node_id": "R_kgDOTByR6w",
    "stargazers_count": 3685,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T08:33:30Z",
    "source_url": "https://api.github.com/repos/iart-ai/motion-skills"
  }
}
```

</details>
