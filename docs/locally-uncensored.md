# Locally Uncensored

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6487 |
| 评估时间 / Evaluated at | 2026-12-10T04:00:12.203249Z |

## 中文

Locally Uncensored 是一套桌面端本地 AI 工作台，把对话、图像与视频生成、编码智能体和工具型 Agent 放进同一个应用。本地模式下模型与数据留在用户自己的机器上，无需 Docker、终端或配置文件。

它帮助 AI 完成写作、看图理解、文档问答、生成图像视频、修改代码以及调用工具等具体任务；需要更大模型时也可切换到可选的托管云端。

### 主要功能

- 对话：使用本地模型聊天，支持图片输入、本地索引的文档问答、跨会话记忆、人格设定、语音输入与输出，并可导入 ChatGPT、Claude 或 Gemini 的导出记录。
- 图像与视频（Create）：由应用自动安装并维护 ComfyUI，提供文生图、图生图与局部重绘、去背景、图生视频、延长片段、运动控制、会说话的角色、音乐以及 Character Studio 训练 LoRA；作品统一进入画廊。
- 编码（Code）：编码智能体先建立仓库地图，只改动被要求的行并在应用前展示 diff，运行测试并读取失败信息，携带类型化 git 工具与每项目的 `.lurules` 规则；提供 Ask、Plan、Bypass 模式。
- Agent：网页搜索与抓取、读写文件、shell、代码执行、截图、图像与视频生成，并可挂载用户自己的 MCP 服务器；长任务转入后台 Agent，每次工具调用经过权限门。
- 远程与比较：可通过局域网或 Cloudflare 隧道用手机访问（二维码配对、默认关闭），并排比较两个模型或在本机跑基准测试。

### 环境要求

- 本地模式必需：对应平台的桌面安装包（Windows 10/11 的 setup.exe、macOS 14+ Apple Silicon 的 .dmg、Linux 的 AppImage/deb/rpm）。对话在多数 8 GB 内存的 PC 上可运行；首次启动向导会检测并一键安装本地推理引擎（如 Ollama）与 ComfyUI。
- 按模型选配的硬件：图像模型通常需要 6–8 GB 显存，较大的视频模型需要 12 GB 或以上；显存不足时可按需使用可选的 LU Cloud 托管模型。
- 可选依赖：LU Cloud 为付费选项（15 欧元点数包无订阅，或每月 19 欧元托管），本地模式免费；源码构建需要 Node、Git 与 Ollama。语音与 Computer Control 为 Beta 功能。

### 使用限制

- macOS 桌面版仅支持 Apple Silicon，Intel Mac 不支持；README 标注 Mac 版本为 Beta，仅在一台 Mac 上运行过，Computer Control 与自动更新在 macOS 上尚未确认。
- 放大（Upscale）与擦除物体（Erase Object）仅在云端运行；跟随云端开关后语音功能会被隐藏。
- 语音为 Beta：仅英语、仅本地模式，README 记录其在 Windows 上实测、在 Mac 上手工试用。
- Computer Control 为 Beta：默认关闭，每个新会话与每次操作都会询问，不触碰终端、密码管理器与密码字段；README 记录其在 Windows 上实测、在 Mac 上尚未完整测试。
- 许可为 AGPL-3.0。

### 开始使用

1. 从 Releases 下载对应平台安装包并运行；首次启动向导会查找本机已有的 AI 引擎，没有则一键安装，并对 ComfyUI 做同样处理。
2. 在模型管理器中挑选模型，管理器会标记哪些模型适配本机硬件；可复用 Ollama、LM Studio 等引擎已有模型而不复制。
3. 在同一窗口的 Chat、Create、Code、Agent 标签页中开始任务；需要更大模型时再按需开启可选的 LU Cloud 开关。
4. 若要从源码开发，克隆仓库后运行 `npm install`，用 `npm run dev` 进入浏览器开发模式，或用 `npm run tauri build` 构建桌面二进制。

### 收录与来源

AI 任务用途、功能、环境与限制依据官方 README 核对。Star 为 2026-12-10T04:00:12Z 的 GitHub API 快照（6487），达到总量 ≥1,000 条件；近 1 个日历月 Star 净增缺少基线，未作为依据。

近期活动：[2026-12-09 · commit](https://github.com/PurpleDoubleD/locally-uncensored/commit/c19919e6aff43abfdb7b02a802f04aeef1a64cc4)。

本次为文档复核，未安装或运行上游项目；上述提交只证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/PurpleDoubleD/locally-uncensored/blob/master/README.md)
- [Releases](https://github.com/PurpleDoubleD/locally-uncensored/releases/latest)

## English

Locally Uncensored is a desktop local-AI studio that puts chat, image and video generation, a coding agent, and a tool-using agent in one app. In local mode, models and data stay on the user's machine with no Docker, terminal, or config files.

It helps AI complete concrete tasks such as writing, image understanding, document Q&A, image and video generation, code edits, and tool use; an optional hosted cloud is available for larger models.

### Features

- Chat: conversation with local models, image input, document Q&A over a local index, cross-conversation memory, personas, voice input and output, and import of ChatGPT, Claude, or Gemini exports.
- Create: the app installs and maintains ComfyUI, with text-to-image, image-to-image and masked inpainting, background removal, image-to-video, clip extension, motion control, talking characters, music, and Character Studio for training LoRAs; output lands in a gallery.
- Code: a coding agent maps the repo, edits only requested lines, shows the diff before applying, runs tests and reads failures, and carries typed git tools plus per-project `.lurules`; Ask, Plan, and Bypass modes are available.
- Agent: web search and fetch, file read/write, shell, code execution, screenshots, image and video generation, and user-provided MCP servers; long jobs move to background agents and every tool call passes a permission gate.
- Everywhere: reach the app from a phone over LAN or a Cloudflare tunnel (QR pairing, off by default), and compare two models or benchmark them on the same machine.

### Requirements

- Required for local mode: a desktop installer for the platform (Windows 10/11 setup.exe, macOS 14+ Apple Silicon .dmg, Linux AppImage/deb/rpm). Chat runs on most PCs with 8 GB RAM; the first-launch wizard detects and one-click installs a local inference engine such as Ollama, and does the same for ComfyUI.
- Model-dependent hardware: image models generally need 6–8 GB VRAM and larger video models 12 GB or more; when VRAM is short, the optional LU Cloud can run larger models.
- Optional: LU Cloud is paid (a €15 credit pack without subscription, or €19/month hosted) while local mode is free; building from source needs Node, Git, and Ollama. Voice and Computer Control are beta features.

### Limitations

- The macOS desktop build supports Apple Silicon only; Intel Macs are not supported. The README marks the Mac build as beta, run on one Mac so far, with Computer Control and automatic update not confirmed on macOS.
- Upscale and Erase Object run in the cloud only; the Voice feature is hidden when the Cloud switch is on.
- Voice is beta: English only, local mode only, tested in the real app on Windows and tried by hand on a Mac.
- Computer Control is beta: off by default, asks in each new chat and before every action, and never touches terminals, password managers, or password fields; the README records a Windows check and incomplete Mac testing.
- The license is AGPL-3.0.

### Getting started

1. Download the installer for your platform from Releases and run it; the first-launch wizard finds an existing AI engine or installs one, and does the same for ComfyUI.
2. Pick a model in the model manager, which marks what fits your hardware; models already stored in Ollama or LM Studio can be linked without copying.
3. Start a task in the Chat, Create, Code, or Agent tab in the same window; turn on the optional LU Cloud switch only if you need larger models.
4. For development, clone the repo, run `npm install`, use `npm run dev` for browser dev mode, or `npm run tauri build` for a desktop binary.

### Review and sources

The documented AI task use, features, requirements, and limitations were reviewed. The Star figure is a GitHub API snapshot at 2026-12-10T04:00:12Z (6487), meeting the total-Star threshold of 1,000; the one-calendar-month net-Star baseline is unavailable and was not used.

Recent activity: [2026-12-09 · commit](https://github.com/PurpleDoubleD/locally-uncensored/commit/c19919e6aff43abfdb7b02a802f04aeef1a64cc4).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/PurpleDoubleD/locally-uncensored/blob/master/README.md)
- [Releases](https://github.com/PurpleDoubleD/locally-uncensored/releases/latest)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/PurpleDoubleD/locally-uncensored/commit/c19919e6aff43abfdb7b02a802f04aeef1a64cc4) (2026-12-09T01:36:07Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-10T04:00:12.203249Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "locally-uncensored",
    "name": "Locally Uncensored",
    "repository": "PurpleDoubleD/locally-uncensored",
    "repo_node_id": "R_kgDORv4DoQ",
    "category": "ai",
    "summary": {
      "zh-CN": "本地优先的跨平台桌面 AI 工作台，集成模型对话、本地文档问答、ComfyUI 图像视频生成、仓库级编码智能体与 MCP 工具调用。",
      "en": "Local-first desktop AI studio uniting Ollama/local chat, document Q&A, ComfyUI image/video generation, a repo-aware coding agent, and permission-gated MCP tool workflows."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-10T04:00:12.203249Z",
        "en": "2026-12-10T04:00:12.203249Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "桌面端本地 AI 工作台，集成对话、图像与视频生成、编码智能体和工具型 Agent。",
        "en": "A desktop local-AI studio combining chat, image and video generation, a coding agent, and a tool-using agent."
      },
      "source_url": "https://github.com/PurpleDoubleD/locally-uncensored/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PurpleDoubleD/locally-uncensored/commit/c19919e6aff43abfdb7b02a802f04aeef1a64cc4",
        "occurred_at": "2026-12-09T01:36:07Z",
        "reviewed_at": "2026-12-10T04:00:12.203249Z",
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
        "url": "https://github.com/PurpleDoubleD/locally-uncensored/blob/master/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "desktop-app",
        "web-ui"
      ],
      "capabilities": [
        "local-multimodal-chat-rag",
        "comfyui-image-video-generation",
        "repo-map-coding-agent",
        "mcp-tool-agent",
        "local-model-benchmarking"
      ],
      "inputs": [
        "natural-language-prompt",
        "image",
        "pdf-document",
        "source-code"
      ],
      "outputs": [
        "text",
        "image",
        "video",
        "git-diff"
      ],
      "platforms": [
        "windows",
        "macos",
        "apple-silicon",
        "linux"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "PurpleDoubleD/locally-uncensored",
    "repo_node_id": "R_kgDORv4DoQ",
    "stargazers_count": 6487,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-10T04:00:12.203249Z",
    "source_url": "https://api.github.com/repos/PurpleDoubleD/locally-uncensored"
  }
}
```

</details>
