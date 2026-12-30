# swiftshader

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/swiftshader](https://github.com/google/swiftshader)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2602 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

通过 CPU 执行 Vulkan 渲染，为无独立 GPU 的环境生成图像。

### 主要功能

- 可从[上游文档](https://github.com/google/swiftshader/blob/8c473a111d30c193683b93600b6f571940800d08/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 图像

### 环境要求

示例使用 CMake + Vulkan。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`cmake ..`](https://github.com/google/swiftshader/blob/8c473a111d30c193683b93600b6f571940800d08/README.md#L23) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/swiftshader) 在 2026-12-30T14:30:46Z 记录了 2602 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T21:02:47Z · commit](https://github.com/google/swiftshader/commit/8c473a111d30c193683b93600b6f571940800d08)。

本次为文档复核，未安装或运行上游项目。

## English

Render Vulkan graphics on the CPU for machines without dedicated GPUs.

### Features

- [Upstream reference](https://github.com/google/swiftshader/blob/8c473a111d30c193683b93600b6f571940800d08/README.md) · C/C++ SDK
- **Inputs and outputs**　code → images

### Requirements

The example uses CMake + Vulkan.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`cmake ..`](https://github.com/google/swiftshader/blob/8c473a111d30c193683b93600b6f571940800d08/README.md#L23) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/swiftshader) recorded 2602 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T21:02:47Z](https://github.com/google/swiftshader/commit/8c473a111d30c193683b93600b6f571940800d08).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "swiftshader",
    "name": "swiftshader",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/swiftshader",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MjI5Nzg5OA==",
    "category": "media",
    "summary": {
      "zh-CN": "通过 CPU 执行 Vulkan 渲染，为无独立 GPU 的环境生成图像。",
      "en": "Render Vulkan graphics on the CPU for machines without dedicated GPUs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过 CPU 执行 Vulkan 渲染，为无独立 GPU 的环境生成图像。上游示例或接入说明见 cmake ..。",
        "en": "Render Vulkan graphics on the CPU for machines without dedicated GPUs. See cmake .. in the upstream reference."
      },
      "source_url": "https://github.com/google/swiftshader/blob/8c473a111d30c193683b93600b6f571940800d08/README.md#L23"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/swiftshader/commit/8c473a111d30c193683b93600b6f571940800d08",
        "occurred_at": "2026-12-17T21:02:47Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google/swiftshader/blob/8c473a111d30c193683b93600b6f571940800d08/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/swiftshader/blob/8c473a111d30c193683b93600b6f571940800d08/README.md#L23"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/swiftshader"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "render-vulkan-graphics-cpu-machines-without-dedicated-gpus",
        "graphics-processing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "constraints": [],
      "callable_entrypoint": "cmake .."
    }
  },
  "snapshot": {
    "full_name": "google/swiftshader",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MjI5Nzg5OA==",
    "stargazers_count": 2602,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/swiftshader"
  }
}
```

</details>
