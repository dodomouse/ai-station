# HunyuanWorld-Voyager

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/HunyuanWorld-Voyager](https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1637 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

从静态图片和相机运动生成带深度的视频，再将结果转换为点云。

### 环境要求

示例环境为 Python 3.11.9, PyTorch 2.4.0, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/blob/9b0f02a314dd41d38cc0a9550f72629374b0e4db/README.md)。

### 使用限制

先用 create_input.py 构造相机条件，转换点云时需保留同一组条件文件。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/blob/9b0f02a314dd41d38cc0a9550f72629374b0e4db/README.md#L279)，按示例准备输入和参数。入口为 `python3 sample_image2video.py`。
2. 查看样例场景的坐标方向、比例与遮挡区域，再导入后续工具。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/HunyuanWorld-Voyager)于 2026-12-30T14:29:14Z 记录 1637 Star，达到 1,000 Star 的收录门槛。[2026-11-25 的提交](https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/commit/9b0f02a314dd41d38cc0a9550f72629374b0e4db)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate RGBD video along a camera path from a still image and convert the result to a point cloud.

### Requirements

The example uses Python 3.11.9, PyTorch 2.4.0, CUDA. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/blob/9b0f02a314dd41d38cc0a9550f72629374b0e4db/README.md) for setup details.

### Limitations

Prepare camera conditions with create_input.py and retain those files for point cloud conversion.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/blob/9b0f02a314dd41d38cc0a9550f72629374b0e4db/README.md#L279) to prepare the inputs and arguments for `python3 sample_image2video.py`.
2. Inspect orientation, scale and occlusions in the sample scene before exporting to another tool.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/HunyuanWorld-Voyager) snapshot at 2026-12-30T14:29:14Z recorded 1637 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-25](https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/commit/9b0f02a314dd41d38cc0a9550f72629374b0e4db) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "hunyuanworld-voyager",
    "name": "HunyuanWorld-Voyager",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/HunyuanWorld-Voyager",
    "repo_node_id": "R_kgDOPlE1bg",
    "category": "media",
    "summary": {
      "zh-CN": "从静态图片和相机运动生成带深度的视频，再将结果转换为点云。",
      "en": "Generate RGBD video along a camera path from a still image and convert the result to a point cloud."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从静态图片和相机运动生成带深度的视频，再将结果转换为点云。",
        "en": "Generate RGBD video along a camera path from a still image and convert the result to a point cloud."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/blob/9b0f02a314dd41d38cc0a9550f72629374b0e4db/README.md#L279"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/commit/9b0f02a314dd41d38cc0a9550f72629374b0e4db",
        "occurred_at": "2026-11-25T06:01:04Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/blob/9b0f02a314dd41d38cc0a9550f72629374b0e4db/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager/blob/9b0f02a314dd41d38cc0a9550f72629374b0e4db/README.md#L279"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/HunyuanWorld-Voyager"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "rgbd-generation",
        "point-cloud-reconstruction"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "video",
        "point-cloud"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python3 sample_image2video.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/HunyuanWorld-Voyager",
    "stargazers_count": 1637,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/HunyuanWorld-Voyager",
    "repo_node_id": "R_kgDOPlE1bg",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
