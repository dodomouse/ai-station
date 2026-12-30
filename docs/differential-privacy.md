# differential-privacy

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/differential-privacy](https://github.com/google/differential-privacy)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 3387 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

对表格执行带差分隐私的聚合查询，输出加噪统计量。

### 主要功能

- 可从[上游文档](https://github.com/google/differential-privacy/blob/300dddef8ee191a8d122d9a73178930fcd25cc02/README.md)了解命令行。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 GoogleSQL + differential privacy CLI。

### 使用限制

需要明确隐私预算和贡献上限，不能从示例推断实际数据集的保护程度。

### 开始使用

1. 参照 [`examples/googlesql`](https://github.com/google/differential-privacy/blob/300dddef8ee191a8d122d9a73178930fcd25cc02/README.md#L27) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/differential-privacy) 在 2026-12-30T14:30:46Z 记录了 3387 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T20:24:19Z · commit](https://github.com/google/differential-privacy/commit/300dddef8ee191a8d122d9a73178930fcd25cc02)。

本次为文档复核，未安装或运行上游项目。

## English

Run differentially private aggregates and return noisy statistics.

### Features

- [Upstream reference](https://github.com/google/differential-privacy/blob/300dddef8ee191a8d122d9a73178930fcd25cc02/README.md) · CLI
- **Inputs and outputs**　tables → tables

### Requirements

The example uses GoogleSQL + differential privacy CLI.

### Limitations

Specify a privacy budget and contribution bounds for the actual dataset.

### Getting started

1. Open the upstream instructions at [`examples/googlesql`](https://github.com/google/differential-privacy/blob/300dddef8ee191a8d122d9a73178930fcd25cc02/README.md#L27) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/differential-privacy) recorded 3387 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T20:24:19Z](https://github.com/google/differential-privacy/commit/300dddef8ee191a8d122d9a73178930fcd25cc02).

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
    "id": "differential-privacy",
    "name": "differential-privacy",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/differential-privacy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDYzMjA5Mzg=",
    "category": "data",
    "summary": {
      "zh-CN": "对表格执行带差分隐私的聚合查询，输出加噪统计量。",
      "en": "Run differentially private aggregates and return noisy statistics."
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
        "zh-CN": "对表格执行带差分隐私的聚合查询，输出加噪统计量。上游示例或接入说明见 examples/googlesql。",
        "en": "Run differentially private aggregates and return noisy statistics. See examples/googlesql in the upstream reference."
      },
      "source_url": "https://github.com/google/differential-privacy/blob/300dddef8ee191a8d122d9a73178930fcd25cc02/README.md#L27"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/differential-privacy/commit/300dddef8ee191a8d122d9a73178930fcd25cc02",
        "occurred_at": "2026-12-29T20:24:19Z",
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
        "url": "https://github.com/google/differential-privacy/blob/300dddef8ee191a8d122d9a73178930fcd25cc02/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/differential-privacy/blob/300dddef8ee191a8d122d9a73178930fcd25cc02/README.md#L27"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/differential-privacy"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "run-differentially-private-aggregates-return-noisy-statistics",
        "structured-data-processing"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/differential-privacy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDYzMjA5Mzg=",
    "stargazers_count": 3387,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/differential-privacy"
  }
}
```

</details>
