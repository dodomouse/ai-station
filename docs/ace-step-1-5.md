# ACE-Step 1.5

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ACE-Music/ACE-Step-1.5](https://github.com/ACE-Music/ACE-Step-1.5)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 16973 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:41.786595Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:33.931885Z |

## 中文

ACE-Step 1.5 是开源本地音乐生成基础模型（MIT 许可），采用语言模型（LM）规划器结合扩散 Transformer（DiT，含 4B 参数的 XL 系列变体）的混合架构，将简短提示词与可选歌词转化为 10 秒至 10 分钟（600 秒）的完整音乐音频。

项目支持在消费级硬件上离线运行，并提供命令行脚本（`cli.py`）、本地 HTTP API 服务、Gradio Web UI、Docker 容器及 LoRA 风格微调脚本（`train.py`），供开发者与智能体集成音乐创作、翻唱重绘与配乐转换工作流。

### 主要功能

- 混合音乐生成架构：LM 通过思维链规划歌曲结构、元数据、歌词与描述，指导 DiT 合成支持 1,000+ 乐器/风格及 50+ 语种歌词的完整曲目，单次可批量生成最多 8 首。
- 多样化音频编辑：除文本/歌词生曲外，还支持翻唱生成（cover generation）、局部重绘（repainting）以及人声转背景音乐（vocal-to-BGM conversion）。
- 轻量个性化微调：支持基于少量歌曲样本运行 `train.py` 训练专属风格的 LoRA 权重。
- 多端启动与接口：仓库内置 `cli.py`、`start_api_server.sh` / `run_api_server.sh`、`start_gradio_ui.sh`（含 macOS、ROCm、Intel XPU 与 Windows `.bat` 变体）以及 `Dockerfile` / `Dockerfile.jetson`。

### 环境要求

- Python **>=3.11, <3.13**（`pyproject.toml` 声明，仓库提供 `install_uv.sh` / `uv.lock`）。
- 硬件支持 NVIDIA CUDA GPU（Windows/Linux x86_64 CUDA 12.8、Linux aarch64 CUDA 13.0、Jetson）、Apple Silicon macOS（arm64 MPS/CPU，`torch>=2.9.1`）、AMD ROCm 与 Intel XPU。
- 显存参考：基础版本可在低于 4 GB 显存下本地运行；4B 参数的 ACE-Step 1.5 XL 系列（`xl-base` / `xl-sft` / `xl-turbo`）启用卸载时需至少 12 GB 显存，推荐 20 GB 及以上。

### 使用限制

- Python 版本受限于 `>=3.11,<3.13`，不同硬件后端（CUDA、macOS arm64、ROCm、Intel XPU）需匹配各自对应的依赖配置与启动脚本。
- 模型权重托管于 Hugging Face / ModelScope，首次本地推理前需下载对应模型检查点；高参数 XL 变体对显存要求明显高于基础版。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 克隆仓库并按平台准备 Python 3.11/3.12 与 `uv` 环境（可参考仓库内的 `install_uv.sh` 与对应硬件 `requirements*.txt`）。
2. 从 Hugging Face（`ACE-Step/Ace-Step1.5` 或 XL 变体）或 ModelScope 获取所需模型权重。
3. 运行 `python cli.py`、`./start_gradio_ui.sh`（macOS 可用 `./start_gradio_ui_macos.sh`）或 `./start_api_server.sh` 执行本地音乐生成与 API 调用。

### 收录与来源

AI 时代任务可用性已依据官方 README、`pyproject.toml` 与仓库脚本核对。Star 为 2026-12-30T04:00:33.931885Z 的 GitHub API 快照（16973），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-14 · commit](https://github.com/ACE-Music/ACE-Step-1.5/commit/2e59c9d00d62c86ddb3d3b779203a20663f001f7)（`docs: highlight ACE Music v1 Flash in the README (#1409)`）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/pyproject.toml)
- [命令行入口 / cli.py](https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/cli.py)
- [API 启动脚本 / run_api_server.sh](https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/run_api_server.sh)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/ACE-Music/ACE-Step-1.5)

## English

ACE-Step 1.5 is an MIT-licensed open-source music foundation model combining a Chain-of-Thought Language Model (LM) song planner with a Diffusion Transformer (DiT, including 4B-parameter XL variants) to synthesize 10-second to 10-minute (600s) songs locally from prompts and optional lyrics.

It ships a CLI (`cli.py`), local HTTP API server scripts, Gradio Web UI launchers, Docker configurations, and LoRA training (`train.py`) across CUDA, Apple Silicon macOS, AMD ROCm, and Intel XPU hardware for developer and AI-agent audio workflows.

### Features

- Hybrid LM + DiT music generation: plans song blueprints, lyrics, and metadata across 50+ languages and 1,000+ instruments/styles, supporting batch generation of up to 8 songs simultaneously.
- Audio editing and transformation: unifies prompt-to-song synthesis with cover generation, audio repainting, and vocal-to-BGM conversion.
- Lightweight LoRA personalization: supports fine-tuning custom style LoRA adapters from a small set of reference songs via `train.py`.
- Multi-interface deployment: provides `cli.py`, API server scripts (`start_api_server.sh`, `run_api_server.sh`), Gradio UI scripts (`start_gradio_ui.sh` and platform variants for macOS, ROCm, and XPU), and `Dockerfile` / `Dockerfile.jetson`.

### Requirements

- Python **>=3.11, <3.13** (declared in `pyproject.toml`, managed with `uv`).
- Supported accelerators and platforms include NVIDIA CUDA GPUs (Windows/Linux x86_64 CUDA 12.8, Linux aarch64 CUDA 13.0, Jetson), Apple Silicon macOS (arm64 MPS/CPU), AMD ROCm, and Intel XPU.
- VRAM requirements: base models run locally in under 4 GB VRAM, whereas the 4B-parameter XL variants (`xl-base`, `xl-sft`, `xl-turbo`) require at least 12 GB VRAM with offload (20 GB+ recommended).

### Limitations

- Restricts Python to `>=3.11,<3.13`, and requires platform-specific dependency files or startup scripts for CUDA, macOS arm64, ROCm, and Intel XPU backends.
- Pretrained model checkpoints must be downloaded separately from Hugging Face or ModelScope before local offline inference.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Clone the repository and set up Python 3.11/3.12 dependencies with `uv` (using `install_uv.sh` or the matching `requirements*.txt` for your hardware backend).
2. Download the desired ACE-Step 1.5 checkpoint from Hugging Face (`ACE-Step/Ace-Step1.5` or XL series) or ModelScope.
3. Launch generation via `python cli.py`, `./start_gradio_ui.sh` (`./start_gradio_ui_macos.sh` on macOS), or `./start_api_server.sh`.

### Review and sources

The documented AI-era task usability was reviewed against the official README, `pyproject.toml`, and repository launch scripts. The Star snapshot at 2026-12-30T04:00:33.931885Z is 16973, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-14 · commit](https://github.com/ACE-Music/ACE-Step-1.5/commit/2e59c9d00d62c86ddb3d3b779203a20663f001f7) (`docs: highlight ACE Music v1 Flash in the README (#1409)`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/pyproject.toml)
- [命令行入口 / cli.py](https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/cli.py)
- [API 启动脚本 / run_api_server.sh](https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/run_api_server.sh)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/ACE-Music/ACE-Step-1.5)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:41.786595Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ace-step-1-5",
    "name": "ACE-Step 1.5",
    "repository": "ACE-Music/ACE-Step-1.5",
    "repo_node_id": "R_kgDOPpe8ZA",
    "category": "media",
    "summary": {
      "zh-CN": "开源本地音乐生成与编辑模型（LM 规划器 + DiT 架构），支持提示词与 50+ 语种歌词生成最长 10 分钟歌曲、翻唱重绘、人声转伴奏及 LoRA 微调，提供 CLI、HTTP API、Gradio 与 Docker。",
      "en": "Open-source local music generation and editing model (LM planner + DiT) supporting prompt/lyrics-to-song synthesis up to 10 minutes across 50+ languages, cover generation, audio repainting, vocal-to-BGM conversion, and LoRA training via CLI, HTTP API, Gradio UI, and Docker."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:41.786595Z",
        "en": "2026-12-30T04:00:41.786595Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供本地可调用的音乐生成基础模型、CLI、HTTP API 服务与 LoRA 微调能力，供开发者与智能体完成提示词/歌词生曲、翻唱重绘与人声转配乐任务。",
        "en": "Provides a locally runnable music foundation model with CLI, HTTP API server, Gradio UI, and LoRA training scripts for prompt-and-lyrics song generation, cover synthesis, audio repainting, and vocal-to-BGM workflows."
      },
      "source_url": "https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ACE-Music/ACE-Step-1.5/commit/2e59c9d00d62c86ddb3d3b779203a20663f001f7",
        "occurred_at": "2026-12-14T01:33:06Z",
        "reviewed_at": "2026-12-30T04:00:41.786595Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新 README 文档的提交（#1409），证明近三个日历月复核窗口内有仓库维护活动；不代表实机运行验证。",
          "en": "Commit #1409 updating README documentation establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/README.md"
      },
      {
        "title": "Python 包清单 / pyproject.toml",
        "url": "https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/pyproject.toml"
      },
      {
        "title": "命令行入口 / cli.py",
        "url": "https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/cli.py"
      },
      {
        "title": "API 启动脚本 / run_api_server.sh",
        "url": "https://github.com/ACE-Music/ACE-Step-1.5/blob/2e59c9d00d62c86ddb3d3b779203a20663f001f7/run_api_server.sh"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/ACE-Music/ACE-Step-1.5"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "cli",
        "python-sdk",
        "http-api",
        "web-ui",
        "docker-service"
      ],
      "capabilities": [
        "local-text-and-lyrics-to-music-generation",
        "long-form-song-blueprint-synthesis",
        "music-cover-and-audio-repainting",
        "vocal-to-bgm-conversion",
        "lora-style-personalization"
      ],
      "inputs": [
        "natural-language-prompt",
        "text",
        "audio",
        "model-weights"
      ],
      "outputs": [
        "audio",
        "model-weights"
      ],
      "platforms": [
        "linux",
        "windows",
        "macos",
        "apple-silicon",
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": "python cli.py",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ACE-Music/ACE-Step-1.5",
    "repo_node_id": "R_kgDOPpe8ZA",
    "stargazers_count": 16973,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:33.931885Z",
    "source_url": "https://api.github.com/repos/ACE-Music/ACE-Step-1.5"
  }
}
```

</details>
