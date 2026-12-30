# bsuite

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/bsuite](https://github.com/google-deepmind/bsuite)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1570 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

用标准化小型任务评测强化学习算法，观察学习速度与策略变化。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/bsuite/blob/028dede719da6a4872acf87ed13df5ade7dfd98f/README.md)了解Python接口。
- **输入与输出**　传感器数据 → 文本

### 环境要求

示例使用 Python + bsuite。

### 使用限制

训练效果取决于环境版本、奖励定义和随机种子。

### 开始使用

1. 参照 [`bsuite.load_from_id('catch/0')`](https://github.com/google-deepmind/bsuite/blob/028dede719da6a4872acf87ed13df5ade7dfd98f/README.md#L102) 核对所需文件和配置。
2. 先跑一个短回合，分别记录观测、动作和奖励。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/bsuite) 在 2026-12-30T14:30:46Z 记录了 1570 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T19:38:37Z · commit](https://github.com/google-deepmind/bsuite/commit/028dede719da6a4872acf87ed13df5ade7dfd98f)。

本次为文档复核，未安装或运行上游项目。

## English

Benchmark reinforcement learning algorithms on small tasks and track learning behavior.

### Features

- [Upstream reference](https://github.com/google-deepmind/bsuite/blob/028dede719da6a4872acf87ed13df5ade7dfd98f/README.md) · Python SDK
- **Inputs and outputs**　observations → text

### Requirements

The example uses Python + bsuite.

### Limitations

Results depend on the environment version, reward definition and seed.

### Getting started

1. Open the upstream instructions at [`bsuite.load_from_id('catch/0')`](https://github.com/google-deepmind/bsuite/blob/028dede719da6a4872acf87ed13df5ade7dfd98f/README.md#L102) and check the settings for that revision.
2. Run a short episode and record observations, actions and rewards.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/bsuite) recorded 1570 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T19:38:37Z](https://github.com/google-deepmind/bsuite/commit/028dede719da6a4872acf87ed13df5ade7dfd98f).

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
    "id": "bsuite",
    "name": "bsuite",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/bsuite",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDAyNTkxNjY=",
    "category": "ai",
    "summary": {
      "zh-CN": "用标准化小型任务评测强化学习算法，观察学习速度与策略变化。",
      "en": "Benchmark reinforcement learning algorithms on small tasks and track learning behavior."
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
        "zh-CN": "用标准化小型任务评测强化学习算法，观察学习速度与策略变化。上游示例或接入说明见 bsuite.load_from_id('catch/0')。",
        "en": "Benchmark reinforcement learning algorithms on small tasks and track learning behavior. See bsuite.load_from_id('catch/0') in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/bsuite/blob/028dede719da6a4872acf87ed13df5ade7dfd98f/README.md#L102"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/bsuite/commit/028dede719da6a4872acf87ed13df5ade7dfd98f",
        "occurred_at": "2026-12-21T19:38:37Z",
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
        "url": "https://github.com/google-deepmind/bsuite/blob/028dede719da6a4872acf87ed13df5ade7dfd98f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/bsuite/blob/028dede719da6a4872acf87ed13df5ade7dfd98f/README.md#L102"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/bsuite"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "benchmark-reinforcement-learning-algorithms-small-tasks-track-learning-beha",
        "reinforcement-learning"
      ],
      "inputs": [
        "sensor-telemetry"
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
    "full_name": "google-deepmind/bsuite",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDAyNTkxNjY=",
    "stargazers_count": 1570,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/bsuite"
  }
}
```

</details>
