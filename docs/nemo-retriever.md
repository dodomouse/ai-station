# NeMo-Retriever

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/NeMo-Retriever](https://github.com/NVIDIA/NeMo-Retriever)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 3157 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

将 PDF 内容和元数据提取为分块表格，也能逐页导出 Markdown 供检索。

### 环境要求

示例环境为 Python, nemo_retriever, pandas。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/NeMo-Retriever/blob/744bee39e899e22280a8d861d2877996007dd41a/README.md)。

### 使用限制

批量和进程内模式返回 DataFrame，调用前要为所选解析阶段准备模型或服务。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/NeMo-Retriever/blob/744bee39e899e22280a8d861d2877996007dd41a/README.md#L38)，按示例准备输入和参数。入口为 `create_ingestor`。
2. 核对分块表中的页码、段落顺序和表格内容，再把结果送入检索索引。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/NeMo-Retriever)于 2026-12-30T14:29:20Z 记录 3157 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA/NeMo-Retriever/commit/744bee39e899e22280a8d861d2877996007dd41a)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Extract PDF content and metadata into a table of chunks and export page-level Markdown for retrieval.

### Requirements

The example uses Python, nemo_retriever, pandas. See the [project guide at the reviewed revision](https://github.com/NVIDIA/NeMo-Retriever/blob/744bee39e899e22280a8d861d2877996007dd41a/README.md) for setup details.

### Limitations

Batch and in-process modes return a DataFrame. Provision models or services for the selected extraction stages.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/NeMo-Retriever/blob/744bee39e899e22280a8d861d2877996007dd41a/README.md#L38) to prepare the inputs and arguments for `create_ingestor`.
2. Check page numbers, reading order and tables in the chunks before indexing.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/NeMo-Retriever) snapshot at 2026-12-30T14:29:20Z recorded 3157 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA/NeMo-Retriever/commit/744bee39e899e22280a8d861d2877996007dd41a) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "nemo-retriever",
    "name": "NeMo-Retriever",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/NeMo-Retriever",
    "repo_node_id": "R_kgDOMm8pgw",
    "category": "data",
    "summary": {
      "zh-CN": "将 PDF 内容和元数据提取为分块表格，也能逐页导出 Markdown 供检索。",
      "en": "Extract PDF content and metadata into a table of chunks and export page-level Markdown for retrieval."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将 PDF 内容和元数据提取为分块表格，也能逐页导出 Markdown 供检索。",
        "en": "Extract PDF content and metadata into a table of chunks and export page-level Markdown for retrieval."
      },
      "source_url": "https://github.com/NVIDIA/NeMo-Retriever/blob/744bee39e899e22280a8d861d2877996007dd41a/README.md#L38"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/NeMo-Retriever/commit/744bee39e899e22280a8d861d2877996007dd41a",
        "occurred_at": "2026-12-29T22:50:16Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/NVIDIA/NeMo-Retriever/blob/744bee39e899e22280a8d861d2877996007dd41a/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/NeMo-Retriever/blob/744bee39e899e22280a8d861d2877996007dd41a/README.md#L38"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/NeMo-Retriever"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "document-chunking",
        "metadata-extraction"
      ],
      "inputs": [
        "pdf-document"
      ],
      "outputs": [
        "markdown",
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "create_ingestor",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/NeMo-Retriever",
    "stargazers_count": 3157,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/NeMo-Retriever",
    "repo_node_id": "R_kgDOMm8pgw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
