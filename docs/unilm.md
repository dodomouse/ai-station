# unilm

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/unilm](https://github.com/microsoft/unilm)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 22259 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

选用多模态预训练模型，提取图文特征用于跨模态检索。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/unilm/blob/0ad33e0acf97e7228e48be23d7a57882f7dc698a/README.md)了解Python接口。
- **输入与输出**　图像 / 文本 → 向量

### 环境要求

示例使用 Python + BEiT-3。

### 使用限制

输入尺寸和预处理要匹配所选模型。更换权重后应重新核对输出。

### 开始使用

1. 参照 [`beit3`](https://github.com/microsoft/unilm/blob/0ad33e0acf97e7228e48be23d7a57882f7dc698a/README.md#L95) 核对所需文件和配置。
2. 准备一个已知内容的样本，按示例预处理并检查预测。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/unilm) 在 2026-12-30T14:29:26Z 记录了 22259 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T09:25:00Z · commit](https://github.com/microsoft/unilm/commit/0ad33e0acf97e7228e48be23d7a57882f7dc698a)。

本次为文档复核，未安装或运行上游项目。

## English

Select a pretrained multimodal model and extract image and text features for cross-modal retrieval.

### Features

- [Upstream reference](https://github.com/microsoft/unilm/blob/0ad33e0acf97e7228e48be23d7a57882f7dc698a/README.md) · Python SDK
- **Inputs and outputs**　images / text → vectors

### Requirements

The example uses Python + BEiT-3.

### Limitations

Match input size and preprocessing to the model. Recheck outputs after switching weights.

### Getting started

1. Open the upstream instructions at [`beit3`](https://github.com/microsoft/unilm/blob/0ad33e0acf97e7228e48be23d7a57882f7dc698a/README.md#L95) and check the settings for that revision.
2. Preprocess one known sample as shown and inspect its predictions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/unilm) recorded 22259 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T09:25:00Z](https://github.com/microsoft/unilm/commit/0ad33e0acf97e7228e48be23d7a57882f7dc698a).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "unilm",
    "name": "unilm",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/unilm",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTgzNTA0ODQ=",
    "category": "media",
    "summary": {
      "zh-CN": "选用多模态预训练模型，提取图文特征用于跨模态检索。",
      "en": "Select a pretrained multimodal model and extract image and text features for cross-modal retrieval."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "选用多模态预训练模型，提取图文特征用于跨模态检索。上游示例或接入说明见 beit3。",
        "en": "Select a pretrained multimodal model and extract image and text features for cross-modal retrieval. See beit3 in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/unilm/blob/0ad33e0acf97e7228e48be23d7a57882f7dc698a/README.md#L95"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/unilm/commit/0ad33e0acf97e7228e48be23d7a57882f7dc698a",
        "occurred_at": "2026-12-23T09:25:00Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/unilm/blob/0ad33e0acf97e7228e48be23d7a57882f7dc698a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/unilm/blob/0ad33e0acf97e7228e48be23d7a57882f7dc698a/README.md#L95"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/unilm"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "select-pretrained-multimodal-model-extract-image-text-features-cross-modal",
        "vision-model-inference"
      ],
      "inputs": [
        "image",
        "text"
      ],
      "outputs": [
        "vector-embedding"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/unilm",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTgzNTA0ODQ=",
    "stargazers_count": 22259,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/unilm"
  }
}
```

</details>
