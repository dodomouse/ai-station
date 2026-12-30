# android_env

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/android_env](https://github.com/google-deepmind/android_env)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1273 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

向学习智能体提供 Android 屏幕观测，执行触控动作并读取反馈。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/android_env/blob/f27c21c0d9c4942d3745726e96af925785aab17d/README.md)了解Python接口。
- **输入与输出**　桌面画面 → 传感器数据

### 环境要求

示例使用 Python + Android。

### 使用限制

环境版本、随机种子和仿真步长会影响轨迹，仿真结果不能直接证明实机表现。

### 开始使用

1. 参照 [`python3 -m pip install android-env`](https://github.com/google-deepmind/android_env/blob/f27c21c0d9c4942d3745726e96af925785aab17d/README.md#L85) 核对所需文件和配置。
2. 固定初始条件，记录一次短回合的状态变化。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/android_env) 在 2026-12-30T14:30:46Z 记录了 1273 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-26T04:55:53Z · commit](https://github.com/google-deepmind/android_env/commit/f27c21c0d9c4942d3745726e96af925785aab17d)。

本次为文档复核，未安装或运行上游项目。

## English

Expose Android screens to learning agents and collect feedback from touch actions.

### Features

- [Upstream reference](https://github.com/google-deepmind/android_env/blob/f27c21c0d9c4942d3745726e96af925785aab17d/README.md) · Python SDK
- **Inputs and outputs**　screenshots → observations

### Requirements

The example uses Python + Android.

### Limitations

Environment version, seed and step size affect trajectories. Simulated results do not establish real-world performance.

### Getting started

1. Open the upstream instructions at [`python3 -m pip install android-env`](https://github.com/google-deepmind/android_env/blob/f27c21c0d9c4942d3745726e96af925785aab17d/README.md#L85) and check the settings for that revision.
2. Fix the initial conditions and record state changes over a short episode.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/android_env) recorded 1273 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-26T04:55:53Z](https://github.com/google-deepmind/android_env/commit/f27c21c0d9c4942d3745726e96af925785aab17d).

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
    "id": "android-env",
    "name": "android_env",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/android_env",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNjAxMTE1MDc=",
    "category": "ai",
    "summary": {
      "zh-CN": "向学习智能体提供 Android 屏幕观测，执行触控动作并读取反馈。",
      "en": "Expose Android screens to learning agents and collect feedback from touch actions."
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
        "zh-CN": "向学习智能体提供 Android 屏幕观测，执行触控动作并读取反馈。上游示例或接入说明见 python3 -m pip install android-env。",
        "en": "Expose Android screens to learning agents and collect feedback from touch actions. See python3 -m pip install android-env in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/android_env/blob/f27c21c0d9c4942d3745726e96af925785aab17d/README.md#L85"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/android_env/commit/f27c21c0d9c4942d3745726e96af925785aab17d",
        "occurred_at": "2026-12-26T04:55:53Z",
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
        "url": "https://github.com/google-deepmind/android_env/blob/f27c21c0d9c4942d3745726e96af925785aab17d/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/android_env/blob/f27c21c0d9c4942d3745726e96af925785aab17d/README.md#L85"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/android_env"
      }
    ],
    "ai_profile": {
      "subdomain": "desktop-mobile-automation",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "expose-android-screens-learning-agents-collect-feedback-touch-actions",
        "simulation-rollouts"
      ],
      "inputs": [
        "desktop-screen"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "android"
      ],
      "constraints": [],
      "callable_entrypoint": "python3 -m pip install android-env"
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/android_env",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNjAxMTE1MDc=",
    "stargazers_count": 1273,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/android_env"
  }
}
```

</details>
