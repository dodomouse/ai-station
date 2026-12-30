# alphagenome

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/alphagenome](https://github.com/google-deepmind/alphagenome)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2286 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

通过模型接口读取基因组区间的功能预测，比较不同信号轨迹。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/alphagenome/blob/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7/README.md)了解Python接口、HTTP接口。
- **输入与输出**　文本 → 表格数据

### 环境要求

示例使用 Python + AlphaGenome API key。

### 使用限制

需要 API 密钥，研究预测须独立验证。

### 开始使用

1. 参照 [`pip install alphagenome`](https://github.com/google-deepmind/alphagenome/blob/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7/README.md#L67) 核对所需文件和配置。
2. 从一个样例批次开始，检查结果的形状、单位和取值范围。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/alphagenome) 在 2026-12-30T14:30:46Z 记录了 2286 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-04T11:40:51Z · commit](https://github.com/google-deepmind/alphagenome/commit/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7)。

本次为文档复核，未安装或运行上游项目。

## English

Retrieve functional predictions for genomic intervals and compare signal tracks.

### Features

- [Upstream reference](https://github.com/google-deepmind/alphagenome/blob/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7/README.md) · Python SDK, HTTP API
- **Inputs and outputs**　text → tables

### Requirements

The example uses Python + AlphaGenome API key.

### Limitations

An API key is required. Research predictions require independent validation.

### Getting started

1. Open the upstream instructions at [`pip install alphagenome`](https://github.com/google-deepmind/alphagenome/blob/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7/README.md#L67) and check the settings for that revision.
2. Inspect the shape, units and range of results from a sample batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/alphagenome) recorded 2286 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-04T11:40:51Z](https://github.com/google-deepmind/alphagenome/commit/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7).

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
    "id": "alphagenome",
    "name": "alphagenome",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/alphagenome",
    "repo_node_id": "R_kgDONBCqRw",
    "category": "ai",
    "summary": {
      "zh-CN": "通过模型接口读取基因组区间的功能预测，比较不同信号轨迹。",
      "en": "Retrieve functional predictions for genomic intervals and compare signal tracks."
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
        "zh-CN": "通过模型接口读取基因组区间的功能预测，比较不同信号轨迹。上游示例或接入说明见 pip install alphagenome。",
        "en": "Retrieve functional predictions for genomic intervals and compare signal tracks. See pip install alphagenome in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/alphagenome/blob/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7/README.md#L67"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/alphagenome/commit/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7",
        "occurred_at": "2026-12-04T11:40:51Z",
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
        "url": "https://github.com/google-deepmind/alphagenome/blob/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/alphagenome/blob/7ab2cb17cf3af6b1db7fe690ca233bb5461808a7/README.md#L67"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/alphagenome"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk",
        "http-api"
      ],
      "capabilities": [
        "retrieve-functional-predictions-genomic-intervals-compare-signal-tracks",
        "predictive-modeling"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ],
      "callable_entrypoint": "pip install alphagenome"
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/alphagenome",
    "repo_node_id": "R_kgDONBCqRw",
    "stargazers_count": 2286,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/alphagenome"
  }
}
```

</details>
