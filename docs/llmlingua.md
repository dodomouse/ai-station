# LLMLingua

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/LLMLingua](https://github.com/microsoft/LLMLingua)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 7182 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

压缩长提示和上下文，减少送入模型的词元数。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/LLMLingua/blob/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8/README.md)了解Python接口。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Python + llmlingua。

### 使用限制

压缩可能丢失限定条件，需对照原文核查关键事实。

### 开始使用

1. 参照 [`from llmlingua import PromptCompressor`](https://github.com/microsoft/LLMLingua/blob/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8/README.md#L166) 核对所需文件和配置。
2. 用同一问题分别测试原提示和压缩版，比较词元数与答案中保留的事实。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/LLMLingua) 在 2026-12-30T14:29:26Z 记录了 7182 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-24T01:23:48Z · commit](https://github.com/microsoft/LLMLingua/commit/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8)。

本次为文档复核，未安装或运行上游项目。

## English

Compress prompts and context to reduce the token count sent to a model.

### Features

- [Upstream reference](https://github.com/microsoft/LLMLingua/blob/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8/README.md) · Python SDK
- **Inputs and outputs**　text → text

### Requirements

The example uses Python + llmlingua.

### Limitations

Compression may discard qualifications. Compare key facts with the source.

### Getting started

1. Open the upstream instructions at [`from llmlingua import PromptCompressor`](https://github.com/microsoft/LLMLingua/blob/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8/README.md#L166) and check the settings for that revision.
2. Ask the same question with both prompts and compare token counts and retained facts.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/LLMLingua) recorded 7182 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-24T01:23:48Z](https://github.com/microsoft/LLMLingua/commit/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8).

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
    "id": "llmlingua",
    "name": "LLMLingua",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/LLMLingua",
    "repo_node_id": "R_kgDOJ4oydw",
    "category": "ai",
    "summary": {
      "zh-CN": "压缩长提示和上下文，减少送入模型的词元数。",
      "en": "Compress prompts and context to reduce the token count sent to a model."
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
        "zh-CN": "压缩长提示和上下文，减少送入模型的词元数。上游示例或接入说明见 from llmlingua import PromptCompressor。",
        "en": "Compress prompts and context to reduce the token count sent to a model. See from llmlingua import PromptCompressor in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/LLMLingua/blob/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8/README.md#L166"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/LLMLingua/commit/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8",
        "occurred_at": "2026-11-24T01:23:48Z",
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
        "url": "https://github.com/microsoft/LLMLingua/blob/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/LLMLingua/blob/2c6af3f84b9a8f85d6b0903ec13dbed26b7dccf8/README.md#L166"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/LLMLingua"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-memory-context",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "compress-prompts-context-reduce-token-count-sent-model",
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
      "callable_entrypoint": "from llmlingua import PromptCompressor"
    }
  },
  "snapshot": {
    "full_name": "microsoft/LLMLingua",
    "repo_node_id": "R_kgDOJ4oydw",
    "stargazers_count": 7182,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/LLMLingua"
  }
}
```

</details>
