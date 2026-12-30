# Demucs

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[adefossez/demucs](https://github.com/adefossez/demucs)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3779 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:03.864823Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:20:58.100035Z |

## 中文

Demucs（`adefossez/demucs`，由原作者 Alexandre Défossez 维护的官方 v4 仓库，MIT 许可）是基于混合频谱/波形 U-Net 与跨域 Transformer（Hybrid Transformer Demucs, `htdemucs`）的开源音乐音源分离（music source separation）模型与 Python 工具包。

它可将任意歌曲音频离线分离为鼓（drums）、贝斯（bass）、人声（vocals）与其余伴奏音轨（并支持双轨卡拉 OK 伴奏提取模式及增加吉他/钢琴的实验性 6 轨模型），在 AI 配音翻译、人声去背景音、播客降噪预处理及音乐重混管线中被广泛用作人声与伴奏分离组件。

### 主要功能

- 混合域 Transformer 音源分离：提供默认 `htdemucs`、精调版 `-n htdemucs_ft` 以及基线 `-n hdemucs_mmi` 模型（MUSDB HQ 测试集最高达 9.20 dB SDR），支持导出 `float32` 或 `int24` 音频。
- 多模式分轨与 CPU/GPU 执行：支持标准 4 轨分离、双轨人声/伴奏（卡拉 OK）模式、实验性 6 轨分离（增加 `guitar` 与 `piano`），以及 GPU 加速或 CPU 多核并行（`-j` 参数）。
- 现代化轻量打包与 Hugging Face 权重：v4.1.0 更新了基于 `hatchling` 与 `safetensors` 的轻量推理依赖，预训练权重托管于 Hugging Face，同时保留 `hubconf.py` 与 `Demucs.ipynb` 示例。

### 环境要求

- Python **>=3.10** 与 PyTorch **>=2.1**（`pyproject.toml` 对 Intel macOS `x86_64` 约束为 `torch>=2.1,<2.3` 与 `numpy<2`）。
- 推理依赖 `einops`、`huggingface-hub`、`julius`、`lameenc`、`safetensors`、`sphn` 等；如需重新训练模型，需额外安装 `[train]` 可选依赖（`dora-search`、`hydra-core`、`musdb`、`museval`）。

### 使用限制

- 原作者在 README 中明确说明当前仅作基础维护，回复较慢且暂不开发新功能；论文中的 Sparse Hybrid Transformer 因依赖未发布的自定义 CUDA 内核而未包含在仓库中。
- 实验性 6 音源模型中的钢琴（`piano`）音轨目前仍存在较明显的串音与伪影（bleeding and artifacts）。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在 Python >=3.10 环境中通过 PyPI 或仓库源码安装 `demucs` 包。
2. 使用命令行工具（可加 `-n htdemucs` 或 `-n htdemucs_ft` 指定模型，CPU 环境可用 `-j` 开启多核）或在 Python / `Demucs.ipynb` 中导入 `demucs` 对目标音频执行分轨。
3. 从输出目录读取分离后的人声（vocals）、鼓、贝斯与伴奏音轨文件，接入后续 ASR、TTS 配音或混音流程。

### 收录与来源

AI 时代任务可用性已依据官方 README、`pyproject.toml`、`hubconf.py` 与示例笔记本核对。Star 为 2026-12-30T04:20:58.100035Z 的 GitHub API 快照（3779），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-03 · PR #15](https://github.com/adefossez/demucs/pull/15)（窗口内 PR 活动，仓库近期亦有 [2026-10-26 许可说明提交](https://github.com/adefossez/demucs/commit/829d21890023800713e5dd231c67e43ecc06069b)）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月内的仓库活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/pyproject.toml)
- [PyTorch Hub 入口 / hubconf.py](https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/hubconf.py)
- [交互笔记本 / Demucs.ipynb](https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/Demucs.ipynb)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/adefossez/demucs)

## English

Demucs (`adefossez/demucs`, the officially maintained v4 repository by original author Alexandre Défossez under the MIT License) is a music source separation model and Python toolkit built on Hybrid Spectrogram and Waveform U-Nets with a cross-domain Transformer Encoder (Hybrid Transformer Demucs, `htdemucs`).

It separates songs offline into vocals, drums, bass, and remaining accompaniment stems (plus a 2-stem karaoke mode and an experimental 6-source model adding guitar and piano), serving AI dubbing, vocal isolation, remixing, and speech/audio preprocessing pipelines.

### Features

- Hybrid Transformer source separation: ships `htdemucs` (default), per-source fine-tuned `htdemucs_ft` (`-n htdemucs_ft`), and baseline `hdemucs_mmi`, reaching up to 9.20 dB SDR on MUSDB HQ with `float32` and `int24` export options.
- Flexible stem modes and hardware execution: supports 4-stem separation, 2-stem vocal/karaoke splitting, an experimental 6-stem model (`guitar` and `piano`), GPU inference, and multi-core CPU evaluation (`-j` flag).
- Lightweight packaging & Hugging Face weights: v4.1.0 streamlined inference dependencies with `safetensors` and `huggingface-hub` hosting alongside `hubconf.py` and `Demucs.ipynb`.

### Requirements

- Python **>=3.10** and PyTorch **>=2.1** (Intel macOS `x86_64` is constrained to `torch>=2.1,<2.3` and `numpy<2` in `pyproject.toml`).
- Core inference packages (`einops`, `huggingface-hub`, `julius`, `lameenc`, `safetensors`, `sphn`); training requires the optional `[train]` dependency group (`dora-search`, `hydra-core`, `musdb`, `museval`).

### Limitations

- Maintained in low-activity mode: the author notes slow replies and no planned new features, and the paper's Sparse Hybrid Transformer variant is omitted due to unreleased custom CUDA kernels.
- The `piano` stem in the experimental 6-source model exhibits noticeable bleeding and artifacts.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install `demucs` in a Python >=3.10 environment from PyPI or a local clone of the repository.
2. Run separation via the Demucs CLI (selecting `-n htdemucs` or `-n htdemucs_ft`, and `-j` for multi-core CPU runs) or import `demucs` in Python / `Demucs.ipynb`.
3. Consume the separated vocal and instrumental stem files in downstream dubbing, transcription, or audio production tasks.

### Review and sources

The documented AI-era task usability was reviewed against the official README, `pyproject.toml`, `hubconf.py`, and `Demucs.ipynb`. The Star snapshot at 2026-12-30T04:20:58.100035Z is 3779, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-03 · PR #15](https://github.com/adefossez/demucs/pull/15) (alongside commit [2026-10-26](https://github.com/adefossez/demucs/commit/829d21890023800713e5dd231c67e43ecc06069b)).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/pyproject.toml)
- [PyTorch Hub 入口 / hubconf.py](https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/hubconf.py)
- [交互笔记本 / Demucs.ipynb](https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/Demucs.ipynb)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/adefossez/demucs)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:03.864823Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "demucs",
    "name": "Demucs",
    "aliases": {
      "en": [
        "Hybrid Transformer Demucs",
        "htdemucs"
      ],
      "zh-CN": [
        "Hybrid Transformer Demucs",
        "htdemucs"
      ]
    },
    "repository": "adefossez/demucs",
    "repo_node_id": "R_kgDOKuOJRg",
    "category": "media",
    "summary": {
      "zh-CN": "基于混合频谱/波形跨域 Transformer（htdemucs v4）的开源音乐音源与人声伴奏分离 Python 库与命令行工具，支持人声、鼓、贝斯、伴奏四轨分离及双轨卡拉 OK 提取。",
      "en": "MIT-licensed Hybrid Spectrogram/Waveform Transformer music source separation Python library and CLI (Demucs v4 / htdemucs) for offline vocal, drum, bass, and accompaniment stem isolation and 2-stem karaoke splitting."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:03.864823Z",
        "en": "2026-12-30T04:21:03.864823Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 视频配音翻译、语音识别前处理与音频制作智能体提供高质量离线人声剥离与多乐器音轨分离的 CLI 及 Python 接口。",
        "en": "Provides AI video dubbing, speech preprocessing, and audio production workflows with offline vocal remover and multi-stem music demixing via CLI and Python APIs."
      },
      "source_url": "https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/adefossez/demucs/pull/15",
        "occurred_at": "2026-12-03T14:47:46Z",
        "reviewed_at": "2026-12-30T04:21:03.864823Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #15 在复核窗口内有更新记录，仅用于证明近三个日历月内仓库活动，不代表变更已合入或实机运行验证。",
          "en": "Activity on pull request #15 establishes repository activity within the three-calendar-month review window; it is not runtime validation or proof that a proposed change was merged."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/README.md"
      },
      {
        "title": "Python 包清单 / pyproject.toml",
        "url": "https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/pyproject.toml"
      },
      {
        "title": "PyTorch Hub 入口 / hubconf.py",
        "url": "https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/hubconf.py"
      },
      {
        "title": "交互笔记本 / Demucs.ipynb",
        "url": "https://github.com/adefossez/demucs/blob/829d21890023800713e5dd231c67e43ecc06069b/Demucs.ipynb"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/adefossez/demucs"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "music-stem-and-vocal-source-separation",
        "hybrid-spectrogram-waveform-transformer-demixing",
        "karaoke-two-stem-and-six-stem-splitting"
      ],
      "inputs": [
        "audio",
        "model-weights"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "apple-silicon",
        "cuda-gpu"
      ],
      "callable_entrypoint": "import demucs",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "adefossez/demucs",
    "repo_node_id": "R_kgDOKuOJRg",
    "stargazers_count": 3779,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:58.100035Z",
    "source_url": "https://api.github.com/repos/adefossez/demucs"
  }
}
```

</details>
