# DirectXMath

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/DirectXMath](https://github.com/microsoft/DirectXMath)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1832 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

调用 SIMD 向量与矩阵运算，为三维场景计算空间变换。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/DirectXMath/blob/d9639569f69b0c3557ccfeeccca0c84f251555ab/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 向量

### 环境要求

示例使用 C++ + Visual Studio。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`DirectXMath.h`](https://github.com/microsoft/DirectXMath/blob/d9639569f69b0c3557ccfeeccca0c84f251555ab/README.md#L23) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/DirectXMath) 在 2026-12-30T14:30:51Z 记录了 1832 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-14T19:40:45Z · commit](https://github.com/microsoft/DirectXMath/commit/d9639569f69b0c3557ccfeeccca0c84f251555ab)。

本次为文档复核，未安装或运行上游项目。

## English

Compute spatial transformations with SIMD vector and matrix operations.

### Features

- [Upstream reference](https://github.com/microsoft/DirectXMath/blob/d9639569f69b0c3557ccfeeccca0c84f251555ab/README.md) · C/C++ SDK
- **Inputs and outputs**　code → vectors

### Requirements

The example uses C++ + Visual Studio.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`DirectXMath.h`](https://github.com/microsoft/DirectXMath/blob/d9639569f69b0c3557ccfeeccca0c84f251555ab/README.md#L23) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/DirectXMath) recorded 1832 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-14T19:40:45Z](https://github.com/microsoft/DirectXMath/commit/d9639569f69b0c3557ccfeeccca0c84f251555ab).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:47:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "directxmath",
    "name": "DirectXMath",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/DirectXMath",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTUxMjMzMA==",
    "category": "development",
    "summary": {
      "zh-CN": "调用 SIMD 向量与矩阵运算，为三维场景计算空间变换。",
      "en": "Compute spatial transformations with SIMD vector and matrix operations."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:47:50Z",
        "en": "2026-12-30T14:47:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "调用 SIMD 向量与矩阵运算，为三维场景计算空间变换。上游示例或接入说明见 DirectXMath.h。",
        "en": "Compute spatial transformations with SIMD vector and matrix operations. See DirectXMath.h in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/DirectXMath/blob/d9639569f69b0c3557ccfeeccca0c84f251555ab/README.md#L23"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/DirectXMath/commit/d9639569f69b0c3557ccfeeccca0c84f251555ab",
        "occurred_at": "2026-12-14T19:40:45Z",
        "reviewed_at": "2026-12-30T14:47:50Z",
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
        "url": "https://github.com/microsoft/DirectXMath/blob/d9639569f69b0c3557ccfeeccca0c84f251555ab/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/DirectXMath/blob/d9639569f69b0c3557ccfeeccca0c84f251555ab/README.md#L23"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/DirectXMath"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "compute-spatial-transformations-simd-vector-matrix-operations",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "vector-embedding"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/DirectXMath",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTUxMjMzMA==",
    "stargazers_count": 1832,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/DirectXMath"
  }
}
```

</details>
