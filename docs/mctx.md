# mctx

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/mctx](https://github.com/google-deepmind/mctx)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2701 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在 JAX 中批量执行蒙特卡洛树搜索，根据策略与价值估计选择动作。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/mctx/blob/6c8e6b744fd87d4b1f478cee37284da5ff17c698/README.md)了解Python接口。
- **输入与输出**　向量 → 文本

### 环境要求

示例使用 Python + JAX。

### 使用限制

训练效果取决于环境版本、奖励定义和随机种子。

### 开始使用

1. 参照 [`muzero_policy`](https://github.com/google-deepmind/mctx/blob/6c8e6b744fd87d4b1f478cee37284da5ff17c698/README.md#L80) 核对所需文件和配置。
2. 先跑一个短回合，分别记录观测、动作和奖励。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/mctx) 在 2026-12-30T14:30:46Z 记录了 2701 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T00:59:16Z · commit](https://github.com/google-deepmind/mctx/commit/6c8e6b744fd87d4b1f478cee37284da5ff17c698)。

本次为文档复核，未安装或运行上游项目。

## English

Batch Monte Carlo tree searches in JAX and select actions from policy and value estimates.

### Features

- [Upstream reference](https://github.com/google-deepmind/mctx/blob/6c8e6b744fd87d4b1f478cee37284da5ff17c698/README.md) · Python SDK
- **Inputs and outputs**　vectors → text

### Requirements

The example uses Python + JAX.

### Limitations

Results depend on the environment version, reward definition and seed.

### Getting started

1. Open the upstream instructions at [`muzero_policy`](https://github.com/google-deepmind/mctx/blob/6c8e6b744fd87d4b1f478cee37284da5ff17c698/README.md#L80) and check the settings for that revision.
2. Run a short episode and record observations, actions and rewards.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/mctx) recorded 2701 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T00:59:16Z](https://github.com/google-deepmind/mctx/commit/6c8e6b744fd87d4b1f478cee37284da5ff17c698).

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
    "id": "mctx",
    "name": "mctx",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/mctx",
    "repo_node_id": "R_kgDOG7c0JA",
    "category": "ai",
    "summary": {
      "zh-CN": "在 JAX 中批量执行蒙特卡洛树搜索，根据策略与价值估计选择动作。",
      "en": "Batch Monte Carlo tree searches in JAX and select actions from policy and value estimates."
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
        "zh-CN": "在 JAX 中批量执行蒙特卡洛树搜索，根据策略与价值估计选择动作。上游示例或接入说明见 muzero_policy。",
        "en": "Batch Monte Carlo tree searches in JAX and select actions from policy and value estimates. See muzero_policy in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/mctx/blob/6c8e6b744fd87d4b1f478cee37284da5ff17c698/README.md#L80"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/mctx/commit/6c8e6b744fd87d4b1f478cee37284da5ff17c698",
        "occurred_at": "2026-12-22T00:59:16Z",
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
        "url": "https://github.com/google-deepmind/mctx/blob/6c8e6b744fd87d4b1f478cee37284da5ff17c698/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/mctx/blob/6c8e6b744fd87d4b1f478cee37284da5ff17c698/README.md#L80"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/mctx"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "batch-monte-carlo-tree-searches-jax-select-actions-policy-value-estimates",
        "reinforcement-learning"
      ],
      "inputs": [
        "vector-embedding"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/mctx",
    "repo_node_id": "R_kgDOG7c0JA",
    "stargazers_count": 2701,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/mctx"
  }
}
```

</details>
