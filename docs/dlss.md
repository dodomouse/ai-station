# DLSS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/DLSS](https://github.com/NVIDIA/DLSS)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1780 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

把 DLSS 集成到渲染器，使用低分辨率输入与运动信息重建高分辨率画面。

### 环境要求

示例环境为 Windows, Direct3D 12, NVIDIA RTX, NGX。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/DLSS/blob/9981c6350dc58c0ce21f024fd65e31e851c31689/README.md)。

### 使用限制

示例应用仅在 Releases 中提供，调用前需先创建对应的 DLSS 功能对象。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/DLSS/blob/9981c6350dc58c0ce21f024fd65e31e851c31689/include/nvsdk_ngx_helpers_d3d.h#L297)，按示例准备输入和参数。入口为 `NGX_D3D12_EVALUATE_DLSS_EXT`。
2. 对同一帧比较输入和放大后的纹理，检查运动边缘和细节。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/DLSS)于 2026-12-30T14:29:20Z 记录 1780 Star，达到 1,000 Star 的收录门槛。[2026-10-16 的提交](https://github.com/NVIDIA/DLSS/commit/9981c6350dc58c0ce21f024fd65e31e851c31689)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Integrate DLSS into a renderer to reconstruct higher-resolution frames from lower-resolution inputs and motion data.

### Requirements

The example uses Windows, Direct3D 12, NVIDIA RTX, NGX. See the [project guide at the reviewed revision](https://github.com/NVIDIA/DLSS/blob/9981c6350dc58c0ce21f024fd65e31e851c31689/README.md) for setup details.

### Limitations

The sample application ships in Releases. Create the corresponding DLSS feature before evaluation.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/DLSS/blob/9981c6350dc58c0ce21f024fd65e31e851c31689/include/nvsdk_ngx_helpers_d3d.h#L297) to prepare the inputs and arguments for `NGX_D3D12_EVALUATE_DLSS_EXT`.
2. Compare the input and upscaled textures for one frame, checking moving edges and detail.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/DLSS) snapshot at 2026-12-30T14:29:20Z recorded 1780 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-16](https://github.com/NVIDIA/DLSS/commit/9981c6350dc58c0ce21f024fd65e31e851c31689) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:50:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "dlss",
    "name": "DLSS",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/DLSS",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTAwMjQ2OTQ=",
    "category": "media",
    "summary": {
      "zh-CN": "把 DLSS 集成到渲染器，使用低分辨率输入与运动信息重建高分辨率画面。",
      "en": "Integrate DLSS into a renderer to reconstruct higher-resolution frames from lower-resolution inputs and motion data."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:50:51Z",
        "en": "2026-12-30T14:50:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把 DLSS 集成到渲染器，使用低分辨率输入与运动信息重建高分辨率画面。",
        "en": "Integrate DLSS into a renderer to reconstruct higher-resolution frames from lower-resolution inputs and motion data."
      },
      "source_url": "https://github.com/NVIDIA/DLSS/blob/9981c6350dc58c0ce21f024fd65e31e851c31689/include/nvsdk_ngx_helpers_d3d.h#L297"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/DLSS/commit/9981c6350dc58c0ce21f024fd65e31e851c31689",
        "occurred_at": "2026-10-16T15:26:35Z",
        "reviewed_at": "2026-12-30T14:50:51Z",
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
        "url": "https://github.com/NVIDIA/DLSS/blob/9981c6350dc58c0ce21f024fd65e31e851c31689/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/DLSS/blob/9981c6350dc58c0ce21f024fd65e31e851c31689/include/nvsdk_ngx_helpers_d3d.h#L297"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/DLSS"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "neural-upscaling",
        "frame-reconstruction"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "windows"
      ],
      "callable_entrypoint": "NGX_D3D12_EVALUATE_DLSS_EXT",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/DLSS",
    "stargazers_count": 1780,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/DLSS",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTAwMjQ2OTQ=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
