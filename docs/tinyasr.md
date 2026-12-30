# tinyasr

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[dkaraush/tinyasr](https://github.com/dkaraush/tinyasr)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 7360 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:00.656411Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:53.972859Z |

## 中文

`tinyasr` 是零外部依赖的轻量级多语言语音识别（ASR）Rust 库与 INT4 量化 Zipformer 模型集合（Apache-2.0 许可），单个压缩模型体积仅约 30–38 MiB（运行内存约 120 MiB），即可在移动端、桌面端及浏览器（WebAssembly）上离线识别 75 种语言及文字变体。

仓库同时提供 Rust crate（`rlib`）、C 静态库接口（`include/tinyasr.h` 与 `include/tinylid.h`）以及浏览器在线演示页面，内置流式与全上下文二次精修转写、Silero VAD、标点大小写恢复、词级时间戳、长文本自动分段（`tinypar`）和 78 语种口语语种识别（`tinylid`），适合端侧语音智能体与嵌入式/跨平台离线转写集成。

### 主要功能

- 超小体积与端侧高速推理：INT4 量化模型约 30–38 MiB，纯 Rust 多线程实现针对 ARM（`i8mm`、`dotprod`、NEON）、`x86_64`（AVX-512 VNNI、AVX-VNNI、AVX2、AVX）及 WebAssembly（SIMD128、Relaxed SIMD）手写 SIMD 内核。
- 流式实时输出 + 二次精修：支持边说边出字的实时流式更新，以及在恒定约 2–3 MiB 音频内存开销下对完整录音执行更高精度的分块全上下文二次解码。
- 开箱即用后处理与语种识别：自动输出标点、大小写、词级时间戳与长文自动分段（700 KB `tinypar`），内置 Silero VAD 与话轮结束（end-of-turn）检测，并集成 ~4 MiB 的 4-bit Whisper-tiny 语种识别模块 `tinylid`（覆盖 78 种语言，过滤音乐、噪音与静音）。
- Rust 与 C ABI 双接口：可通过 `cargo build --release --features c-api` 编译出静态库 `target/release/libtinyasr.a`，搭配 `include/tinyasr.h` 与 `include/tinylid.h` 嵌入 C/C++、移动应用或跨语言宿主。

### 环境要求

- 编译原生 Rust 库或 C 静态库需要支持 **Rust 2024 edition** 的 Rust 工具链（`Cargo.toml` 声明 `edition = "2024"`，无第三方 crate 依赖）。
- 浏览器端运行需要支持 WebAssembly（推荐支持 SIMD128 / Relaxed SIMD）的现代浏览器。
- 推理时需下载对应的 INT4 语言模型文件（托管于 Hugging Face `TelegramMessenger/TinyASR`）。

### 使用限制

- 仓库提供底层 Rust crate、C 头文件静态库与 Web 演示工程，并非开箱带通用命令行子命令的独立音频处理 CLI 程序。
- 极低体积 INT4 模型主要面向端侧低资源与实时离线场景，特定语种或专业领域词错误率（WER/CER）应结合官方基准表按需评估。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 克隆仓库并安装支持 Rust 2024 edition 的 Cargo 工具链，运行 `cargo build --release --features c-api` 构建 `target/release/libtinyasr.a`（或作为 Rust `rlib` 引入）。
2. 从 Hugging Face（`https://huggingface.co/TelegramMessenger/TinyASR`）下载目标语种的 ~30–38 MiB INT4 模型文件（及按需使用的 `tinylid` / `tinypar` 模型）。
3. 通过 Rust API 或 `include/tinyasr.h`、`include/tinylid.h` 头文件在桌面、移动端或 WebAssembly 应用中接入流式语音识别与话轮检测。

### 收录与来源

AI 时代任务可用性已依据官方 README、`Cargo.toml` 与基准页面核对。Star 为 2026-12-30T04:00:53.972859Z 的 GitHub API 快照（7360），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/dkaraush/tinyasr/commit/c2e03f26442ab2e4b9e14c3919a85eede2f86d84)（`Update README.md: Zipformer mention`）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件（上游采用 Apache-2.0 许可）。

- [官方 README / Official README](https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/README.md)
- [Rust 包清单 / Cargo.toml](https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/Cargo.toml)
- [基准报告页面 / benchmark.html](https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/benchmark.html)
- [在线 Web 演示 / Live web demo](https://dkaraush.github.io/tinyasr/web/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/dkaraush/tinyasr)

## English

`tinyasr` is an Apache-2.0 licensed, zero-dependency Rust speech recognition library and collection of quantized INT4 Zipformer models (~30–38 MiB gzipped per model, ~120 MiB runtime RAM) delivering offline multilingual ASR across 75 languages on mobile, desktop, and browser (WebAssembly) targets.

Exposing both a Rust library (`rlib`) and a C static library (`include/tinyasr.h`, `include/tinylid.h`), it bundles streaming plus full-context second-pass decoding, Silero VAD, end-of-turn detection, punctuation, capitalization, word timestamps, paragraph splitting (`tinypar`), and 78-language spoken language identification (`tinylid`).

### Features

- Compact footprint and SIMD acceleration: ~30–38 MiB INT4 models with multi-threaded SIMD kernels for ARM (`i8mm`, `dotprod`, NEON), `x86_64` (AVX-512 VNNI, AVX-VNNI, AVX2, AVX), and WebAssembly (SIMD128, Relaxed SIMD).
- Streaming + chunked second pass: provides live partial updates for active utterances alongside a higher-accuracy full-context pass over finished recordings using ~2–3 MiB constant audio RAM.
- Production-ready transcription and language ID: outputs punctuation, capitalization, word timestamps, automatic paragraph breaks (`tinypar`, 700 KB), built-in Silero VAD, end-of-turn detection, and `tinylid` (78-language 4-bit Whisper-tiny encoder, ~4 MiB).
- Portable Rust and C APIs: builds as a zero-dependency Rust crate or `libtinyasr.a` via `cargo build --release --features c-api` with `include/tinyasr.h` and `include/tinylid.h`.

### Requirements

- A Rust toolchain supporting **edition 2024** (`Cargo.toml`) to compile native `rlib` or `staticlib` artifacts.
- A WebAssembly-capable browser (with SIMD128 / Relaxed SIMD for peak speed) for in-browser inference.
- Pre-quantized INT4 model weights downloaded from Hugging Face (`TelegramMessenger/TinyASR`).

### Limitations

- Distributed as an embeddable Rust/C library and WebAssembly demo rather than a standalone general-purpose CLI transcription binary.
- Quantized ~30–38 MiB models optimize for on-device latency and small downloads; check the upstream FLEURS and Common Voice 17 benchmark table for per-language WER/CER trade-offs.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Clone the repository and build the native static library with `cargo build --release --features c-api` (producing `target/release/libtinyasr.a`), or depend on the crate directly from Rust.
2. Fetch the target ~30–38 MiB INT4 language model from `https://huggingface.co/TelegramMessenger/TinyASR`.
3. Link against `libtinyasr.a` using `include/tinyasr.h` (and `include/tinylid.h` for language ID) or run the browser WebAssembly build.

### Review and sources

The documented AI-era task usability was reviewed against the official README, `Cargo.toml`, and benchmark report. The Star snapshot at 2026-12-30T04:00:53.972859Z is 7360, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/dkaraush/tinyasr/commit/c2e03f26442ab2e4b9e14c3919a85eede2f86d84) (`Update README.md: Zipformer mention`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses Apache-2.0).

- [官方 README / Official README](https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/README.md)
- [Rust 包清单 / Cargo.toml](https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/Cargo.toml)
- [基准报告页面 / benchmark.html](https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/benchmark.html)
- [在线 Web 演示 / Live web demo](https://dkaraush.github.io/tinyasr/web/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/dkaraush/tinyasr)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:00.656411Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "tinyasr",
    "name": "tinyasr",
    "repository": "dkaraush/tinyasr",
    "repo_node_id": "R_kgDOVoDmlA",
    "category": "media",
    "summary": {
      "zh-CN": "零依赖端侧多语言语音识别 Rust 库与 C API（含 WebAssembly 支持），采用约 30–38 MiB 的 INT4 量化 Zipformer 模型离线识别 75 种语言，内置流式与二次精修解码、Silero VAD、标点时间戳与 78 语种识别。",
      "en": "Zero-dependency Rust crate and C static library (with WebAssembly support) for offline on-device speech recognition across 75 languages using ~30-38 MiB INT4 Zipformer models, featuring streaming + second-pass decoding, Silero VAD, word timestamps, punctuation, and 78-language identification."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:00.656411Z",
        "en": "2026-12-30T04:01:00.656411Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为语音智能体、桌面/移动客户端与浏览器应用提供超低体积离线多语种 ASR、VAD 话轮结束检测、词级时间戳与语种识别的原生 Rust/C/Wasm 引擎。",
        "en": "Provides voice agents, mobile/desktop apps, and browser runtimes with a tiny offline multilingual ASR, VAD end-of-turn detector, word-timestamping, and spoken language-ID engine via Rust, C API, and WebAssembly."
      },
      "source_url": "https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/dkaraush/tinyasr/commit/c2e03f26442ab2e4b9e14c3919a85eede2f86d84",
        "occurred_at": "2026-12-29T14:22:19Z",
        "reviewed_at": "2026-12-30T04:01:00.656411Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "补充 README 中 Zipformer 架构说明的仓库提交，证明近三个日历月复核窗口内有维护活动；不代表实机运行验证。",
          "en": "Commit updating README with Zipformer architecture details establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/README.md"
      },
      {
        "title": "Rust 包清单 / Cargo.toml",
        "url": "https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/Cargo.toml"
      },
      {
        "title": "基准报告页面 / benchmark.html",
        "url": "https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/benchmark.html"
      },
      {
        "title": "在线 Web 演示 / Live web demo",
        "url": "https://dkaraush.github.io/tinyasr/web/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/dkaraush/tinyasr"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "rust-crate",
        "c-cpp-sdk",
        "web-ui"
      ],
      "capabilities": [
        "int4-quantized-on-device-multilingual-asr",
        "streaming-and-second-pass-speech-transcription",
        "vad-punctuation-and-word-timestamp-generation",
        "spoken-language-identification",
        "wasm-arm-and-x86-simd-inference"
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
        "linux",
        "macos",
        "windows",
        "apple-silicon",
        "android",
        "ios",
        "browser"
      ],
      "callable_entrypoint": "cargo build --release --features c-api",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "dkaraush/tinyasr",
    "repo_node_id": "R_kgDOVoDmlA",
    "stargazers_count": 7360,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:53.972859Z",
    "source_url": "https://api.github.com/repos/dkaraush/tinyasr"
  }
}
```

</details>
