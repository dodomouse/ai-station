# GraphRAG

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/graphrag](https://github.com/microsoft/graphrag)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 37578 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

从文档中提取实体关系并建立图索引，用社区摘要回答跨文档问题。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/README.md)了解命令行。
- **输入与输出**　文本 / 自然语言指令 → 文本

### 环境要求

示例使用 Python + GraphRAG CLI。

### 使用限制

索引会调用模型并产生费用，先估算语料规模和请求量。

### 开始使用

1. 参照 [`command line quickstart`](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/README.md#L33) 核对所需文件和配置。
2. 只索引少量文档，检查实体与来源的对应关系后再扩大语料规模。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/graphrag) 在 2026-12-30T14:29:26Z 记录了 37578 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-14T17:07:11Z · commit](https://github.com/microsoft/graphrag/commit/9f837908c0cac04e3673f52db5f64800ac1cadb9)。

本次为文档复核，未安装或运行上游项目。

## English

Index entities and relationships from documents and answer corpus-wide questions using community summaries.

### Features

- [Upstream reference](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/README.md) · CLI
- **Inputs and outputs**　text / prompts → text

### Requirements

The example uses Python + GraphRAG CLI.

### Limitations

Indexing can incur model charges. Estimate corpus size and request volume first.

### Getting started

1. Open the upstream instructions at [`command line quickstart`](https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/README.md#L33) and check the settings for that revision.
2. Index a few documents and check entity provenance before expanding the corpus.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/graphrag) recorded 37578 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-14T17:07:11Z](https://github.com/microsoft/graphrag/commit/9f837908c0cac04e3673f52db5f64800ac1cadb9).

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
    "id": "graphrag",
    "name": "GraphRAG",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/graphrag",
    "repo_node_id": "R_kgDOLmXsJQ",
    "category": "ai",
    "summary": {
      "zh-CN": "从文档中提取实体关系并建立图索引，用社区摘要回答跨文档问题。",
      "en": "Index entities and relationships from documents and answer corpus-wide questions using community summaries."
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
        "zh-CN": "从文档中提取实体关系并建立图索引，用社区摘要回答跨文档问题。上游示例或接入说明见 command line quickstart。",
        "en": "Index entities and relationships from documents and answer corpus-wide questions using community summaries. See command line quickstart in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/README.md#L33"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/graphrag/commit/9f837908c0cac04e3673f52db5f64800ac1cadb9",
        "occurred_at": "2026-12-14T17:07:11Z",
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
        "url": "https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/graphrag/blob/9f837908c0cac04e3673f52db5f64800ac1cadb9/README.md#L33"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/graphrag"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "index-entities-relationships-documents-answer-corpus-wide-questions-using-c",
        "retrieval-augmented-generation"
      ],
      "inputs": [
        "text",
        "natural-language-prompt"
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
    "full_name": "microsoft/graphrag",
    "repo_node_id": "R_kgDOLmXsJQ",
    "stargazers_count": 37578,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/graphrag"
  }
}
```

</details>
