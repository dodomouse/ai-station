# anarlog

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[fastrepl/anarlog](https://github.com/fastrepl/anarlog)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 文档与效率 / Documents and productivity |
| 状态 / Status | 已收录 / Included |
| Star | 13343 |
| 评估时间 / Evaluated at | 2026-12-23T04:00:24.232094Z |

## 中文

anarlog 是本地优先的开源 AI 会议记事本，作为 Granola 的开源替代，不派机器人加入通话：直接采集设备音频，可在本机转写，并把笔记保存在本地 SQLite 数据库中。

它将转写与总结/对话模型分离，帮助 AI 在保护本地数据前提下完成会议转写、摘要、标题生成与问答；附带的 CLI 与本地 MCP 服务可让代理直接读取本地会议库。

### 主要功能

- 无机器人入会：从设备采集音频，不出现在参会者列表中；录音与转写保存在本地文件与 SQLite，可随时导出 Markdown。
- 可选本地或自带模型：转写支持 Apple Silicon 上的 Soniqo/Apple Speech 实时转写，以及 Apple Silicon、Windows、Linux 上的内置 Whisper 批量转写；摘要与对话可选本地模型服务器（如 Ollama、LM Studio）、自带 API 密钥的提供方或符合条件的 Apple Intelligence。
- `anarlog` 命令同时是 CLI 与本地 MCP 服务器，读取桌面应用本地数据库，供代理搜索与读取会议，不开放端口也不向 Anarlog 服务器发送会议数据。
- 2.0 版以 Rust/GPUI 原生界面替代 Tauri 与系统 WebView，沿用同一本地 SQLite 数据库。

### 环境要求

- 基础必需：按平台安装桌面应用。macOS 15 及以上（Apple Silicon 或 Intel）用 `brew install --cask anarlog` 或官网 DMG；Linux Debian/Ubuntu 可用签名 APT 仓库（Beta），AppImage、`.deb`、Arch PKGBUILD 为 Beta；Windows x64 安装包或 Microsoft Store 为 Beta；GitHub Releases 提供各构建与 SHA-256 校验值。
- 按转写方式所需的硬件/环境：实时设备端转写（Soniqo、Apple Speech）需要受支持的 Apple Silicon Mac；内置 Whisper 批量转写可在 Apple Silicon、Windows 与 Linux 上运行（x86-64 需支持 AVX2、FMA、F16C、BMI2 的 CPU）；Intel Mac 需另配本地转写服务器或自选提供方。
- 按所选 AI 方式配置的凭据：本地模型或自带 API 密钥无需 Anarlog 账户；仅在使用托管 AI、CloudSync 与分享等 Pro 功能时需要相应账户或订阅，且并非所有提供方密钥都需要配置。
- 仅 CLI/MCP 可选安装：可从桌面应用 Settings → Integrations → Advanced → CLI & MCP 安装；Mac App Store 版本不包含该可执行文件，需按官方 README 从源码 `cargo install --locked --path apps/cli` 构建。
- 仅源码开发需要：Node.js 22+、pnpm 11.1.1、相应 Rust toolchain、process-compose 1.122.0+；Apple Silicon 编译 MLX shader 库还需带 Metal Toolchain 的 Xcode；Debian/Ubuntu 可用 `bash scripts/setup-linux.sh`。托管 AI、CloudSync、认证、计费与集成还需可选本地服务及配置。

### 使用限制

- 无机器人入会意味着无法替用户参加其未加入的会议；Linux 与 Windows 构建处于 Beta。
- 项目声明没有 SOC 2、ISO 27001 或 HIPAA 认证；可选 Anarlog Cloud 运行在 US；Pro 默认开启 CloudSync（加密设置完成后启动），可在 Settings → Sync 关闭。
- 内置 Whisper 在 Apple Silicon、Windows、Linux 为批量转写而非实时；Intel Mac 的依赖条件如上。
- 本地开发中的网站与桌面应用无需密钥即可启动，但完整托管后端功能需要可选配置。本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在 macOS 15+ 执行 `brew install --cask anarlog`，或按[下载页](https://anarlog.so/download)与 [Install 表](https://github.com/fastrepl/anarlog/blob/main/README.md)选择对应平台安装包。
2. 按[快速入门](https://docs.anarlog.so/quickstart)录制首次会议，在 Settings → Voice 与 Settings → Intelligence 中选择本机转写、本地模型服务器或自带 API 提供方（如需托管 AI 再配置 Pro/云）。
3. 如需代理访问会议记录，在直接下载版的 Settings → Integrations 中安装 CLI，并按 [MCP for agents](https://docs.anarlog.so/agents/mcp) 在 MCP 客户端配置 `anarlog mcp` 标准输入输出服务。

### 收录与来源

Star 快照 13343（2026-12-23T04:00:24.232094Z），满足总量 ≥1,000 条件；近期活动：[2026-12-23 · commit](https://github.com/fastrepl/anarlog/commit/471ae40cd0008f0091ba1fe2f92b6c52120d3787)（在 bot-free 本地转写回答中写明 Anarlog 名称 #9224）。许可不作为准入条件。

- [Official README](https://github.com/fastrepl/anarlog/blob/main/README.md)
- [Documentation](https://docs.anarlog.so)
- [Download](https://anarlog.so/download)

## English

anarlog is a local-first, open-source AI meeting notepad and Granola alternative. No bot joins the call: it captures device audio, can transcribe on your machine, and keeps notes in a local SQLite database.

It separates transcription from the language model used for summaries and chat, helping AI produce transcripts, summaries, titles, and answers while keeping data local. Its CLI and local MCP server let agents read the local meeting database.

### Features

- Bot-free capture from device audio with nothing added to the participant list; notes and transcripts live in local SQLite and files, with Markdown export.
- Optional local or bring-your-own AI: live Soniqo or Apple Speech transcription on supported Apple Silicon Macs, built-in Whisper batch transcription on Apple Silicon, Windows, and Linux, plus Ollama/LM Studio local servers, your own API key, or eligible Apple Intelligence for summaries and chat.
- The `anarlog` executable is both a CLI and a local MCP server that reads the desktop app's local database so agents can search and read meetings; it opens no port and sends no meeting data to Anarlog's servers.
- Version 2.0 replaces the Tauri and system WebView shell with a native Rust/GPUI UI while keeping the same local SQLite database.

### Requirements

- Base requirement: desktop app per platform. macOS 15+ (Apple Silicon or Intel) via `brew install --cask anarlog` or DMG; Linux Debian/Ubuntu signed APT repository (Beta), AppImage, `.deb`, and Arch PKGBUILD (Beta); Windows x64 installer or Microsoft Store (Beta). GitHub Releases provide builds with SHA-256 checksums.
- Hardware and runtime depend on the transcription route: live on-device transcription (Soniqo, Apple Speech) needs a supported Apple Silicon Mac; built-in Whisper batch transcription runs on Apple Silicon, Windows, and Linux (x86-64 CPU needs AVX2, FMA, F16C, BMI2); Intel Macs need a local transcription server or a chosen provider.
- Credentials depend on the chosen AI route: local models or your own API key need no Anarlog account; hosted AI, CloudSync, and sharing are Pro features requiring the corresponding account or subscription, and you do not need every provider key.
- Optional CLI/MCP install: available from Settings → Integrations → Advanced → CLI & MCP in direct-download builds. The Mac App Store build does not include it; build from source with `cargo install --locked --path apps/cli` per the README.
- Source development only: Node.js 22+, pnpm 11.1.1, the specified Rust toolchains, and process-compose 1.122.0+; Apple Silicon MLX shader compilation also needs Xcode with the Metal Toolchain. On Debian/Ubuntu, `bash scripts/setup-linux.sh` installs toolchains and system packages. Hosted AI, CloudSync, auth, billing, and integrations need additional optional local services and configuration.

### Limitations

- With no bot joining calls, anarlog cannot attend a meeting you skip; Linux and Windows builds are Beta.
- The project claims no SOC 2, ISO 27001, or HIPAA certification, and its optional Anarlog Cloud runs in the US. CloudSync is on by default for Pro once encryption setup finishes and can be turned off in Settings → Sync.
- Built-in Whisper provides batch rather than live transcription on Apple Silicon, Windows, and Linux; Intel Macs have the extra requirement noted above.
- The local-first desktop app and website start without secrets, while a full hosted backend needs optional configuration. This is a documentation review; the upstream software was not installed or run.

### Getting started

1. On macOS 15+, run `brew install --cask anarlog`, or pick a matching package from the [download page](https://anarlog.so/download) and the [Install table](https://github.com/fastrepl/anarlog/blob/main/README.md).
2. Follow the [quickstart](https://docs.anarlog.so/quickstart) to record your first meeting, then choose on-device transcription, a local model server, or your own API provider under Settings → Voice and Settings → Intelligence (configure Pro or cloud only if you want hosted AI).
3. To let agents access meetings, install the CLI from Settings → Integrations in a direct-download build and configure `anarlog mcp` over stdio per [MCP for agents](https://docs.anarlog.so/agents/mcp).

### Review and sources

Star snapshot 13343 at 2026-12-23T04:00:24.232094Z, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-23 · commit](https://github.com/fastrepl/anarlog/commit/471ae40cd0008f0091ba1fe2f92b6c52120d3787), naming Anarlog in the bot-free local transcription answer (#9224). Licensing is not an admission criterion.

- [Official README](https://github.com/fastrepl/anarlog/blob/main/README.md)
- [Documentation](https://docs.anarlog.so)
- [Download](https://anarlog.so/download)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/fastrepl/anarlog/commit/471ae40cd0008f0091ba1fe2f92b6c52120d3787) (2026-12-23T01:48:47Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T04:00:24.232094Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "anarlog",
    "name": "anarlog",
    "repository": "fastrepl/anarlog",
    "repo_node_id": "R_kgDONa1RRQ",
    "category": "productivity",
    "summary": {
      "zh-CN": "本地优先的开源会议 AI 记事本，无机器人入会，支持设备端转写、本地 SQLite 存储与 CLI/MCP 供代理检索会议记录。",
      "en": "Local-first open-source AI meeting notepad with bot-free device audio capture, on-device transcription, local SQLite notes, and a CLI/MCP server for agents."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T04:00:24.232094Z",
        "en": "2026-12-23T04:00:24.232094Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "本地优先的开源会议 AI 记事本，无机器人入会，支持设备端转写、本地 SQLite 存储与 CLI/MCP 供代理检索会议记录。",
        "en": "Local-first open-source AI meeting notepad with bot-free device audio capture, on-device transcription, local SQLite notes, and a CLI/MCP server for agents."
      },
      "source_url": "https://github.com/fastrepl/anarlog/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/fastrepl/anarlog/commit/471ae40cd0008f0091ba1fe2f92b6c52120d3787",
        "occurred_at": "2026-12-23T01:48:47Z",
        "reviewed_at": "2026-12-23T04:00:24.232094Z",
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
        "url": "https://github.com/fastrepl/anarlog/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "documents-office-publishing",
      "interfaces": [
        "desktop-app",
        "cli",
        "mcp-server"
      ],
      "capabilities": [
        "bot-free-device-audio-capture",
        "on-device-speech-transcription",
        "local-sqlite-meeting-notebook",
        "mcp-meeting-search-and-retrieval",
        "markdown-meeting-note-export"
      ],
      "inputs": [
        "audio",
        "natural-language-prompt"
      ],
      "outputs": [
        "markdown",
        "text",
        "sql-tabular-data"
      ],
      "platforms": [
        "macos",
        "apple-silicon",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "anarlog mcp",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "fastrepl/anarlog",
    "repo_node_id": "R_kgDONa1RRQ",
    "stargazers_count": 13343,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T04:00:24.232094Z",
    "source_url": "https://api.github.com/repos/fastrepl/anarlog"
  }
}
```

</details>
