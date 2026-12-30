# VoiceMode

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[mbailey/voicemode](https://github.com/mbailey/voicemode)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1545 |
| 评估时间 / Evaluated at | 2026-12-25T07:34:00Z |

## 中文

VoiceMode 是面向 AI 编程智能体的开源 MCP 服务器与命令行工具，结合本地离线 Kokoro TTS 与 Whisper.cpp STT，为 Claude Code、Codex、Gemini CLI 等支持 MCP 的智能体提供双向自然语音对话能力。

它帮助开发者直接通过麦克风与扬声器和编程智能体进行实时口头协作：通过 `uvx --from voice-mode voicemode-mcp-launcher` 暴露 MCP 工具并配合 `voicemode` CLI 管理本地语音服务，适用于交互式语音对话场景，而非批量渲染视频旁白音频文件。

### 主要功能

- MCP 语音服务接入：通过 `uvx --from voice-mode voicemode-mcp-launcher` 启动标准 MCP 服务器，可注册到 Claude Code、Codex、Gemini CLI 等任何支持 MCP 的智能体。
- 本地离线语音闭环：通过 `uvx voice-mode-install` 安装并管理本地 Kokoro TTS 与 Whisper.cpp STT 服务，实现离线语音播报与语音识别，无需强制依赖付费云端 API。
- 命令行管理入口：提供 `uvx --from voice-mode voicemode` CLI，用于检查配置、管理本地语音后端与辅助调试。
- 跨平台支持：覆盖 Linux、macOS、Windows（原生或 WSL）与 NixOS。

### 环境要求

- Python 3.10–3.14 与 `uv`。
- Linux、macOS、Windows（原生或 WSL）或 NixOS 系统。
- 进行交互式语音对话需配备麦克风与扬声器；离线运行需安装可选的本地 Kokoro TTS 与 Whisper.cpp 服务。

### 使用限制

- 核心定位是面向编程智能体的实时双向交互式语音对话（官方文档重点展示 Claude Code 插件体验），并非用于批量生成或渲染视频旁白音频文件。
- 未安装本地 Kokoro 与 Whisper.cpp 服务时，可选回退到 OpenAI API（需另配 API 密钥）。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 安装本地离线语音服务（Whisper.cpp 与 Kokoro）：`uvx voice-mode-install`。
2. 将 MCP 服务器接入智能体：
   - Claude Code 示例：`claude mcp add --scope user voicemode -- uvx --from voice-mode voicemode-mcp-launcher`
   - Codex、Gemini CLI 或其他支持 MCP 的智能体可将 `uvx --from voice-mode voicemode-mcp-launcher` 配置为 MCP 服务器命令。
3. 查看 CLI 子命令与帮助：`uvx --from voice-mode voicemode --help`。

### 收录与来源

AI 任务用途已依据官方 README 与 GitHub 仓库元数据核对。Star 为 2026-12-25T07:30:00Z 的快照，数值 1545，达到总量 ≥1,000 条件。近期活动：[2026-12-21 · commit](https://github.com/mbailey/voicemode/commit/bb81f351606125e8646342a548463c3fff5bf423)（同日发布 [v9.3.0](https://github.com/mbailey/voicemode/releases/tag/v9.3.0)）。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件（仓库标注 MIT）。

- [Official README](https://github.com/mbailey/voicemode/blob/master/README.md)
- [GitHub Repository](https://github.com/mbailey/voicemode)
- [Release v9.3.0](https://github.com/mbailey/voicemode/releases/tag/v9.3.0)

## English

VoiceMode is an open-source MCP server and CLI that adds two-way voice input and output to AI coding agents such as Claude Code, Codex, and Gemini CLI, backed by local offline Kokoro TTS and Whisper.cpp STT services.

It helps developers hold natural spoken conversations with coding agents through `uvx --from voice-mode voicemode-mcp-launcher` and manage local voice backends via the `voicemode` CLI. It is built for interactive two-way voice conversations rather than batch video narration file rendering.

### Features

- MCP server for coding agents: launches via `uvx --from voice-mode voicemode-mcp-launcher` so Claude Code, Codex, Gemini CLI, and other MCP-capable agents can speak and listen.
- Local offline speech stack: `uvx voice-mode-install` sets up local Kokoro TTS and Whisper.cpp STT services for offline two-way voice interaction without mandatory paid cloud APIs.
- CLI companion: `uvx --from voice-mode voicemode` provides command-line controls and diagnostics for local voice services.
- Multi-OS support: supports Linux, macOS, Windows (native or WSL), and NixOS.

### Requirements

- Python 3.10–3.14 and `uv`.
- Linux, macOS, Windows (native or WSL), or NixOS.
- A microphone and speakers for interactive voice conversations; optional local Kokoro TTS and Whisper.cpp services for offline operation.

### Limitations

- Designed primarily for interactive two-way spoken conversations with coding agents (with a Claude Code plugin highlighted in the README) rather than batch video narration rendering.
- Falls back to the optional OpenAI API if local Kokoro and Whisper.cpp services are not installed.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install local offline Whisper.cpp and Kokoro voice services: `uvx voice-mode-install`.
2. Register the MCP server with your coding agent:
   - Claude Code example: `claude mcp add --scope user voicemode -- uvx --from voice-mode voicemode-mcp-launcher`
   - Codex, Gemini CLI, or other MCP-capable agents can connect to `uvx --from voice-mode voicemode-mcp-launcher`.
3. Inspect CLI commands and options: `uvx --from voice-mode voicemode --help`.

### Review and sources

The documented AI task use was reviewed against the official README and GitHub repository metadata. The Star snapshot at 2026-12-25T07:30:00Z is 1545, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-21 · commit](https://github.com/mbailey/voicemode/commit/bb81f351606125e8646342a548463c3fff5bf423) (alongside [v9.3.0](https://github.com/mbailey/voicemode/releases/tag/v9.3.0) on the same day). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (MIT listed in repository).

- [Official README](https://github.com/mbailey/voicemode/blob/master/README.md)
- [GitHub Repository](https://github.com/mbailey/voicemode)
- [Release v9.3.0](https://github.com/mbailey/voicemode/releases/tag/v9.3.0)

## Review evidence

本次依据 GitHub API 元数据与官方 README 复核，未安装或运行上游项目。

Reviewed against GitHub API metadata and the official README; upstream software was not installed or run.

- [GitHub activity](https://github.com/mbailey/voicemode/commit/bb81f351606125e8646342a548463c3fff5bf423) (2026-12-21T01:14:11Z)
- [Official README](https://github.com/mbailey/voicemode/blob/master/README.md)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:34:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "voicemode",
    "name": "VoiceMode",
    "repository": "mbailey/voicemode",
    "repo_node_id": "R_kgDOO4MTNQ",
    "category": "media",
    "summary": {
      "zh-CN": "面向编程智能体的开源 MCP 服务器与命令行工具，结合本地离线 Kokoro TTS 与 Whisper.cpp STT，实现双向自然语音对话交互。",
      "en": "Open-source MCP server and CLI for coding agents combining local offline Kokoro TTS and Whisper.cpp STT for interactive two-way voice conversations."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:34:00Z",
        "en": "2026-12-25T07:34:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过标准 MCP 服务器（uvx --from voice-mode voicemode-mcp-launcher）与 CLI 为 Codex、Gemini CLI、Claude Code 等智能体接入本地离线 Kokoro TTS 与 Whisper.cpp STT 双向语音交互。",
        "en": "Connects Codex, Gemini CLI, Claude Code, and other MCP-capable agents to local offline Kokoro TTS and Whisper.cpp STT via a standard MCP server (uvx --from voice-mode voicemode-mcp-launcher) and CLI."
      },
      "source_url": "https://github.com/mbailey/voicemode/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/mbailey/voicemode/commit/bb81f351606125e8646342a548463c3fff5bf423",
        "occurred_at": "2026-12-21T01:14:11Z",
        "reviewed_at": "2026-12-25T07:34:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体提交，证明近三个日历月窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API commit establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/mbailey/voicemode/blob/master/README.md"
      },
      {
        "title": "GitHub Repository",
        "url": "https://github.com/mbailey/voicemode"
      },
      {
        "title": "Release v9.3.0",
        "url": "https://github.com/mbailey/voicemode/releases/tag/v9.3.0"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "mcp-server",
        "cli"
      ],
      "capabilities": [
        "two-way-agent-voice-chat",
        "local-kokoro-tts-playback",
        "local-whispercpp-stt-capture",
        "mcp-voice-tool-integration"
      ],
      "inputs": [
        "audio",
        "text"
      ],
      "outputs": [
        "audio",
        "text"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "cross-platform"
      ],
      "callable_entrypoint": "uvx --from voice-mode voicemode-mcp-launcher",
      "constraints": [
        "requires-hardware-device",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "mbailey/voicemode",
    "repo_node_id": "R_kgDOO4MTNQ",
    "stargazers_count": 1545,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:30:00Z",
    "source_url": "https://api.github.com/repos/mbailey/voicemode"
  }
}
```

</details>
