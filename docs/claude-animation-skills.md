# Claude Animation Skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4504 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:41.786738Z |

## 中文

Claude Animation Skills 提供 16 套面向 Claude Code 的本地动画制作技能（如 `/ps2`、`/sims`、`/roblox`、`/anthropic`、`/vox`、`/low-poly`、`/minecraft`、`/zach-3d-films`、`/kurzgesagt`、`/stick-figure`、`/graph` 等），无需实拍素材即可在本机将一句创意渲染为 1080×1920 竖屏 MP4 动画与安全区预览图。

### 主要功能

- 内置 16 种二维与三维视觉风格模板（基于 GSAP 或 Three.js HTML 模板、HyperFrames 与 `skills/<name>/build.py`），直接输出 1080×1920 30fps 竖屏视频与带 Instagram 安全区标记的帧预览表。
- 新风格配备人物、车辆、房间、世界与纸艺组件库（记录于各 `SKILL.md`），支持快速替换文案或由智能体编排全新场景。
- `/stick-figure` 与 `/zach-3d-films` 支持完整解说短片流程，通过 `./install.sh --voice` 在本机离线合成配音与逐词时间轴字幕，无需外部语音 API 密钥。

### 环境要求

- 需要 macOS 或 Linux 环境，并安装 `ffmpeg`、Node.js 18+ 与 Python 3.9+，以及 Claude Code 客户端。
- 若启用本地配音（`./install.sh --voice`，约 1 GB 下载），需要 Python 3.10 至 3.13。

### 使用限制

- 大多数快速技能默认生成无声竖屏画面（仅 `/stick-figure` 与 `/zach-3d-films` 含完整配音与字幕流程，通常需要多轮交互打磨）。
- Windows 仅 `/zach-d-films` 提供独立 PowerShell 安装脚本（`kit\setup.ps1`）及部分旧技能支持 Git Bash，其余流程主要在 macOS 与 Linux 上测试。

### 开始使用

先准备 `ffmpeg` 与 Node.js，克隆仓库后在根目录执行 `./install.sh`（如需配音再运行一次 `./install.sh --voice`），或通过 `/plugin marketplace add artemnovitckii/claude-animation-skills` 安装插件；随后在 Claude Code 中输入如 `/ps2 grandma outruns the cops` 即可在本地渲染 MP4。

### 收录与来源

- 近期活动：[2026-12-14 · Commit e225238](https://github.com/artemnovitckii/claude-animation-skills/commit/e225238a715e5533c0c8f1579eb159a2b849760a)（新增 `ps2`、`sims`、`roblox`、`anthropic`、`vox` 五种动画风格与循环预览）。
- Star 快照：[GitHub API](https://api.github.com/repos/artemnovitckii/claude-animation-skills) 于 `2026-12-30T04:00:33.931885Z` 记录 4504 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/README.md) · [install.sh](https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/install.sh)

## English

Claude Animation Skills is a collection of sixteen Claude Code skills (`/ps2`, `/sims`, `/roblox`, `/anthropic`, `/vox`, `/low-poly`, `/minecraft`, `/zach-3d-films`, `/kurzgesagt`, `/stick-figure`, `/graph`, and more) that turn short text prompts into local 1080×1920 30fps vertical MP4 reels without external footage.

### Features

- Compiles JSON scene specs into GSAP or Three.js HTML templates and renders 1080×1920 MP4 animations plus contact sheets with Instagram safe-area overlays via HyperFrames and FFmpeg.
- Bundles reusable scene part kits documented in each `SKILL.md` so Claude Code can either swap captions quickly or compose custom multi-object scenes.
- Supports full narrated explainer reels in `/stick-figure` and `/zach-3d-films` with offline local voice synthesis and word-level caption timing (`./install.sh --voice`, no voice API key required).

### Requirements

- macOS or Linux with `ffmpeg`, Node.js 18+, Python 3.9+, and Claude Code.
- Local voiceover setup (`./install.sh --voice`, ~1 GB) requires Python 3.10–3.13.

### Limitations

- Quick style skills render silent 1080×1920 MP4 clips by default; full voiceover and timed-caption workflows apply to `/stick-figure` and `/zach-3d-films` and typically span an interactive session.
- Windows support is partial (`/zach-d-films` provides `kit\setup.ps1` and older quick skills work in Git Bash, while the full suite is tested primarily on macOS and Linux).

### Getting started

Clone the repository and run `./install.sh` (plus `./install.sh --voice` if needed), or install via Claude Code's plugin marketplace (`/plugin marketplace add artemnovitckii/claude-animation-skills`), then invoke a skill such as `/ps2 grandma outruns the cops` inside Claude Code.

### Review and sources

- Recent activity: [2026-12-14 · Commit e225238](https://github.com/artemnovitckii/claude-animation-skills/commit/e225238a715e5533c0c8f1579eb159a2b849760a) (`Five new styles: ps2, sims, roblox, anthropic, vox; one looping previ…`).
- Star snapshot: [GitHub API](https://api.github.com/repos/artemnovitckii/claude-animation-skills) recorded 4504 stars at `2026-12-30T04:00:33.931885Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/README.md) · [install.sh](https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/install.sh)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:41.786738Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "claude-animation-skills",
    "name": "Claude Animation Skills",
    "repository": "artemnovitckii/claude-animation-skills",
    "repo_node_id": "R_kgDOVeqKbQ",
    "category": "media",
    "summary": {
      "zh-CN": "包含 16 种视觉风格的 Claude Code 本地动画技能集，基于 GSAP/Three.js、HyperFrames 与 FFmpeg 将创意渲染为 1080x1920 竖屏 MP4 短片。",
      "en": "Sixteen Claude Code animation skills rendering 1080x1920 vertical MP4 reels and narrated explainers locally with GSAP, Three.js, HyperFrames, and FFmpeg."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:41.786738Z",
        "en": "2026-12-30T04:00:41.786738Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为编码智能体提供 16 套即装即用的动画 SKILL.md 与本地 HTML/Three.js/FFmpeg 渲染管线，直接从提示词输出竖屏 MP4。",
        "en": "Equips coding agents with sixteen installable SKILL.md workflows and local GSAP/Three.js/FFmpeg build scripts that turn prompts into vertical MP4 animations."
      },
      "source_url": "https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/artemnovitckii/claude-animation-skills/commit/e225238a715e5533c0c8f1579eb159a2b849760a",
        "occurred_at": "2026-12-14T01:58:36Z",
        "reviewed_at": "2026-12-30T04:00:41.786738Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 e225238：新增 ps2、sims、roblox、anthropic、vox 五种动画风格及循环预览。",
          "en": "Commit e225238: Five new styles: ps2, sims, roblox, anthropic, vox; one looping preview."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/README.md"
      },
      {
        "title": "install.sh",
        "url": "https://github.com/artemnovitckii/claude-animation-skills/blob/e225238a715e5533c0c8f1579eb159a2b849760a/install.sh"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "vertical-reel-mp4-animation-rendering",
        "gsap-and-threejs-stylized-motion-templates",
        "offline-voiceover-timed-explainer-reels",
        "claude-code-animation-skill-pack"
      ],
      "inputs": [
        "natural-language-prompt",
        "json-yaml",
        "html-css"
      ],
      "outputs": [
        "video",
        "image",
        "audio"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "./install.sh",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "artemnovitckii/claude-animation-skills",
    "repo_node_id": "R_kgDOVeqKbQ",
    "stargazers_count": 4504,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:33.931885Z",
    "source_url": "https://api.github.com/repos/artemnovitckii/claude-animation-skills"
  }
}
```

</details>
