# highway

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/highway](https://github.com/google/highway)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6070 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

编写可移植 SIMD 代码，在运行时选择适合当前处理器的实现。

### 主要功能

- 可从[上游文档](https://github.com/google/highway/blob/09c104a2c48e2e7f60ddb7c76b1b608b7a288254/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 C++ + CMake。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`HWY_DYNAMIC_DISPATCH`](https://github.com/google/highway/blob/09c104a2c48e2e7f60ddb7c76b1b608b7a288254/README.md#L42) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/highway) 在 2026-12-30T14:29:23Z 记录了 6070 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T10:54:57Z · commit](https://github.com/google/highway/commit/09c104a2c48e2e7f60ddb7c76b1b608b7a288254)。

本次为文档复核，未安装或运行上游项目。

## English

Write portable SIMD code and dispatch to a CPU-specific implementation.

### Features

- [Upstream reference](https://github.com/google/highway/blob/09c104a2c48e2e7f60ddb7c76b1b608b7a288254/README.md) · C/C++ SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses C++ + CMake.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`HWY_DYNAMIC_DISPATCH`](https://github.com/google/highway/blob/09c104a2c48e2e7f60ddb7c76b1b608b7a288254/README.md#L42) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/highway) recorded 6070 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T10:54:57Z](https://github.com/google/highway/commit/09c104a2c48e2e7f60ddb7c76b1b608b7a288254).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "highway",
    "name": "highway",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/highway",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDY3OTEzMjg=",
    "category": "development",
    "summary": {
      "zh-CN": "编写可移植 SIMD 代码，在运行时选择适合当前处理器的实现。",
      "en": "Write portable SIMD code and dispatch to a CPU-specific implementation."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编写可移植 SIMD 代码，在运行时选择适合当前处理器的实现。上游示例或接入说明见 HWY_DYNAMIC_DISPATCH。",
        "en": "Write portable SIMD code and dispatch to a CPU-specific implementation. See HWY_DYNAMIC_DISPATCH in the upstream reference."
      },
      "source_url": "https://github.com/google/highway/blob/09c104a2c48e2e7f60ddb7c76b1b608b7a288254/README.md#L42"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/highway/commit/09c104a2c48e2e7f60ddb7c76b1b608b7a288254",
        "occurred_at": "2026-12-29T10:54:57Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/highway/blob/09c104a2c48e2e7f60ddb7c76b1b608b7a288254/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/highway/blob/09c104a2c48e2e7f60ddb7c76b1b608b7a288254/README.md#L42"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/highway"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "write-portable-simd-code-dispatch-cpu-specific-implementation",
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
    "full_name": "google/highway",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDY3OTEzMjg=",
    "stargazers_count": 6070,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/highway"
  }
}
```

</details>
