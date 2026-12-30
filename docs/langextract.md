# langextract

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/langextract](https://github.com/google/langextract)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 40139 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

用抽取示例引导语言模型，将非结构化文本转成可回溯原文的记录。

### 主要功能

- 可从[上游文档](https://github.com/google/langextract/blob/2f0cef65f063c7062fa1395ecd1176af298a6f7a/README.md)了解Python接口。
- **输入与输出**　文本 → JSON/YAML

### 环境要求

示例使用 Python + LangExtract + LLM。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`import langextract as lx`](https://github.com/google/langextract/blob/2f0cef65f063c7062fa1395ecd1176af298a6f7a/README.md#L72) 核对所需文件和配置。
2. 对一段已标注文本执行抽取，逐个核对字段对应的原文位置。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/langextract) 在 2026-12-30T14:29:23Z 记录了 40139 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T23:07:39Z · commit](https://github.com/google/langextract/commit/2f0cef65f063c7062fa1395ecd1176af298a6f7a)。

本次为文档复核，未安装或运行上游项目。

## English

Extract structured records from text and trace values back to source spans.

### Features

- [Upstream reference](https://github.com/google/langextract/blob/2f0cef65f063c7062fa1395ecd1176af298a6f7a/README.md) · Python SDK
- **Inputs and outputs**　text → JSON/YAML

### Requirements

The example uses Python + LangExtract + LLM.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`import langextract as lx`](https://github.com/google/langextract/blob/2f0cef65f063c7062fa1395ecd1176af298a6f7a/README.md#L72) and check the settings for that revision.
2. Extract fields from a labeled passage and check source offsets for each field.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/langextract) recorded 40139 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T23:07:39Z](https://github.com/google/langextract/commit/2f0cef65f063c7062fa1395ecd1176af298a6f7a).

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
    "id": "langextract",
    "name": "langextract",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/langextract",
    "repo_node_id": "R_kgDOPJPepw",
    "category": "data",
    "summary": {
      "zh-CN": "用抽取示例引导语言模型，将非结构化文本转成可回溯原文的记录。",
      "en": "Extract structured records from text and trace values back to source spans."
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
        "zh-CN": "用抽取示例引导语言模型，将非结构化文本转成可回溯原文的记录。上游示例或接入说明见 import langextract as lx。",
        "en": "Extract structured records from text and trace values back to source spans. See import langextract as lx in the upstream reference."
      },
      "source_url": "https://github.com/google/langextract/blob/2f0cef65f063c7062fa1395ecd1176af298a6f7a/README.md#L72"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/langextract/commit/2f0cef65f063c7062fa1395ecd1176af298a6f7a",
        "occurred_at": "2026-12-23T23:07:39Z",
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
        "url": "https://github.com/google/langextract/blob/2f0cef65f063c7062fa1395ecd1176af298a6f7a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/langextract/blob/2f0cef65f063c7062fa1395ecd1176af298a6f7a/README.md#L72"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/langextract"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "extract-structured-records-text-trace-values-back-source-spans",
        "structured-data-processing"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "import langextract as lx"
    }
  },
  "snapshot": {
    "full_name": "google/langextract",
    "repo_node_id": "R_kgDOPJPepw",
    "stargazers_count": 40139,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/langextract"
  }
}
```

</details>
