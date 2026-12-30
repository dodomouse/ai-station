# vizier

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/vizier](https://github.com/google/vizier)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1685 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

声明黑盒优化目标，按试验结果推荐下一组超参数。

### 主要功能

- 可从[上游文档](https://github.com/google/vizier/blob/687a5a8467d75850e85796dc3d40f7012018190f/README.md)了解Python接口。
- **输入与输出**　JSON/YAML → 表格数据

### 环境要求

示例使用 Python + Vizier。

### 使用限制

优化需要外部目标函数返回可比较的指标，先限制试验次数。

### 开始使用

1. 参照 [`from vizier.service import clients`](https://github.com/google/vizier/blob/687a5a8467d75850e85796dc3d40f7012018190f/README.md#L31) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/vizier) 在 2026-12-30T14:30:46Z 记录了 1685 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T20:16:11Z · commit](https://github.com/google/vizier/commit/687a5a8467d75850e85796dc3d40f7012018190f)。

本次为文档复核，未安装或运行上游项目。

## English

Define black-box objectives and suggest hyperparameters from trial results.

### Features

- [Upstream reference](https://github.com/google/vizier/blob/687a5a8467d75850e85796dc3d40f7012018190f/README.md) · Python SDK
- **Inputs and outputs**　JSON/YAML → tables

### Requirements

The example uses Python + Vizier.

### Limitations

Provide comparable measurements from an objective function and bound trial count.

### Getting started

1. Open the upstream instructions at [`from vizier.service import clients`](https://github.com/google/vizier/blob/687a5a8467d75850e85796dc3d40f7012018190f/README.md#L31) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/vizier) recorded 1685 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T20:16:11Z](https://github.com/google/vizier/commit/687a5a8467d75850e85796dc3d40f7012018190f).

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
    "id": "vizier",
    "name": "vizier",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/vizier",
    "repo_node_id": "R_kgDOG22tAA",
    "category": "ai",
    "summary": {
      "zh-CN": "声明黑盒优化目标，按试验结果推荐下一组超参数。",
      "en": "Define black-box objectives and suggest hyperparameters from trial results."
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
        "zh-CN": "声明黑盒优化目标，按试验结果推荐下一组超参数。上游示例或接入说明见 from vizier.service import clients。",
        "en": "Define black-box objectives and suggest hyperparameters from trial results. See from vizier.service import clients in the upstream reference."
      },
      "source_url": "https://github.com/google/vizier/blob/687a5a8467d75850e85796dc3d40f7012018190f/README.md#L31"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/vizier/commit/687a5a8467d75850e85796dc3d40f7012018190f",
        "occurred_at": "2026-12-29T20:16:11Z",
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
        "url": "https://github.com/google/vizier/blob/687a5a8467d75850e85796dc3d40f7012018190f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/vizier/blob/687a5a8467d75850e85796dc3d40f7012018190f/README.md#L31"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/vizier"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "define-black-box-objectives-suggest-hyperparameters-trial-results",
        "model-training"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "from vizier.service import clients"
    }
  },
  "snapshot": {
    "full_name": "google/vizier",
    "repo_node_id": "R_kgDOG22tAA",
    "stargazers_count": 1685,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/vizier"
  }
}
```

</details>
