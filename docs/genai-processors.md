# genai-processors

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-gemini/genai-processors](https://github.com/google-gemini/genai-processors)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2146 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

组合异步多模态处理器，流式处理生成模型的输入与响应。

### 主要功能

- 可从[上游文档](https://github.com/google-gemini/genai-processors/blob/c01e439c43bbeb4534f2c0bf588cae8af13c9f32/README.md)了解Python接口。
- **输入与输出**　文本 / 音频 → 文本 / 音频

### 环境要求

示例使用 Python + asyncio。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`from genai_processors import processor`](https://github.com/google-gemini/genai-processors/blob/c01e439c43bbeb4534f2c0bf588cae8af13c9f32/README.md#L27) 核对所需文件和配置。
2. 用一个短输入核对输出格式，再换成实际任务。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-gemini/genai-processors) 在 2026-12-30T14:30:46Z 记录了 2146 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-07T19:57:50Z · commit](https://github.com/google-gemini/genai-processors/commit/c01e439c43bbeb4534f2c0bf588cae8af13c9f32)。

本次为文档复核，未安装或运行上游项目。

## English

Compose asynchronous multimodal processors and stream model inputs and responses.

### Features

- [Upstream reference](https://github.com/google-gemini/genai-processors/blob/c01e439c43bbeb4534f2c0bf588cae8af13c9f32/README.md) · Python SDK
- **Inputs and outputs**　text / audio → text / audio

### Requirements

The example uses Python + asyncio.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`from genai_processors import processor`](https://github.com/google-gemini/genai-processors/blob/c01e439c43bbeb4534f2c0bf588cae8af13c9f32/README.md#L27) and check the settings for that revision.
2. Check the response format on a short input before using real data.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-gemini/genai-processors) recorded 2146 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-07T19:57:50Z](https://github.com/google-gemini/genai-processors/commit/c01e439c43bbeb4534f2c0bf588cae8af13c9f32).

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
    "id": "genai-processors",
    "name": "genai-processors",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-gemini/genai-processors",
    "repo_node_id": "R_kgDOOh4BrA",
    "category": "ai",
    "summary": {
      "zh-CN": "组合异步多模态处理器，流式处理生成模型的输入与响应。",
      "en": "Compose asynchronous multimodal processors and stream model inputs and responses."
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
        "zh-CN": "组合异步多模态处理器，流式处理生成模型的输入与响应。上游示例或接入说明见 from genai_processors import processor。",
        "en": "Compose asynchronous multimodal processors and stream model inputs and responses. See from genai_processors import processor in the upstream reference."
      },
      "source_url": "https://github.com/google-gemini/genai-processors/blob/c01e439c43bbeb4534f2c0bf588cae8af13c9f32/README.md#L27"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-gemini/genai-processors/commit/c01e439c43bbeb4534f2c0bf588cae8af13c9f32",
        "occurred_at": "2026-12-07T19:57:50Z",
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
        "url": "https://github.com/google-gemini/genai-processors/blob/c01e439c43bbeb4534f2c0bf588cae8af13c9f32/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-gemini/genai-processors/blob/c01e439c43bbeb4534f2c0bf588cae8af13c9f32/README.md#L27"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-gemini/genai-processors"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "compose-asynchronous-multimodal-processors-stream-model-inputs-responses",
        "language-model-inference"
      ],
      "inputs": [
        "text",
        "audio"
      ],
      "outputs": [
        "text",
        "audio"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "from genai_processors import processor"
    }
  },
  "snapshot": {
    "full_name": "google-gemini/genai-processors",
    "repo_node_id": "R_kgDOOh4BrA",
    "stargazers_count": 2146,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-gemini/genai-processors"
  }
}
```

</details>
