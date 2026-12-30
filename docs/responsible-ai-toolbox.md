# responsible-ai-toolbox

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/responsible-ai-toolbox](https://github.com/microsoft/responsible-ai-toolbox)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1874 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

在交互面板中比较模型误差，查看特征解释与群体差异。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/responsible-ai-toolbox/blob/2e9150f8a69966dd6aba07f6439666f212b08c78/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + Jupyter + raiwidgets。

### 使用限制

指标取决于数据集、采样方法和评分规则，跨配置比较前需对齐这些条件。

### 开始使用

1. 参照 [`pip install raiwidgets`](https://github.com/microsoft/responsible-ai-toolbox/blob/2e9150f8a69966dd6aba07f6439666f212b08c78/README.md#L79) 核对所需文件和配置。
2. 用一个已知结果的样例校验评测流程，保留逐项结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/responsible-ai-toolbox) 在 2026-12-30T14:30:51Z 记录了 1874 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-10T19:22:47Z · commit](https://github.com/microsoft/responsible-ai-toolbox/commit/2e9150f8a69966dd6aba07f6439666f212b08c78)。

本次为文档复核，未安装或运行上游项目。

## English

Compare model errors and inspect feature explanations and group disparities.

### Features

- [Upstream reference](https://github.com/microsoft/responsible-ai-toolbox/blob/2e9150f8a69966dd6aba07f6439666f212b08c78/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + Jupyter + raiwidgets.

### Limitations

Scores depend on the dataset, sampling and scoring rules. Align those conditions before comparing runs.

### Getting started

1. Open the upstream instructions at [`pip install raiwidgets`](https://github.com/microsoft/responsible-ai-toolbox/blob/2e9150f8a69966dd6aba07f6439666f212b08c78/README.md#L79) and check the settings for that revision.
2. Check the evaluation against a known case and retain per-case results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/responsible-ai-toolbox) recorded 1874 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-10T19:22:47Z](https://github.com/microsoft/responsible-ai-toolbox/commit/2e9150f8a69966dd6aba07f6439666f212b08c78).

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
    "id": "responsible-ai-toolbox",
    "name": "responsible-ai-toolbox",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/responsible-ai-toolbox",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzc2NDU0MjU=",
    "category": "ai",
    "summary": {
      "zh-CN": "在交互面板中比较模型误差，查看特征解释与群体差异。",
      "en": "Compare model errors and inspect feature explanations and group disparities."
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
        "zh-CN": "在交互面板中比较模型误差，查看特征解释与群体差异。上游示例或接入说明见 pip install raiwidgets。",
        "en": "Compare model errors and inspect feature explanations and group disparities. See pip install raiwidgets in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/responsible-ai-toolbox/blob/2e9150f8a69966dd6aba07f6439666f212b08c78/README.md#L79"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/responsible-ai-toolbox/commit/2e9150f8a69966dd6aba07f6439666f212b08c78",
        "occurred_at": "2026-12-10T19:22:47Z",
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
        "url": "https://github.com/microsoft/responsible-ai-toolbox/blob/2e9150f8a69966dd6aba07f6439666f212b08c78/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/responsible-ai-toolbox/blob/2e9150f8a69966dd6aba07f6439666f212b08c78/README.md#L79"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/responsible-ai-toolbox"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "compare-model-errors-inspect-feature-explanations-group-disparities",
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
      "callable_entrypoint": "pip install raiwidgets"
    }
  },
  "snapshot": {
    "full_name": "microsoft/responsible-ai-toolbox",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzc2NDU0MjU=",
    "stargazers_count": 1874,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/responsible-ai-toolbox"
  }
}
```

</details>
