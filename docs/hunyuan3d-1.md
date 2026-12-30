# Hunyuan3D-1

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/Hunyuan3D-1](https://github.com/Tencent-Hunyuan/Hunyuan3D-1)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3520 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

从单张图片或文字提示构建三维资产，分阶段生成多视图与网格。

### 环境要求

示例环境为 Python, Conda, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/Hunyuan3D-1/blob/3a74410c77691a5477dc550bf4e5346369184f7e/README.md)。

### 使用限制

分阶段图生三维示例需要输入图片和输出目录，Lite 版标注至少 10 GB 显存。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/Hunyuan3D-1/blob/3a74410c77691a5477dc550bf4e5346369184f7e/README.md#L211)，按示例准备输入和参数。入口为 `bash scripts/image_to_3d_lite_separately.sh`。
2. 查看样例场景的坐标方向、比例与遮挡区域，再导入后续工具。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-1)于 2026-12-30T14:29:14Z 记录 3520 Star，达到 1,000 Star 的收录门槛。[2026-11-02 的提交](https://github.com/Tencent-Hunyuan/Hunyuan3D-1/commit/3a74410c77691a5477dc550bf4e5346369184f7e)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Create 3D assets from a single image or text by generating multiple views and reconstructing a mesh.

### Requirements

The example uses Python, Conda, CUDA. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/Hunyuan3D-1/blob/3a74410c77691a5477dc550bf4e5346369184f7e/README.md) for setup details.

### Limitations

Supply an image and output directory. The staged Lite image workflow lists at least 10 GB of GPU memory.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/Hunyuan3D-1/blob/3a74410c77691a5477dc550bf4e5346369184f7e/README.md#L211) to prepare the inputs and arguments for `bash scripts/image_to_3d_lite_separately.sh`.
2. Inspect orientation, scale and occlusions in the sample scene before exporting to another tool.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-1) snapshot at 2026-12-30T14:29:14Z recorded 3520 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-02](https://github.com/Tencent-Hunyuan/Hunyuan3D-1/commit/3a74410c77691a5477dc550bf4e5346369184f7e) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "hunyuan3d-1",
    "name": "Hunyuan3D-1",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/Hunyuan3D-1",
    "repo_node_id": "R_kgDONIdP9A",
    "category": "media",
    "summary": {
      "zh-CN": "从单张图片或文字提示构建三维资产，分阶段生成多视图与网格。",
      "en": "Create 3D assets from a single image or text by generating multiple views and reconstructing a mesh."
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
        "zh-CN": "从单张图片或文字提示构建三维资产，分阶段生成多视图与网格。",
        "en": "Create 3D assets from a single image or text by generating multiple views and reconstructing a mesh."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/Hunyuan3D-1/blob/3a74410c77691a5477dc550bf4e5346369184f7e/README.md#L211"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/Hunyuan3D-1/commit/3a74410c77691a5477dc550bf4e5346369184f7e",
        "occurred_at": "2026-11-02T08:38:16Z",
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
        "url": "https://github.com/Tencent-Hunyuan/Hunyuan3D-1/blob/3a74410c77691a5477dc550bf4e5346369184f7e/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/Hunyuan3D-1/blob/3a74410c77691a5477dc550bf4e5346369184f7e/README.md#L211"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-1"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "image-to-3d",
        "text-to-3d"
      ],
      "inputs": [
        "image",
        "natural-language-prompt"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "bash scripts/image_to_3d_lite_separately.sh",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/Hunyuan3D-1",
    "stargazers_count": 3520,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-1",
    "repo_node_id": "R_kgDONIdP9A",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
