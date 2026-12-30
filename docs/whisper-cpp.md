# whisper.cpp

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 56579 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:34.198703Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:30.118856Z |

## 中文

`whisper.cpp` 是 OpenAI Whisper 自动语音识别（ASR）模型的纯 C/C++ 高性能移植实现（MIT 许可），基于 `ggml` 张量库构建，无第三方运行时依赖，推理阶段零动态内存分配，并提供 `whisper-cli` 命令行工具与 `include/whisper.h` C 语言 API。

它支持混合 F16/F32 精度、整数量化与语音活动检测（VAD），可在纯 CPU、Apple Silicon（ARM NEON、Accelerate、Metal 与 Core ML）、NVIDIA CUDA、AMD ROCm、Vulkan、OpenVINO 以及嵌入式/移动端离线运行，广泛服务于 AI 智能体的本地语音转写、离线语音助手、视频字幕提取与跨平台端侧集成任务。

### 主要功能

- **零外部依赖纯 C/C++ 推理与 C API**：核心高层逻辑集中在 `include/whisper.h` 与 `src/whisper.cpp`，推理时零内存分配，易于通过 `bindings/` 嵌入各类语言与端侧应用。
- **广泛的硬件加速与量化支持**：原生优化 Apple Silicon（NEON / Accelerate / Metal / Core ML）、x86 AVX、POWER VSX、纯 CPU、NVIDIA GPU、AMD ROCm、Vulkan、OpenVINO 以及 AMD Ryzen AI / 华为昇腾 NPU 与摩尔线程 GPU，支持 F16/F32 混合精度与整数量化。
- **全平台覆盖与内置 VAD**：支持 macOS（Intel/Arm）、Linux/FreeBSD、Windows（MSVC/MinGW）、iOS、Android、Raspberry Pi、WebAssembly 与 Docker 容器，并内置语音活动检测（VAD）及离线语音指令示例。

### 环境要求

- 从源码编译需支持 C/C++ 的编译器与 `CMake`（`CMakeLists.txt` 最低声明 `VERSION 3.5`）或 `Make`。
- 运行前需通过仓库脚本（如 `sh ./models/download-ggml-model.sh base.en`）下载转换为自定义 `ggml` 格式的 Whisper 模型权重；若输入音频并非 16-bit WAV，还需配合 `ffmpeg` 进行预处理转换。

### 使用限制

- 官方 README 明确说明示例命令行工具 `whisper-cli`（`examples/cli`）当前**仅直接接受 16-bit WAV 音频文件**，处理 MP3/MP4/M4A 等格式前须先用 `ffmpeg` 转换采样格式。
- 不同硬件后端（如 Core ML、CUDA、ROCm、Vulkan、OpenVINO 或 SYCL）需要在 CMake 构建阶段显式启用对应编译选项并准备相应驱动/SDK。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 克隆仓库 `git clone https://github.com/ggml-org/whisper.cpp.git` 并进入目录，运行 `sh ./models/download-ggml-model.sh base.en` 下载 `ggml` 格式模型（或直接执行 `make base.en` 运行快速演示）。
2. 使用 CMake 编译工程：`cmake -B build && cmake --build build -j --config Release`。
3. 将待转写音频转换为 16-bit WAV 后，执行 `./build/bin/whisper-cli -f samples/jfk.wav` 完成离线语音识别（可通过 `./build/bin/whisper-cli -h` 查看详细参数）。

### 收录与来源

AI 任务用途已依据官方文档与构建脚本核对。Star 为 2026-12-30T04:21:30.118856Z 的 GitHub API 快照（56579），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-11 · commit](https://github.com/ggml-org/whisper.cpp/commit/c331e9ca30b539cb5104150cabd654b6d6cd011c)（`examples : reject invalid n_dims in ggml_common_quantize_0 (#4240)`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/README.md)
- [CMake 构建清单 / CMakeLists.txt](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/CMakeLists.txt)
- [SYCL 说明 / README_sycl.md](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/README_sycl.md)
- [XCFramework 构建脚本 / build-xcframework.sh](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/build-xcframework.sh)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/ggml-org/whisper.cpp)

## English

`whisper.cpp` is an MIT-licensed, dependency-free C/C++ port of OpenAI's Whisper automatic speech recognition (ASR) model built on `ggml`, providing zero runtime memory allocations, a C-style library API (`include/whisper.h`), and the `whisper-cli` command-line transcription tool.

With mixed F16/F32 precision, integer quantization, Voice Activity Detection (VAD), and hardware backends spanning CPU, Apple Silicon (NEON, Accelerate, Metal, Core ML), NVIDIA GPU, AMD ROCm, Vulkan, OpenVINO, mobile, and WebAssembly, it powers local speech-to-text transcription and offline voice assistants for developers and AI agents.

### Features

- **Dependency-free C/C++ engine and C API**: Implements high-level Whisper inference in `include/whisper.h` and `src/whisper.cpp` on top of `ggml` with zero runtime allocations and multi-language `bindings/`.
- **Broad hardware acceleration and quantization**: Supports integer quantization, mixed F16/F32 precision, CPU-only execution (ARM NEON, x86 AVX, POWER VSX), Apple Metal/Core ML, NVIDIA GPUs, AMD ROCm, Vulkan, OpenVINO, and NPU backends.
- **Cross-platform deployment and VAD**: Runs across macOS, Linux/FreeBSD, Windows (MSVC/MinGW), iOS, Android, Raspberry Pi, WebAssembly, and Docker, with built-in Voice Activity Detection.

### Requirements

- A C/C++ toolchain with `CMake` (`CMakeLists.txt` specifies `VERSION 3.5` minimum) or `Make` to build from source.
- Whisper weights converted to `ggml` format (for example via `sh ./models/download-ggml-model.sh base.en`), plus `ffmpeg` when converting non-WAV audio inputs.

### Limitations

- Upstream notes that the `whisper-cli` example currently accepts **16-bit WAV files only**, so other audio/video formats must be converted beforehand (for example with `ffmpeg`).
- Optional GPU/NPU backends (Metal, Core ML, CUDA, ROCm, Vulkan, OpenVINO, SYCL) require enabling their respective CMake build flags and installing vendor runtimes.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Clone `https://github.com/ggml-org/whisper.cpp.git` and download a `ggml` model such as `sh ./models/download-ggml-model.sh base.en` (or run `make base.en` for a one-step demo).
2. Build the binaries with CMake: `cmake -B build && cmake --build build -j --config Release`.
3. Convert input audio to 16-bit WAV if needed and run `./build/bin/whisper-cli -f samples/jfk.wav` (check `./build/bin/whisper-cli -h` for CLI flags).

### Review and sources

The documented AI task use was reviewed against the official README and `CMakeLists.txt`. The Star snapshot at 2026-12-30T04:21:30.118856Z records 56579 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-11 · commit](https://github.com/ggml-org/whisper.cpp/commit/c331e9ca30b539cb5104150cabd654b6d6cd011c) (`examples : reject invalid n_dims in ggml_common_quantize_0 (#4240)`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/README.md)
- [CMake 构建清单 / CMakeLists.txt](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/CMakeLists.txt)
- [SYCL 说明 / README_sycl.md](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/README_sycl.md)
- [XCFramework 构建脚本 / build-xcframework.sh](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/build-xcframework.sh)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/ggml-org/whisper.cpp)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:34.198703Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "whisper-cpp",
    "name": "whisper.cpp",
    "repository": "ggml-org/whisper.cpp",
    "repo_node_id": "R_kgDOIEMdig",
    "category": "media",
    "summary": {
      "zh-CN": "基于 ggml 的零依赖纯 C/C++ OpenAI Whisper 语音识别引擎，提供 whisper-cli 与 C API，支持整数量化、VAD 及 CPU/Apple Silicon/CUDA/Vulkan/Wasm 离线转写。",
      "en": "MIT-licensed dependency-free C/C++ port of OpenAI Whisper on ggml offering `whisper-cli` and a C API (`whisper.h`) with integer quantization, VAD, and CPU, Apple Silicon Metal/Core ML, CUDA, ROCm, Vulkan, mobile, and Wasm inference."
    },
    "alternatives": [
      "whisper",
      "faster-whisper",
      "whisperx",
      "sherpa-onnx"
    ],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:34.198703Z",
        "en": "2026-12-30T04:21:34.198703Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供轻量离线运行的 whisper-cli 命令行与 C API，支持量化模型与全平台硬件加速，便于 AI 智能体与端侧应用执行本地语音转文本及离线语音交互。",
        "en": "Provides a lightweight, offline `whisper-cli` executable and zero-allocation C API supporting quantized `ggml` models across desktop, server, mobile, and WebAssembly for agent speech transcription and voice input."
      },
      "source_url": "https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ggml-org/whisper.cpp/commit/c331e9ca30b539cb5104150cabd654b6d6cd011c",
        "occurred_at": "2026-12-11T11:43:48Z",
        "reviewed_at": "2026-12-30T04:21:34.198703Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的量化示例校验修正提交（#4240），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub commit (#4240) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/README.md"
      },
      {
        "title": "CMake 构建清单 / CMakeLists.txt",
        "url": "https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/CMakeLists.txt"
      },
      {
        "title": "SYCL 说明 / README_sycl.md",
        "url": "https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/README_sycl.md"
      },
      {
        "title": "XCFramework 构建脚本 / build-xcframework.sh",
        "url": "https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/build-xcframework.sh"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/ggml-org/whisper.cpp"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "cli",
        "c-cpp-sdk",
        "docker-service"
      ],
      "capabilities": [
        "local-cpp-speech-recognition",
        "ggml-integer-quantized-asr",
        "apple-silicon-metal-coreml-acceleration",
        "voice-activity-detection-vad",
        "zero-dependency-c-api-inference"
      ],
      "inputs": [
        "audio",
        "model-weights"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "windows",
        "apple-silicon",
        "cuda-gpu",
        "docker",
        "browser",
        "android",
        "ios"
      ],
      "callable_entrypoint": "./build/bin/whisper-cli -f samples/jfk.wav",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ggml-org/whisper.cpp",
    "repo_node_id": "R_kgDOIEMdig",
    "stargazers_count": 56579,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:30.118856Z",
    "source_url": "https://api.github.com/repos/ggml-org/whisper.cpp"
  }
}
```

</details>
