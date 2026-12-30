# double-conversion

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/double-conversion](https://github.com/google/double-conversion)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1199 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在十进制文本和二进制浮点数间转换，处理数值解析与格式化。

### 主要功能

- 可从[上游文档](https://github.com/google/double-conversion/blob/68baaf3a69d9d590a934c5e1e193429aee9fd680/README.md)了解C/C++接口。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 C++ + double-conversion。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`double-conversion/string-to-double.h`](https://github.com/google/double-conversion/blob/68baaf3a69d9d590a934c5e1e193429aee9fd680/README.md#L14) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/double-conversion) 在 2026-12-30T14:30:46Z 记录了 1199 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-15T12:19:20Z · commit](https://github.com/google/double-conversion/commit/68baaf3a69d9d590a934c5e1e193429aee9fd680)。

本次为文档复核，未安装或运行上游项目。

## English

Convert decimal strings to binary floating-point values and format numbers.

### Features

- [Upstream reference](https://github.com/google/double-conversion/blob/68baaf3a69d9d590a934c5e1e193429aee9fd680/README.md) · C/C++ SDK
- **Inputs and outputs**　text → text

### Requirements

The example uses C++ + double-conversion.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`double-conversion/string-to-double.h`](https://github.com/google/double-conversion/blob/68baaf3a69d9d590a934c5e1e193429aee9fd680/README.md#L14) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/double-conversion) recorded 1199 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-15T12:19:20Z](https://github.com/google/double-conversion/commit/68baaf3a69d9d590a934c5e1e193429aee9fd680).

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
    "id": "double-conversion",
    "name": "double-conversion",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/double-conversion",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTM5NzExNA==",
    "category": "development",
    "summary": {
      "zh-CN": "在十进制文本和二进制浮点数间转换，处理数值解析与格式化。",
      "en": "Convert decimal strings to binary floating-point values and format numbers."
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
        "zh-CN": "在十进制文本和二进制浮点数间转换，处理数值解析与格式化。上游示例或接入说明见 double-conversion/string-to-double.h。",
        "en": "Convert decimal strings to binary floating-point values and format numbers. See double-conversion/string-to-double.h in the upstream reference."
      },
      "source_url": "https://github.com/google/double-conversion/blob/68baaf3a69d9d590a934c5e1e193429aee9fd680/README.md#L14"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/double-conversion/commit/68baaf3a69d9d590a934c5e1e193429aee9fd680",
        "occurred_at": "2026-12-15T12:19:20Z",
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
        "url": "https://github.com/google/double-conversion/blob/68baaf3a69d9d590a934c5e1e193429aee9fd680/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/double-conversion/blob/68baaf3a69d9d590a934c5e1e193429aee9fd680/README.md#L14"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/double-conversion"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "convert-decimal-strings-binary-floating-point-values-format-numbers",
        "software-integration"
      ],
      "inputs": [
        "text"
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
    "full_name": "google/double-conversion",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTM5NzExNA==",
    "stargazers_count": 1199,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/double-conversion"
  }
}
```

</details>
