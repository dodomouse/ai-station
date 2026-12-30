# GSL

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/GSL](https://github.com/microsoft/GSL)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6759 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

用带长度的视图表示连续内存，减少 C++ 接口中的裸指针与长度配对。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/GSL/blob/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 C++ + CMake。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`gsl::span`](https://github.com/microsoft/GSL/blob/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3/README.md#L31) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/GSL) 在 2026-12-30T14:29:26Z 记录了 6759 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T17:40:16Z · commit](https://github.com/microsoft/GSL/commit/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3)。

本次为文档复核，未安装或运行上游项目。

## English

Represent contiguous memory with bounded views and simplify C++ pointer and length interfaces.

### Features

- [Upstream reference](https://github.com/microsoft/GSL/blob/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3/README.md) · C/C++ SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses C++ + CMake.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`gsl::span`](https://github.com/microsoft/GSL/blob/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3/README.md#L31) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/GSL) recorded 6759 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T17:40:16Z](https://github.com/microsoft/GSL/commit/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3).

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
    "id": "gsl",
    "name": "GSL",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/GSL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTAwNTc5NQ==",
    "category": "development",
    "summary": {
      "zh-CN": "用带长度的视图表示连续内存，减少 C++ 接口中的裸指针与长度配对。",
      "en": "Represent contiguous memory with bounded views and simplify C++ pointer and length interfaces."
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
        "zh-CN": "用带长度的视图表示连续内存，减少 C++ 接口中的裸指针与长度配对。上游示例或接入说明见 gsl::span。",
        "en": "Represent contiguous memory with bounded views and simplify C++ pointer and length interfaces. See gsl::span in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/GSL/blob/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3/README.md#L31"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/GSL/commit/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3",
        "occurred_at": "2026-12-29T17:40:16Z",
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
        "url": "https://github.com/microsoft/GSL/blob/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/GSL/blob/10a7adf60d5c2a69519c9b5a01a32240fe2c17c3/README.md#L31"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/GSL"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "represent-contiguous-memory-bounded-views-simplify-c-pointer-length-interfa",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/GSL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTAwNTc5NQ==",
    "stargazers_count": 6759,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/GSL"
  }
}
```

</details>
