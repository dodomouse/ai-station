# fully-homomorphic-encryption

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/fully-homomorphic-encryption](https://github.com/google/fully-homomorphic-encryption)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3794 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

用已编译的模型演示加密输入上的手写数字分类，对照推理结果。

### 主要功能

- 可从[上游文档](https://github.com/google/fully-homomorphic-encryption/blob/3b885652f7a5a18e809ee6cb8429116f8d218a5a/demos/README.md)了解命令行。
- **输入与输出**　图像 → 文本

### 环境要求

示例使用 Bazel + HEIR + MNIST。

### 使用限制

上游提醒 HEIR 接口升级可能暂时影响示例构建，需核对生成文件版本。

### 开始使用

1. 参照 [`bazel run -c opt //demos/mnist/lattigo:evaluate_fhe`](https://github.com/google/fully-homomorphic-encryption/blob/3b885652f7a5a18e809ee6cb8429116f8d218a5a/demos/README.md#L19) 核对所需文件和配置。
2. 选择 MNIST 演示，比较示例输入的预测类别与已知标签。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/fully-homomorphic-encryption) 在 2026-12-30T14:29:23Z 记录了 3794 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-01T07:56:45Z · commit](https://github.com/google/fully-homomorphic-encryption/commit/3b885652f7a5a18e809ee6cb8429116f8d218a5a)。

本次为文档复核，未安装或运行上游项目。

## English

Study handwritten digit classification on encrypted inputs with a precompiled model.

### Features

- [Upstream reference](https://github.com/google/fully-homomorphic-encryption/blob/3b885652f7a5a18e809ee6cb8429116f8d218a5a/demos/README.md) · CLI
- **Inputs and outputs**　images → text

### Requirements

The example uses Bazel + HEIR + MNIST.

### Limitations

Upstream warns that HEIR API changes can temporarily break builds. Check generated file versions.

### Getting started

1. Open the upstream instructions at [`bazel run -c opt //demos/mnist/lattigo:evaluate_fhe`](https://github.com/google/fully-homomorphic-encryption/blob/3b885652f7a5a18e809ee6cb8429116f8d218a5a/demos/README.md#L19) and check the settings for that revision.
2. Use the MNIST demonstration and check the predicted class against its known label.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/fully-homomorphic-encryption) recorded 3794 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-01T07:56:45Z](https://github.com/google/fully-homomorphic-encryption/commit/3b885652f7a5a18e809ee6cb8429116f8d218a5a).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:51:41Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "fully-homomorphic-encryption",
    "name": "fully-homomorphic-encryption",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/fully-homomorphic-encryption",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNjQ3MDUzNDA=",
    "category": "ai",
    "summary": {
      "zh-CN": "用已编译的模型演示加密输入上的手写数字分类，对照推理结果。",
      "en": "Study handwritten digit classification on encrypted inputs with a precompiled model."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:51:41Z",
        "en": "2026-12-30T14:51:41Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用已编译的模型演示加密输入上的手写数字分类，对照推理结果。上游示例或接入说明见 bazel run -c opt //demos/mnist/lattigo:evaluate_fhe。",
        "en": "Study handwritten digit classification on encrypted inputs with a precompiled model. See bazel run -c opt //demos/mnist/lattigo:evaluate_fhe in the upstream reference."
      },
      "source_url": "https://github.com/google/fully-homomorphic-encryption/blob/3b885652f7a5a18e809ee6cb8429116f8d218a5a/demos/README.md#L19"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/fully-homomorphic-encryption/commit/3b885652f7a5a18e809ee6cb8429116f8d218a5a",
        "occurred_at": "2026-12-01T07:56:45Z",
        "reviewed_at": "2026-12-30T14:51:41Z",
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
        "url": "https://github.com/google/fully-homomorphic-encryption/blob/3b885652f7a5a18e809ee6cb8429116f8d218a5a/demos/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/fully-homomorphic-encryption/blob/3b885652f7a5a18e809ee6cb8429116f8d218a5a/demos/README.md#L19"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/fully-homomorphic-encryption"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "study-handwritten-digit-classification-encrypted-inputs-precompiled-model",
        "predictive-modeling"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "bazel run -c opt //demos/mnist/lattigo:evaluate_fhe"
    }
  },
  "snapshot": {
    "full_name": "google/fully-homomorphic-encryption",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNjQ3MDUzNDA=",
    "stargazers_count": 3794,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/fully-homomorphic-encryption"
  }
}
```

</details>
