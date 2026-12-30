# fuzzbench

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/fuzzbench](https://github.com/google/fuzzbench)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1218 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

读取 FuzzBench 公开基准报告，使用原始 CSV 数据复核统计差异。

### 主要功能

- 可从[上游文档](https://github.com/google/fuzzbench/blob/1e6f3398cb31b0dfb423c9c76ad086fea95e843d/README.md)了解数据集、技术资料。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 浏览器或 CSV 分析工具。

### 使用限制

指标取决于数据集、采样方法和评分规则，跨配置比较前需对齐这些条件。

### 开始使用

1. 参照 [`sample report`](https://github.com/google/fuzzbench/blob/1e6f3398cb31b0dfb423c9c76ad086fea95e843d/README.md#L23) 核对所需文件和配置。
2. 用公开报告末尾的压缩 CSV 复核一组实验的汇总统计。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/fuzzbench) 在 2026-12-30T14:30:46Z 记录了 1218 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-04T14:38:32Z · commit](https://github.com/google/fuzzbench/commit/1e6f3398cb31b0dfb423c9c76ad086fea95e843d)。

本次为文档复核，未安装或运行上游项目。

## English

Read published FuzzBench reports and check statistical comparisons using the raw CSV data.

### Features

- [Upstream reference](https://github.com/google/fuzzbench/blob/1e6f3398cb31b0dfb423c9c76ad086fea95e843d/README.md) · dataset, documentation
- **Inputs and outputs**　tables → tables

### Requirements

The example uses a browser or CSV analysis tool.

### Limitations

Scores depend on the dataset, sampling and scoring rules. Align those conditions before comparing runs.

### Getting started

1. Open the upstream instructions at [`sample report`](https://github.com/google/fuzzbench/blob/1e6f3398cb31b0dfb423c9c76ad086fea95e843d/README.md#L23) and check the settings for that revision.
2. Use the compressed CSV from the published report to check summary statistics for one experiment.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/fuzzbench) recorded 1218 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-04T14:38:32Z](https://github.com/google/fuzzbench/commit/1e6f3398cb31b0dfb423c9c76ad086fea95e843d).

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
    "id": "fuzzbench",
    "name": "fuzzbench",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/fuzzbench",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzgxMDU2MTk=",
    "category": "ai",
    "summary": {
      "zh-CN": "读取 FuzzBench 公开基准报告，使用原始 CSV 数据复核统计差异。",
      "en": "Read published FuzzBench reports and check statistical comparisons using the raw CSV data."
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
        "zh-CN": "读取 FuzzBench 公开基准报告，使用原始 CSV 数据复核统计差异。上游示例或接入说明见 sample report。",
        "en": "Read published FuzzBench reports and check statistical comparisons using the raw CSV data. See sample report in the upstream reference."
      },
      "source_url": "https://github.com/google/fuzzbench/blob/1e6f3398cb31b0dfb423c9c76ad086fea95e843d/README.md#L23"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/fuzzbench/commit/1e6f3398cb31b0dfb423c9c76ad086fea95e843d",
        "occurred_at": "2026-12-04T14:38:32Z",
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
        "url": "https://github.com/google/fuzzbench/blob/1e6f3398cb31b0dfb423c9c76ad086fea95e843d/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/fuzzbench/blob/1e6f3398cb31b0dfb423c9c76ad086fea95e843d/README.md#L23"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/fuzzbench"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "dataset-corpus",
        "documentation-book"
      ],
      "capabilities": [
        "read-published-fuzzbench-reports-check-statistical-comparisons-using-raw-cs",
        "model-evaluation"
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
    "full_name": "google/fuzzbench",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzgxMDU2MTk=",
    "stargazers_count": 1218,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/fuzzbench"
  }
}
```

</details>
