# meridian

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/meridian](https://github.com/google/meridian)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2318 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

拟合媒体组合模型，估算营销渠道贡献并比较预算方案。

### 主要功能

- 可从[上游文档](https://github.com/google/meridian/blob/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python 3.11–3.13。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`pip install --upgrade google-meridian`](https://github.com/google/meridian/blob/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f/README.md#L46) 核对所需文件和配置。
2. 从一个样例批次开始，检查结果的形状、单位和取值范围。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/meridian) 在 2026-12-30T14:30:46Z 记录了 2318 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:45:23Z · commit](https://github.com/google/meridian/commit/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f)。

本次为文档复核，未安装或运行上游项目。

## English

Fit marketing mix models and compare channel contributions and budget scenarios.

### Features

- [Upstream reference](https://github.com/google/meridian/blob/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python 3.11–3.13.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`pip install --upgrade google-meridian`](https://github.com/google/meridian/blob/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f/README.md#L46) and check the settings for that revision.
2. Inspect the shape, units and range of results from a sample batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/meridian) recorded 2318 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:45:23Z](https://github.com/google/meridian/commit/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f).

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
    "id": "meridian",
    "name": "meridian",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/meridian",
    "repo_node_id": "R_kgDOLMNAFw",
    "category": "data",
    "summary": {
      "zh-CN": "拟合媒体组合模型，估算营销渠道贡献并比较预算方案。",
      "en": "Fit marketing mix models and compare channel contributions and budget scenarios."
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
        "zh-CN": "拟合媒体组合模型，估算营销渠道贡献并比较预算方案。上游示例或接入说明见 pip install --upgrade google-meridian。",
        "en": "Fit marketing mix models and compare channel contributions and budget scenarios. See pip install --upgrade google-meridian in the upstream reference."
      },
      "source_url": "https://github.com/google/meridian/blob/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f/README.md#L46"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/meridian/commit/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f",
        "occurred_at": "2026-12-29T19:45:23Z",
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
        "url": "https://github.com/google/meridian/blob/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/meridian/blob/4fd2a81c9b8c6b8f4e1a9208d8cef53d27b2ce4f/README.md#L46"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/meridian"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "fit-marketing-mix-models-compare-channel-contributions-budget-scenarios",
        "predictive-modeling"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install --upgrade google-meridian"
    }
  },
  "snapshot": {
    "full_name": "google/meridian",
    "repo_node_id": "R_kgDOLMNAFw",
    "stargazers_count": 2318,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/meridian"
  }
}
```

</details>
