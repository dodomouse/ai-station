# re2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/re2](https://github.com/google/re2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 9883 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

通过正则表达式检查完整字符串或子串，提取匹配字段。

### 主要功能

- 可从[上游文档](https://github.com/google/re2/blob/f8d59480c652c6ced3de7de5a54f43769c6feb1a/README.md)了解C/C++接口。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 C++ + RE2。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`RE2::FullMatch`](https://github.com/google/re2/blob/f8d59480c652c6ced3de7de5a54f43769c6feb1a/README.md#L54) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/re2) 在 2026-12-30T14:29:23Z 记录了 9883 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-08T06:12:48Z · commit](https://github.com/google/re2/commit/f8d59480c652c6ced3de7de5a54f43769c6feb1a)。

本次为文档复核，未安装或运行上游项目。

## English

Match full strings or substrings and extract fields with regular expressions.

### Features

- [Upstream reference](https://github.com/google/re2/blob/f8d59480c652c6ced3de7de5a54f43769c6feb1a/README.md) · C/C++ SDK
- **Inputs and outputs**　text → text

### Requirements

The example uses C++ + RE2.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`RE2::FullMatch`](https://github.com/google/re2/blob/f8d59480c652c6ced3de7de5a54f43769c6feb1a/README.md#L54) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/re2) recorded 9883 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-08T06:12:48Z](https://github.com/google/re2/commit/f8d59480c652c6ced3de7de5a54f43769c6feb1a).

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
    "id": "re2",
    "name": "re2",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/re2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzA4Njg5Mw==",
    "category": "development",
    "summary": {
      "zh-CN": "通过正则表达式检查完整字符串或子串，提取匹配字段。",
      "en": "Match full strings or substrings and extract fields with regular expressions."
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
        "zh-CN": "通过正则表达式检查完整字符串或子串，提取匹配字段。上游示例或接入说明见 RE2::FullMatch。",
        "en": "Match full strings or substrings and extract fields with regular expressions. See RE2::FullMatch in the upstream reference."
      },
      "source_url": "https://github.com/google/re2/blob/f8d59480c652c6ced3de7de5a54f43769c6feb1a/README.md#L54"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/re2/commit/f8d59480c652c6ced3de7de5a54f43769c6feb1a",
        "occurred_at": "2026-12-08T06:12:48Z",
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
        "url": "https://github.com/google/re2/blob/f8d59480c652c6ced3de7de5a54f43769c6feb1a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/re2/blob/f8d59480c652c6ced3de7de5a54f43769c6feb1a/README.md#L54"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/re2"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "match-full-strings-or-substrings-extract-fields-regular-expressions",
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
    "full_name": "google/re2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzA4Njg5Mw==",
    "stargazers_count": 9883,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/re2"
  }
}
```

</details>
