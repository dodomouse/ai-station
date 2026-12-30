# hummingbird

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/hummingbird](https://github.com/microsoft/hummingbird)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3557 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

把传统机器学习模型转换为张量计算图，复用 PyTorch 推理后端。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/hummingbird/blob/eab43888deb4926493779dbd7bb4efbca991f263/README.md)了解Python接口。
- **输入与输出**　模型权重 → 模型权重

### 环境要求

示例使用 Python + PyTorch + hummingbird-ml。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`convert(skl_model, 'pytorch')`](https://github.com/microsoft/hummingbird/blob/eab43888deb4926493779dbd7bb4efbca991f263/README.md#L105) 核对所需文件和配置。
2. 转换一个已训练的估计器，再对同一批数据比较原始预测和张量后端结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/hummingbird) 在 2026-12-30T14:30:51Z 记录了 3557 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-04T01:35:16Z · commit](https://github.com/microsoft/hummingbird/commit/eab43888deb4926493779dbd7bb4efbca991f263)。

本次为文档复核，未安装或运行上游项目。

## English

Convert classical estimators to tensor graphs and run inference through PyTorch.

### Features

- [Upstream reference](https://github.com/microsoft/hummingbird/blob/eab43888deb4926493779dbd7bb4efbca991f263/README.md) · Python SDK
- **Inputs and outputs**　weights → weights

### Requirements

The example uses Python + PyTorch + hummingbird-ml.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`convert(skl_model, 'pytorch')`](https://github.com/microsoft/hummingbird/blob/eab43888deb4926493779dbd7bb4efbca991f263/README.md#L105) and check the settings for that revision.
2. Convert a fitted estimator and compare its predictions with the tensor backend on the same batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/hummingbird) recorded 3557 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-04T01:35:16Z](https://github.com/microsoft/hummingbird/commit/eab43888deb4926493779dbd7bb4efbca991f263).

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
    "id": "hummingbird",
    "name": "hummingbird",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/hummingbird",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDY5MjQ3NDQ=",
    "category": "ai",
    "summary": {
      "zh-CN": "把传统机器学习模型转换为张量计算图，复用 PyTorch 推理后端。",
      "en": "Convert classical estimators to tensor graphs and run inference through PyTorch."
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
        "zh-CN": "把传统机器学习模型转换为张量计算图，复用 PyTorch 推理后端。上游示例或接入说明见 convert(skl_model, 'pytorch')。",
        "en": "Convert classical estimators to tensor graphs and run inference through PyTorch. See convert(skl_model, 'pytorch') in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/hummingbird/blob/eab43888deb4926493779dbd7bb4efbca991f263/README.md#L105"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/hummingbird/commit/eab43888deb4926493779dbd7bb4efbca991f263",
        "occurred_at": "2026-12-04T01:35:16Z",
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
        "url": "https://github.com/microsoft/hummingbird/blob/eab43888deb4926493779dbd7bb4efbca991f263/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/hummingbird/blob/eab43888deb4926493779dbd7bb4efbca991f263/README.md#L105"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/hummingbird"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "convert-classical-estimators-tensor-graphs-run-inference-through-pytorch",
        "predictive-modeling"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/hummingbird",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDY5MjQ3NDQ=",
    "stargazers_count": 3557,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/hummingbird"
  }
}
```

</details>
