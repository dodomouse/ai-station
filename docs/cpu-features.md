# cpu_features

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/cpu_features](https://github.com/google/cpu_features)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2621 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

运行时读取处理器指令集特性，选择兼容的计算实现。

### 主要功能

- 可从[上游文档](https://github.com/google/cpu_features/blob/4814778e45acc394b37ca0837441ad32a2305bb1/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 C99 + CMake。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`GetX86Info().features`](https://github.com/google/cpu_features/blob/4814778e45acc394b37ca0837441ad32a2305bb1/README.md#L99) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/cpu_features) 在 2026-12-30T14:30:46Z 记录了 2621 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-20T12:46:58Z · commit](https://github.com/google/cpu_features/commit/4814778e45acc394b37ca0837441ad32a2305bb1)。

本次为文档复核，未安装或运行上游项目。

## English

Detect CPU features at runtime and choose compatible kernels.

### Features

- [Upstream reference](https://github.com/google/cpu_features/blob/4814778e45acc394b37ca0837441ad32a2305bb1/README.md) · C/C++ SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses C99 + CMake.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`GetX86Info().features`](https://github.com/google/cpu_features/blob/4814778e45acc394b37ca0837441ad32a2305bb1/README.md#L99) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/cpu_features) recorded 2621 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-20T12:46:58Z](https://github.com/google/cpu_features/commit/4814778e45acc394b37ca0837441ad32a2305bb1).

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
    "id": "cpu-features",
    "name": "cpu_features",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/cpu_features",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTk2OTI2MzM=",
    "category": "development",
    "summary": {
      "zh-CN": "运行时读取处理器指令集特性，选择兼容的计算实现。",
      "en": "Detect CPU features at runtime and choose compatible kernels."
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
        "zh-CN": "运行时读取处理器指令集特性，选择兼容的计算实现。上游示例或接入说明见 GetX86Info().features。",
        "en": "Detect CPU features at runtime and choose compatible kernels. See GetX86Info().features in the upstream reference."
      },
      "source_url": "https://github.com/google/cpu_features/blob/4814778e45acc394b37ca0837441ad32a2305bb1/README.md#L99"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/cpu_features/commit/4814778e45acc394b37ca0837441ad32a2305bb1",
        "occurred_at": "2026-10-20T12:46:58Z",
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
        "url": "https://github.com/google/cpu_features/blob/4814778e45acc394b37ca0837441ad32a2305bb1/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/cpu_features/blob/4814778e45acc394b37ca0837441ad32a2305bb1/README.md#L99"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/cpu_features"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "detect-cpu-features-at-runtime-choose-compatible-kernels",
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
    "full_name": "google/cpu_features",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTk2OTI2MzM=",
    "stargazers_count": 2621,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/cpu_features"
  }
}
```

</details>
