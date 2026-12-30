# jaxopt

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/jaxopt](https://github.com/google/jaxopt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1076 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在 JAX 中批量求解优化问题，对求解过程进行微分。

### 主要功能

- 可从[上游文档](https://github.com/google/jaxopt/blob/1fbc5e14d8ddff9187672d889aab32560cc8acd7/README.md)了解Python接口。
- **输入与输出**　向量 → 向量

### 环境要求

示例使用 Python + JAX。

### 使用限制

上游声明已停止维护，复现实验时需固定兼容版本。

### 开始使用

1. 参照 [`pip install jaxopt`](https://github.com/google/jaxopt/blob/1fbc5e14d8ddff9187672d889aab32560cc8acd7/README.md#L33) 核对所需文件和配置。
2. 从一个样例批次开始，检查结果的形状、单位和取值范围。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/jaxopt) 在 2026-12-30T14:30:46Z 记录了 1076 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-04T21:39:30Z · commit](https://github.com/google/jaxopt/commit/1fbc5e14d8ddff9187672d889aab32560cc8acd7)。

本次为文档复核，未安装或运行上游项目。

## English

Batch optimization problems in JAX and differentiate through solvers.

### Features

- [Upstream reference](https://github.com/google/jaxopt/blob/1fbc5e14d8ddff9187672d889aab32560cc8acd7/README.md) · Python SDK
- **Inputs and outputs**　vectors → vectors

### Requirements

The example uses Python + JAX.

### Limitations

Upstream has stopped maintenance. Pin compatible versions for reproduction.

### Getting started

1. Open the upstream instructions at [`pip install jaxopt`](https://github.com/google/jaxopt/blob/1fbc5e14d8ddff9187672d889aab32560cc8acd7/README.md#L33) and check the settings for that revision.
2. Inspect the shape, units and range of results from a sample batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/jaxopt) recorded 1076 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-04T21:39:30Z](https://github.com/google/jaxopt/commit/1fbc5e14d8ddff9187672d889aab32560cc8acd7).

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
    "id": "jaxopt",
    "name": "jaxopt",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/jaxopt",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODUzMjYzMjU=",
    "category": "ai",
    "summary": {
      "zh-CN": "在 JAX 中批量求解优化问题，对求解过程进行微分。",
      "en": "Batch optimization problems in JAX and differentiate through solvers."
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
        "zh-CN": "在 JAX 中批量求解优化问题，对求解过程进行微分。上游示例或接入说明见 pip install jaxopt。",
        "en": "Batch optimization problems in JAX and differentiate through solvers. See pip install jaxopt in the upstream reference."
      },
      "source_url": "https://github.com/google/jaxopt/blob/1fbc5e14d8ddff9187672d889aab32560cc8acd7/README.md#L33"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/jaxopt/commit/1fbc5e14d8ddff9187672d889aab32560cc8acd7",
        "occurred_at": "2026-12-04T21:39:30Z",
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
        "url": "https://github.com/google/jaxopt/blob/1fbc5e14d8ddff9187672d889aab32560cc8acd7/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/jaxopt/blob/1fbc5e14d8ddff9187672d889aab32560cc8acd7/README.md#L33"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/jaxopt"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "batch-optimization-problems-jax-differentiate-through-solvers",
        "predictive-modeling"
      ],
      "inputs": [
        "vector-embedding"
      ],
      "outputs": [
        "vector-embedding"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install jaxopt"
    }
  },
  "snapshot": {
    "full_name": "google/jaxopt",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODUzMjYzMjU=",
    "stargazers_count": 1076,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/jaxopt"
  }
}
```

</details>
