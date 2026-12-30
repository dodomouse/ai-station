# open_x_embodiment

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/open_x_embodiment](https://github.com/google-deepmind/open_x_embodiment)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2142 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

加载多种机器人演示轨迹，对比 RT-1-X 动作预测与记录值。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/open_x_embodiment/blob/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe/README.md)了解数据集。
- **输入与输出**　传感器数据 / 图像 → 表格数据

### 环境要求

示例使用 Colab + TensorFlow Datasets。

### 使用限制

环境版本、随机种子和仿真步长会影响轨迹，仿真结果不能直接证明实机表现。

### 开始使用

1. 参照 [`inference colab`](https://github.com/google-deepmind/open_x_embodiment/blob/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe/README.md#L37) 核对所需文件和配置。
2. 从一个离线回合读取图像和动作，叠加模型预测并逐帧对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/open_x_embodiment) 在 2026-12-30T14:30:46Z 记录了 2142 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-03T00:33:33Z · commit](https://github.com/google-deepmind/open_x_embodiment/commit/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe)。

本次为文档复核，未安装或运行上游项目。

## English

Load robot demonstrations and compare RT-1-X action predictions with recorded trajectories.

### Features

- [Upstream reference](https://github.com/google-deepmind/open_x_embodiment/blob/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe/README.md) · dataset
- **Inputs and outputs**　observations / images → tables

### Requirements

The example uses Colab + TensorFlow Datasets.

### Limitations

Environment version, seed and step size affect trajectories. Simulated results do not establish real-world performance.

### Getting started

1. Open the upstream instructions at [`inference colab`](https://github.com/google-deepmind/open_x_embodiment/blob/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe/README.md#L37) and check the settings for that revision.
2. Load an offline episode and overlay predicted actions on recorded frames.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/open_x_embodiment) recorded 2142 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-03T00:33:33Z](https://github.com/google-deepmind/open_x_embodiment/commit/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe).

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
    "id": "open-x-embodiment",
    "name": "open_x_embodiment",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/open_x_embodiment",
    "repo_node_id": "R_kgDOKixTNA",
    "category": "ai",
    "summary": {
      "zh-CN": "加载多种机器人演示轨迹，对比 RT-1-X 动作预测与记录值。",
      "en": "Load robot demonstrations and compare RT-1-X action predictions with recorded trajectories."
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
        "zh-CN": "加载多种机器人演示轨迹，对比 RT-1-X 动作预测与记录值。上游示例或接入说明见 inference colab。",
        "en": "Load robot demonstrations and compare RT-1-X action predictions with recorded trajectories. See inference colab in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/open_x_embodiment/blob/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe/README.md#L37"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/open_x_embodiment/commit/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe",
        "occurred_at": "2026-12-03T00:33:33Z",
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
        "url": "https://github.com/google-deepmind/open_x_embodiment/blob/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/open_x_embodiment/blob/4189cffa9e837eb183fb0f6ab08d94d8430ec3fe/README.md#L37"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/open_x_embodiment"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "load-robot-demonstrations-compare-rt-1-x-action-predictions-recorded-trajec",
        "simulation-rollouts"
      ],
      "inputs": [
        "sensor-telemetry",
        "image"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/open_x_embodiment",
    "repo_node_id": "R_kgDOKixTNA",
    "stargazers_count": 2142,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/open_x_embodiment"
  }
}
```

</details>
