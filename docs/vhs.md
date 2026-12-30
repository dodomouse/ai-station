# VHS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[charmbracelet/vhs](https://github.com/charmbracelet/vhs)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 21669 |
| 评估时间 / Evaluated at | 2026-12-25T07:38:00Z |

## 中文

VHS 是 Charm 推出的开源声明式命令行终端录屏与演示视频生成工具（MIT 许可），通过纯文本 `.tape` 脚本驱动终端输入并自动渲染可复现的 GIF、MP4、WebM 或 PNG 帧序列。

它非常适合被 Codex、Gemini 等 AI 编程智能体直接调用：智能体只需编写声明式 `.tape` 脚本（定义输出格式、字体、按键输入、回车与停顿），再执行 `vhs demo.tape` 或运行官方 Docker 镜像，即可在无头环境下为 CLI 工具、TUI 应用与技术文档自动生成可版本管理的演示视频。

### 主要功能

- 声明式 `.tape` DSL：用简洁的纯文本指令（如 `Output demo.gif`、`Set FontSize`、`Type`、`Enter`、`Sleep`）描述完整终端交互过程。
- 多格式无头导出：单条命令即可渲染为 GIF、MP4、WebM 或 PNG 帧序列，适合集成到 CI 与自动化文档流程。
- 可复现演示脚本：`.tape` 文件可直接纳入 Git 版本控制，命令或输出变更后由人或智能体一键重录。
- 原生 CLI 与容器运行：支持本地 `vhs new demo.tape`、`vhs demo.tape` 以及 `ghcr.io/charmbracelet/vhs` Docker 镜像执行。

### 环境要求

- 需要 FFmpeg 以及 `ttyd` / Chromium（可通过 Homebrew、Nix、Scoop、Go 安装并管理，或直接使用官方 Docker 镜像）。
- 支持 macOS、Linux 与 Windows 平台。

### 使用限制

- 专注于终端/CLI 演示与 TUI 交互录制，不面向通用 2D/3D 矢量图形动画或复杂多轨时间轴合成。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 通过包管理器安装 VHS（含 FFmpeg 与 `ttyd`/Chromium 依赖），或直接准备 Docker 环境。
2. 运行 `vhs new demo.tape` 创建模板，或让 Codex / Gemini 编写包含 `Output`、`Set`、`Type`、`Enter`、`Sleep` 指令的 `.tape` 文件。
3. 执行 `vhs demo.tape`（或 `docker run --rm -v $PWD:/vhs ghcr.io/charmbracelet/vhs demo.tape`）生成目标 GIF、MP4 或 WebM 文件。

### 收录与来源

AI 任务用途已依据官方 README 与 GitHub 仓库元数据核对。Star 为 2026-12-25T07:37:00Z 的快照，数值 21669，达到总量 ≥1,000 条件。近期活动：[2026-12-16 · commit](https://github.com/charmbracelet/vhs/commit/7952ba1889d6a4349a1e70f4d5c2d00d731dad7a)。本次为文档复核，未安装或运行上游项目；该提交仅证明复核窗口内存在活动，不代表运行验证。仓库采用 MIT 许可，许可不作为准入条件。

- [Official README](https://github.com/charmbracelet/vhs/blob/main/README.md)
- [Release v2.0.1](https://github.com/charmbracelet/vhs/releases/tag/v2.0.1)

## English

VHS is an open-source, declarative CLI terminal demo recorder from Charm (MIT license) that turns plain-text `.tape` scripts into reproducible GIF, MP4, WebM, or PNG frame-sequence recordings.

It is directly scriptable by AI coding agents such as Codex and Gemini: an agent writes a `.tape` DSL file specifying output format, terminal settings, typed commands, keystrokes, and pauses, then runs `vhs demo.tape` or the official Docker image headlessly to generate version-controlled CLI and TUI demo videos for documentation and releases.

### Features

- Declarative `.tape` DSL: describe terminal sessions in plain text using commands such as `Output demo.gif`, `Set FontSize`, `Type`, `Enter`, and `Sleep`.
- Multi-format headless rendering: export GIF, MP4, WebM, or PNG frame sequences from a single command, suitable for CI and automated docs pipelines.
- Reproducible walkthroughs: `.tape` scripts live in Git alongside code so humans or agents can re-render demos whenever CLI behavior changes.
- Local CLI and Docker entrypoints: run `vhs new demo.tape`, `vhs demo.tape`, or `docker run --rm -v $PWD:/vhs ghcr.io/charmbracelet/vhs demo.tape`.

### Requirements

- FFmpeg and `ttyd` / Chromium (auto-managed or installed via Homebrew, Nix, Scoop, Go, or the official Docker image).
- Supports macOS, Linux, and Windows.

### Limitations

- Specialized for terminal/CLI demos and TUI recordings rather than general-purpose 2D/3D vector graphics or multi-track timeline compositing.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install VHS along with FFmpeg and `ttyd`/Chromium via your package manager, or use the official Docker image.
2. Run `vhs new demo.tape`—or have Codex / Gemini author a `.tape` script defining `Output`, `Set`, `Type`, `Enter`, and `Sleep` steps.
3. Execute `vhs demo.tape` (or `docker run --rm -v $PWD:/vhs ghcr.io/charmbracelet/vhs demo.tape`) to render the GIF, MP4, or WebM output.

### Review and sources

The documented AI task use was reviewed against the official README and GitHub repository metadata. The Star snapshot at 2026-12-25T07:37:00Z is 21669, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-16 · commit](https://github.com/charmbracelet/vhs/commit/7952ba1889d6a4349a1e70f4d5c2d00d731dad7a). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. The repository uses the MIT license; licensing is not an admission criterion.

- [Official README](https://github.com/charmbracelet/vhs/blob/main/README.md)
- [Release v2.0.1](https://github.com/charmbracelet/vhs/releases/tag/v2.0.1)

## Review evidence

本次依据 GitHub 官方文档与 API 快照复核，未安装或运行上游项目。

Reviewed against official GitHub documentation and API snapshots; upstream software was not installed or run.

- [GitHub activity](https://github.com/charmbracelet/vhs/commit/7952ba1889d6a4349a1e70f4d5c2d00d731dad7a) (2026-12-16T07:37:09Z)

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
    "id": "vhs",
    "name": "VHS",
    "repository": "charmbracelet/vhs",
    "repo_node_id": "R_kgDOHru5HQ",
    "category": "media",
    "summary": {
      "zh-CN": "声明式终端录屏 CLI 工具，通过纯文本 .tape 脚本在本地或 Docker 无头渲染 GIF、MP4 与 WebM 演示视频。",
      "en": "Declarative CLI terminal demo recorder that turns plain-text .tape scripts into GIF, MP4, and WebM videos locally or via Docker."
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
        "zh-CN": "以声明式 .tape 纯文本脚本和无头 CLI/Docker 入口渲染终端演示视频，可由 Codex、Gemini 等智能体直接编写与调用。",
        "en": "Renders reproducible terminal demo videos from plain-text .tape scripts via a headless CLI and Docker image, directly callable by Codex, Gemini, and other agents."
      },
      "source_url": "https://github.com/charmbracelet/vhs/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/charmbracelet/vhs/commit/7952ba1889d6a4349a1e70f4d5c2d00d731dad7a",
        "occurred_at": "2026-12-16T07:37:09Z",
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
        "url": "https://github.com/charmbracelet/vhs/blob/main/README.md"
      },
      {
        "title": "Release v2.0.1",
        "url": "https://github.com/charmbracelet/vhs/releases/tag/v2.0.1"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "docker-service"
      ],
      "capabilities": [
        "declarative-tape-terminal-recording",
        "headless-cli-demo-rendering",
        "gif-mp4-webm-frame-export",
        "ci-reproducible-tui-captures"
      ],
      "inputs": [
        "text",
        "source-code"
      ],
      "outputs": [
        "video",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "docker"
      ],
      "callable_entrypoint": "vhs demo.tape",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "charmbracelet/vhs",
    "repo_node_id": "R_kgDOHru5HQ",
    "stargazers_count": 21669,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:37:00Z",
    "source_url": "https://api.github.com/repos/charmbracelet/vhs"
  }
}
```

</details>
