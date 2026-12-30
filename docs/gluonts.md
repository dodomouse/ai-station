# gluonts

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/gluonts](https://github.com/awslabs/gluonts)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5279 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

训练 DeepAR 等时序模型，输出未来观测值的概率分布。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/gluonts/blob/28fc169753f3f61c6a6d2e7d4cc45181362128e8/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + PyTorch + GluonTS。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`uv pip install "gluonts[torch]"`](https://github.com/awslabs/gluonts/blob/28fc169753f3f61c6a6d2e7d4cc45181362128e8/README.md#L24) 核对所需文件和配置。
2. 从一个样例批次开始，检查结果的形状、单位和取值范围。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/gluonts) 在 2026-12-30T14:29:18Z 记录了 5279 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T14:52:23Z · commit](https://github.com/awslabs/gluonts/commit/28fc169753f3f61c6a6d2e7d4cc45181362128e8)。

本次为文档复核，未安装或运行上游项目。

## English

Train time-series models such as DeepAR and predict distributions over future values.

### Features

- [Upstream reference](https://github.com/awslabs/gluonts/blob/28fc169753f3f61c6a6d2e7d4cc45181362128e8/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + PyTorch + GluonTS.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`uv pip install "gluonts[torch]"`](https://github.com/awslabs/gluonts/blob/28fc169753f3f61c6a6d2e7d4cc45181362128e8/README.md#L24) and check the settings for that revision.
2. Inspect the shape, units and range of results from a sample batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/gluonts) recorded 5279 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T14:52:23Z](https://github.com/awslabs/gluonts/commit/28fc169753f3f61c6a6d2e7d4cc45181362128e8).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gluonts",
    "name": "gluonts",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/gluonts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODY4NzIxMTk=",
    "category": "ai",
    "summary": {
      "zh-CN": "训练 DeepAR 等时序模型，输出未来观测值的概率分布。",
      "en": "Train time-series models such as DeepAR and predict distributions over future values."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "训练 DeepAR 等时序模型，输出未来观测值的概率分布。上游示例或接入说明见 uv pip install \"gluonts[torch]\"。",
        "en": "Train time-series models such as DeepAR and predict distributions over future values. See uv pip install \"gluonts[torch]\" in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/gluonts/blob/28fc169753f3f61c6a6d2e7d4cc45181362128e8/README.md#L24"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/gluonts/commit/28fc169753f3f61c6a6d2e7d4cc45181362128e8",
        "occurred_at": "2026-12-18T14:52:23Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/awslabs/gluonts/blob/28fc169753f3f61c6a6d2e7d4cc45181362128e8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/gluonts/blob/28fc169753f3f61c6a6d2e7d4cc45181362128e8/README.md#L24"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/gluonts"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "train-time-series-models-such-deepar-predict-distributions-over-future-valu",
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
      "callable_entrypoint": "uv pip install \"gluonts[torch]\""
    }
  },
  "snapshot": {
    "full_name": "awslabs/gluonts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODY4NzIxMTk=",
    "stargazers_count": 5279,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/gluonts"
  }
}
```

</details>
