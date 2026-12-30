# Ultralytics YOLO

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ultralytics/ultralytics](https://github.com/ultralytics/ultralytics)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 64619 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

用 `yolo predict` 命令行或 Python 的 `YOLO` 接口处理图像与视频流，输出目标边界框、类别和置信度，用于通用目标检测、实例分割、姿态估计与目标跟踪。

### 主要功能

可训练和验证检测模型、导出 ONNX，并可切换到实例分割或姿态估计模型。

### 环境要求

上游要求 Python 3.8 及以上和 PyTorch 1.8 及以上。示例使用预训练权重 `yolo26n.pt`。

### 使用限制

示例预训练检测模型覆盖 COCO 的 80 类常见物体；特定领域类别通常需要额外标注和自定义训练，且二维边界框本身不包含三维深度信息。

### 开始使用

运行 `pip install ultralytics`，然后用 `yolo predict model=yolo26n.pt source=frame.jpg save=True` 处理本地照片。到命令打印的目录检查标注图。

### 收录与来源

[2026-12-29 · Commit 26684a6](https://github.com/ultralytics/ultralytics/commit/26684a6238c14b34284b789ed54d2f9198bbe8e1) · 更新 Core ML 相机性能数据及训练图像标注要求。 [GitHub API](https://api.github.com/repos/ultralytics/ultralytics) 在 2026-12-29T08:40:54Z 记录了 64619 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/ultralytics/ultralytics/blob/26684a6238c14b34284b789ed54d2f9198bbe8e1/README.md) · [Prediction guide](https://github.com/ultralytics/ultralytics/blob/26684a6238c14b34284b789ed54d2f9198bbe8e1/docs/en/modes/predict.md)

## English

Run the `yolo predict` CLI or Python `YOLO` SDK on images and video streams to obtain bounding boxes, classes and confidence scores for object detection, instance segmentation, pose estimation and tracking.

### Features

Train and validate detectors, export ONNX models or select weights for instance segmentation or pose estimation.

### Requirements

Upstream specifies Python 3.8+ and PyTorch 1.8+. The example uses pretrained `yolo26n.pt` weights.

### Limitations

The sample pretrained detector covers 80 COCO classes; domain-specific objects typically require custom labeled training data, and 2D bounding boxes alone do not provide 3D depth.

### Getting started

Run `pip install ultralytics`, then process a local photo with `yolo predict model=yolo26n.pt source=frame.jpg save=True`. Inspect the annotated image in the reported directory.

### Review and sources

[2026-12-29 · Commit 26684a6](https://github.com/ultralytics/ultralytics/commit/26684a6238c14b34284b789ed54d2f9198bbe8e1) · Updated Core ML camera timings and training image labeling guidance. The [GitHub API](https://api.github.com/repos/ultralytics/ultralytics) snapshot at 2026-12-29T08:40:54Z recorded 64619 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/ultralytics/ultralytics/blob/26684a6238c14b34284b789ed54d2f9198bbe8e1/README.md) · [Prediction guide](https://github.com/ultralytics/ultralytics/blob/26684a6238c14b34284b789ed54d2f9198bbe8e1/docs/en/modes/predict.md)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T08:44:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ultralytics",
    "name": "Ultralytics YOLO",
    "repository": "ultralytics/ultralytics",
    "repo_node_id": "R_kgDOH-jzvQ",
    "category": "ai",
    "summary": {
      "zh-CN": "基于 PyTorch 的计算机视觉框架，提供 yolo CLI 与 Python SDK，支持目标检测、实例分割、姿态估计、跟踪、训练与 ONNX 导出。",
      "en": "PyTorch computer-vision framework, yolo CLI, and Python YOLO SDK for object detection, instance segmentation, pose estimation, tracking, custom training, and ONNX export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T08:44:51Z",
        "en": "2026-12-29T08:44:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 `yolo predict` 或 Python 的 `YOLO` 接口处理相机图像，得到目标框、类别和置信度，供后续跟踪或定位使用。",
        "en": "Run `yolo predict` or the Python `YOLO` interface on camera images to obtain boxes, classes and confidence scores for tracking or localization."
      },
      "source_url": "https://github.com/ultralytics/ultralytics/blob/26684a6238c14b34284b789ed54d2f9198bbe8e1/docs/en/modes/predict.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ultralytics/ultralytics/commit/26684a6238c14b34284b789ed54d2f9198bbe8e1",
        "occurred_at": "2026-12-29T06:26:25Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新 Core ML 相机性能数据及训练图像标注要求。",
          "en": "Updated Core ML camera timings and training image labeling guidance."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/ultralytics/ultralytics/blob/26684a6238c14b34284b789ed54d2f9198bbe8e1/README.md"
      },
      {
        "title": "Prediction guide",
        "url": "https://github.com/ultralytics/ultralytics/blob/26684a6238c14b34284b789ed54d2f9198bbe8e1/docs/en/modes/predict.md"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "real-time-object-detection",
        "instance-segmentation",
        "human-pose-estimation",
        "multi-object-tracking",
        "custom-vision-model-training",
        "onnx-model-export"
      ],
      "inputs": [
        "image",
        "video",
        "model-weights"
      ],
      "outputs": [
        "image",
        "video",
        "json-yaml",
        "model-weights"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "cuda-gpu",
        "apple-silicon"
      ],
      "callable_entrypoint": "yolo predict",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ultralytics/ultralytics",
    "repo_node_id": "R_kgDOH-jzvQ",
    "stargazers_count": 64619,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:54Z",
    "source_url": "https://api.github.com/repos/ultralytics/ultralytics"
  }
}
```

</details>
