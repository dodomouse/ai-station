# PowerApps-Samples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/PowerApps-Samples](https://github.com/microsoft/PowerApps-Samples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 2017 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

用购物意图数据学习 AI Builder 预测流程，根据访问行为预测是否购买。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/PowerApps-Samples/blob/81d1364ff6ac4d4f94ba2719d308efc31995059e/ai-builder/README.md)了解数据集、技术资料。
- **输入与输出**　表格数据 → 文本

### 环境要求

示例使用 Power Apps + AI Builder。

### 使用限制

示例说明要求在导入时提供原始 CSV 地址，运行模型需能访问 AI Builder。

### 开始使用

1. 参照 [`aib_onlineshopperintention.csv`](https://github.com/microsoft/PowerApps-Samples/blob/81d1364ff6ac4d4f94ba2719d308efc31995059e/ai-builder/README.md#L17) 核对所需文件和配置。
2. 按样例导入购物记录，将是否购买作为预测目标，对照留出样本检查结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/PowerApps-Samples) 在 2026-12-30T14:30:51Z 记录了 2017 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-29T17:49:54Z · commit](https://github.com/microsoft/PowerApps-Samples/commit/81d1364ff6ac4d4f94ba2719d308efc31995059e)。

本次为文档复核，未安装或运行上游项目。

## English

Use shopper intent data in AI Builder and predict purchases from visit behavior.

### Features

- [Upstream reference](https://github.com/microsoft/PowerApps-Samples/blob/81d1364ff6ac4d4f94ba2719d308efc31995059e/ai-builder/README.md) · dataset, documentation
- **Inputs and outputs**　tables → text

### Requirements

The example uses Power Apps + AI Builder.

### Limitations

Supply the raw CSV URL during import and use an account with access to AI Builder.

### Getting started

1. Open the upstream instructions at [`aib_onlineshopperintention.csv`](https://github.com/microsoft/PowerApps-Samples/blob/81d1364ff6ac4d4f94ba2719d308efc31995059e/ai-builder/README.md#L17) and check the settings for that revision.
2. Import shopping sessions and check purchase predictions on held-out records.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/PowerApps-Samples) recorded 2017 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-29T17:49:54Z](https://github.com/microsoft/PowerApps-Samples/commit/81d1364ff6ac4d4f94ba2719d308efc31995059e).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:51:41Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "powerapps-samples",
    "name": "PowerApps-Samples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/PowerApps-Samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjY4OTgzMjk=",
    "category": "knowledge",
    "summary": {
      "zh-CN": "用购物意图数据学习 AI Builder 预测流程，根据访问行为预测是否购买。",
      "en": "Use shopper intent data in AI Builder and predict purchases from visit behavior."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:51:41Z",
        "en": "2026-12-30T14:51:41Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用购物意图数据学习 AI Builder 预测流程，根据访问行为预测是否购买。上游示例或接入说明见 aib_onlineshopperintention.csv。",
        "en": "Use shopper intent data in AI Builder and predict purchases from visit behavior. See aib_onlineshopperintention.csv in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/PowerApps-Samples/blob/81d1364ff6ac4d4f94ba2719d308efc31995059e/ai-builder/README.md#L17"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/PowerApps-Samples/commit/81d1364ff6ac4d4f94ba2719d308efc31995059e",
        "occurred_at": "2026-10-29T17:49:54Z",
        "reviewed_at": "2026-12-30T14:51:41Z",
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
        "url": "https://github.com/microsoft/PowerApps-Samples/blob/81d1364ff6ac4d4f94ba2719d308efc31995059e/ai-builder/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/PowerApps-Samples/blob/81d1364ff6ac4d4f94ba2719d308efc31995059e/ai-builder/README.md#L17"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/PowerApps-Samples"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "dataset-corpus",
        "documentation-book"
      ],
      "capabilities": [
        "use-shopper-intent-data-ai-builder-predict-purchases-visit-behavior",
        "guided-programming-exercises"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/PowerApps-Samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjY4OTgzMjk=",
    "stargazers_count": 2017,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/PowerApps-Samples"
  }
}
```

</details>
