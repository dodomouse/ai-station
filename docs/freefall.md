# Freefall

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 24111 |
| 评估时间 / Evaluated at | 2026-12-17T16:00:37.485633Z |

## 中文

Freefall 是运行在 macOS 上的语音与屏幕 AI Agent：用户说出指令，它就在屏幕上点击、输入并完成操作。它兼容任意模型（OpenAI、Anthropic、Google Gemini、OpenRouter 或本机模型），流式接收屏幕与语音，在用户仍在说话时就开始行动，并把快速判断交给轻量决策模型，让主模型专注于规划。

它帮助 AI 完成任务：`freefall mcp` 可将自身作为 MCP Server 暴露，让 Claude Code、Codex、Cursor 等编码 Agent 观察屏幕、发起任务、发送命令，从而在写完代码后自行查看界面、点击验证并读回报错信息。

### 主要功能

- 原生 macOS 菜单栏 App，支持按键说话（默认 ⌃Space）、屏幕上的光标伴侣，以及 Dry-run、Background（在目标 App 内操作而光标不动）、Drive、Guide（只讲解与指示，从不操作）四种输入模式。
- 任意模型：用一行 `vendor:model` 指定规划模型，支持 OpenAI、Anthropic、Gemini、OpenRouter、Ollama、LM Studio、vLLM 及任意 OpenAI 兼容服务器；也可复用已登录的 ChatGPT 套餐（经 Codex CLI）而无需 API Key。
- 连续屏幕流：基于 ScreenCaptureKit，仅发送变化帧并自动缩放、打时间戳，支持 Retina 与多显示器；可用 `--exclude-app <bundle id>` 隐藏指定 App。
- 语音输入与本地语音：支持麦克风或 WAV 文件；`--stt whisper-local` 将语音转文字限制在本机 127.0.0.1，不跟随重定向或代理，开启时拒绝 Live 模式；服务未随软件捆绑，需自行安装（README 以 whisper.cpp v1.9.5 测试）。
- 命令流式执行：规划模型每行输出一个命令（click、type、press、drag、scroll 等），写完一行即执行；“向下滚动”“下一个标签页”“放大”等常见口令约一毫秒本地匹配，不调用模型、不花费 Key。
- 快速决策模型将有界判断（是否呼叫我、步骤是否完成、动作是否有风险等）分流给独立的决策后端。
- MCP Server：`freefall mcp` 让其他 Agent 经同一安全门观察屏幕、发起任务、发送命令；另有 `freefall serve` 在本地 WebSocket 后运行规划、决策、安全门与任务列表。
- 安全边界：发送、删除、支付、填密码前需确认；连按两次 Esc 停止全部操作；触碰鼠标或键盘会暂停；命令行默认 dry-run，需显式 `--live` 才真正执行。

### 环境要求

- 官方推荐 macOS 14 及以上 Apple 芯片机器；Intel Mac 不支持。Windows 与 Linux 为预览版（Windows MSI 未签名，Linux 提供 AppImage）。
- 一行安装脚本 `curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh`（安装前校验 SHA-256，无需 sudo）；也可从 Releases 下载 DMG。Homebrew 版本尚未发布。
- 源码构建需 Command Line Tools（`xcode-select --install`，无需 Xcode）与 Python 3.11+ 或 uv。
- 应用未使用 Apple Developer ID 签名，首次打开需在“系统设置 → 隐私与安全性”点“仍要打开”；一行安装脚本会自动校验下载并清除隔离属性。
- 首次启动需授予屏幕与系统音频录制、辅助功能、麦克风三项权限，并选择模型与 Key（存入系统钥匙串）。可选无需 Key、无需网络的 Demo 模型。

### 使用限制

- Intel Mac 不支持；Windows / Linux 仍为早期预览，MSI 未签名，体验不等同 macOS 版。
- Live 模式标注为 preview：真实模型效果数据仍在测量，OpenAI Realtime 后端尚未针对线上 API 运行；qwen 实时后端为实验性且未测试，App 不提供该选项。
- 本地语音（whisper-local）不随软件捆绑，需自行搭建服务；开启时 Live 模式被拒绝。
- 只要背后使用云端模型，屏幕画面与界面文字仍会发送给模型服务商；软件免费，但模型用量需自行付费。
- 启用 Live 模式时会持续把语音与整屏传给 Live 模型；Private 模式仅捕获并读取所选 App 窗口，其余区域遮黑，且不读取密码框内容。
- 卸载或清理不在官方说明范围内；计时日志与运行记录仅留在本地 `runs/` 目录。

### 开始使用

1. 按 README 的安装说明，用一行脚本或在 [Releases](https://github.com/walidboulanouar/freefall/releases) 下载 DMG 安装；首次打开按提示点“仍要打开”。
2. 在应用首次引导中授予屏幕与系统音频录制、辅助功能、麦克风权限，选择模型或用 Demo，先跑一次 dry run（只在真实屏幕上规划并显示将点击的位置，不实际点击）。
3. 命令行先体检再试跑：`freefall doctor` 查看权限与 Key；`make demo` 离线演练；用 `freefall run --dry-run --text "search for Jev in the browser" --provider openrouter:anthropic/claude-haiku-5.5 --decider openai:gpt-6-luna` 验证。
4. 确认后把 `--dry-run` 换成 `--live` 真正执行；需要让编码 Agent 调用时，用 `claude mcp add freefall -- freefall mcp` 注册 MCP Server。

### 收录与来源

AI 任务用途已依据官方 README 核对（MCP Server 供 Claude Code、Codex、Cursor 等 Agent 观察屏幕并发送命令）。Star 为 2026-12-17T16:00:37.485633Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-12-17 · commit](https://github.com/walidboulanouar/freefall/commit/8fc22dd0255aebf05d1aa777dd2920ebdcdd472a)：Freefall 0.3.0 发布，改进默认 Live 语音、新增全双工选项、push to talk 与 Windows/Linux 首帧前授权，并包含多项修复。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为本次准入条件（README 标注 MIT）。

- [Official README](https://github.com/walidboulanouar/freefall/blob/main/README.md)
- [Releases](https://github.com/walidboulanouar/freefall/releases)
- [Official site](https://freefall.run/)

## English

Freefall is a voice-and-screen AI agent for macOS: you say what you want, and it clicks and types on screen to do it. It works with any model (OpenAI, Anthropic, Google Gemini, OpenRouter, or a model on your own machine), streams your screen and voice, starts acting while you are still talking, and hands quick judgments to a fast decision model so the large model only plans.

It helps AI complete tasks: `freefall mcp` exposes it as an MCP Server so coding agents such as Claude Code, Codex, and Cursor can watch the screen, start tasks, and send commands — letting an agent see the UI, click to verify, and read back errors after writing code.

### Features

- Native macOS menu-bar app with push to talk (⌃Space by default), an on-screen companion, and four input modes: Dry-run, Background (acts inside another app while your pointer stays put), Drive, and Guide (explains and points, never acts).
- Any model: one `vendor:model` string selects the planner — OpenAI, Anthropic, Gemini, OpenRouter, Ollama, LM Studio, vLLM, or any OpenAI-compatible server; or reuse an already-signed-in ChatGPT plan via Codex CLI with no API key.
- Continuous screen stream via ScreenCaptureKit: only changed frames are sent, downscaled and timestamped, Retina and multi-display aware; hide any app with `--exclude-app <bundle id>`.
- Voice input from a microphone or WAV file; `--stt whisper-local` keeps speech-to-text on 127.0.0.1, refuses redirects and proxies, and disables Live mode while on; the server is not bundled (README tested with whisper.cpp v1.9.5).
- Streaming commands: the planner writes one command per line (click, type, press, drag, scroll) and each line runs as soon as it is complete; instant commands such as "scroll down", "next tab", and "zoom in" match locally in about a millisecond with no model call or key.
- Fast decision model routes bounded questions (is this for me, is the step done, is the action risky) to a separate decision backend.
- MCP Server: `freefall mcp` lets other agents watch the screen, start tasks, and send commands through the same safety gate; `freefall serve` runs the planner, decision model, gate, and task list behind a local WebSocket.
- Safety: confirmation before sending, deleting, paying, or entering a password; Esc twice stops everything; touching the mouse or keyboard pauses; the CLI stays dry-run unless `--live` is passed.

### Requirements

- Official recommendation: macOS 14 or later on Apple silicon; Intel Macs are not supported. Windows and Linux are in preview (unsigned Windows MSI, Linux AppImage available).
- One-line installer `curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh` (verifies SHA-256 before installing, no sudo); DMG from Releases. Homebrew is not published yet.
- Building from source needs Command Line Tools (`xcode-select --install`, no Xcode) and Python 3.11+ or uv.
- The app is not signed with an Apple Developer ID, so first open requires clicking "Open Anyway" in System Settings > Privacy & Security; the one-line installer verifies the download and clears the quarantine flag.
- First launch asks for Screen & System Audio Recording, Accessibility, and Microphone permissions, then a model and key (saved in the login Keychain). A Demo model needs no key and no network.

### Limitations

- Intel Macs are not supported; Windows/Linux remain early previews with an unsigned MSI and do not match the macOS experience.
- Live mode is a preview: results with real models are still being measured, the OpenAI Realtime backend has not been run against the live API, and the qwen realtime backend is experimental, untested, and never offered in the app.
- Local speech (whisper-local) is not bundled and requires your own server; it disables Live mode while enabled.
- With a cloud model behind it, screen content and on-screen text are still sent to the model provider; the software is free, but model usage is paid by the user.
- Live mode streams voice and the whole screen to the Live model; Private mode captures and reads only the chosen app window, masks everything else, and never reads password field values.
- Uninstall and cleanup are outside the documented scope; timing logs and run records stay local in `runs/`.

### Getting started

1. Install via the one-line script or download the DMG from [Releases](https://github.com/walidboulanouar/freefall/releases), then click "Open Anyway" on first open.
2. In onboarding, grant Screen & System Audio Recording, Accessibility, and Microphone permissions, pick a model or Demo, and run a dry run (plans and shows where it would act on your real screen, clicking nothing).
3. Check the setup first: `freefall doctor` for permissions and keys; `make demo` for an offline drill; `freefall run --dry-run --text "search for Jev in the browser" --provider openrouter:anthropic/claude-haiku-5.5 --decider openai:gpt-6-luna`.
4. Once it looks right, replace `--dry-run` with `--live`; to let a coding agent call it, register `claude mcp add freefall -- freefall mcp`.

### Review and sources

The documented AI task use was reviewed (the MCP server lets Claude Code, Codex, and Cursor agents watch the screen and send commands). The Star snapshot at 2026-12-17T16:00:37.485633Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-17 · commit](https://github.com/walidboulanouar/freefall/commit/8fc22dd0255aebf05d1aa777dd2920ebdcdd472a) — Freefall 0.3.0 with a faster default Live voice, a full-duplex option, push to talk, consent before the first frame on Windows/Linux, and several fixes.

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (README marks it MIT).

- [Official README](https://github.com/walidboulanouar/freefall/blob/main/README.md)
- [Releases](https://github.com/walidboulanouar/freefall/releases)
- [Official site](https://freefall.run/)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/walidboulanouar/freefall/commit/8fc22dd0255aebf05d1aa777dd2920ebdcdd472a) (2026-12-17T06:28:17Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490141&idx=1&sn=036096f0f28f05a95f6c29508c4be96e&chksm=e8be0681dfc98f978463faf5dd22003a57adb6bf1e92c4aace6a03464f707bc5d448449dbb56)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-17T16:00:37.485633Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "freefall",
    "name": "Freefall",
    "repository": "walidboulanouar/freefall",
    "repo_node_id": "R_kgDOWTsu2g",
    "category": "automation",
    "summary": {
      "zh-CN": "面向 Apple Silicon macOS 的语音与屏幕操控智能体，提供菜单栏应用、CLI 与 freefall mcp 服务供编码智能体观察并验证界面。",
      "en": "Voice-and-screen agent for Apple Silicon macOS exposing a freefall mcp server and CLI so coding agents can stream screen changes, click UIs, and verify app behavior."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-17T16:00:37.485633Z",
        "en": "2026-12-17T16:00:37.485633Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "macOS 上的语音与屏幕 AI Agent，可通过 MCP Server 供编码 Agent 观察屏幕、发起任务并发送命令。",
        "en": "Voice-and-screen AI agent for macOS that can expose an MCP Server so coding agents can watch the screen, start tasks, and send commands."
      },
      "source_url": "https://github.com/walidboulanouar/freefall/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/walidboulanouar/freefall/commit/8fc22dd0255aebf05d1aa777dd2920ebdcdd472a",
        "occurred_at": "2026-12-17T06:28:17Z",
        "reviewed_at": "2026-12-17T16:00:37.485633Z",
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
        "url": "https://github.com/walidboulanouar/freefall/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490141&idx=1&sn=036096f0f28f05a95f6c29508c4be96e&chksm=e8be0681dfc98f978463faf5dd22003a57adb6bf1e92c4aace6a03464f707bc5d448449dbb56"
      }
    ],
    "ai_profile": {
      "subdomain": "desktop-mobile-automation",
      "interfaces": [
        "desktop-app",
        "cli",
        "mcp-server"
      ],
      "capabilities": [
        "macos-gui-computer-use",
        "voice-controlled-screen-actions",
        "mcp-screen-verification",
        "continuous-screen-delta-streaming",
        "local-whisper-voice-input"
      ],
      "inputs": [
        "desktop-screen",
        "audio",
        "natural-language-prompt"
      ],
      "outputs": [
        "desktop-screen",
        "text",
        "json-yaml"
      ],
      "platforms": [
        "macos",
        "apple-silicon",
        "windows",
        "linux"
      ],
      "callable_entrypoint": "freefall mcp",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "walidboulanouar/freefall",
    "repo_node_id": "R_kgDOWTsu2g",
    "stargazers_count": 24111,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-17T16:00:37.485633Z",
    "source_url": "https://api.github.com/repos/walidboulanouar/freefall"
  }
}
```

</details>
