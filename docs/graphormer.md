# Graphormer

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/Graphormer](https://github.com/microsoft/Graphormer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2493 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

对分子图进行 Transformer 建模，训练材料性质预测模型。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/Graphormer/blob/c55f56923c2d7cd654161a6c84b28a2db65b5f3d/README.md)了解Python接口。
- **输入与输出**　表格数据 → 模型权重

### 环境要求

示例使用 Docker + Python。

### 使用限制

该示例构建旧版环境，部分进阶预训练模型只在 Azure Quantum Elements 提供。

### 开始使用

1. 参照 [`docker build --tag graphormer:legacy .`](https://github.com/microsoft/Graphormer/blob/c55f56923c2d7cd654161a6c84b28a2db65b5f3d/README.md#L60) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/Graphormer) 在 2026-12-30T14:30:51Z 记录了 2493 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-04T23:16:14Z · commit](https://github.com/microsoft/Graphormer/commit/c55f56923c2d7cd654161a6c84b28a2db65b5f3d)。

本次为文档复核，未安装或运行上游项目。

## English

Encode molecular graphs with transformers and train property predictors.

### Features

- [Upstream reference](https://github.com/microsoft/Graphormer/blob/c55f56923c2d7cd654161a6c84b28a2db65b5f3d/README.md) · Python SDK
- **Inputs and outputs**　tables → weights

### Requirements

The example uses Docker + Python.

### Limitations

The example builds a legacy environment. Some advanced checkpoints require Azure Quantum Elements.

### Getting started

1. Open the upstream instructions at [`docker build --tag graphormer:legacy .`](https://github.com/microsoft/Graphormer/blob/c55f56923c2d7cd654161a6c84b28a2db65b5f3d/README.md#L60) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/Graphormer) recorded 2493 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-04T23:16:14Z](https://github.com/microsoft/Graphormer/commit/c55f56923c2d7cd654161a6c84b28a2db65b5f3d).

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
    "id": "graphormer",
    "name": "Graphormer",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/Graphormer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzEyNTc0MTQ=",
    "category": "ai",
    "summary": {
      "zh-CN": "对分子图进行 Transformer 建模，训练材料性质预测模型。",
      "en": "Encode molecular graphs with transformers and train property predictors."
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
        "zh-CN": "对分子图进行 Transformer 建模，训练材料性质预测模型。上游示例或接入说明见 docker build --tag graphormer:legacy .。",
        "en": "Encode molecular graphs with transformers and train property predictors. See docker build --tag graphormer:legacy . in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/Graphormer/blob/c55f56923c2d7cd654161a6c84b28a2db65b5f3d/README.md#L60"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/Graphormer/commit/c55f56923c2d7cd654161a6c84b28a2db65b5f3d",
        "occurred_at": "2026-11-04T23:16:14Z",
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
        "url": "https://github.com/microsoft/Graphormer/blob/c55f56923c2d7cd654161a6c84b28a2db65b5f3d/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/Graphormer/blob/c55f56923c2d7cd654161a6c84b28a2db65b5f3d/README.md#L60"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/Graphormer"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "encode-molecular-graphs-transformers-train-property-predictors",
        "model-training"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "docker"
      ],
      "constraints": [],
      "callable_entrypoint": "docker build --tag graphormer:legacy ."
    }
  },
  "snapshot": {
    "full_name": "microsoft/Graphormer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzEyNTc0MTQ=",
    "stargazers_count": 2493,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/Graphormer"
  }
}
```

</details>
