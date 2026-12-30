# Cinetic

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4175 |
| 评估时间 / Evaluated at | 2026-12-19T04:00:18.774084Z |

## 中文

Cinetic v3 是面向编码智能体的动效设计 skill。给智能体一个关于发布、功能演示、产品更新或讲解的 brief，Cinetic Studio 帮助其编写脚本、制作动画、配乐剪辑并检查导出，交付影片与可修改的源码。

它帮助 AI 完成动效创作任务：从脚本到镜头、排版、合成效果与导出检查都有对应指引。

### 主要功能

- Studio 按 brief 协助写脚本、动画、配乐与导出检查；默认横版 1920×1080、60 fps，可指定其他尺寸与时长。
- 提供发布方向、定时脚本排练、字形与动效、八种合成效果、配乐试听、节奏复核与导出检查等指引与可运行示例。
- 可通过 Codex 与 Claude Code 插件安装，插件包含 Studio 与 Cinetic 2 Remotion kit。
- 提供 `examples/jump`、`examples/launch`、`examples/loop` 等示例与 field guide。

### 环境要求

- 必需：一个编码智能体，以及 Studio skill（`npx skills add Leonxlnx/cinetic --skill cinetic-studio`，或复制 `skills/cinetic-studio` 到智能体 skills 目录）。
- 可选（仅本地渲染需要）：Python 3.10+、带 libx264 与 ffprobe 的 FFmpeg；完整依赖可 `python -m pip install numpy scipy skia-python uharfbuzz opencv-python-headless`。也可使用自有 renderer，基础 skill 安装不自动包含这些本地工具。
- 声音素材按各自许可提供，需要在影片中按要求署名。

### 使用限制

- 默认输出为 1920×1080、60 fps，其他规格须在 brief 中明确。
- Studio 音效目录链接的文件遵循各自条款，需逐条检查并署名。
- 发布影片与第三方素材与 skill 包分离，不包含在 skill 内。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 任选一种方式安装 Studio：`npx skills add Leonxlnx/cinetic --skill cinetic-studio`，或复制 `skills/cinetic-studio`，或使用 v3 发布包。
2. 在 Codex CLI（`codex plugin marketplace add Leonxlnx/cinetic`、`codex plugin add cinetic@cinetic`）或 Claude Code（`/plugin marketplace add Leonxlnx/cinetic`、`/plugin install cinetic@cinetic`）中启用插件。
3. 按 [field guide](https://github.com/Leonxlnx/cinetic/blob/main/docs/studio.md) 给出 brief，让智能体使用 `$cinetic-studio` 生成影片；本地渲染时再安装可选依赖。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-19T04:00:18.774084Z 的快照，总 Star 达到 ≥1000 条件。

近期活动：[2026-12-16 · commit](https://github.com/Leonxlnx/cinetic/commit/ba59853731b5c1a8053fcdc979120f62921ce040)，展示影片并随附 Codex 插件，位于复核窗口内。

本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

- [Official README](https://github.com/Leonxlnx/cinetic/blob/main/README.md)

## English

Cinetic v3 is a motion design skill for coding agents. Give an agent a brief for a launch, feature demo, product update, or explainer, and Cinetic Studio helps write the script, animate the artwork, cut to music, and check the export, delivering the film and editable code.

It helps AI complete motion design tasks, with guidance from script and shots to typography, compositing effects, and export checks.

### Features

- Studio helps script, animate, score, and check exports from a brief; default 1920×1080 at 60 fps, with other sizes and runtimes specifiable.
- Provides launch direction, timed script rehearsal, type and motion, eight compositing effects, a local listening room, pace review, and export checks with runnable examples.
- Installable as Codex and Claude Code plugins that include Studio and the Cinetic 2 Remotion kit.
- Ships examples (`examples/jump`, `examples/launch`, `examples/loop`) and a field guide.

### Requirements

- Required: a coding agent plus the Studio skill (`npx skills add Leonxlnx/cinetic --skill cinetic-studio`, or copy `skills/cinetic-studio` into the agent's skills directory).
- Optional (local rendering only): Python 3.10+ and FFmpeg with libx264 and ffprobe; full dependencies via `python -m pip install numpy scipy skia-python uharfbuzz opencv-python-headless`. A custom renderer may be used; basic skill installation does not include these local tools.
- Sound recordings are under their own terms and require attribution where specified.

### Limitations

- Default output is 1920×1080 at 60 fps; other specs must be stated in the brief.
- Sound catalog files follow their own licenses and require per-recording checks and attribution.
- The launch film and third-party assets are separate from the skill package.
- This is a documentation review; the upstream project was not installed or run.

### Getting started

1. Install Studio via `npx skills add Leonxlnx/cinetic --skill cinetic-studio`, by copying `skills/cinetic-studio`, or from the v3 release bundle.
2. Enable the plugin in Codex CLI (`codex plugin marketplace add Leonxlnx/cinetic`, `codex plugin add cinetic@cinetic`) or Claude Code (`/plugin marketplace add Leonxlnx/cinetic`, `/plugin install cinetic@cinetic`).
3. Follow the [field guide](https://github.com/Leonxlnx/cinetic/blob/main/docs/studio.md) to give a brief and have the agent use `$cinetic-studio`; install optional dependencies only for local rendering.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-19T04:00:18.774084Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-16 · commit](https://github.com/Leonxlnx/cinetic/commit/ba59853731b5c1a8053fcdc979120f62921ce040), showing how a film is made and shipping the Codex plugin, within the review window.

This is a documentation review; the upstream project was not installed or run. Licensing is not an admission criterion.

- [Official README](https://github.com/Leonxlnx/cinetic/blob/main/README.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/Leonxlnx/cinetic/commit/ba59853731b5c1a8053fcdc979120f62921ce040) (2026-12-16T09:24:39Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-19T04:00:18.774084Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "leonxlnx-cinetic",
    "name": "Cinetic",
    "repository": "Leonxlnx/cinetic",
    "repo_node_id": "R_kgDOUxXGPw",
    "category": "media",
    "summary": {
      "zh-CN": "面向编码智能体的动效设计技能（$cinetic-studio）与插件，从简报覆盖脚本节奏、字形合成、配乐剪辑及带可编辑源码的 1080p60 影片导出。",
      "en": "Motion-design skill ($cinetic-studio) and Codex/Claude plugin guiding agents from a brief through timed scripts, kinetic typography, audio pacing, and 1080p60 rendering."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-19T04:00:18.774084Z",
        "en": "2026-12-19T04:00:18.774084Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向编码智能体的动效设计 skill，让 AI 根据 brief 生成带可编辑源码的影片。",
        "en": "A motion design skill for coding agents that turns a brief into a film with editable source code."
      },
      "source_url": "https://github.com/Leonxlnx/cinetic/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Leonxlnx/cinetic/commit/ba59853731b5c1a8053fcdc979120f62921ce040",
        "occurred_at": "2026-12-16T09:24:39Z",
        "reviewed_at": "2026-12-19T04:00:18.774084Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/Leonxlnx/cinetic/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "ide-plugin"
      ],
      "capabilities": [
        "brief-to-motion-film-authoring",
        "timed-script-and-soundtrack-pacing",
        "kinetic-typography-and-compositing",
        "editable-python-skia-remotion-source",
        "export-verification-checks"
      ],
      "inputs": [
        "natural-language-prompt",
        "text",
        "audio"
      ],
      "outputs": [
        "video",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx skills add Leonxlnx/cinetic --skill cinetic-studio",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Leonxlnx/cinetic",
    "repo_node_id": "R_kgDOUxXGPw",
    "stargazers_count": 4175,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-19T04:00:18.774084Z",
    "source_url": "https://api.github.com/repos/Leonxlnx/cinetic"
  }
}
```

</details>
