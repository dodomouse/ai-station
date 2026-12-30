# dm-haiku

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/dm-haiku](https://github.com/google-deepmind/dm-haiku)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3316 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

把有状态网络模块转成纯函数，在 JAX 中管理初始化与推理。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/dm-haiku/blob/99975c913af21d298a348dc2fc42faf58eef85ed/README.md)了解Python接口。
- **输入与输出**　向量 → 模型权重

### 环境要求

示例使用 Python + JAX。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`hk.transform`](https://github.com/google-deepmind/dm-haiku/blob/99975c913af21d298a348dc2fc42faf58eef85ed/README.md#L65) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/dm-haiku) 在 2026-12-30T14:30:46Z 记录了 3316 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T00:59:32Z · commit](https://github.com/google-deepmind/dm-haiku/commit/99975c913af21d298a348dc2fc42faf58eef85ed)。

本次为文档复核，未安装或运行上游项目。

## English

Transform stateful network modules into pure JAX initialization and inference functions.

### Features

- [Upstream reference](https://github.com/google-deepmind/dm-haiku/blob/99975c913af21d298a348dc2fc42faf58eef85ed/README.md) · Python SDK
- **Inputs and outputs**　vectors → weights

### Requirements

The example uses Python + JAX.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`hk.transform`](https://github.com/google-deepmind/dm-haiku/blob/99975c913af21d298a348dc2fc42faf58eef85ed/README.md#L65) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/dm-haiku) recorded 3316 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T00:59:32Z](https://github.com/google-deepmind/dm-haiku/commit/99975c913af21d298a348dc2fc42faf58eef85ed).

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
    "id": "dm-haiku",
    "name": "dm-haiku",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/dm-haiku",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDEyOTYxNjA=",
    "category": "ai",
    "summary": {
      "zh-CN": "把有状态网络模块转成纯函数，在 JAX 中管理初始化与推理。",
      "en": "Transform stateful network modules into pure JAX initialization and inference functions."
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
        "zh-CN": "把有状态网络模块转成纯函数，在 JAX 中管理初始化与推理。上游示例或接入说明见 hk.transform。",
        "en": "Transform stateful network modules into pure JAX initialization and inference functions. See hk.transform in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/dm-haiku/blob/99975c913af21d298a348dc2fc42faf58eef85ed/README.md#L65"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/dm-haiku/commit/99975c913af21d298a348dc2fc42faf58eef85ed",
        "occurred_at": "2026-12-22T00:59:32Z",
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
        "url": "https://github.com/google-deepmind/dm-haiku/blob/99975c913af21d298a348dc2fc42faf58eef85ed/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/dm-haiku/blob/99975c913af21d298a348dc2fc42faf58eef85ed/README.md#L65"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/dm-haiku"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "transform-stateful-network-modules-pure-jax-initialization-inference-functi",
        "model-training"
      ],
      "inputs": [
        "vector-embedding"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/dm-haiku",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDEyOTYxNjA=",
    "stargazers_count": 3316,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/dm-haiku"
  }
}
```

</details>
