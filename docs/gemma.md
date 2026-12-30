# gemma

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/gemma](https://github.com/google-deepmind/gemma)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5981 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在 Python 中加载 Gemma 模型，按聊天上下文采样回复。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/README.md)了解Python接口。
- **输入与输出**　自然语言指令 / 模型权重 → 文本

### 环境要求

示例使用 Python + Gemma。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`ChatSampler`](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/README.md#L43) 核对所需文件和配置。
2. 用一个短输入核对输出格式，再换成实际任务。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/gemma) 在 2026-12-30T14:29:23Z 记录了 5981 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T17:14:12Z · commit](https://github.com/google-deepmind/gemma/commit/5249d3f75a803586b8a8a676065ac8d4c5ccd53b)。

本次为文档复核，未安装或运行上游项目。

## English

Load Gemma models in Python and sample replies from conversation context.

### Features

- [Upstream reference](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/README.md) · Python SDK
- **Inputs and outputs**　prompts / weights → text

### Requirements

The example uses Python + Gemma.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`ChatSampler`](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/README.md#L43) and check the settings for that revision.
2. Check the response format on a short input before using real data.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/gemma) recorded 5981 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T17:14:12Z](https://github.com/google-deepmind/gemma/commit/5249d3f75a803586b8a8a676065ac8d4c5ccd53b).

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
    "id": "gemma",
    "name": "gemma",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/gemma",
    "repo_node_id": "R_kgDOLVcbDA",
    "category": "ai",
    "summary": {
      "zh-CN": "在 Python 中加载 Gemma 模型，按聊天上下文采样回复。",
      "en": "Load Gemma models in Python and sample replies from conversation context."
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
        "zh-CN": "在 Python 中加载 Gemma 模型，按聊天上下文采样回复。上游示例或接入说明见 ChatSampler。",
        "en": "Load Gemma models in Python and sample replies from conversation context. See ChatSampler in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/README.md#L43"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/gemma/commit/5249d3f75a803586b8a8a676065ac8d4c5ccd53b",
        "occurred_at": "2026-12-21T17:14:12Z",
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
        "url": "https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/README.md#L43"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/gemma"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "load-gemma-models-python-sample-replies-conversation-context",
        "language-model-inference"
      ],
      "inputs": [
        "natural-language-prompt",
        "model-weights"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/gemma",
    "repo_node_id": "R_kgDOLVcbDA",
    "stargazers_count": 5981,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-deepmind/gemma"
  }
}
```

</details>
