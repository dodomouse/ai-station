# ACE-Step

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ACE-Music/ACE-Step](https://github.com/ACE-Music/ACE-Step)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 5356 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:41.786570Z |

## 中文

ACE-Step 是开源音乐生成基座模型与推理/微调工具链，结合扩散生成、深度压缩自编码器（DCAE）与轻量线性 Transformer，支持文本/歌词生曲、Audio2Audio 重混、歌词编辑、音色克隆、分轨生成及 LoRA 微调。

### 主要功能

- 支持最长约 4 分钟的带歌词对齐音乐合成，兼顾旋律、和声、节奏一致性与推理速度。
- 提供 Audio2Audio、音色克隆、歌词局部编辑、混音及人声/伴奏生成（如 `lyric2vocal`、`singing2accompaniment`）。
- 提供 `acestep` CLI、`infer.py`、`infer-api.py`、Gradio 交互界面、ComfyUI 工作流示例以及基于 `trainer.py` / `trainer-api.py` 的 LoRA 训练流程。

### 环境要求

- 推荐使用 Python 3.10 与支持 CUDA 的 GPU（官方 `Dockerfile` 基于 `nvidia/cuda:12.6.0-runtime-ubuntu22.04`）；开启 CPU offload 与重叠解码优化后峰值显存可降至约 8 GB。
- Windows 下启用 `torch_compile` 需额外安装 `pip install triton-windows`；首次运行需从 Hugging Face 或 ModelScope 下载预训练权重（如 `ACE-Step-v1-3.5B`）。

### 使用限制

- 高速生成与 LoRA 训练依赖 GPU 显存与算力；无 GPU 或未启用内存卸载时难以流畅合成长曲目。
- 音色克隆与风格迁移应遵守目标音源版权与肖像/声音合规要求。

### 开始使用

克隆仓库并通过 `pip install -r requirements.txt` 与 `pip install .` 安装后（或使用仓库 `Dockerfile` / `docker-compose.yaml`），运行 `acestep --torch_compile true --cpu_offload true --overlapped_decode true` 启动本地服务，或通过 `infer.py` / `infer-api.py` 进行脚本与 API 推理。

### 收录与来源

- 近期活动：[2026-12-14 · Commit 2571b81](https://github.com/ACE-Music/ACE-Step/commit/2571b814cadfee592e10db0daa14a629148981e9)（`docs: highlight ACE Music v1 Flash in the README (#435)`）。
- Star 快照：[GitHub API](https://api.github.com/repos/ACE-Music/ACE-Step) 于 `2026-12-30T04:00:33.931885Z` 记录 5356 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/README.md) · [Dockerfile](https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/Dockerfile) · [infer.py](https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/infer.py) · [infer-api.py](https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/infer-api.py)

## English

ACE-Step is an open-source music generation foundation model and inference/training toolkit combining diffusion synthesis, Deep Compression AutoEncoder (DCAE), and a linear transformer for text/lyric-to-music generation, Audio2Audio remixing, lyric editing, voice cloning, and LoRA fine-tuning.

### Features

- Synthesizes up to 4 minutes of coherent music aligned with lyrics, melody, harmony, and rhythm.
- Supports Audio2Audio generation, voice cloning, lyric editing, remixing, and track tasks such as `lyric2vocal` and `singing2accompaniment`.
- Ships with the `acestep` CLI, `infer.py`, `infer-api.py`, Gradio demo UI, ComfyUI workflow JSON, Docker deployment, and `trainer.py` / `trainer-api.py` LoRA training scripts.

### Requirements

- Python 3.10 and a CUDA GPU are recommended (the official `Dockerfile` uses `nvidia/cuda:12.6.0-runtime-ubuntu22.04`); memory optimization flags reduce peak VRAM usage to around 8 GB.
- Using `torch_compile` on Windows requires `pip install triton-windows`; pretrained checkpoints (`ACE-Step-v1-3.5B`) are fetched from Hugging Face or ModelScope.

### Limitations

- Fast multi-minute synthesis and LoRA fine-tuning require dedicated GPU acceleration.
- Voice cloning and audio remixing outputs remain subject to the rights and consent governing any reference audio.

### Getting started

Install the package from a local clone (`pip install -r requirements.txt` and `pip install .`) or build via `docker-compose.yaml`, then launch `acestep --torch_compile true --cpu_offload true --overlapped_decode true` or invoke `infer.py` / `infer-api.py` for programmatic synthesis.

### Review and sources

- Recent activity: [2026-12-14 · Commit 2571b81](https://github.com/ACE-Music/ACE-Step/commit/2571b814cadfee592e10db0daa14a629148981e9) (`docs: highlight ACE Music v1 Flash in the README (#435)`).
- Star snapshot: [GitHub API](https://api.github.com/repos/ACE-Music/ACE-Step) recorded 5356 stars at `2026-12-30T04:00:33.931885Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/README.md) · [Dockerfile](https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/Dockerfile) · [infer.py](https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/infer.py) · [infer-api.py](https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/infer-api.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:41.786570Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ace-step",
    "name": "ACE-Step",
    "repository": "ACE-Music/ACE-Step",
    "repo_node_id": "R_kgDOOg6t_g",
    "category": "media",
    "summary": {
      "zh-CN": "开源音乐生成基座模型与 CLI/API 工具链（acestep、infer-api.py），支持文本歌词生曲、Audio2Audio 重混、音色克隆、歌词编辑与 LoRA 微调。",
      "en": "Open-source diffusion music generation foundation model with CLI, HTTP API, Gradio UI, and Docker support for lyric-aligned song synthesis, Audio2Audio remixing, voice cloning, and LoRA training."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:41.786570Z",
        "en": "2026-12-30T04:00:41.786570Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供本地 CLI、Python 脚本与 HTTP API，供开发者与智能体按提示词、歌词或参考音频合成长曲目并微调音乐 LoRA。",
        "en": "Exposes CLI, Python scripts, and HTTP API entrypoints for generating full lyric-aligned songs, Audio2Audio remixes, and custom LoRA adapters locally."
      },
      "source_url": "https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ACE-Music/ACE-Step/commit/2571b814cadfee592e10db0daa14a629148981e9",
        "occurred_at": "2026-12-14T01:33:02Z",
        "reviewed_at": "2026-12-30T04:00:41.786570Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 2571b81：在 README 中补充 ACE Music v1 Flash 说明（#435）。",
          "en": "Commit 2571b81: docs: highlight ACE Music v1 Flash in the README (#435)."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/README.md"
      },
      {
        "title": "Dockerfile",
        "url": "https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/Dockerfile"
      },
      {
        "title": "infer-api.py",
        "url": "https://github.com/ACE-Music/ACE-Step/blob/2571b814cadfee592e10db0daa14a629148981e9/infer-api.py"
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
        "text-and-lyric-to-music-generation",
        "audio-to-audio-remixing",
        "lyric-editing-and-vocal-synthesis",
        "voice-cloning-music-control",
        "music-lora-fine-tuning"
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
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": "acestep --torch_compile true --cpu_offload true --overlapped_decode true",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ACE-Music/ACE-Step",
    "repo_node_id": "R_kgDOOg6t_g",
    "stargazers_count": 5356,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:33.931885Z",
    "source_url": "https://api.github.com/repos/ACE-Music/ACE-Step"
  }
}
```

</details>
