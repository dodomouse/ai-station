# havenask

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/havenask](https://github.com/alibaba/havenask)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1851 |
| 评估时间 / Evaluated at | 2026-12-30T14:53:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

把 Markdown 和 PDF 文档转换为检索索引，用问答接口返回回答和来源文件。

### 环境要求

示例环境为 Docker, Python 3.10, Havenask。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/havenask/blob/f5545ed431bd3c0345b16c54c161d13e7b618f71/README.md)。

### 使用限制

先用 script.embed_files 生成 llm.data 并启动索引服务，API 示例需从 llm 目录运行。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/havenask/blob/f5545ed431bd3c0345b16c54c161d13e7b618f71/llm/README.md#L145)，按示例准备输入和参数。入口为 `python api_demo.py`。
2. 向 /chat 提交已知问题，对照 source 中的文件核对答案。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/havenask)于 2026-12-30T14:29:16Z 记录 1851 Star，达到 1,000 Star 的收录门槛。[2026-12-15 关闭的 PR](https://github.com/alibaba/havenask/pull/306)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Index Markdown and PDF documents for a retrieval-backed chat endpoint that returns answers and source files.

### Requirements

The example uses Docker, Python 3.10, Havenask. See the [project guide at the reviewed revision](https://github.com/alibaba/havenask/blob/f5545ed431bd3c0345b16c54c161d13e7b618f71/README.md) for setup details.

### Limitations

Build llm.data with script.embed_files and start the index service before running the API example from llm.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/havenask/blob/f5545ed431bd3c0345b16c54c161d13e7b618f71/llm/README.md#L145) to prepare the inputs and arguments for `python api_demo.py`.
2. Ask a known question at /chat and check the answer against files listed in source.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/havenask) snapshot at 2026-12-30T14:29:16Z recorded 1851 Stars, meeting the 1,000-Star threshold. The [PR closed on 2026-12-15](https://github.com/alibaba/havenask/pull/306) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:53:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "havenask",
    "name": "havenask",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/havenask",
    "repo_node_id": "R_kgDOIPErMA",
    "category": "data",
    "summary": {
      "zh-CN": "把 Markdown 和 PDF 文档转换为检索索引，用问答接口返回回答和来源文件。",
      "en": "Index Markdown and PDF documents for a retrieval-backed chat endpoint that returns answers and source files."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:53:28Z",
        "en": "2026-12-30T14:53:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把 Markdown 和 PDF 文档转换为检索索引，用问答接口返回回答和来源文件。",
        "en": "Index Markdown and PDF documents for a retrieval-backed chat endpoint that returns answers and source files."
      },
      "source_url": "https://github.com/alibaba/havenask/blob/f5545ed431bd3c0345b16c54c161d13e7b618f71/llm/README.md#L145"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/alibaba/havenask/pull/306",
        "occurred_at": "2026-12-15T06:55:19Z",
        "reviewed_at": "2026-12-30T14:53:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内关闭的 PR。",
          "en": "The closure of this PR falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/alibaba/havenask/blob/f5545ed431bd3c0345b16c54c161d13e7b618f71/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/havenask/blob/f5545ed431bd3c0345b16c54c161d13e7b618f71/llm/README.md#L145"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/havenask"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "cli",
        "http-api"
      ],
      "capabilities": [
        "retrieval-augmented-generation",
        "document-indexing"
      ],
      "inputs": [
        "markdown",
        "pdf-document"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "docker"
      ],
      "callable_entrypoint": "python api_demo.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/havenask",
    "stargazers_count": 1851,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/havenask",
    "repo_node_id": "R_kgDOIPErMA",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
