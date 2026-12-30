# re2j

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/re2j](https://github.com/google/re2j)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1270 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在 Java 中以线性时间执行正则匹配，查找并提取文本片段。

### 主要功能

- 可从[上游文档](https://github.com/google/re2j/blob/1eb14e855aea0b0b6623d390f86dcde751342f44/README.md)了解技术资料。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Java + RE2/J。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`java.util.regex`](https://github.com/google/re2j/blob/1eb14e855aea0b0b6623d390f86dcde751342f44/README.md#L9) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/re2j) 在 2026-12-30T14:30:46Z 记录了 1270 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T16:32:37Z · commit](https://github.com/google/re2j/commit/1eb14e855aea0b0b6623d390f86dcde751342f44)。

本次为文档复核，未安装或运行上游项目。

## English

Run linear-time regular expression matching in Java and extract text spans.

### Features

- [Upstream reference](https://github.com/google/re2j/blob/1eb14e855aea0b0b6623d390f86dcde751342f44/README.md) · documentation
- **Inputs and outputs**　text → text

### Requirements

The example uses Java + RE2/J.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`java.util.regex`](https://github.com/google/re2j/blob/1eb14e855aea0b0b6623d390f86dcde751342f44/README.md#L9) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/re2j) recorded 1270 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T16:32:37Z](https://github.com/google/re2j/commit/1eb14e855aea0b0b6623d390f86dcde751342f44).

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
    "id": "re2j",
    "name": "re2j",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/re2j",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMDk0NTEzMg==",
    "category": "development",
    "summary": {
      "zh-CN": "在 Java 中以线性时间执行正则匹配，查找并提取文本片段。",
      "en": "Run linear-time regular expression matching in Java and extract text spans."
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
        "zh-CN": "在 Java 中以线性时间执行正则匹配，查找并提取文本片段。上游示例或接入说明见 java.util.regex。",
        "en": "Run linear-time regular expression matching in Java and extract text spans. See java.util.regex in the upstream reference."
      },
      "source_url": "https://github.com/google/re2j/blob/1eb14e855aea0b0b6623d390f86dcde751342f44/README.md#L9"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/re2j/commit/1eb14e855aea0b0b6623d390f86dcde751342f44",
        "occurred_at": "2026-12-29T16:32:37Z",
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
        "url": "https://github.com/google/re2j/blob/1eb14e855aea0b0b6623d390f86dcde751342f44/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/re2j/blob/1eb14e855aea0b0b6623d390f86dcde751342f44/README.md#L9"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/re2j"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "run-linear-time-regular-expression-matching-java-extract-text-spans",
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
    "full_name": "google/re2j",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMDk0NTEzMg==",
    "stargazers_count": 1270,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/re2j"
  }
}
```

</details>
