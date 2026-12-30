# Basalt

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[jesdga95/basalt](https://github.com/jesdga95/basalt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4666 |
| 评估时间 / Evaluated at | 2026-12-09T04:04:21.542089Z |

## 中文

Basalt 是一个面向大语言模型的本地推理引擎，支持 Qwen3.8-Flash-Next、DeepSeek-V4.1-Flash、Qwen3.8-27B、Qwen4-35B-A3B、Hy4-flash、Gemma 4、GLM-5.3-Flash 等模型。它在 Linux/Windows x64 的 NVIDIA Blackwell GPU（sm_120）以及 DGX Spark、RTX Spark 的集成 Blackwell（sm_121）上运行，把放不进显存的 MoE 专家放在系统内存中；服务端同时支持 OpenAI 与 Anthropic API。

它帮助 AI 完成任务的方式是在本地提供这些模型的推理服务，供代理或应用通过兼容 API 调用。

### 主要功能

- 支持多个开放权重模型，不同模型有不同的上下文长度与草稿模型；默认开启推测解码。
- 用 NVFP4、FP8、int8 与 STQ-Trellis 等量化格式减小内存占用。
- 服务端监听 127.0.0.1，兼容 OpenAI 与 Anthropic API 协议。
- 所有模型可读取 PDF 与文本文档；部分模型支持图像与视频输入。
- 提供预编译包、容器镜像与源码构建三种入口。

### 环境要求

- 必需：Linux x86-64（AVX2）或 Windows 10 1903+ x64 搭配 NVIDIA Blackwell GPU（算力 12.0）；或 DGX Spark/GB10 的 Linux Arm64（12.1）；或 RTX Spark 的 Windows on Arm（12.1，CUDA 13.4+）。通用要求含 CUDA 13、CMake 3.24+、Ninja、Linux 上 GCC 13+、Python 3.12+，以及足够存放专家的系统内存。预编译包需要 glibc 2.38 与 GLIBCXX_3.4.32，不能在 Ubuntu 22.04 上运行。
- 可选：多 GPU 的 peer/split 模式；视频需要 `--vision` 与 FFmpeg；旧 glibc 环境可用容器镜像。
- 凭据：本地推理不需要 API 密钥；模型包通过 Hugging Face CLI 下载，服务端本身不要求任何提供方密钥。

### 使用限制

- 硬件要求特定：需要 Blackwell 架构 GPU；预编译二进制依赖较新的 glibc，不能在 Ubuntu 22.04 直接运行。
- 源码构建时必须用 `-DBASALT_MODELS` 指定要构建的模型。
- 仅支持列出的模型；上下文长度各异，草稿模型默认开启（表格另有说明者除外）。
- 视频仅 Qwen4-35B-A3B、Qwen3.8-Flash-Next、Qwen3.8-27B 支持，且需 `--vision` 与 FFmpeg；其余模型不支持视频。
- v0.7.2 变更记录突出长上下文解码与 prompt top-k 加速。

### 开始使用

1. 从 releases 下载对应平台的预编译包，或按文档从源码构建（需指定 `-DBASALT_MODELS`）。
2. 运行 `pip install -r requirements.txt`，并用 `hf download` 下载模型包到 `models/`。
3. 编写 `basalt_config.json`，填写模型路径、GPU、gpu-mode、kv、resident-experts 与端口。
4. 执行 `bin/basalt serve --config basalt_config.json`，服务默认监听 127.0.0.1。
5. 可选：对支持视频的模型启用 `--vision` 并安装 FFmpeg。

### 来源

近三个月活动：[2026-12-09 · commit](https://github.com/jesdga95/basalt/commit/a48a775545bdcb2772f866669ea5b3cc3f93a512)（0.7.2 变更记录）。Star 快照 4666，评估时间 2026-12-09T04:04:21Z。本次为文档复核，未安装或运行上游项目。

- [Official README](https://github.com/jesdga95/basalt/blob/main/README.md)
- [Website](https://basalt.jgulfo.com)
- [Releases](https://github.com/jesdga95/basalt/releases)

## English

Basalt is a local inference engine for large language models including Qwen3.8-Flash-Next, DeepSeek-V4.1-Flash, Qwen3.8-27B, Qwen4-35B-A3B, Hy4-flash, Gemma 4, and GLM-5.3-Flash. It runs on NVIDIA Blackwell GPUs (sm_120) on Linux/Windows x64 and on integrated Blackwell (sm_121) in DGX Spark and RTX Spark, keeping MoE experts that do not fit in VRAM in system RAM. The server speaks both OpenAI and Anthropic APIs.

It supports AI tasks by serving these models locally for agents and applications through compatible APIs.

### Features

- Multiple open-weight models with differing context limits and drafters; speculative decoding is on by default unless noted.
- Quantization formats such as NVFP4, FP8, int8, and STQ-Trellis reduce memory footprint.
- Server listens on 127.0.0.1 and is compatible with OpenAI and Anthropic APIs.
- Every model reads PDF and text documents; some accept images and video.
- Prebuilt archives, a container image, and source builds are available.

### Requirements

- Required: Linux x86-64 with AVX2 or Windows 10 1903+ x64 with an NVIDIA Blackwell GPU (12.0); or DGX Spark/GB10 Linux Arm64 (12.1); or RTX Spark Windows on Arm (12.1, CUDA 13.4+). General requirements include CUDA 13, CMake 3.24+, Ninja, GCC 13+ on Linux, Python 3.12+, and enough system RAM for experts. Prebuilt archives need glibc 2.38 and GLIBCXX_3.4.32, so they do not run on Ubuntu 22.04.
- Optional: multi-GPU peer/split modes; video needs `--vision` and FFmpeg; older-glibc systems can use the container image.
- Credentials: none for local inference; model packs are downloaded with the Hugging Face CLI and no provider key is required by the server.

### Limitations

- Hardware-specific: a Blackwell GPU is required, and prebuilt binaries depend on a newer glibc that Ubuntu 22.04 does not provide.
- Source builds require `-DBASALT_MODELS` to select models.
- Only the listed models are supported; context limits vary and drafters are on by default unless stated.
- Video is supported only by Qwen4-35B-A3B, Qwen3.8-Flash-Next, and Qwen3.8-27B, and requires `--vision` plus FFmpeg.
- The 0.7.2 changelog highlights long-context decode and prompt top-k speedups.

### Getting started

1. Download the prebuilt archive for your platform from releases, or build from source with `-DBASALT_MODELS` set.
2. Run `pip install -r requirements.txt` and download a model pack into `models/` with `hf download`.
3. Write `basalt_config.json` with model path, GPU, gpu-mode, kv, resident-experts, and port.
4. Run `bin/basalt serve --config basalt_config.json`; the server listens on 127.0.0.1.
5. Optional: enable `--vision` and install FFmpeg for video-capable models.

### Sources

Recent activity: [2026-12-09 · commit](https://github.com/jesdga95/basalt/commit/a48a775545bdcb2772f866669ea5b3cc3f93a512) (0.7.2 changelog). Star snapshot 4666, evaluated at 2026-12-09T04:04:21Z. Documentation review; the upstream project was not installed or run.

- [Official README](https://github.com/jesdga95/basalt/blob/main/README.md)
- [Website](https://basalt.jgulfo.com)
- [Releases](https://github.com/jesdga95/basalt/releases)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/jesdga95/basalt/commit/a48a775545bdcb2772f866669ea5b3cc3f93a512) (2026-12-09T03:59:21Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-09T04:04:21.542089Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "basalt",
    "name": "Basalt",
    "repository": "jesdga95/basalt",
    "repo_node_id": "R_kgDOU-vzGQ",
    "category": "ai",
    "summary": {
      "zh-CN": "面向 NVIDIA Blackwell 显卡的本地推理服务端（basalt serve），支持 MoE 系统内存卸载、低比特量化与 OpenAI/Anthropic 兼容 API。",
      "en": "Local C++/CUDA LLM and VLM inference server (`basalt serve`) for NVIDIA Blackwell GPUs with system-RAM MoE offloading, NVFP4/FP8 quantization, and OpenAI/Anthropic HTTP APIs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-09T04:04:21.542089Z",
        "en": "2026-12-09T04:04:21.542089Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向 NVIDIA Blackwell 的本地推理引擎，提供 OpenAI 与 Anthropic 兼容 API。",
        "en": "A local inference engine optimized for NVIDIA Blackwell with OpenAI- and Anthropic-compatible APIs."
      },
      "source_url": "https://github.com/jesdga95/basalt/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/jesdga95/basalt/commit/a48a775545bdcb2772f866669ea5b3cc3f93a512",
        "occurred_at": "2026-12-09T03:59:21Z",
        "reviewed_at": "2026-12-09T04:04:21.542089Z",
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
        "url": "https://github.com/jesdga95/basalt/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli",
        "http-api",
        "docker-service"
      ],
      "capabilities": [
        "blackwell-gpu-local-llm-serving",
        "moe-expert-system-ram-offloading",
        "nvfp4-fp8-int8-quantized-inference",
        "speculative-decoding-acceleration",
        "openai-and-anthropic-compatible-api"
      ],
      "inputs": [
        "model-weights",
        "text",
        "pdf-document",
        "image"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "windows",
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": "bin/basalt serve --config basalt_config.json",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "jesdga95/basalt",
    "repo_node_id": "R_kgDOU-vzGQ",
    "stargazers_count": 4666,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-09T04:04:21.542089Z",
    "source_url": "https://api.github.com/repos/jesdga95/basalt"
  }
}
```

</details>
