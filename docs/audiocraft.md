# AudioCraft

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 24127 |
| 评估时间 / Evaluated at | 2026-12-30T04:20:55.530813Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:20:46.660602Z |

## 中文

AudioCraft 是 Meta FAIR 开源的深度学习音频处理与生成 PyTorch 研究库，统一提供文本/旋律可控音乐生成（MusicGen、MusicGen Style、JASCO、MAGNeT）、文本生成环境音效（AudioGen）、高保真神经音频编解码器（EnCodec 与 Multi Band Diffusion）以及音频水印（AudioSeal）的推理与训练代码。

开发者与 AI 智能体在视频配乐、环境音效合成、神经音频离散 Token 压缩或模型微调实验中，可通过 `pip install -U audiocraft` 调用 Python API 生成可控配乐与声效，或基于仓库 `config/` 与 `egs/` 复现完整训练流程。

### 主要功能

- **多模型可控音乐与音效生成**：集成 `MusicGen`（文本与旋律条件音乐生成）、`MusicGen Style`（文本与风格参考）、`JASCO`（和弦、旋律与鼓轨条件生成，附 `jasco_demo.ipynb`）、`AudioGen`（文本转音效）及非自回归模型 `MAGNeT`。
- **高保真神经音频编解码与扩散解码**：内置 `EnCodec` 神经音频压缩/分词器与兼容的 `Multi Band Diffusion` 解码器。
- **音频水印与完整 PyTorch 训练管线**：支持 `AudioSeal` 音频水印（可通过 `pip install -e '.[wm]'` 安装扩展），并公开 EnCodec、MusicGen、Multi Band Diffusion 与 JASCO 的训练代码。

### 环境要求

- 官方 README 指定安装基准为 `Python 3.9` 与 `PyTorch 2.1.0`（`setup.py` 最低声明 `python_requires >= 3.8.0`，建议在安装 `xformers` 与 `audiocraft` 前先安装 `torch==2.1.0`）。
- 建议系统安装 `ffmpeg`（通过操作系统包管理器或 Conda `ffmpeg<5`），模型权重缓存目录可通过 `AUDIOCRAFT_CACHE_DIR` 环境变量自定义。

### 使用限制

- **代码与模型权重采用不同许可**：仓库源码以 **MIT** 许可发布（`LICENSE`），但官方预训练模型权重采用 **CC-BY-NC 4.0** 非商用许可（`LICENSE_weights`），未另行获得授权前不可将官方权重用于商业生产。
- 训练功能必须从克隆的本地仓库以可编辑模式安装（`python -m pip install -e .`），且生成与训练通常需要具备足够显存的 GPU 环境。
- 本次为文档复核，未安装或运行上游项目。PR 仅作为窗口内活动证据，不代表变更已合并。许可不作为本次准入条件。

### 开始使用

1. 准备 Python 3.9 环境并安装 PyTorch 与 `ffmpeg`：`python -m pip install 'torch==2.1.0'`。
2. 运行 `python -m pip install -U audiocraft` 安装稳定版推理包（若需训练模型，克隆仓库后运行 `python -m pip install -e .`；需水印训练则运行 `python -m pip install -e '.[wm]'`）。
3. 查阅 [AudioCraft API 文档](https://facebookresearch.github.io/audiocraft/api_docs/audiocraft/index.html) 或 [`jasco_demo.ipynb`](https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/jasco_demo.ipynb) 加载 MusicGen / AudioGen / EnCodec 模型执行音频生成或编码。

### 收录与来源

AI 任务用途已依据官方文档、`setup.py` 与示例文件核对。Star 为 2026-12-30T04:20:46.660602Z 的 GitHub API 快照（24127），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-13 · PR #640](https://github.com/facebookresearch/audiocraft/pull/640)（窗口内仓库 PR 活动更新）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/README.md)
- [安装清单 / setup.py](https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/setup.py)
- [JASCO 示例 / jasco_demo.ipynb](https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/jasco_demo.ipynb)
- [API 文档 / API documentation](https://facebookresearch.github.io/audiocraft/api_docs/audiocraft/index.html)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/facebookresearch/audiocraft)

## English

AudioCraft is Meta FAIR's PyTorch library for deep-learning audio processing and generation, uniting inference and training pipelines for controllable music generation (MusicGen, MusicGen Style, JASCO, MAGNeT), text-to-sound synthesis (AudioGen), neural audio compression/tokenization (EnCodec and Multi Band Diffusion), and audio watermarking (AudioSeal).

Developers and AI agents building video soundtracks, sound-effect pipelines, or audio-tokenization experiments can install `audiocraft` as a Python SDK or clone the repository in editable mode to run custom training grids.

### Features

- **Text, melody, chord, and style-conditioned audio generation**: Bundles `MusicGen`, `MusicGen Style`, `JASCO` (chord/melody/drum conditioning, demonstrated in `jasco_demo.ipynb`), `AudioGen` (text-to-sound), and non-autoregressive `MAGNeT`.
- **Neural audio codec and diffusion decoding**: Ships `EnCodec` high-fidelity neural audio compression/tokenization and the EnCodec-compatible `Multi Band Diffusion` decoder.
- **Audio watermarking and PyTorch training**: Integrates `AudioSeal` watermarking (`pip install -e '.[wm]'`) alongside full training pipelines for EnCodec, MusicGen, Multi Band Diffusion, and JASCO.

### Requirements

- Upstream installation instructions target `Python 3.9` and `PyTorch 2.1.0` (`python -m pip install 'torch==2.1.0'` prior to installing `audiocraft`), alongside `ffmpeg` (for example `conda install "ffmpeg<5" -c conda-forge`).
- Model cache locations can be configured via `AUDIOCRAFT_CACHE_DIR` as well as standard Hugging Face and Torch Hub cache settings.

### Limitations

- **Split code and model-weight licensing**: Source code is MIT-licensed (`LICENSE`), whereas official pretrained model weights are released under **CC-BY-NC 4.0** non-commercial terms (`LICENSE_weights`).
- Running training pipelines requires cloning the repository and installing in editable mode (`python -m pip install -e .`), typically on a CUDA-capable GPU.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing is not an admission criterion.

### Getting started

1. Install PyTorch 2.1.0 and `ffmpeg` in a Python 3.9 environment, then run `python -m pip install -U audiocraft` (or `python -m pip install -e .` from a local clone for training).
2. Set `AUDIOCRAFT_CACHE_DIR` if you want downloaded Hugging Face checkpoints stored in a custom directory.
3. Follow the [AudioCraft API documentation](https://facebookresearch.github.io/audiocraft/api_docs/audiocraft/index.html) or [`jasco_demo.ipynb`](https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/jasco_demo.ipynb) to synthesize music, sound effects, or EnCodec tokens in Python.

### Review and sources

The documented AI task use was reviewed against the official README, `setup.py`, and `jasco_demo.ipynb`. The Star snapshot at 2026-12-30T04:20:46.660602Z records 24127 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-13 · PR #640](https://github.com/facebookresearch/audiocraft/pull/640).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/README.md)
- [安装清单 / setup.py](https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/setup.py)
- [JASCO 示例 / jasco_demo.ipynb](https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/jasco_demo.ipynb)
- [API 文档 / API documentation](https://facebookresearch.github.io/audiocraft/api_docs/audiocraft/index.html)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/facebookresearch/audiocraft)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:20:55.530813Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "audiocraft",
    "name": "AudioCraft",
    "repository": "facebookresearch/audiocraft",
    "repo_node_id": "R_kgDOJsyiaQ",
    "category": "media",
    "summary": {
      "zh-CN": "Meta 开源的 PyTorch 深度学习音频生成与编解码库，集成 MusicGen、JASCO、AudioGen、MAGNeT、EnCodec 与 AudioSeal 的推理及训练代码（代码 MIT，权重 CC-BY-NC 4.0）。",
      "en": "Meta FAIR's PyTorch audio generation and compression library bundling MusicGen, JASCO, AudioGen, MAGNeT, EnCodec, Multi Band Diffusion, and AudioSeal inference and training (MIT code, CC-BY-NC 4.0 weights)."
    },
    "alternatives": [
      "yue",
      "mmaudio",
      "earshot",
      "ace-music-v1-flash"
    ],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:20:55.530813Z",
        "en": "2026-12-30T04:20:55.530813Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供面向文本/旋律/和弦配乐生成（MusicGen/JASCO）、文本生成音效（AudioGen）、神经音频分词（EnCodec）及音频水印（AudioSeal）的 PyTorch 推理与训练 SDK。",
        "en": "Provides a PyTorch SDK for controllable text/melody/chord music generation (MusicGen, JASCO), text-to-sound synthesis (AudioGen), neural audio tokenization (EnCodec), and audio watermarking (AudioSeal)."
      },
      "source_url": "https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/facebookresearch/audiocraft/pull/640",
        "occurred_at": "2026-12-13T06:12:44Z",
        "reviewed_at": "2026-12-30T04:20:55.530813Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的 PR #640 更新活动，仅用于证明近 3 个日历月复核窗口内仓库存在活动，不代表变更已合并或实机运行验证。",
          "en": "The recorded GitHub PR #640 update establishes repository activity within the three-calendar-month review window; it does not prove a merged change or runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/README.md"
      },
      {
        "title": "安装清单 / setup.py",
        "url": "https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/setup.py"
      },
      {
        "title": "JASCO 示例 / jasco_demo.ipynb",
        "url": "https://github.com/facebookresearch/audiocraft/blob/896ec7c47f5e5d1e5aa1e4b260c4405328bf009d/jasco_demo.ipynb"
      },
      {
        "title": "API 文档 / API documentation",
        "url": "https://facebookresearch.github.io/audiocraft/api_docs/audiocraft/index.html"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/facebookresearch/audiocraft"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "controllable-text-and-melody-to-music",
        "text-to-sound-effect-generation",
        "neural-audio-codec-compression",
        "audio-watermarking-and-training-pipelines"
      ],
      "inputs": [
        "text",
        "natural-language-prompt",
        "audio",
        "model-weights"
      ],
      "outputs": [
        "audio",
        "model-weights"
      ],
      "platforms": [
        "linux",
        "cuda-gpu",
        "cross-platform"
      ],
      "callable_entrypoint": "import audiocraft",
      "constraints": [
        "non-commercial-license",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "facebookresearch/audiocraft",
    "repo_node_id": "R_kgDOJsyiaQ",
    "stargazers_count": 24127,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:46.660602Z",
    "source_url": "https://api.github.com/repos/facebookresearch/audiocraft"
  }
}
```

</details>
