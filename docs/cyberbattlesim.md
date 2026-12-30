# CyberBattleSim

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/CyberBattleSim](https://github.com/microsoft/CyberBattleSim)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1808 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

比较抽象网络模拟中防御智能体的回合步数与累计奖励，复核强化学习实验。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/CyberBattleSim/blob/aebf185ab0a7515f983ee696cb7b71d3fdcd107f/README.md)了解数据集、技术资料。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Jupyter + benchmark notebooks。

### 使用限制

基准采用抽象拓扑与概率模型，不能据此推断真实网络的防护效果。

### 开始使用

1. 参照 [`latest_benchmark`](https://github.com/microsoft/CyberBattleSim/blob/aebf185ab0a7515f983ee696cb7b71d3fdcd107f/README.md#L63) 核对所需文件和配置。
2. 打开已有的基准笔记本，比较同一模拟条件下的防御收益曲线。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/CyberBattleSim) 在 2026-12-30T14:30:51Z 记录了 1808 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-13T14:31:04Z · PR](https://github.com/microsoft/CyberBattleSim/pull/203)。

本次为文档复核，未安装或运行上游项目。

## English

Compare episode lengths and cumulative rewards for defensive agents in abstract network simulations.

### Features

- [Upstream reference](https://github.com/microsoft/CyberBattleSim/blob/aebf185ab0a7515f983ee696cb7b71d3fdcd107f/README.md) · dataset, documentation
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Jupyter + benchmark notebooks.

### Limitations

The benchmark uses abstract topologies and probabilities. It cannot establish real network protection.

### Getting started

1. Open the upstream instructions at [`latest_benchmark`](https://github.com/microsoft/CyberBattleSim/blob/aebf185ab0a7515f983ee696cb7b71d3fdcd107f/README.md#L63) and check the settings for that revision.
2. Open a published benchmark notebook and compare defensive reward curves under matching conditions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/CyberBattleSim) recorded 1808 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [PR dated 2026-11-13T14:31:04Z](https://github.com/microsoft/CyberBattleSim/pull/203).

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
    "id": "cyberbattlesim",
    "name": "CyberBattleSim",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/CyberBattleSim",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTM3Njc2MTE=",
    "category": "ai",
    "summary": {
      "zh-CN": "比较抽象网络模拟中防御智能体的回合步数与累计奖励，复核强化学习实验。",
      "en": "Compare episode lengths and cumulative rewards for defensive agents in abstract network simulations."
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
        "zh-CN": "比较抽象网络模拟中防御智能体的回合步数与累计奖励，复核强化学习实验。上游示例或接入说明见 latest_benchmark。",
        "en": "Compare episode lengths and cumulative rewards for defensive agents in abstract network simulations. See latest_benchmark in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/CyberBattleSim/blob/aebf185ab0a7515f983ee696cb7b71d3fdcd107f/README.md#L63"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/microsoft/CyberBattleSim/pull/203",
        "occurred_at": "2026-11-13T14:31:04Z",
        "reviewed_at": "2026-12-30T14:51:41Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 PR 的时间在复核日前三个日历月内。",
          "en": "This PR falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/CyberBattleSim/blob/aebf185ab0a7515f983ee696cb7b71d3fdcd107f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/CyberBattleSim/blob/aebf185ab0a7515f983ee696cb7b71d3fdcd107f/README.md#L63"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/CyberBattleSim"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "dataset-corpus",
        "documentation-book"
      ],
      "capabilities": [
        "compare-episode-lengths-cumulative-rewards-defensive-agents-abstract-networ",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/CyberBattleSim",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTM3Njc2MTE=",
    "stargazers_count": 1808,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/CyberBattleSim"
  }
}
```

</details>
