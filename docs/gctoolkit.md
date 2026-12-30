# gctoolkit

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/gctoolkit](https://github.com/microsoft/gctoolkit)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1296 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

解析 JVM 垃圾回收日志，提取回收事件与停顿指标。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/gctoolkit/blob/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070/README.md)了解技术资料。
- **输入与输出**　文本 → 运行指标

### 环境要求

示例使用 Java + GCToolkit。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`gctoolkit-parser`](https://github.com/microsoft/gctoolkit/blob/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070/README.md#L27) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/gctoolkit) 在 2026-12-30T14:30:54Z 记录了 1296 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-07T03:55:53Z · commit](https://github.com/microsoft/gctoolkit/commit/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070)。

本次为文档复核，未安装或运行上游项目。

## English

Parse JVM garbage collection logs and extract events and pause metrics.

### Features

- [Upstream reference](https://github.com/microsoft/gctoolkit/blob/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070/README.md) · documentation
- **Inputs and outputs**　text → metrics

### Requirements

The example uses Java + GCToolkit.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`gctoolkit-parser`](https://github.com/microsoft/gctoolkit/blob/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070/README.md#L27) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/gctoolkit) recorded 1296 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-07T03:55:53Z](https://github.com/microsoft/gctoolkit/commit/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gctoolkit",
    "name": "gctoolkit",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/gctoolkit",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODc5MzA0MDg=",
    "category": "data",
    "summary": {
      "zh-CN": "解析 JVM 垃圾回收日志，提取回收事件与停顿指标。",
      "en": "Parse JVM garbage collection logs and extract events and pause metrics."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "解析 JVM 垃圾回收日志，提取回收事件与停顿指标。上游示例或接入说明见 gctoolkit-parser。",
        "en": "Parse JVM garbage collection logs and extract events and pause metrics. See gctoolkit-parser in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/gctoolkit/blob/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070/README.md#L27"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/gctoolkit/commit/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070",
        "occurred_at": "2026-12-07T03:55:53Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/gctoolkit/blob/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/gctoolkit/blob/55f1e2af6d1f5fcbfce1e32c354ffe3eed07c070/README.md#L27"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/gctoolkit"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "parse-jvm-garbage-collection-logs-extract-events-pause-metrics",
        "structured-data-processing"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/gctoolkit",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODc5MzA0MDg=",
    "stargazers_count": 1296,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/gctoolkit"
  }
}
```

</details>
