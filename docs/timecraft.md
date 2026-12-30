# TimeCraft

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/TimeCraft](https://github.com/microsoft/TimeCraft)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1101 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

准备跨领域时序数据，用扩散模型生成合成序列。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/TimeCraft/blob/9a81eeef4f8487353a4aedb0b80b8a534e765720/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + Conda。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`python TimeDP/utils/prepare_datasets.py`](https://github.com/microsoft/TimeCraft/blob/9a81eeef4f8487353a4aedb0b80b8a534e765720/README.md#L137) 核对所需文件和配置。
2. 用样本脚本准备序列，比较生成序列和原数据的分布与周期。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/TimeCraft) 在 2026-12-30T14:30:54Z 记录了 1101 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-28T06:29:54Z · commit](https://github.com/microsoft/TimeCraft/commit/9a81eeef4f8487353a4aedb0b80b8a534e765720)。

本次为文档复核，未安装或运行上游项目。

## English

Prepare cross-domain time series and synthesize sequences with diffusion models.

### Features

- [Upstream reference](https://github.com/microsoft/TimeCraft/blob/9a81eeef4f8487353a4aedb0b80b8a534e765720/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + Conda.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`python TimeDP/utils/prepare_datasets.py`](https://github.com/microsoft/TimeCraft/blob/9a81eeef4f8487353a4aedb0b80b8a534e765720/README.md#L137) and check the settings for that revision.
2. Prepare sample sequences and compare distributions and periodic patterns with the originals.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/TimeCraft) recorded 1101 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-28T06:29:54Z](https://github.com/microsoft/TimeCraft/commit/9a81eeef4f8487353a4aedb0b80b8a534e765720).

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
    "id": "timecraft",
    "name": "TimeCraft",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/TimeCraft",
    "repo_node_id": "R_kgDONmcuUg",
    "category": "ai",
    "summary": {
      "zh-CN": "准备跨领域时序数据，用扩散模型生成合成序列。",
      "en": "Prepare cross-domain time series and synthesize sequences with diffusion models."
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
        "zh-CN": "准备跨领域时序数据，用扩散模型生成合成序列。上游示例或接入说明见 python TimeDP/utils/prepare_datasets.py。",
        "en": "Prepare cross-domain time series and synthesize sequences with diffusion models. See python TimeDP/utils/prepare_datasets.py in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/TimeCraft/blob/9a81eeef4f8487353a4aedb0b80b8a534e765720/README.md#L137"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/TimeCraft/commit/9a81eeef4f8487353a4aedb0b80b8a534e765720",
        "occurred_at": "2026-10-28T06:29:54Z",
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
        "url": "https://github.com/microsoft/TimeCraft/blob/9a81eeef4f8487353a4aedb0b80b8a534e765720/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/TimeCraft/blob/9a81eeef4f8487353a4aedb0b80b8a534e765720/README.md#L137"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/TimeCraft"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "prepare-cross-domain-time-series-synthesize-sequences-diffusion-models",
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
      "callable_entrypoint": "python TimeDP/utils/prepare_datasets.py"
    }
  },
  "snapshot": {
    "full_name": "microsoft/TimeCraft",
    "repo_node_id": "R_kgDONmcuUg",
    "stargazers_count": 1101,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/TimeCraft"
  }
}
```

</details>
