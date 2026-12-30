# SAM 3D Objects

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[facebookresearch/sam-3d-objects](https://github.com/facebookresearch/sam-3d-objects)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 7991 |
| 评估时间 / Evaluated at | 2026-12-29T07:23:28Z |

## 中文

将照片和目标掩码传给 Python 的 `Inference` 接口，即可重建选中的物体，并将三维高斯表示导出为 PLY 文件。

### 主要功能

单物体示例可用于提取道具，多物体示例还会估计各物体在场景中的相对布局。

### 环境要求

官方配置要求 64 位 Linux 和至少 32 GB 显存的 NVIDIA GPU。用 Mamba 或 Conda 创建环境，按安装指南配置 PyTorch3D 和推理依赖。

### 使用限制

模型权重需在 Hugging Face 申请访问，获批后登录下载。单张照片中被遮挡的部分由模型推测。

### 开始使用

按 `doc/setup.md` 安装并确认 `checkpoints/hf/pipeline.yaml` 就位。运行 `python demo.py` 试用样例。换用自己的图片和掩码后，可用 `output["gs"].save_ply("splat.ply")` 导出结果。

### 收录与来源

[2026-11-27 · Issue #208](https://github.com/facebookresearch/sam-3d-objects/issues/208) · 用户报告安装推理依赖后导入 sam3d_objects 时缺少模块。 [GitHub API](https://api.github.com/repos/facebookresearch/sam-3d-objects) 在 2026-12-29T07:19:36Z 记录了 7991 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/facebookresearch/sam-3d-objects/blob/f91db411c50efee93d8db7aeb323885650f6f722/README.md) · [Setup and checkpoints](https://github.com/facebookresearch/sam-3d-objects/blob/f91db411c50efee93d8db7aeb323885650f6f722/doc/setup.md)

## English

Pass a photo and a target mask to the Python `Inference` interface to reconstruct a selected object and export its 3D Gaussian splats as a PLY file.

### Features

The single-object example isolates a prop. The multi-object notebook also estimates how objects are arranged relative to one another.

### Requirements

Upstream requires 64-bit Linux and an NVIDIA GPU with at least 32 GB of VRAM. Create the environment with Mamba or Conda and follow the setup guide for PyTorch3D and inference dependencies.

### Limitations

Request access on Hugging Face and sign in after approval to download the weights. The model infers geometry hidden from the camera.

### Getting started

Follow `doc/setup.md` and check that `checkpoints/hf/pipeline.yaml` is in place. Run `python demo.py` on the sample. With your own image and mask, export the inference result using `output["gs"].save_ply("splat.ply")`.

### Review and sources

[2026-11-27 · Issue #208](https://github.com/facebookresearch/sam-3d-objects/issues/208) · A user reported a missing module when importing sam3d_objects after installing inference dependencies. The [GitHub API](https://api.github.com/repos/facebookresearch/sam-3d-objects) snapshot at 2026-12-29T07:19:36Z recorded 7991 stars, meeting the 1,000-star threshold. This review covered upstream documentation and code without installing or running the project.

[README](https://github.com/facebookresearch/sam-3d-objects/blob/f91db411c50efee93d8db7aeb323885650f6f722/README.md) · [Setup and checkpoints](https://github.com/facebookresearch/sam-3d-objects/blob/f91db411c50efee93d8db7aeb323885650f6f722/doc/setup.md)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T07:23:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sam-3d-objects",
    "name": "SAM 3D Objects",
    "repository": "facebookresearch/sam-3d-objects",
    "repo_node_id": "R_kgDOP5R0-Q",
    "category": "media",
    "summary": {
      "zh-CN": "基于 PyTorch 的单图三维物体重建工具，从照片与目标掩码估计形状、纹理、姿态与场景布局，并导出 PLY 三维高斯文件。",
      "en": "PyTorch Python inference pipeline reconstructing 3D object shape, texture, pose, and multi-object layout from a single photo and masks, exporting PLY 3D Gaussian splats."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T07:23:28Z",
        "en": "2026-12-29T07:23:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将照片和目标掩码传给 Python 的 `Inference` 接口，即可重建选中的物体，并将三维高斯表示导出为 PLY 文件。",
        "en": "Pass a photo and a target mask to the Python `Inference` interface to reconstruct a selected object and export its 3D Gaussian splats as a PLY file."
      },
      "source_url": "https://github.com/facebookresearch/sam-3d-objects/blob/f91db411c50efee93d8db7aeb323885650f6f722/doc/setup.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/facebookresearch/sam-3d-objects/issues/208",
        "occurred_at": "2026-11-27T15:15:12Z",
        "reviewed_at": "2026-12-29T07:23:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "用户报告安装推理依赖后导入 sam3d_objects 时缺少模块。",
          "en": "A user reported a missing module when importing sam3d_objects after installing inference dependencies."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/facebookresearch/sam-3d-objects/blob/f91db411c50efee93d8db7aeb323885650f6f722/README.md"
      },
      {
        "title": "Setup and checkpoints",
        "url": "https://github.com/facebookresearch/sam-3d-objects/blob/f91db411c50efee93d8db7aeb323885650f6f722/doc/setup.md"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "single-image-3d-reconstruction",
        "3d-gaussian-splatting-export",
        "multi-object-pose-layout",
        "mask-guided-prop-extraction"
      ],
      "inputs": [
        "image",
        "model-weights"
      ],
      "outputs": [
        "3d-mesh-scene",
        "point-cloud"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "python demo.py",
      "constraints": [
        "linux-only",
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "facebookresearch/sam-3d-objects",
    "repo_node_id": "R_kgDOP5R0-Q",
    "stargazers_count": 7991,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T07:19:36Z",
    "source_url": "https://api.github.com/repos/facebookresearch/sam-3d-objects"
  }
}
```

</details>
