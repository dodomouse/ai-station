# open_spiel

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/open_spiel](https://github.com/google-deepmind/open_spiel)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5696 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在可复现的博弈环境中运行多智能体策略，比较各方收益。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/open_spiel/blob/4956843d7375e29a4c986425c66f897d7ac15340/README.md)了解Python接口、C/C++接口。
- **输入与输出**　传感器数据 → 文本

### 环境要求

示例使用 Python + OpenSpiel。

### 使用限制

训练效果取决于环境版本、奖励定义和随机种子。

### 开始使用

1. 参照 [`open_spiel/colabs`](https://github.com/google-deepmind/open_spiel/blob/4956843d7375e29a4c986425c66f897d7ac15340/README.md#L25) 核对所需文件和配置。
2. 先跑一个短回合，分别记录观测、动作和奖励。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/open_spiel) 在 2026-12-30T14:29:23Z 记录了 5696 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-13T14:45:16Z · commit](https://github.com/google-deepmind/open_spiel/commit/4956843d7375e29a4c986425c66f897d7ac15340)。

本次为文档复核，未安装或运行上游项目。

## English

Run multi-agent policies in game environments and compare player rewards.

### Features

- [Upstream reference](https://github.com/google-deepmind/open_spiel/blob/4956843d7375e29a4c986425c66f897d7ac15340/README.md) · Python SDK, C/C++ SDK
- **Inputs and outputs**　observations → text

### Requirements

The example uses Python + OpenSpiel.

### Limitations

Results depend on the environment version, reward definition and seed.

### Getting started

1. Open the upstream instructions at [`open_spiel/colabs`](https://github.com/google-deepmind/open_spiel/blob/4956843d7375e29a4c986425c66f897d7ac15340/README.md#L25) and check the settings for that revision.
2. Run a short episode and record observations, actions and rewards.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/open_spiel) recorded 5696 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-13T14:45:16Z](https://github.com/google-deepmind/open_spiel/commit/4956843d7375e29a4c986425c66f897d7ac15340).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "open-spiel",
    "name": "open_spiel",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/open_spiel",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTgyMzI2ODU=",
    "category": "ai",
    "summary": {
      "zh-CN": "在可复现的博弈环境中运行多智能体策略，比较各方收益。",
      "en": "Run multi-agent policies in game environments and compare player rewards."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在可复现的博弈环境中运行多智能体策略，比较各方收益。上游示例或接入说明见 open_spiel/colabs。",
        "en": "Run multi-agent policies in game environments and compare player rewards. See open_spiel/colabs in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/open_spiel/blob/4956843d7375e29a4c986425c66f897d7ac15340/README.md#L25"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/open_spiel/commit/4956843d7375e29a4c986425c66f897d7ac15340",
        "occurred_at": "2026-11-13T14:45:16Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google-deepmind/open_spiel/blob/4956843d7375e29a4c986425c66f897d7ac15340/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/open_spiel/blob/4956843d7375e29a4c986425c66f897d7ac15340/README.md#L25"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/open_spiel"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "run-multi-agent-policies-game-environments-compare-player-rewards",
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
    "full_name": "google-deepmind/open_spiel",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTgyMzI2ODU=",
    "stargazers_count": 5696,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-deepmind/open_spiel"
  }
}
```

</details>
