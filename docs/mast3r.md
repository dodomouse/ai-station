# MASt3R

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[naver/mast3r](https://github.com/naver/mast3r)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3208 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:44.152528Z |

## 中文

MASt3R（Matching And Stereo 3D Reconstruction）是 Naver Labs Europe 基于 DUSt3R 架构开源的三维空间图像匹配、稠密双目/多视角三维重建与视觉定位 PyTorch 框架（ECCV 2024 / 3DV 2025 MASt3R-SfM）。

### 主要功能

- 将二维图像特征匹配直接锚定在三维空间点云表示上，支持高精度稠密匹配与度量尺度双目/多视图三维重建（如 `MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric` 预训练模型）。
- 提供无约束运动恢复结构（MASt3R-SfM）与全局对齐脚本：`make_pairs.py`、`demo_dust3r_ga.py`、`demo_glomap.py` 以及 Kapture 建图脚本 `kapture_mast3r_mapping.py`。
- 包含交互式三维重建演示 `demo.py`（支持本地与 `docker/` 容器运行）、视觉重定位脚本 `visloc.py` 以及训练入口 `train.py`。

### 环境要求

- 必须递归克隆子模块（`git clone --recursive` 以拉取 `dust3r`），配置 Python 3.11、CMake 3.14.0 与支持 CUDA 的 PyTorch（示例 `pytorch-cuda=12.1`），并安装 `requirements.txt` 与 `dust3r/requirements.txt`。
- 检索与大场景 SfM 需通过 Cython 编译安装 `asmk`；可选在 `dust3r/croco/models/curope/` 下编译 RoPE CUDA 算子加速推理，以及安装 `dust3r/requirements_optional.txt` 以启用 HEIC 图像和 `visloc.py` 依赖。

### 使用限制

- 代码与相关权重采用 **CC BY-NC-SA 4.0** 许可发布，仅限非商业用途（`non-commercial use only`）；商业场景使用前须核对上游授权限制。
- 漏拉 `dust3r` 子模块会导致依赖缺失无法运行，且稠密多视图重建与自定义 RoPE 算子依赖 NVIDIA CUDA GPU。

### 开始使用

执行 `git clone --recursive https://github.com/naver/mast3r` 并在 Python 3.11 + CUDA 环境中安装依赖与 `asmk` 后，运行 `python demo.py`（可通过 `huggingface_hub` 自动拉取预训练权重或加载本地下载的 `.pth` 权重）启动交互式多视图三维重建，或使用 `make_pairs.py` 与 `visloc.py` 执行 SfM 和视觉定位。

### 收录与来源

- 近期活动：[2026-12-06 · Issue #154](https://github.com/naver/mast3r/issues/154) 在评估窗口内有更新记录。
- Star 快照：[GitHub API](https://api.github.com/repos/naver/mast3r) 于 `2026-12-30T04:21:37.226266Z` 记录 3208 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。许可不作为本目录准入门槛，但使用时须遵守上游非商用条款。

[README](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/README.md) · [requirements.txt](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/requirements.txt) · [demo.py](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/demo.py) · [visloc.py](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/visloc.py) · [make_pairs.py](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/make_pairs.py)

## English

MASt3R (Matching And Stereo 3D Reconstruction) is Naver Labs Europe's PyTorch framework for 3D-grounded dense image matching, multi-view metric 3D reconstruction, unconstrained Structure-from-Motion (MASt3R-SfM), and visual localization.

### Features

- Grounds dense 2D correspondence matching directly in 3D space using ViT encoder-decoder checkpoints (such as `MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric`) fetched via `huggingface_hub` or direct URLs.
- Provides unconstrained SfM, global alignment, and mapping entrypoints (`make_pairs.py`, `demo_dust3r_ga.py`, `demo_glomap.py`, `kapture_mast3r_mapping.py`).
- Includes an interactive 3D reconstruction demo (`demo.py` and `docker/`), visual camera localization (`visloc.py`), and `train.py`.

### Requirements

- A recursive Git clone (`git clone --recursive` to initialize the `dust3r` submodule), Python 3.11, CMake 3.14.0, CUDA-enabled PyTorch (e.g., `pytorch-cuda=12.1`), and packages from `requirements.txt` and `dust3r/requirements.txt`.
- Cython-compiled `asmk` for image retrieval, optional `dust3r/requirements_optional.txt` for HEIC and `visloc.py`, and optional compiled CUDA RoPE kernels under `dust3r/croco/models/curope/`.

### Limitations

- Distributed under the **CC BY-NC-SA 4.0** non-commercial license; commercial use is prohibited under the upstream license terms.
- Requires the `dust3r` submodule and a CUDA GPU for dense multi-view 3D reconstruction and accelerated RoPE kernels.

### Getting started

Clone recursively with `git clone --recursive https://github.com/naver/mast3r`, install the Conda/pip dependencies and `asmk`, and launch `python demo.py` for interactive 3D reconstruction (checkpoints auto-download via `huggingface_hub`) or invoke `make_pairs.py` and `visloc.py` for SfM and visual localization.

### Review and sources

- Recent activity: [2026-12-06 · Issue #154](https://github.com/naver/mast3r/issues/154) recorded activity within the three-month review window.
- Star snapshot: [GitHub API](https://api.github.com/repos/naver/mast3r) recorded 3208 stars at `2026-12-30T04:21:37.226266Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing does not determine catalog admission, though users must observe upstream's non-commercial license.

[README](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/README.md) · [requirements.txt](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/requirements.txt) · [demo.py](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/demo.py) · [visloc.py](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/visloc.py) · [make_pairs.py](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/make_pairs.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:44.152528Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "mast3r",
    "name": "MASt3R",
    "repository": "naver/mast3r",
    "repo_node_id": "R_kgDOMJSHqw",
    "category": "media",
    "summary": {
      "zh-CN": "基于三维空间锚定的稠密图像匹配、多视图度量三维重建（MASt3R-SfM）与视觉定位 PyTorch 框架，提供 demo.py、visloc.py 与 Docker 交互演示。",
      "en": "PyTorch framework for 3D-grounded dense image matching, multi-view metric 3D reconstruction, unconstrained Structure-from-Motion (MASt3R-SfM), and visual localization."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:44.152528Z",
        "en": "2026-12-30T04:21:44.152528Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供预训练三维视觉模型与 demo.py、make_pairs.py、visloc.py 脚本，从无标定二维图像集合重建三维点云场景并执行相机视觉定位。",
        "en": "Provides pretrained 3D vision checkpoints and demo.py, make_pairs.py, and visloc.py entrypoints to reconstruct metric 3D scenes and localize cameras from uncalibrated 2D images."
      },
      "source_url": "https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/naver/mast3r/issues/154",
        "occurred_at": "2026-12-06T10:40:38Z",
        "reviewed_at": "2026-12-30T04:21:44.152528Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #154 在近三个月评估窗口内（2026-12-06）有更新活动记录；仅用于证明仓库活跃度，不代表问题已修复。",
          "en": "Issue #154 recorded activity within the three-month review window on 2026-12-06; establishes repository activity only, not a resolved issue."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/README.md"
      },
      {
        "title": "demo.py",
        "url": "https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/demo.py"
      },
      {
        "title": "visloc.py",
        "url": "https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/visloc.py"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk",
        "cli",
        "web-ui",
        "docker-service"
      ],
      "capabilities": [
        "3d-grounded-dense-image-matching",
        "multi-view-stereo-3d-reconstruction",
        "unconstrained-structure-from-motion",
        "visual-camera-localization"
      ],
      "inputs": [
        "image",
        "model-weights"
      ],
      "outputs": [
        "point-cloud",
        "3d-mesh-scene"
      ],
      "platforms": [
        "linux",
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": "python demo.py",
      "constraints": [
        "requires-gpu",
        "non-commercial-license",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "naver/mast3r",
    "repo_node_id": "R_kgDOMJSHqw",
    "stargazers_count": 3208,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:37.226266Z",
    "source_url": "https://api.github.com/repos/naver/mast3r"
  }
}
```

</details>
