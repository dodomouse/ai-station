# vision_transformer

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/vision_transformer](https://github.com/google-research/vision_transformer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 12804 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在笔记本中加载视觉 Transformer，比较图像分类预测。

### 主要功能

- 可从[上游文档](https://github.com/google-research/vision_transformer/blob/64801f1b3b367b3611cc27a3d45cc22870a36fb3/README.md)了解Python接口。
- **输入与输出**　图像 → 文本

### 环境要求

示例使用 Colab + JAX + Flax。

### 使用限制

输入尺寸和预处理要匹配所选模型。更换权重后应重新核对输出。

### 开始使用

1. 参照 [`vit_jax.ipynb`](https://github.com/google-research/vision_transformer/blob/64801f1b3b367b3611cc27a3d45cc22870a36fb3/README.md#L56) 核对所需文件和配置。
2. 准备一个已知内容的样本，按示例预处理并检查预测。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-research/vision_transformer) 在 2026-12-30T14:29:23Z 记录了 12804 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-15T16:41:46Z · PR](https://github.com/google-research/vision_transformer/pull/336)。

本次为文档复核，未安装或运行上游项目。

## English

Load vision transformers in a notebook and compare image classification predictions.

### Features

- [Upstream reference](https://github.com/google-research/vision_transformer/blob/64801f1b3b367b3611cc27a3d45cc22870a36fb3/README.md) · Python SDK
- **Inputs and outputs**　images → text

### Requirements

The example uses Colab + JAX + Flax.

### Limitations

Match input size and preprocessing to the model. Recheck outputs after switching weights.

### Getting started

1. Open the upstream instructions at [`vit_jax.ipynb`](https://github.com/google-research/vision_transformer/blob/64801f1b3b367b3611cc27a3d45cc22870a36fb3/README.md#L56) and check the settings for that revision.
2. Preprocess one known sample as shown and inspect its predictions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-research/vision_transformer) recorded 12804 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [PR dated 2026-11-15T16:41:46Z](https://github.com/google-research/vision_transformer/pull/336).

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
    "id": "vision-transformer",
    "name": "vision_transformer",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-research/vision_transformer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMDYwMTg5NDY=",
    "category": "media",
    "summary": {
      "zh-CN": "在笔记本中加载视觉 Transformer，比较图像分类预测。",
      "en": "Load vision transformers in a notebook and compare image classification predictions."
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
        "zh-CN": "在笔记本中加载视觉 Transformer，比较图像分类预测。上游示例或接入说明见 vit_jax.ipynb。",
        "en": "Load vision transformers in a notebook and compare image classification predictions. See vit_jax.ipynb in the upstream reference."
      },
      "source_url": "https://github.com/google-research/vision_transformer/blob/64801f1b3b367b3611cc27a3d45cc22870a36fb3/README.md#L56"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/google-research/vision_transformer/pull/336",
        "occurred_at": "2026-11-15T16:41:46Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google-research/vision_transformer/blob/64801f1b3b367b3611cc27a3d45cc22870a36fb3/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-research/vision_transformer/blob/64801f1b3b367b3611cc27a3d45cc22870a36fb3/README.md#L56"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-research/vision_transformer"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "load-vision-transformers-notebook-compare-image-classification-predictions",
        "vision-model-inference"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-research/vision_transformer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMDYwMTg5NDY=",
    "stargazers_count": 12804,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-research/vision_transformer"
  }
}
```

</details>
