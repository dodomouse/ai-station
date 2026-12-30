# tapnet

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/tapnet](https://github.com/google-deepmind/tapnet)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2316 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在视频中跟踪指定像素点，估计跨帧位置与可见性。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md)了解Python接口。
- **输入与输出**　视频 → 表格数据

### 环境要求

示例使用 Colab + PyTorch。

### 使用限制

输入尺寸和预处理要匹配所选模型。更换权重后应重新核对输出。

### 开始使用

1. 参照 [`colabs/torch_tapir_demo.ipynb`](https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md#L58) 核对所需文件和配置。
2. 准备一个已知内容的样本，按示例预处理并检查预测。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/tapnet) 在 2026-12-30T14:30:46Z 记录了 2316 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-02T17:40:00Z · commit](https://github.com/google-deepmind/tapnet/commit/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b)。

本次为文档复核，未安装或运行上游项目。

## English

Track selected video points and estimate positions and visibility across frames.

### Features

- [Upstream reference](https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md) · Python SDK
- **Inputs and outputs**　video → tables

### Requirements

The example uses Colab + PyTorch.

### Limitations

Match input size and preprocessing to the model. Recheck outputs after switching weights.

### Getting started

1. Open the upstream instructions at [`colabs/torch_tapir_demo.ipynb`](https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md#L58) and check the settings for that revision.
2. Preprocess one known sample as shown and inspect its predictions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/tapnet) recorded 2316 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-02T17:40:00Z](https://github.com/google-deepmind/tapnet/commit/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b).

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
    "id": "tapnet",
    "name": "tapnet",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/tapnet",
    "repo_node_id": "R_kgDOIXXuhA",
    "category": "media",
    "summary": {
      "zh-CN": "在视频中跟踪指定像素点，估计跨帧位置与可见性。",
      "en": "Track selected video points and estimate positions and visibility across frames."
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
        "zh-CN": "在视频中跟踪指定像素点，估计跨帧位置与可见性。上游示例或接入说明见 colabs/torch_tapir_demo.ipynb。",
        "en": "Track selected video points and estimate positions and visibility across frames. See colabs/torch_tapir_demo.ipynb in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md#L58"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/tapnet/commit/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b",
        "occurred_at": "2026-11-02T17:40:00Z",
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
        "url": "https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md#L58"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/tapnet"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "track-selected-video-points-estimate-positions-visibility-across-frames",
        "vision-model-inference"
      ],
      "inputs": [
        "video"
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
    "full_name": "google-deepmind/tapnet",
    "repo_node_id": "R_kgDOIXXuhA",
    "stargazers_count": 2316,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/tapnet"
  }
}
```

</details>
