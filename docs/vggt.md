# VGGT

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[facebookresearch/vggt](https://github.com/facebookresearch/vggt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 14873 |
| 评估时间 / Evaluated at | 2026-12-30T04:20:55.530822Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:20:46.660602Z |

## 中文

VGGT（Visual Geometry Grounded Transformer，CVPR 2025 最佳论文奖成果，由牛津大学视觉几何组 VGG 与 Meta AI 联合发布）是前馈式三维视觉几何神经网络，可在数秒内从单张、少量乃至数百张输入视角图像直接推理出场景的核心 3D 几何属性，包括相机内外参、三维点图（point maps）、深度图（depth maps）与三维点轨迹（3D point tracks）。

仓库提供 Python 包 `vggt`、COLMAP 格式导出脚本（`demo_colmap.py`，支持可选光束法平差 bundle adjustment，可直接衔接 `gsplat` 及各类 NeRF / 3D Gaussian Splatting 训练库）、交互式 Gradio 界面（`demo_gradio.py`）、Viser 三维可视化（`demo_viser.py`）以及自定义数据集微调代码（`training/`）。

### 主要功能

- 秒级前馈多视图 3D 几何重建：无需传统耗时的多阶段迭代初始化，直接从 1 至数百张图像联合预测相机位姿与内参、深度图、三维点云图和跨视角 3D 点跟踪。
- 原生 COLMAP 导出对接 NeRF / 3DGS：`demo_colmap.py` 可将预测的相机与三维点直接保存为标准 COLMAP 格式（可选启用 bundle adjustment），无缝输入 `gsplat` 或 Nerfstudio 等新视角合成管线。
- 交互可视化与自定义微调：内置 `demo_gradio.py` 与 `demo_viser.py` 交互演示脚本，并在 `training/` 目录下提供训练与自定义数据集微调示例。

### 环境要求

- Python **>= 3.10**，核心依赖包含 PyTorch、`torchvision`、`numpy<2`、`Pillow`、`huggingface_hub`、`einops`、`safetensors` 与 `opencv-python`（见 `requirements.txt` 与 `pyproject.toml`，另提供 `linux-64` Pixi 配置）。
- 运行交互式演示需额外安装 `[demo]` 依赖组（`gradio==5.17.1`、`viser==0.2.23`、`onnxruntime`、`trimesh` 等，见 `requirements_demo.txt`），多帧快速三维推理需要具备足够显存的 GPU。

### 使用限制

- 代码与不同模型检查点的商用条款存在区分：上游 README 说明代码现采用允许商用的自定义许可证（排除军事用途，详见仓库 `LICENSE.txt`），但模型权重中**仅 `facebook/VGGT-1B-Commercial` 允许商用**（需在 Hugging Face 填写自动审批申请表获取访问权限），原始检查点仍限非商业用途；许可不决定本目录收录资格。
- 输入帧数上限受单卡 GPU 显存预算制约（尽管上游已修复中间张量驻留问题使同等显存可处理约 2–3 倍输入帧）。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 克隆仓库并安装依赖：`git clone https://github.com/facebookresearch/vggt.git && cd vggt && pip install -r requirements.txt`（如需交互界面可一并安装 `requirements_demo.txt`）。
2. 按实际用途在 Hugging Face 获取原始研究权重或申请商业友好的 `facebook/VGGT-1B-Commercial` 权重。
3. 运行 `python demo_colmap.py --scene_dir=/YOUR/SCENE_DIR/` 将多视角图像重建导出为 COLMAP 场景供 3DGS/NeRF 使用，或运行 `python demo_gradio.py` / `python demo_viser.py` 交互查看重建三维点云与相机位姿。

### 收录与来源

AI 时代任务可用性已依据官方 README、`pyproject.toml` 与 COLMAP/交互演示脚本核对。Star 为 2026-12-30T04:20:46.660602Z 的 GitHub API 快照（14873），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-01 · PR #478](https://github.com/facebookresearch/vggt/pull/478)（窗口内 PR 更新活动）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月内的仓库活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/pyproject.toml)
- [COLMAP 导出脚本 / demo_colmap.py](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/demo_colmap.py)
- [Gradio 演示脚本 / demo_gradio.py](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/demo_gradio.py)
- [Viser 可视化脚本 / demo_viser.py](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/demo_viser.py)
- [项目主页 / Project page](https://vgg-t.github.io/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/facebookresearch/vggt)

## English

VGGT (Visual Geometry Grounded Transformer, CVPR 2025 Best Paper Award from Oxford VGG and Meta AI) is a feed-forward neural network that directly infers camera intrinsics and extrinsics, point maps, depth maps, and 3D point tracks from one, a few, or hundreds of views within seconds.

The repository ships the `vggt` Python package, a COLMAP export script (`demo_colmap.py` with optional bundle adjustment for direct use in `gsplat`, Nerfstudio, and other NeRF/Gaussian Splatting pipelines), interactive Gradio and Viser viewers (`demo_gradio.py`, `demo_viser.py`), and fine-tuning code under `training/`.

### Features

- Seconds-scale feed-forward 3D scene inference: jointly predicts camera extrinsics/intrinsics, dense depth maps, 3D point maps, and multi-view 3D point tracks from single or multi-view image sets.
- Direct COLMAP export for NeRF & 3DGS: `demo_colmap.py` writes predictions in standard COLMAP format (with optional bundle adjustment) ready for `gsplat` and neural rendering libraries.
- Interactive 3D demos and fine-tuning: includes `demo_gradio.py` and `demo_viser.py` for browser-based 3D inspection plus training/fine-tuning scripts in `training/`.

### Requirements

- Python **>= 3.10** with PyTorch, `torchvision`, `numpy<2`, `Pillow`, `huggingface_hub`, `einops`, `safetensors`, and `opencv-python` (`requirements.txt` / `pyproject.toml`; Pixi workspace targets `linux-64`).
- Optional `[demo]` dependencies (`gradio==5.17.1`, `viser==0.2.23`, `onnxruntime`, `trimesh`) for web visualization, and a CUDA-capable GPU scaled to the number of input frames.

### Limitations

- Separate checkpoint and code terms: upstream README states that repository code uses a commercial-use-friendly license (excluding military applications; see `LICENSE.txt`), whereas among model weights **only `facebook/VGGT-1B-Commercial`** (gated behind an automated Hugging Face application form) permits commercial use and the original checkpoint remains non-commercial. Licensing does not determine catalog admission.
- Maximum simultaneous view count scales with available GPU VRAM.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Clone the repository and install dependencies: `git clone https://github.com/facebookresearch/vggt.git && cd vggt && pip install -r requirements.txt` (plus `requirements_demo.txt` for interactive viewers).
2. Obtain either the research checkpoint or request access to `facebook/VGGT-1B-Commercial` on Hugging Face according to your use case.
3. Run `python demo_colmap.py --scene_dir=/YOUR/SCENE_DIR/` to reconstruct multi-view images into COLMAP format, or launch `python demo_gradio.py` / `python demo_viser.py` for interactive 3D inspection.

### Review and sources

The documented AI-era task usability was reviewed against the official README, `pyproject.toml`, and demo scripts. The Star snapshot at 2026-12-30T04:20:46.660602Z is 14873, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-01 · PR #478](https://github.com/facebookresearch/vggt/pull/478).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/pyproject.toml)
- [COLMAP 导出脚本 / demo_colmap.py](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/demo_colmap.py)
- [Gradio 演示脚本 / demo_gradio.py](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/demo_gradio.py)
- [Viser 可视化脚本 / demo_viser.py](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/demo_viser.py)
- [项目主页 / Project page](https://vgg-t.github.io/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/facebookresearch/vggt)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:20:55.530822Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "vggt",
    "name": "VGGT",
    "aliases": {
      "en": [
        "Visual Geometry Grounded Transformer"
      ],
      "zh-CN": [
        "Visual Geometry Grounded Transformer"
      ]
    },
    "repository": "facebookresearch/vggt",
    "repo_node_id": "R_kgDON7rtpA",
    "category": "media",
    "summary": {
      "zh-CN": "前馈式多视图三维视觉几何 Transformer（CVPR 2025），可在数秒内从单张至数百张图像联合推理相机内外参、深度图、三维点云图与 3D 点轨迹，并支持导出 COLMAP 格式对接 3DGS/NeRF 及 Gradio/Viser 可视化。",
      "en": "Feed-forward Visual Geometry Grounded Transformer (CVPR 2025) that infers camera intrinsics/extrinsics, depth maps, 3D point maps, and 3D point tracks from 1 to hundreds of views in seconds, with COLMAP export for NeRF/3DGS and Gradio/Viser demos."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:20:55.530822Z",
        "en": "2026-12-30T04:20:55.530822Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为三维重建、空间感知与 3D Gaussian Splatting / NeRF 数据准备管线提供秒级前馈相机标定、深度点云估计与 COLMAP 导出脚本。",
        "en": "Provides 3D vision, spatial perception, and NeRF/3DGS pipelines with seconds-scale feed-forward camera pose estimation, dense point/depth reconstruction, and COLMAP export scripts."
      },
      "source_url": "https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/facebookresearch/vggt/pull/478",
        "occurred_at": "2026-12-01T06:27:24Z",
        "reviewed_at": "2026-12-30T04:20:55.530822Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #478 在复核窗口内有更新记录，仅用于证明近三个日历月内仓库活动，不代表变更已合入或实机运行验证。",
          "en": "Activity on pull request #478 establishes repository activity within the three-calendar-month review window; it is not runtime validation or proof that a proposed change was merged."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/README.md"
      },
      {
        "title": "Python 包清单 / pyproject.toml",
        "url": "https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/pyproject.toml"
      },
      {
        "title": "COLMAP 导出脚本 / demo_colmap.py",
        "url": "https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/demo_colmap.py"
      },
      {
        "title": "Gradio 演示脚本 / demo_gradio.py",
        "url": "https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/demo_gradio.py"
      },
      {
        "title": "Viser 可视化脚本 / demo_viser.py",
        "url": "https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/demo_viser.py"
      },
      {
        "title": "项目主页 / Project page",
        "url": "https://vgg-t.github.io/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/facebookresearch/vggt"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk",
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "feed-forward-multi-view-3d-reconstruction",
        "camera-extrinsics-and-intrinsics-estimation",
        "depth-map-point-map-and-3d-point-tracking",
        "colmap-export-for-nerf-and-gaussian-splatting"
      ],
      "inputs": [
        "image",
        "video",
        "model-weights"
      ],
      "outputs": [
        "point-cloud",
        "3d-mesh-scene",
        "image"
      ],
      "platforms": [
        "linux",
        "cuda-gpu",
        "cross-platform"
      ],
      "callable_entrypoint": "python demo_colmap.py --scene_dir=/YOUR/SCENE_DIR/",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "facebookresearch/vggt",
    "repo_node_id": "R_kgDON7rtpA",
    "stargazers_count": 14873,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:46.660602Z",
    "source_url": "https://api.github.com/repos/facebookresearch/vggt"
  }
}
```

</details>
