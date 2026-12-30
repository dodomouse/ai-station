# SEAL

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/SEAL](https://github.com/microsoft/SEAL)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4077 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

用同态加密库的教学样例演示加密整数运算，对照计算结果。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/SEAL/blob/61cc4c779e4fac2ef13f8d3daab716298d345e2e/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 C++ + CMake。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`1_bfv_basics.cpp`](https://github.com/microsoft/SEAL/blob/61cc4c779e4fac2ef13f8d3daab716298d345e2e/README.md#L202) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/SEAL) 在 2026-12-30T14:30:51Z 记录了 4077 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-25T23:37:17Z · commit](https://github.com/microsoft/SEAL/commit/61cc4c779e4fac2ef13f8d3daab716298d345e2e)。

本次为文档复核，未安装或运行上游项目。

## English

Study encrypted integer arithmetic in a homomorphic library example and check the results.

### Features

- [Upstream reference](https://github.com/microsoft/SEAL/blob/61cc4c779e4fac2ef13f8d3daab716298d345e2e/README.md) · C/C++ SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses C++ + CMake.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`1_bfv_basics.cpp`](https://github.com/microsoft/SEAL/blob/61cc4c779e4fac2ef13f8d3daab716298d345e2e/README.md#L202) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/SEAL) recorded 4077 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-25T23:37:17Z](https://github.com/microsoft/SEAL/commit/61cc4c779e4fac2ef13f8d3daab716298d345e2e).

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
    "id": "seal",
    "name": "SEAL",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/SEAL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTY3ODczNTc=",
    "category": "development",
    "summary": {
      "zh-CN": "用同态加密库的教学样例演示加密整数运算，对照计算结果。",
      "en": "Study encrypted integer arithmetic in a homomorphic library example and check the results."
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
        "zh-CN": "用同态加密库的教学样例演示加密整数运算，对照计算结果。上游示例或接入说明见 1_bfv_basics.cpp。",
        "en": "Study encrypted integer arithmetic in a homomorphic library example and check the results. See 1_bfv_basics.cpp in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/SEAL/blob/61cc4c779e4fac2ef13f8d3daab716298d345e2e/README.md#L202"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/SEAL/commit/61cc4c779e4fac2ef13f8d3daab716298d345e2e",
        "occurred_at": "2026-11-25T23:37:17Z",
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
        "url": "https://github.com/microsoft/SEAL/blob/61cc4c779e4fac2ef13f8d3daab716298d345e2e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/SEAL/blob/61cc4c779e4fac2ef13f8d3daab716298d345e2e/README.md#L202"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/SEAL"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "study-encrypted-integer-arithmetic-homomorphic-library-example-check-result",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/SEAL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTY3ODczNTc=",
    "stargazers_count": 4077,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/SEAL"
  }
}
```

</details>
