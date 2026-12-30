# Auto-Editor

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 6592 |
| 评估时间 / Evaluated at | 2026-12-25T07:38:00Z |

## 中文

Auto-Editor 是采用 Nim 编写的高速开源命令行视频自动剪辑工具（Unlicense 公有领域许可），可根据音频响度、画面运动和组合表达式自动完成静音裁剪、变速与时间轴导出。

它同时提供官方 Agent Skill（`npx skills add WyattBlue/auto-editor`）与可脚本化的 `auto-editor` CLI，方便 Codex、Gemini 等智能体直接安装技能或按规则调用命令行，对录屏、口播与教学素材自动去静音、调节奏，并导出成品视频或主流非线性剪辑软件时间轴 XML。

### 主要功能

- 官方 Agent Skill：支持通过 `npx skills add WyattBlue/auto-editor` 为智能体接入官方使用技能，降低参数拼写与表达式出错率。
- 基于规则的自动剪辑与变速：支持音频阈值、画面运动检测与组合表达式（如 `--edit '(or audio:0.03 motion:0.06)' --margin 0.2s`、`--edit motion:threshold=0.02 --margin 0.2sec`）以及多标签 `--edit:N` / `--when:N` 变速规则。
- 直接渲染成品视频：快速输出剪辑后的 MP4、MOV、MKV 视频文件，无需依赖云端 API。
- NLE 时间轴导出：可将自动剪辑结果导出为 Premiere Pro、DaVinci Resolve、Final Cut Pro 与 Shotcut 支持的时间轴 XML，便于人工二次精剪。

### 环境要求

- 使用预编译二进制或包管理器安装（Nim 实现，内置或链接 FFmpeg 库）。
- 支持 macOS、Linux 与 Windows 平台。

### 使用限制

- 聚焦于对已有视频素材进行自动裁剪、节奏优化、变速与时间轴装配，不用于从零生成 2D/3D 矢量图形或程序化动画场景。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 安装 `auto-editor` 二进制或发行包；如需接入智能体工作流，运行 `npx skills add WyattBlue/auto-editor` 安装官方 Agent Skill。
2. 对素材执行默认自动剪辑：`auto-editor path/to/video.mp4`。
3. 按需组合音频与运动规则，例如 `auto-editor example.mp4 --edit motion:threshold=0.02 --margin 0.2sec` 或 `auto-editor video.mp4 --edit '(or audio:0.03 motion:0.06)' --margin 0.2s`，导出渲染视频或 NLE 时间轴 XML。

### 收录与来源

AI 任务用途已依据官方 README 与 GitHub 仓库元数据核对。Star 为 2026-12-25T07:37:00Z 的快照，数值 6592，达到总量 ≥1,000 条件。近期活动：[2026-12-23 · commit](https://github.com/WyattBlue/auto-editor/commit/bea88b27e1408c196db0752a461e7fc57f4c0ead)。本次为文档复核，未安装或运行上游项目；该提交仅证明复核窗口内存在活动，不代表运行验证。仓库采用 Unlicense 许可，许可不作为准入条件。

- [Official README](https://github.com/WyattBlue/auto-editor/blob/master/README.md)
- [Official website](https://auto-editor.com)
- [Release 31.13.0](https://github.com/WyattBlue/auto-editor/releases/tag/31.13.0)

## English

Auto-Editor is a fast, open-source command-line tool written in Nim (The Unlicense) for automated video editing—cutting silence or low-motion segments, applying speed-ramping, and exporting editable timelines.

It ships both an official Agent Skill (`npx skills add WyattBlue/auto-editor`) and a scriptable `auto-editor` CLI, allowing agents such as Codex and Gemini to automatically trim recordings, adjust pacing via audio/motion expressions, and export rendered video files or NLE timeline XMLs locally without paid APIs.

### Features

- Official Agent Skill: installable via `npx skills add WyattBlue/auto-editor` so coding agents can invoke Auto-Editor expressions reliably.
- Rule-driven cutting and speed-ramping: supports audio, motion, and compound expressions (such as `--edit '(or audio:0.03 motion:0.06)' --margin 0.2s` and `--edit motion:threshold=0.02 --margin 0.2sec`) as well as multi-label `--edit:N` / `--when:N` rules.
- Direct video rendering: outputs rendered MP4, MOV, or MKV videos locally using Nim and FFmpeg libraries.
- NLE timeline export: exports Premiere Pro, DaVinci Resolve, Final Cut Pro, and Shotcut timeline XML files for further manual editing.

### Requirements

- Prebuilt binaries or package installation (written in Nim with bundled or linked FFmpeg libraries).
- Supports macOS, Linux, and Windows.

### Limitations

- Focused on automated cutting, pacing, speed-ramping, and timeline assembly of existing footage rather than generating scratch 2D/3D vector graphics.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install the `auto-editor` CLI binary or package; for agent workflows, add the official skill with `npx skills add WyattBlue/auto-editor`.
2. Run a default silence-trimming pass with `auto-editor path/to/video.mp4`.
3. Customize cutting or speed-ramping with expressions such as `auto-editor example.mp4 --edit motion:threshold=0.02 --margin 0.2sec` or `auto-editor video.mp4 --edit '(or audio:0.03 motion:0.06)' --margin 0.2s`, exporting either rendered video or NLE timeline XML.

### Review and sources

The documented AI task use was reviewed against the official README and GitHub repository metadata. The Star snapshot at 2026-12-25T07:37:00Z is 6592, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-23 · commit](https://github.com/WyattBlue/auto-editor/commit/bea88b27e1408c196db0752a461e7fc57f4c0ead). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. The repository uses The Unlicense; licensing is not an admission criterion.

- [Official README](https://github.com/WyattBlue/auto-editor/blob/master/README.md)
- [Official website](https://auto-editor.com)
- [Release 31.13.0](https://github.com/WyattBlue/auto-editor/releases/tag/31.13.0)

## Review evidence

本次依据 GitHub 官方文档与 API 快照复核，未安装或运行上游项目。

Reviewed against official GitHub documentation and API snapshots; upstream software was not installed or run.

- [GitHub activity](https://github.com/WyattBlue/auto-editor/commit/bea88b27e1408c196db0752a461e7fc57f4c0ead) (2026-12-23T09:02:06Z)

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
    "id": "auto-editor",
    "name": "Auto-Editor",
    "repository": "WyattBlue/auto-editor",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjAxMTcyNDg=",
    "category": "media",
    "summary": {
      "zh-CN": "高速 Nim 命令行自动视频剪辑工具，自带官方 Agent Skill，支持静音/运动裁剪、变速与 NLE 时间轴 XML 导出。",
      "en": "Fast Nim CLI for automated silence/motion cutting, speed-ramping, and NLE timeline XML export, shipping an official Agent Skill."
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
        "zh-CN": "提供官方 Agent Skill（npx skills add WyattBlue/auto-editor）与规则化 CLI，支持智能体自动完成视频静音/运动剪辑、变速及 NLE 时间轴导出。",
        "en": "Ships an official Agent Skill (npx skills add WyattBlue/auto-editor) and rule-driven CLI enabling agents to automate silence/motion cutting, speed-ramping, and NLE timeline export."
      },
      "source_url": "https://github.com/WyattBlue/auto-editor/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/WyattBlue/auto-editor/commit/bea88b27e1408c196db0752a461e7fc57f4c0ead",
        "occurred_at": "2026-12-23T09:02:06Z",
        "reviewed_at": "2026-12-25T07:38:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的提交活动，证明近 3 个日历月复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub commit establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/WyattBlue/auto-editor/blob/master/README.md"
      },
      {
        "title": "Official website",
        "url": "https://auto-editor.com"
      },
      {
        "title": "Release 31.13.0",
        "url": "https://github.com/WyattBlue/auto-editor/releases/tag/31.13.0"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "audio-silence-and-motion-video-cutting",
        "boolean-expression-speed-ramping",
        "direct-mp4-mov-mkv-rendering",
        "premiere-resolve-fcp-xml-timeline-export"
      ],
      "inputs": [
        "video",
        "audio"
      ],
      "outputs": [
        "video",
        "json-yaml"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows",
        "cross-platform"
      ],
      "callable_entrypoint": "auto-editor path/to/video.mp4",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "WyattBlue/auto-editor",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjAxMTcyNDg=",
    "stargazers_count": 6592,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:37:00Z",
    "source_url": "https://api.github.com/repos/WyattBlue/auto-editor"
  }
}
```

</details>
