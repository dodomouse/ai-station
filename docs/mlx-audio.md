# MLX Audio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Neywa-Labs/mlx-audio](https://github.com/Neywa-Labs/mlx-audio)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 8512 |
| 评估时间 / Evaluated at | 2026-12-25T07:34:00Z |

## 中文

MLX Audio（原 `Blaizzy/mlx-audio`）是基于 Apple MLX 框架构建的开源语音处理库，在 Apple Silicon Mac 上本地运行文本转语音（TTS）、语音转文本（STT）与语音转语音（STS）任务。

它帮助开发者与 Codex、Gemini 等 AI 智能体在 macOS 上零云端费用完成语音合成与音频处理：既可通过 `mlx_audio.tts.generate` 命令行直接生成音频文件，也可启动本地 OpenAI 兼容服务 `mlx_audio.server` 供 Agent 或脚本统一调用 Kokoro、Qwen3-TTS、KittenTTS 等开源模型。

### 主要功能

- 本地多模型 TTS 命令行：通过 `mlx_audio.tts.generate` 一行命令加载并运行 HuggingFace `mlx-community` 下的 Kokoro、Qwen3-TTS、KittenTTS 等量化模型（3/4/6/8-bit 与 bf16）。
- OpenAI 兼容本地服务：通过 `mlx_audio.server` 启动本地 HTTP 服务，提供 `/v1/audio/speech` 接口，便于 Codex、Gemini CLI 或兼容 OpenAI SDK 的工作流直接替换云端 TTS。
- 统一语音工具链：除 TTS 外，同一库内支持 STT（语音转文本）与 STS（语音转语音）推理，并提供 Python API（`from mlx_audio.tts.utils import load_model`）。
- Apple Silicon 针对性优化：基于 Apple MLX 框架利用统一内存执行本地推理，支持离线运行（下载权重后）。

### 环境要求

- 配备 Apple Silicon（M 系列芯片）的 macOS 设备。
- Python 3.11+ 与 Apple MLX 框架；可通过 `uv tool install` 或 pip 安装。
- 首次加载模型时需联网从 HuggingFace `mlx-community` 下载量化权重（3/4/6/8-bit 或 bf16）。

### 使用限制

- 仅支持 Apple Silicon macOS，不支持 Linux、Windows 或 NVIDIA CUDA 环境。
- 仓库代码采用 MIT 许可，但各具体语音模型（如 Kokoro、Qwen3-TTS、KittenTTS 等）各自保留上游权重许可，部署前需按模型核对。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 安装命令行工具：`uv tool install --force mlx-audio --prerelease=allow`。
2. 直接命令行合成语音：
   - Qwen3-TTS：`mlx_audio.tts.generate --model mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit --text 'Hello, world!' --voice Vivian --output_path ./out`
   - Kokoro：`mlx_audio.tts.generate --model mlx-community/Kokoro-82M-bf16 --text 'Hello!' --voice af_heart`
3. 启动本地 OpenAI 兼容服务并调用：
   - 启动服务：`mlx_audio.server --host 0.0.0.0 --port 8000`
   - 发起请求：`curl -X POST http://localhost:8000/v1/audio/speech -H 'Content-Type: application/json' -d '{"model": "mlx-community/Kokoro-82M-bf16", "input": "Hello!", "voice": "af_heart"}' --output speech.wav`

### 收录与来源

AI 任务用途已依据官方 README 与 GitHub 仓库元数据核对。Star 为 2026-12-25T07:30:00Z 的快照，数值 8512，达到总量 ≥1,000 条件。近期活动：[2026-12-22 · commit](https://github.com/Neywa-Labs/mlx-audio/commit/6e451db9e3816ab96111404d11585641b97b0f5d)（另有 2026-12-21 发布的 [v0.6.13](https://github.com/Neywa-Labs/mlx-audio/releases/tag/v0.6.13)）。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件（仓库标注 MIT）。

- [Official README](https://github.com/Neywa-Labs/mlx-audio/blob/main/README.md)
- [GitHub Repository](https://github.com/Neywa-Labs/mlx-audio)
- [Release v0.6.13](https://github.com/Neywa-Labs/mlx-audio/releases/tag/v0.6.13)

## English

MLX Audio (formerly `Blaizzy/mlx-audio`) is an open-source speech library built on Apple's MLX framework for running text-to-speech (TTS), speech-to-text (STT), and speech-to-speech (STS) locally on Apple Silicon Macs.

It helps developers and AI agents such as Codex and Gemini synthesize speech locally on macOS without paid cloud APIs: agents can invoke the `mlx_audio.tts.generate` CLI directly to write audio files or call the local OpenAI-compatible `mlx_audio.server` endpoint backed by Kokoro, Qwen3-TTS, KittenTTS, and other open models.

### Features

- Local multi-model TTS CLI: run `mlx_audio.tts.generate` with quantized (3/4/6/8-bit and bf16) checkpoints from HuggingFace `mlx-community`, including Kokoro, Qwen3-TTS, and KittenTTS.
- OpenAI-compatible local server: start `mlx_audio.server` to serve `/v1/audio/speech` locally so Codex, Gemini CLI, or OpenAI SDK clients can generate speech over HTTP.
- Unified speech toolkit: covers TTS, STT, and STS in one library, plus a Python API (`from mlx_audio.tts.utils import load_model`).
- Apple Silicon acceleration: built on Apple's MLX framework for local inference using unified memory once model weights are cached.

### Requirements

- macOS with Apple Silicon (M-series chips).
- Python 3.11+ and the Apple MLX framework; installable via `uv tool install` or pip.
- Internet access on first run to download quantized (3/4/6/8-bit or bf16) model weights from HuggingFace `mlx-community`.

### Limitations

- Apple Silicon macOS only; does not run on Linux, Windows, or NVIDIA CUDA.
- Repository code is MIT-licensed, while individual models (Kokoro, Qwen3-TTS, KittenTTS, etc.) retain their own upstream weight licenses.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install the CLI tool: `uv tool install --force mlx-audio --prerelease=allow`.
2. Generate speech directly from the CLI:
   - Qwen3-TTS: `mlx_audio.tts.generate --model mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit --text 'Hello, world!' --voice Vivian --output_path ./out`
   - Kokoro: `mlx_audio.tts.generate --model mlx-community/Kokoro-82M-bf16 --text 'Hello!' --voice af_heart`
3. Start the local OpenAI-compatible server and call `/v1/audio/speech`:
   - Start server: `mlx_audio.server --host 0.0.0.0 --port 8000`
   - Synthesize: `curl -X POST http://localhost:8000/v1/audio/speech -H 'Content-Type: application/json' -d '{"model": "mlx-community/Kokoro-82M-bf16", "input": "Hello!", "voice": "af_heart"}' --output speech.wav`

### Review and sources

The documented AI task use was reviewed against the official README and GitHub repository metadata. The Star snapshot at 2026-12-25T07:30:00Z is 8512, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-22 · commit](https://github.com/Neywa-Labs/mlx-audio/commit/6e451db9e3816ab96111404d11585641b97b0f5d) (and release [v0.6.13](https://github.com/Neywa-Labs/mlx-audio/releases/tag/v0.6.13) on 2026-12-21). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (MIT listed in repository).

- [Official README](https://github.com/Neywa-Labs/mlx-audio/blob/main/README.md)
- [GitHub Repository](https://github.com/Neywa-Labs/mlx-audio)
- [Release v0.6.13](https://github.com/Neywa-Labs/mlx-audio/releases/tag/v0.6.13)

## Review evidence

本次依据 GitHub API 元数据与官方 README 复核，未安装或运行上游项目。

Reviewed against GitHub API metadata and the official README; upstream software was not installed or run.

- [GitHub activity](https://github.com/Neywa-Labs/mlx-audio/commit/6e451db9e3816ab96111404d11585641b97b0f5d) (2026-12-22T17:21:27Z)
- [Official README](https://github.com/Neywa-Labs/mlx-audio/blob/main/README.md)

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
    "id": "mlx-audio",
    "name": "MLX Audio",
    "repository": "Neywa-Labs/mlx-audio",
    "repo_node_id": "R_kgDONVx8zg",
    "category": "media",
    "summary": {
      "zh-CN": "面向 Apple Silicon 的 MLX 本地语音库，提供 TTS/STT/STS 命令行与 OpenAI 兼容服务运行 Kokoro 等模型。",
      "en": "Apple Silicon MLX speech library providing a local TTS/STT/STS CLI (mlx_audio.tts.generate) and OpenAI-compatible HTTP server for Kokoro, Qwen3-TTS, and KittenTTS."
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
        "zh-CN": "为 macOS Apple Silicon 开发者与 AI 智能体提供免云端费用的本地 TTS 命令行（mlx_audio.tts.generate）与 OpenAI 兼容 /v1/audio/speech 服务。",
        "en": "Gives macOS Apple Silicon developers and AI agents a local TTS CLI (mlx_audio.tts.generate) and OpenAI-compatible /v1/audio/speech server without paid cloud APIs."
      },
      "source_url": "https://github.com/Neywa-Labs/mlx-audio/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Neywa-Labs/mlx-audio/commit/6e451db9e3816ab96111404d11585641b97b0f5d",
        "occurred_at": "2026-12-22T17:21:27Z",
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
        "url": "https://github.com/Neywa-Labs/mlx-audio/blob/main/README.md"
      },
      {
        "title": "GitHub Repository",
        "url": "https://github.com/Neywa-Labs/mlx-audio"
      },
      {
        "title": "Release v0.6.13",
        "url": "https://github.com/Neywa-Labs/mlx-audio/releases/tag/v0.6.13"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "cli",
        "http-api",
        "python-sdk"
      ],
      "capabilities": [
        "apple-silicon-mlx-tts",
        "speech-to-text-and-sts",
        "openai-compatible-speech-server",
        "quantized-voice-model-execution"
      ],
      "inputs": [
        "text",
        "audio",
        "model-weights"
      ],
      "outputs": [
        "audio",
        "text"
      ],
      "platforms": [
        "macos",
        "apple-silicon"
      ],
      "callable_entrypoint": "mlx_audio.tts.generate",
      "constraints": [
        "apple-silicon-only",
        "macos-only",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Neywa-Labs/mlx-audio",
    "repo_node_id": "R_kgDONVx8zg",
    "stargazers_count": 8512,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:30:00Z",
    "source_url": "https://api.github.com/repos/Neywa-Labs/mlx-audio"
  }
}
```

</details>
