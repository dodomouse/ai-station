# inksight

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/inksight](https://github.com/google-research/inksight)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1034 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

从手写图片恢复笔画轨迹，把静态字迹转为数字墨迹序列。

### 主要功能

- 可从[上游文档](https://github.com/google-research/inksight/blob/486d4772e2fdd187f0c3416a41479b1ffc080c66/README.md)了解Python接口。
- **输入与输出**　图像 → 表格数据

### 环境要求

示例使用 Python + uv。

### 使用限制

输入尺寸和预处理要匹配所选模型。更换权重后应重新核对输出。

### 开始使用

1. 参照 [`uv sync`](https://github.com/google-research/inksight/blob/486d4772e2fdd187f0c3416a41479b1ffc080c66/README.md#L100) 核对所需文件和配置。
2. 输入一张手写样图，将输出笔画叠加到原图，检查轨迹和笔顺。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-research/inksight) 在 2026-12-30T14:30:46Z 记录了 1034 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T16:15:12Z · issue](https://github.com/google-research/inksight/issues/45)。

本次为文档复核，未安装或运行上游项目。

## English

Recover stroke trajectories from handwriting images and generate digital ink sequences.

### Features

- [Upstream reference](https://github.com/google-research/inksight/blob/486d4772e2fdd187f0c3416a41479b1ffc080c66/README.md) · Python SDK
- **Inputs and outputs**　images → tables

### Requirements

The example uses Python + uv.

### Limitations

Match input size and preprocessing to the model. Recheck outputs after switching weights.

### Getting started

1. Open the upstream instructions at [`uv sync`](https://github.com/google-research/inksight/blob/486d4772e2fdd187f0c3416a41479b1ffc080c66/README.md#L100) and check the settings for that revision.
2. Overlay the recovered strokes on a handwriting sample and inspect paths and stroke order.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-research/inksight) recorded 1034 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-17T16:15:12Z](https://github.com/google-research/inksight/issues/45).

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
    "id": "inksight",
    "name": "inksight",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-research/inksight",
    "repo_node_id": "R_kgDONEwbGA",
    "category": "media",
    "summary": {
      "zh-CN": "从手写图片恢复笔画轨迹，把静态字迹转为数字墨迹序列。",
      "en": "Recover stroke trajectories from handwriting images and generate digital ink sequences."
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
        "zh-CN": "从手写图片恢复笔画轨迹，把静态字迹转为数字墨迹序列。上游示例或接入说明见 uv sync。",
        "en": "Recover stroke trajectories from handwriting images and generate digital ink sequences. See uv sync in the upstream reference."
      },
      "source_url": "https://github.com/google-research/inksight/blob/486d4772e2fdd187f0c3416a41479b1ffc080c66/README.md#L100"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/google-research/inksight/issues/45",
        "occurred_at": "2026-12-17T16:15:12Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google-research/inksight/blob/486d4772e2fdd187f0c3416a41479b1ffc080c66/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-research/inksight/blob/486d4772e2fdd187f0c3416a41479b1ffc080c66/README.md#L100"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-research/inksight"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "recover-stroke-trajectories-handwriting-images-generate-digital-ink-sequenc",
        "vision-model-inference"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "uv sync"
    }
  },
  "snapshot": {
    "full_name": "google-research/inksight",
    "repo_node_id": "R_kgDONEwbGA",
    "stargazers_count": 1034,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-research/inksight"
  }
}
```

</details>
