# Voicebox

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[jamiepine/voicebox](https://github.com/jamiepine/voicebox)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 64079 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:29.319374Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:22.601299Z |

## 中文

Voicebox 是 MIT 开源的本地 AI 语音工作室与全栈语音输入/输出平台，支持在本机离线完成声音克隆、文本描述音色设计（Voice design）、语音合成（TTS）、跨应用语音听写输入以及带章节的 M4B/MP3 有声书导出。

项目包含 Tauri 桌面客户端、Web 界面、Docker 部署配置以及兼容 OpenAI TTS 规范的本地 FastAPI/Uvicorn 后端接口（`POST /v1/audio/speech` 与 `GET /v1/models`），让任意 AI 智能体或 OpenAI TTS 客户端仅修改 `base_url` 即可调用本地自有音色进行对话与配音。

### 主要功能

- **多引擎声音克隆与文本音色设计**：支持通过自然语言描述生成新音色档案（基于 Qwen VoiceDesign 引擎），并提供可选的第 9 款引擎 OmniVoice（支持 23 种语言零样本克隆与属性化音色设计）。
- **OpenAI 兼容本地语音 API**：本地服务（默认开发端口 `17493`）暴露 `POST /v1/audio/speech` 与 `GET /v1/models`，可直接对接现有智能体、脚本与 OpenAI 语音客户端。
- **跨应用听写与自定义 LLM 润色**：支持向任意桌面应用听写输入，并可将听写润色与角色改写请求转发至任意兼容 OpenAI 的聊天模型端点（或使用内置 Qwen3）。
- **有声书与单条音频导出**：支持将多段落故事导出为分章节 M4B 有声书或 MP3 文件。

### 环境要求

- 可直接从 GitHub Releases 下载对应桌面安装包，或通过仓库 `Dockerfile`、`docker-compose.yml` / `docker-compose.rocm.yml` 容器化运行（Linux 提供原生 CUDA 与 ROCm GPU 后端二进制下载）。
- 从源码开发时，前端与 Tauri 工作区要求 `Bun >= 1.0.0` 与 Rust 工具链，后端基于 Python（`requirements.txt`、`uvicorn backend.main:app --reload --port 17493`）并需要 FFmpeg。

### 使用限制

- 可选接入的 OmniVoice 引擎模型权重采用非商用许可（non-commercial weights），商用场景应核对所选语音模型权重的上游授权条款。
- `0.7` 版本起加强了本地 API 的防 DNS 重绑定（DNS rebinding）与跨站请求校验；若通过反向代理、局域网主机名或 Docker 端口映射访问，需按官方 `CHANGELOG.md` 安全说明配置。此外，`0.7` 是最后一个提供 Intel macOS 构建的版本。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 从 [GitHub Releases](https://github.com/jamiepine/voicebox/releases) 或 [voicebox.sh](https://voicebox.sh) 下载并启动桌面应用，或使用 `docker-compose.yml` 部署服务端。
2. 在工作台中克隆样本音色或通过自然语言提示词设计音色，测试语音合成、系统听写或导出 M4B/MP3。
3. 在智能体或外部脚本中将 OpenAI TTS 客户端地址指向本地服务的 `POST /v1/audio/speech`（先通过 `GET /v1/models` 查看可用模型与音色）。

### 收录与来源

AI 任务用途已依据官方文档、构建清单与 Docker 配置核对。Star 为 2026-12-30T04:01:22.601299Z 的 GitHub API 快照（64079），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-16 · commit](https://github.com/jamiepine/voicebox/commit/3448b18eb769349bf64a1e54737aa368a1446678)（`ci(release): skip the from-source LLVM build on Intel macOS...`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/README.md)
- [包清单 / package.json](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/package.json)
- [容器构建 / Dockerfile](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/Dockerfile)
- [官方网站 / Official website](https://voicebox.sh)
- [官方文档 / Documentation](https://docs.voicebox.sh)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/jamiepine/voicebox)

## English

Voicebox is an MIT-licensed local AI voice studio providing an on-device voice I/O stack for zero-shot voice cloning, natural-language voice design, text-to-speech synthesis, system-wide dictation, and chaptered M4B/MP3 audiobook export.

Alongside its Tauri desktop app, web UI, and Docker setups, Voicebox exposes an OpenAI-compatible HTTP speech API (`POST /v1/audio/speech` and `GET /v1/models`) so AI agents and TTS workflows can synthesize owned local voices by changing only the base URL.

### Features

- **Voice cloning and text-to-voice design**: Clones voices locally, designs new voice profiles from text descriptions via Qwen VoiceDesign, and supports an opt-in OmniVoice engine spanning 23 languages.
- **OpenAI-compatible speech API**: Serves `POST /v1/audio/speech` and `GET /v1/models` from the local Python backend (dev port `17493`) for drop-in agent and script integration.
- **Dictation with BYO LLM refinement**: Dictates into applications and can route refinement and personality prompts either to bundled Qwen3 or any OpenAI-compatible chat endpoint.
- **Audiobook and MP3 export**: Exports multi-part stories as chaptered M4B audiobooks or MP3 audio files.

### Requirements

- Installable from prebuilt desktop releases or run via Docker (`Dockerfile`, `docker-compose.yml`, `docker-compose.rocm.yml`); Linux supports downloadable native CUDA and ROCm GPU backend binaries.
- Building from source requires `Bun >= 1.0.0`, Rust/Tauri tooling, Python (`requirements.txt`, `uvicorn backend.main:app`), and FFmpeg.

### Limitations

- The opt-in OmniVoice engine uses non-commercial model weights; verify model weight licenses separately from Voicebox's MIT code license before commercial generation.
- Version `0.7` enforces stricter DNS-rebinding and cross-site protections on the local API (requiring security configuration when accessed via reverse proxies, LAN hostnames, or Docker port mappings) and is the final release supporting Intel macOS builds.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Download a release from [GitHub Releases](https://github.com/jamiepine/voicebox/releases) or [voicebox.sh](https://voicebox.sh), or start the containerized backend with `docker-compose.yml`.
2. Create a cloned or text-designed voice profile in the studio UI, dictate into local apps, or export MP3/M4B audio.
3. Point OpenAI-compatible TTS clients or AI agents to the local server's `POST /v1/audio/speech` endpoint (and inspect available voices/models via `GET /v1/models`).

### Review and sources

The documented AI task use was reviewed against the official README, `package.json`, and `Dockerfile`. The Star snapshot at 2026-12-30T04:01:22.601299Z records 64079 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-16 · commit](https://github.com/jamiepine/voicebox/commit/3448b18eb769349bf64a1e54737aa368a1446678) (`ci(release): skip the from-source LLVM build on Intel macOS...`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/README.md)
- [包清单 / package.json](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/package.json)
- [容器构建 / Dockerfile](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/Dockerfile)
- [官方网站 / Official website](https://voicebox.sh)
- [官方文档 / Documentation](https://docs.voicebox.sh)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/jamiepine/voicebox)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:29.319374Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "voicebox",
    "name": "Voicebox",
    "repository": "jamiepine/voicebox",
    "repo_node_id": "R_kgDORA42tg",
    "category": "media",
    "summary": {
      "zh-CN": "MIT 开源本地 AI 语音工作室，集成声音克隆、自然语言音色设计、跨应用听写、分章 M4B/MP3 导出及兼容 OpenAI 的本地 TTS 接口（POST /v1/audio/speech）。",
      "en": "MIT-licensed local AI voice studio with desktop/web apps, Docker support, and an OpenAI-compatible HTTP TTS API (`POST /v1/audio/speech`) for voice cloning, text-based voice design, dictation, and M4B/MP3 export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:29.319374Z",
        "en": "2026-12-30T04:01:29.319374Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供本地运行的语音克隆、音色设计、语音听写及兼容 OpenAI 规范的 POST /v1/audio/speech 接口，支持 AI 智能体直接调用本地音色完成语音交互与视频/有声书配音。",
        "en": "Provides local voice cloning, text-prompted voice design, dictation, and an OpenAI-compatible `POST /v1/audio/speech` API so AI agents and media pipelines can synthesize speech locally."
      },
      "source_url": "https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/jamiepine/voicebox/commit/3448b18eb769349bf64a1e54737aa368a1446678",
        "occurred_at": "2026-12-16T05:30:14Z",
        "reviewed_at": "2026-12-30T04:01:29.319374Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的构建发布提交，证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub CI/release commit establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/package.json"
      },
      {
        "title": "容器构建 / Dockerfile",
        "url": "https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/Dockerfile"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://voicebox.sh"
      },
      {
        "title": "官方文档 / Documentation",
        "url": "https://docs.voicebox.sh"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/jamiepine/voicebox"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "desktop-app",
        "web-ui",
        "http-api",
        "docker-service"
      ],
      "capabilities": [
        "local-voice-cloning-and-tts",
        "text-described-voice-design",
        "system-wide-voice-dictation",
        "openai-compatible-speech-api",
        "chaptered-m4b-mp3-audiobook-export"
      ],
      "inputs": [
        "text",
        "audio",
        "natural-language-prompt"
      ],
      "outputs": [
        "audio",
        "text"
      ],
      "platforms": [
        "macos",
        "linux",
        "apple-silicon",
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": "POST /v1/audio/speech",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "jamiepine/voicebox",
    "repo_node_id": "R_kgDORA42tg",
    "stargazers_count": 64079,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:22.601299Z",
    "source_url": "https://api.github.com/repos/jamiepine/voicebox"
  }
}
```

</details>
