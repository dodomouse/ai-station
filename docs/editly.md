# editly

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[mifi/editly](https://github.com/mifi/editly)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 5692 |
| 评估时间 / Evaluated at | 2026-12-25T07:38:00Z |

## 中文

editly 是面向命令行与 Node.js 的开源声明式视频合成与编辑工具（MIT 许可），通过 JSON5 配置文件将视频片段、幻灯片、标题字幕、GL 转场、自定义 Canvas/Shader 图层与音频混音组装为成品视频。

它对 Codex、Gemini 等 AI 智能体十分友好：智能体只需生成一份声明式 JSON5 规格文件（定义镜头、标题、GL 转场、Fabric.js/Canvas 或 Shadertoy 图层以及音轨闪避），再调用 `editly spec.json5` CLI 或 Node.js ESM API，即可在本地自动渲染多种画幅的 MP4 与 GIF。

### 主要功能

- 声明式 JSON5 视频规格：用单个 JSON5 文件描述镜头队列、幻灯片、标题、字幕、叠加层与时间控制，便于程序化与智能体生成。
- 丰富视觉图层与 GL 转场：内置 OpenGL 转场特效，并支持自定义 HTML5 Canvas、Fabric.js 与 Shadertoy 着色器图层。
- 音频混音与闪避：支持背景音乐混音、音轨叠加与人声优先闪避（audio ducking）。
- 多画幅与自动适配：支持导出 MP4、GIF 及自定义宽高比（如 16:9、9:16、1:1）并自动加黑边适配（auto-letterboxing）。
- 双入口调用：提供全局命令行 `editly spec.json5` 以及 Node.js ESM 接口 `import editly from 'editly'`。

### 环境要求

- 需要 Node.js（仅支持 ESM 模块）以及位于 `PATH` 中的 `ffmpeg` 与 `ffprobe`。
- 在无头 Linux 环境中运行需要配置 `headless-gl` 与 `xvfb` 等系统依赖。

### 使用限制

- 上游提交节奏较慢（默认分支最近一次提交在 2025-02-20），2026 年第四季度活跃记录体现为社区 issue 活动（如 2026-12-03 的 issue #337 指出了依赖项安全公告）。
- 原生 `gl` / `canvas` 模块在较新版本的 Node.js 上可能需要本地编译工具链。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 确保系统 `PATH` 已安装 `ffmpeg` 和 `ffprobe`，并通过 `npm i -g editly`（或在 ESM 项目中局部安装）安装 editly。
2. 编写或让 Codex / Gemini 生成 `spec.json5`，配置片段、标题、GL 转场、Canvas/Shadertoy 图层与音频轨道。
3. 运行 `editly spec.json5` 或在 Node.js 脚本中调用 `import editly from 'editly'` 导出 MP4 或 GIF 视频。

### 收录与来源

AI 任务用途已依据官方 README 与 GitHub 仓库元数据核对。Star 为 2026-12-25T07:37:00Z 的快照，数值 5692，达到总量 ≥1,000 条件。近期活动：[2026-12-03 · issue](https://github.com/mifi/editly/issues/337)。本次为文档复核，未安装或运行上游项目；该 issue 仅证明复核窗口内存在活动，不代表运行验证。仓库采用 MIT 许可，许可不作为准入条件。

- [Official README](https://github.com/mifi/editly/blob/master/README.md)
- [Issue #337 (dependency advisories review)](https://github.com/mifi/editly/issues/337)

## English

editly is an open-source, declarative command-line video editing tool and Node.js library (MIT license) that assembles clips, slides, titles, subtitles, GL transitions, custom Canvas/Shader layers, and mixed audio from a JSON5 specification.

It gives agents such as Codex and Gemini a simple, declarative JSON5-to-video interface: an agent writes a spec describing clips, slides, titles, OpenGL transitions, Canvas/Fabric.js or Shadertoy layers, and audio ducking, then runs `editly spec.json5` or invokes the Node.js ESM API to render MP4 or GIF outputs locally.

### Features

- Declarative JSON5 specs: define clips, slides, titles, subtitles, overlays, and pacing in a single JSON5 file that is easy for agents to generate and diff.
- Rich visual layers and transitions: supports OpenGL transitions plus custom HTML5 Canvas, Fabric.js, and Shadertoy layers.
- Audio mixing and ducking: combine clip audio with background tracks and automatic audio ducking.
- Multi-aspect export: render MP4, GIF, and custom aspect ratios (16:9, 9:16, 1:1) with automatic letterboxing.
- CLI and Node.js ESM API: run directly via `editly spec.json5` or programmatically via `import editly from 'editly'`.

### Requirements

- Node.js (ESM-only) with `ffmpeg` and `ffprobe` available on `PATH`.
- Headless Linux environments require `headless-gl` and `xvfb` system dependencies.

### Limitations

- Upstream commit cadence is slow (last default-branch commit was 2025-02-20); Q4 2026 activity is community issue tracking (for example, issue #337 on 2026-12-03 noting dependency security advisories).
- Native `gl` and `canvas` dependencies may require native build tools on newer Node.js versions.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Ensure `ffmpeg` and `ffprobe` are on your `PATH`, then install editly globally with `npm i -g editly` (or locally in an ESM Node.js project).
2. Author—or have Codex / Gemini generate—a declarative `spec.json5` defining clips, slides, titles, GL transitions, Canvas/Shadertoy layers, and audio mixing.
3. Run `editly spec.json5` via the CLI or call `import editly from 'editly'` in Node.js to render MP4 or GIF output.

### Review and sources

The documented AI task use was reviewed against the official README and GitHub repository metadata. The Star snapshot at 2026-12-25T07:37:00Z is 5692, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-03 · issue](https://github.com/mifi/editly/issues/337). This is a documentation review; the upstream software was not installed or run. The cited issue establishes activity within the review window, not runtime validation. The repository uses the MIT license; licensing is not an admission criterion.

- [Official README](https://github.com/mifi/editly/blob/master/README.md)
- [Issue #337 (dependency advisories review)](https://github.com/mifi/editly/issues/337)

## Review evidence

本次依据 GitHub 官方文档与 API 快照复核，未安装或运行上游项目。

Reviewed against official GitHub documentation and API snapshots; upstream software was not installed or run.

- [GitHub activity](https://github.com/mifi/editly/issues/337) (2026-12-03T01:23:04Z)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:38:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "editly",
    "name": "editly",
    "repository": "mifi/editly",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTU5NDA5Mzk=",
    "category": "media",
    "summary": {
      "zh-CN": "声明式 JSON5 视频合成 CLI 与 Node.js 库，支持 GL 转场、标题、Canvas/Shadertoy 图层与音频闪避，导出 MP4/GIF。",
      "en": "Declarative JSON5 CLI and Node.js ESM library for programmatic MP4/GIF video assembly with GL transitions, titles, Canvas/Shadertoy layers, and audio ducking."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:38:00Z",
        "en": "2026-12-25T07:38:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "以声明式 JSON5 规格与 CLI/Node.js ESM 接口组装转场、字幕、Canvas/Shadertoy 图层与音频，适合智能体程序化生成短视频与演示片。",
        "en": "Assembles clips, transitions, titles, Canvas/Shadertoy layers, and audio from declarative JSON5 specs via CLI or Node.js ESM API, ideal for agent-driven programmatic video generation."
      },
      "source_url": "https://github.com/mifi/editly/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/mifi/editly/issues/337",
        "occurred_at": "2026-12-03T01:23:04Z",
        "reviewed_at": "2026-12-25T07:38:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的社区 issue 活动，证明近 3 个日历月复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub issue establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/mifi/editly/blob/master/README.md"
      },
      {
        "title": "Issue #337",
        "url": "https://github.com/mifi/editly/issues/337"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "declarative-video-assembly",
        "opengl-scene-transitions",
        "canvas-shader-compositing",
        "audio-mixing-ducking",
        "multi-aspect-ratio-export"
      ],
      "inputs": [
        "json-yaml",
        "video",
        "image",
        "audio"
      ],
      "outputs": [
        "video",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "editly spec.json5",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "mifi/editly",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTU5NDA5Mzk=",
    "stargazers_count": 5692,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:37:00Z",
    "source_url": "https://api.github.com/repos/mifi/editly"
  }
}
```

</details>
