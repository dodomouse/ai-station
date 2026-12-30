# Depth Anything V2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[DepthAnything/Depth-Anything-V2](https://github.com/DepthAnything/Depth-Anything-V2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 9446 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:11.278323Z |

## 中文

Depth Anything V2 是面向单目图像与视频深度估计的开源视觉基座模型与 PyTorch 推理工具链（NeurIPS 2024），提供从 24.8M 到 335.3M 参数的多尺度相对深度模型及 `metric_depth/` 绝对尺度深度扩展。

### 主要功能

- 发布 `Depth-Anything-V2-Small`（24.8M）、`Base`（97.5M）与 `Large`（335.3M）三档可下载预训练权重，兼顾细粒度边缘细节、跨场景鲁棒性与快速推理。
- 提供 `depth_anything_v2.dpt.DepthAnythingV2` Python 接口、单图批处理脚本 `run.py`、视频深度估计脚本 `run_video.py` 以及 Gradio 滑动对比界面 `app.py`。
- 包含 `metric_depth/` 度量深度模型目录与 `DA-2K.md` 评测基准说明，并已在 Hugging Face `transformers` 与 Apple Core ML 生态中获得支持。

### 环境要求

- 需要 Python 环境并通过 `pip install -r requirements.txt` 安装 `torch`、`torchvision`、`opencv-python`、`matplotlib`、`gradio` 与 `gradio_imageslider`。
- 支持 NVIDIA CUDA、Apple Silicon `mps` 与 CPU 设备运行，推理前需将对应 `.pth` 权重下载至 `checkpoints/` 目录。

### 使用限制

- 根目录下默认模型输出的是相对深度（无绝对物理米制尺度）；需要真实物理距离时应改用 `metric_depth/` 子目录下的度量深度模型与对应标定权重。
- 本次复核的上游 README 表格中 `Depth-Anything-V2-Giant`（1.3B）仍标记为“Coming soon”，且不同参数规模的预训练权重可能带有各自的模型许可约束，商用前需核对对应权重说明。

### 开始使用

克隆仓库并执行 `pip install -r requirements.txt`，将预训练权重（如 `depth_anything_v2_vitl.pth`）放入 `checkpoints/` 目录后，可通过 `from depth_anything_v2.dpt import DepthAnythingV2` 在 Python 中调用推理，或直接运行 `python run.py`、`python run_video.py` 与 `python app.py`。

### 收录与来源

- 近期活动：[2026-12-17 · PR #337](https://github.com/DepthAnything/Depth-Anything-V2/pull/337) 在评估窗口内有更新记录。
- Star 快照：[GitHub API](https://api.github.com/repos/DepthAnything/Depth-Anything-V2) 于 `2026-12-30T04:21:06.316579Z` 记录 9446 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。

[README](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/README.md) · [requirements.txt](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/requirements.txt) · [run.py](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/run.py) · [run_video.py](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/run_video.py) · [app.py](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/app.py)

## English

Depth Anything V2 is a NeurIPS 2024 monocular depth estimation foundation model family and PyTorch toolkit providing multi-scale relative depth checkpoints (24.8M to 335.3M parameters) alongside `metric_depth/` metric-scale models for images and videos.

### Features

- Offers downloadable `Small` (24.8M), `Base` (97.5M), and `Large` (335.3M) ViT checkpoints delivering fine-grained depth boundaries and fast single-image or video inference.
- Exposes the `DepthAnythingV2` Python class (`depth_anything_v2.dpt`), CLI scripts `run.py` and `run_video.py`, and an interactive Gradio slider app `app.py`.
- Includes `metric_depth/` metric depth models and the `DA-2K` benchmark, with ecosystem integrations in Hugging Face `transformers` and Apple Core ML.

### Requirements

- Python with `torch`, `torchvision`, `opencv-python`, `matplotlib`, `gradio`, and `gradio_imageslider` installed from `requirements.txt`.
- Runs on CUDA GPUs, Apple Silicon (`mps`), or CPU once pretrained `.pth` weights are placed in `checkpoints/`.

### Limitations

- Base checkpoints estimate relative depth rather than absolute physical distance; metric-scale estimation requires the dedicated models under `metric_depth/`.
- In the reviewed README table, the 1.3B `Giant` checkpoint is still listed as "Coming soon", and users should verify checkpoint-specific license terms before commercial deployment.

### Getting started

Clone the repository, run `pip install -r requirements.txt`, download a checkpoint into `checkpoints/`, and invoke `from depth_anything_v2.dpt import DepthAnythingV2` in Python or run `python run.py`, `python run_video.py`, or `python app.py`.

### Review and sources

- Recent activity: [2026-12-17 · PR #337](https://github.com/DepthAnything/Depth-Anything-V2/pull/337) recorded activity within the three-month review window.
- Star snapshot: [GitHub API](https://api.github.com/repos/DepthAnything/Depth-Anything-V2) recorded 9446 stars at `2026-12-30T04:21:06.316579Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue.

[README](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/README.md) · [requirements.txt](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/requirements.txt) · [run.py](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/run.py) · [run_video.py](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/run_video.py) · [app.py](https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/app.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:11.278323Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "depth-anything-v2",
    "name": "Depth Anything V2",
    "repository": "DepthAnything/Depth-Anything-V2",
    "repo_node_id": "R_kgDOMJFHjQ",
    "category": "media",
    "summary": {
      "zh-CN": "单目图像与视频深度估计基座模型与 PyTorch 工具链（Small/Base/Large 及度量深度扩展），提供 Python API、run.py/run_video.py 脚本与 Gradio 界面。",
      "en": "Monocular image and video depth estimation foundation model and PyTorch toolkit (Small/Base/Large plus metric depth) with Python API, CLI scripts, and Gradio demo."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:11.278323Z",
        "en": "2026-12-30T04:21:11.278323Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供 DepthAnythingV2 Python 类与 run.py / run_video.py 脚本，在 CUDA、Apple Silicon MPS 或 CPU 上从单目图像或视频生成高精度深度图。",
        "en": "Provides the DepthAnythingV2 Python class and run.py / run_video.py scripts to generate monocular relative and metric depth maps on CUDA, Apple Silicon MPS, or CPU."
      },
      "source_url": "https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/DepthAnything/Depth-Anything-V2/pull/337",
        "occurred_at": "2026-12-17T09:40:07Z",
        "reviewed_at": "2026-12-30T04:21:11.278323Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #337 在近三个月评估窗口内（2026-12-17）有更新活动记录；仅用于证明仓库活跃度，不代表变更已合并。",
          "en": "Pull request #337 recorded activity within the three-month review window on 2026-12-17; establishes repository activity only, not a merged change."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/README.md"
      },
      {
        "title": "requirements.txt",
        "url": "https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/requirements.txt"
      },
      {
        "title": "run.py",
        "url": "https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/run.py"
      },
      {
        "title": "run_video.py",
        "url": "https://github.com/DepthAnything/Depth-Anything-V2/blob/a561b849ebae10a6f5ef49e26c83cbbcd36c71bf/run_video.py"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk",
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "monocular-relative-depth-estimation",
        "metric-depth-estimation",
        "video-frame-depth-map-inference",
        "gradio-interactive-depth-preview"
      ],
      "inputs": [
        "image",
        "video",
        "model-weights"
      ],
      "outputs": [
        "image",
        "video"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "apple-silicon",
        "cuda-gpu"
      ],
      "callable_entrypoint": "from depth_anything_v2.dpt import DepthAnythingV2",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "DepthAnything/Depth-Anything-V2",
    "repo_node_id": "R_kgDOMJFHjQ",
    "stargazers_count": 9446,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:06.316579Z",
    "source_url": "https://api.github.com/repos/DepthAnything/Depth-Anything-V2"
  }
}
```

</details>
