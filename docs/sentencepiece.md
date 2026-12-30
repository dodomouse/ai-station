# sentencepiece

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/sentencepiece](https://github.com/google/sentencepiece)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 12251 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

从原始语料学习子词词表，将句子编码为词元并解码还原。

### 主要功能

- 可从[上游文档](https://github.com/google/sentencepiece/blob/45cb561a44805d8df81515a19f38c1c0e956e33a/README.md)了解Python接口。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Python + SentencePiece。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`pip install sentencepiece`](https://github.com/google/sentencepiece/blob/45cb561a44805d8df81515a19f38c1c0e956e33a/README.md#L27) 核对所需文件和配置。
2. 用同一词表编码和解码一段混合语言文本，检查分词和规范化结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/sentencepiece) 在 2026-12-30T14:29:23Z 记录了 12251 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:42:16Z · commit](https://github.com/google/sentencepiece/commit/45cb561a44805d8df81515a19f38c1c0e956e33a)。

本次为文档复核，未安装或运行上游项目。

## English

Learn subword vocabularies from raw text and encode and decode sentences.

### Features

- [Upstream reference](https://github.com/google/sentencepiece/blob/45cb561a44805d8df81515a19f38c1c0e956e33a/README.md) · Python SDK
- **Inputs and outputs**　text → text

### Requirements

The example uses Python + SentencePiece.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`pip install sentencepiece`](https://github.com/google/sentencepiece/blob/45cb561a44805d8df81515a19f38c1c0e956e33a/README.md#L27) and check the settings for that revision.
2. Encode and decode mixed-language text with the same vocabulary and inspect normalization.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/sentencepiece) recorded 12251 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:42:16Z](https://github.com/google/sentencepiece/commit/45cb561a44805d8df81515a19f38c1c0e956e33a).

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
    "id": "sentencepiece",
    "name": "sentencepiece",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/sentencepiece",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NDE4Mzg4Mg==",
    "category": "ai",
    "summary": {
      "zh-CN": "从原始语料学习子词词表，将句子编码为词元并解码还原。",
      "en": "Learn subword vocabularies from raw text and encode and decode sentences."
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
        "zh-CN": "从原始语料学习子词词表，将句子编码为词元并解码还原。上游示例或接入说明见 pip install sentencepiece。",
        "en": "Learn subword vocabularies from raw text and encode and decode sentences. See pip install sentencepiece in the upstream reference."
      },
      "source_url": "https://github.com/google/sentencepiece/blob/45cb561a44805d8df81515a19f38c1c0e956e33a/README.md#L27"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/sentencepiece/commit/45cb561a44805d8df81515a19f38c1c0e956e33a",
        "occurred_at": "2026-12-30T13:42:16Z",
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
        "url": "https://github.com/google/sentencepiece/blob/45cb561a44805d8df81515a19f38c1c0e956e33a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/sentencepiece/blob/45cb561a44805d8df81515a19f38c1c0e956e33a/README.md#L27"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/sentencepiece"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "learn-subword-vocabularies-raw-text-encode-decode-sentences",
        "language-model-inference"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install sentencepiece"
    }
  },
  "snapshot": {
    "full_name": "google/sentencepiece",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NDE4Mzg4Mg==",
    "stargazers_count": 12251,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/sentencepiece"
  }
}
```

</details>
