# android_world

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/android_world](https://github.com/google-research/android_world)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1068 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在 Android 模拟器中运行标准任务，按设备状态评估自主智能体。

### 主要功能

- 可从[上游文档](https://github.com/google-research/android_world/blob/2482603679e6e0f021b71885a39cd22fb4676550/README.md)了解命令行。
- **输入与输出**　桌面画面 → 表格数据

### 环境要求

示例使用 Python 3.11.8 + Android emulator。

### 使用限制

指标取决于数据集、采样方法和评分规则，跨配置比较前需对齐这些条件。

### 开始使用

1. 参照 [`minimal_task_runner.py`](https://github.com/google-research/android_world/blob/2482603679e6e0f021b71885a39cd22fb4676550/README.md#L94) 核对所需文件和配置。
2. 用一个已知结果的样例校验评测流程，保留逐项结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-research/android_world) 在 2026-12-30T14:30:46Z 记录了 1068 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T09:14:32Z · commit](https://github.com/google-research/android_world/commit/2482603679e6e0f021b71885a39cd22fb4676550)。

本次为文档复核，未安装或运行上游项目。

## English

Run Android emulator tasks and evaluate agents against device state.

### Features

- [Upstream reference](https://github.com/google-research/android_world/blob/2482603679e6e0f021b71885a39cd22fb4676550/README.md) · CLI
- **Inputs and outputs**　screenshots → tables

### Requirements

The example uses Python 3.11.8 + Android emulator.

### Limitations

Scores depend on the dataset, sampling and scoring rules. Align those conditions before comparing runs.

### Getting started

1. Open the upstream instructions at [`minimal_task_runner.py`](https://github.com/google-research/android_world/blob/2482603679e6e0f021b71885a39cd22fb4676550/README.md#L94) and check the settings for that revision.
2. Check the evaluation against a known case and retain per-case results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-research/android_world) recorded 1068 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T09:14:32Z](https://github.com/google-research/android_world/commit/2482603679e6e0f021b71885a39cd22fb4676550).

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
    "id": "android-world",
    "name": "android_world",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-research/android_world",
    "repo_node_id": "R_kgDOL7Glng",
    "category": "ai",
    "summary": {
      "zh-CN": "在 Android 模拟器中运行标准任务，按设备状态评估自主智能体。",
      "en": "Run Android emulator tasks and evaluate agents against device state."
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
        "zh-CN": "在 Android 模拟器中运行标准任务，按设备状态评估自主智能体。上游示例或接入说明见 minimal_task_runner.py。",
        "en": "Run Android emulator tasks and evaluate agents against device state. See minimal_task_runner.py in the upstream reference."
      },
      "source_url": "https://github.com/google-research/android_world/blob/2482603679e6e0f021b71885a39cd22fb4676550/README.md#L94"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-research/android_world/commit/2482603679e6e0f021b71885a39cd22fb4676550",
        "occurred_at": "2026-12-30T09:14:32Z",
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
        "url": "https://github.com/google-research/android_world/blob/2482603679e6e0f021b71885a39cd22fb4676550/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-research/android_world/blob/2482603679e6e0f021b71885a39cd22fb4676550/README.md#L94"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-research/android_world"
      }
    ],
    "ai_profile": {
      "subdomain": "desktop-mobile-automation",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "run-android-emulator-tasks-evaluate-agents-against-device-state",
        "model-evaluation"
      ],
      "inputs": [
        "desktop-screen"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "android"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-research/android_world",
    "repo_node_id": "R_kgDOL7Glng",
    "stargazers_count": 1068,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-research/android_world"
  }
}
```

</details>
