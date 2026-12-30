# Kokoro-FastAPI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 5836 |
| 评估时间 / Evaluated at | 2026-12-25T07:34:00Z |

## 中文

Kokoro-FastAPI 是面向开源语音模型 Kokoro-82M 的容器化与本地化 FastAPI 封装服务，提供与 OpenAI 兼容的文本转语音 API 以及词级时间戳字幕接口，支持跨平台 CPU、NVIDIA CUDA、AMD ROCm 与 Apple Silicon MPS 运行。

它帮助开发者与 Codex、Gemini 等 AI 智能体通过标准 HTTP 请求或 OpenAI SDK 生成本地旁白与带时间戳的语音素材：智能体可直接向 `/v1/audio/speech` 输出 MP3 等格式音频，或调用 `/dev/captioned_speech` 获取 Base64 音频与词级时间戳，用于视频配音与字幕同步流程。

### 主要功能

- OpenAI 兼容 TTS 接口：提供 `POST /v1/audio/speech`，可直接用 `curl` 或 OpenAI Python SDK（指向本地 `http://localhost:8880/v1`）生成语音，无需云端 API 密钥。
- 词级时间戳接口：提供 `POST /dev/captioned_speech`，返回 Base64 编码音频及逐词时间戳，方便视频配音与字幕对齐。
- 多说话人与音色混合：支持多音色加权混合（例如 `af_bella+af_sky`）、微调适配（clone-tuning）、语速拉伸、音量均衡、SSML、WebSocket 流式输出及可选跟读 Web UI。
- 跨平台与预置校验权重：提供面向 CPU、NVIDIA CUDA（cu126/cu128/cu129）、AMD ROCm 的预构建 Docker 镜像，并内置固定 SHA256 校验的 Kokoro-82M 模型权重；亦支持 Apple Silicon MPS 本地脚本启动（`./start-gpu_mac.sh`）。

### 环境要求

- 容器部署：安装 Docker，按硬件选用 CPU（`ghcr.io/remsky/kokoro-fastapi-cpu:latest`）、NVIDIA CUDA 或 AMD ROCm 镜像。
- 本地运行：Python 与 PyTorch 环境；Apple Silicon Mac 可通过仓库脚本 `./start-gpu_mac.sh` 启用 MPS 加速。
- 预构建镜像已内置经 SHA256 校验的 Kokoro-82M 权重。

### 使用限制

- 以本地常驻 HTTP 服务形式运行，而非单次执行的独立 CLI 二进制工具。
- 音色与语言覆盖受限于底层 Kokoro-82M 模型目录，不支持任意参考音频的零样本声音克隆（仅支持内置音色及加权混合如 `af_bella+af_sky`）。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 启动本地服务（CPU 镜像示例）：
   - `docker run -p 8880:8880 ghcr.io/remsky/kokoro-fastapi-cpu:latest`（GPU 可改用 `kokoro-fastapi-gpu:latest`，Apple Silicon 本地可运行 `./start-gpu_mac.sh`）。
2. 使用 `curl` 调用 OpenAI 兼容接口生成音频：
   - `curl -X POST http://localhost:8880/v1/audio/speech -H 'Content-Type: application/json' -d '{"model":"kokoro","voice":"af_bella+af_sky","input":"Hello world!","response_format":"mp3"}' --output output.mp3`
3. 使用 OpenAI Python SDK 或时间戳接口：
   - Python：`OpenAI(base_url='http://localhost:8880/v1', api_key='not-needed').audio.speech.create(model='kokoro', voice='af_bella+af_sky', input='Hello!')`
   - 带词级时间戳：向 `POST http://localhost:8880/dev/captioned_speech` 发送请求获取音频与词级时间信息。

### 收录与来源

AI 任务用途已依据官方 README 与 GitHub 仓库元数据核对。Star 为 2026-12-25T07:30:00Z 的快照，数值 5836，达到总量 ≥1,000 条件。近期活动：[2026-12-24 · commit](https://github.com/remsky/Kokoro-FastAPI/commit/fd40739fd292fc56be0b3df2d58513373e5a0c7f)（同日发布 [v0.11.0](https://github.com/remsky/Kokoro-FastAPI/releases/tag/v0.11.0)）。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件（仓库标注 Apache-2.0）。

- [Official README](https://github.com/remsky/Kokoro-FastAPI/blob/master/README.md)
- [GitHub Repository](https://github.com/remsky/Kokoro-FastAPI)
- [Release v0.11.0](https://github.com/remsky/Kokoro-FastAPI/releases/tag/v0.11.0)

## English

Kokoro-FastAPI is a Dockerized and locally runnable FastAPI wrapper for the open-source Kokoro-82M text-to-speech model, exposing an OpenAI-compatible speech endpoint alongside a word-timestamped caption endpoint across CPU, NVIDIA CUDA, AMD ROCm, and Apple Silicon MPS.

It helps developers and AI agents such as Codex and Gemini produce local voiceovers and synchronized captions through standard HTTP calls or the OpenAI SDK: agents can post to `/v1/audio/speech` for audio files or `/dev/captioned_speech` for base64 audio paired with word-level timestamps.

### Features

- OpenAI-compatible TTS API: serves `POST /v1/audio/speech`, callable from `curl` or the OpenAI Python SDK pointed at `http://localhost:8880/v1` with no cloud API key.
- Word-level timestamps: exposes `POST /dev/captioned_speech`, returning base64 audio and word-level timestamps for captioning and video narration pipelines.
- Multi-speaker and voice blending: supports weighted voice combinations (such as `af_bella+af_sky`), clone-tuning, speed stretch, volume leveling, SSML, WebSocket streaming, and an optional readalong web UI.
- Multiplatform builds with verified weights: pre-built Docker images cover CPU, NVIDIA CUDA (`cu126`/`cu128`/`cu129`), and AMD ROCm with pinned SHA256-verified Kokoro-82M weights baked in; Apple Silicon MPS is supported locally via `./start-gpu_mac.sh`.

### Requirements

- Container deployment: Docker with CPU (`ghcr.io/remsky/kokoro-fastapi-cpu:latest`), NVIDIA CUDA, or AMD ROCm images.
- Local execution: Python and PyTorch, or `./start-gpu_mac.sh` on Apple Silicon Macs using MPS.
- Pre-built images bundle pinned SHA256-verified Kokoro-82M weights.

### Limitations

- Runs as a local HTTP service rather than a one-shot CLI binary.
- Inherits Kokoro-82M's built-in voice and language catalog and does not provide zero-shot voice cloning from arbitrary reference audio (supports weighted voice blending such as `af_bella+af_sky`).
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Start the local server (CPU Docker example):
   - `docker run -p 8880:8880 ghcr.io/remsky/kokoro-fastapi-cpu:latest` (or use `kokoro-fastapi-gpu:latest`, or `./start-gpu_mac.sh` on Apple Silicon).
2. Synthesize audio via the OpenAI-compatible endpoint:
   - `curl -X POST http://localhost:8880/v1/audio/speech -H 'Content-Type: application/json' -d '{"model":"kokoro","voice":"af_bella+af_sky","input":"Hello world!","response_format":"mp3"}' --output output.mp3`
3. Call from the OpenAI Python SDK or request word timestamps:
   - Python: `OpenAI(base_url='http://localhost:8880/v1', api_key='not-needed').audio.speech.create(model='kokoro', voice='af_bella+af_sky', input='Hello!')`
   - Word timestamps: send a request to `POST http://localhost:8880/dev/captioned_speech` for base64 audio and word-level timing data.

### Review and sources

The documented AI task use was reviewed against the official README and GitHub repository metadata. The Star snapshot at 2026-12-25T07:30:00Z is 5836, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-24 · commit](https://github.com/remsky/Kokoro-FastAPI/commit/fd40739fd292fc56be0b3df2d58513373e5a0c7f) (alongside [v0.11.0](https://github.com/remsky/Kokoro-FastAPI/releases/tag/v0.11.0) on the same day). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (Apache-2.0 listed in repository).

- [Official README](https://github.com/remsky/Kokoro-FastAPI/blob/master/README.md)
- [GitHub Repository](https://github.com/remsky/Kokoro-FastAPI)
- [Release v0.11.0](https://github.com/remsky/Kokoro-FastAPI/releases/tag/v0.11.0)

## Review evidence

本次依据 GitHub API 元数据与官方 README 复核，未安装或运行上游项目。

Reviewed against GitHub API metadata and the official README; upstream software was not installed or run.

- [GitHub activity](https://github.com/remsky/Kokoro-FastAPI/commit/fd40739fd292fc56be0b3df2d58513373e5a0c7f) (2026-12-24T19:19:44Z)
- [Official README](https://github.com/remsky/Kokoro-FastAPI/blob/master/README.md)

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
    "id": "kokoro-fastapi",
    "name": "Kokoro-FastAPI",
    "repository": "remsky/Kokoro-FastAPI",
    "repo_node_id": "R_kgDONj5t8Q",
    "category": "media",
    "summary": {
      "zh-CN": "面向 Kokoro-82M 的本地与 Docker TTS 服务，提供 OpenAI 兼容接口、词级时间戳字幕与音色混合，支持 CPU/GPU/MPS。",
      "en": "Docker and local FastAPI server for Kokoro-82M offering OpenAI-compatible /v1/audio/speech, word-timestamped /dev/captioned_speech, and voice blending on CPU/GPU/MPS."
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
        "zh-CN": "通过即插即用的本地 OpenAI 兼容 /v1/audio/speech 与词级时间戳 /dev/captioned_speech 接口，供 Codex、Gemini 等智能体免费生成本地语音与字幕对齐素材。",
        "en": "Provides a drop-in local OpenAI-compatible /v1/audio/speech and word-timestamp /dev/captioned_speech server so Codex, Gemini, and other agents can generate speech and caption timings locally."
      },
      "source_url": "https://github.com/remsky/Kokoro-FastAPI/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/remsky/Kokoro-FastAPI/commit/fd40739fd292fc56be0b3df2d58513373e5a0c7f",
        "occurred_at": "2026-12-24T19:19:44Z",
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
        "url": "https://github.com/remsky/Kokoro-FastAPI/blob/master/README.md"
      },
      {
        "title": "GitHub Repository",
        "url": "https://github.com/remsky/Kokoro-FastAPI"
      },
      {
        "title": "Release v0.11.0",
        "url": "https://github.com/remsky/Kokoro-FastAPI/releases/tag/v0.11.0"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "http-api",
        "docker-service",
        "web-ui"
      ],
      "capabilities": [
        "openai-compatible-tts-server",
        "word-level-timestamp-captions",
        "weighted-multi-voice-blending",
        "ssml-and-websocket-streaming",
        "cpu-cuda-rocm-mps-inference"
      ],
      "inputs": [
        "text",
        "json-yaml"
      ],
      "outputs": [
        "audio",
        "subtitle-srt",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "docker",
        "linux",
        "macos",
        "windows",
        "cuda-gpu",
        "apple-silicon"
      ],
      "callable_entrypoint": "docker run -p 8880:8880 ghcr.io/remsky/kokoro-fastapi-cpu:latest",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "remsky/Kokoro-FastAPI",
    "repo_node_id": "R_kgDONj5t8Q",
    "stargazers_count": 5836,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:30:00Z",
    "source_url": "https://api.github.com/repos/remsky/Kokoro-FastAPI"
  }
}
```

</details>
