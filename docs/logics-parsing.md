# Logics-Parsing

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/Logics-Parsing](https://github.com/alibaba/Logics-Parsing)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 文档与效率 / Documents and productivity |
| 状态 / Status | 已收录 / Included |
| Star | 1459 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

解析图片和多页 PDF，输出 Markdown 正文、文档层级和原始标签。

### 环境要求

示例环境为 Python 3.10, vLLM 0.22.1, Transformers 5.6.0。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/Logics-Parsing/blob/40a1a43f3cd76636a83c191e9899e5300facbf07/README.md)。

### 使用限制

需下载 V3 权重并指定输入输出路径，多页模式默认窗口为两页。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/Logics-Parsing/blob/40a1a43f3cd76636a83c191e9899e5300facbf07/README.md#L163)，按示例准备输入和参数。入口为 `python inference_v3.py`。
2. 先选一页包含标题、正文和表格的样本，对照原稿检查顺序与结构。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/Logics-Parsing)于 2026-12-30T14:29:16Z 记录 1459 Star，达到 1,000 Star 的收录门槛。[2026-12-12 的提交](https://github.com/alibaba/Logics-Parsing/commit/40a1a43f3cd76636a83c191e9899e5300facbf07)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Parse images and multi-page PDFs into Markdown content, hierarchical outlines and raw labels.

### Requirements

The example uses Python 3.10, vLLM 0.22.1, Transformers 5.6.0. See the [project guide at the reviewed revision](https://github.com/alibaba/Logics-Parsing/blob/40a1a43f3cd76636a83c191e9899e5300facbf07/README.md) for setup details.

### Limitations

Download the V3 checkpoint and set input and output paths. Multi-page mode defaults to a two-page window.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/Logics-Parsing/blob/40a1a43f3cd76636a83c191e9899e5300facbf07/README.md#L163) to prepare the inputs and arguments for `python inference_v3.py`.
2. Try a page with headings, body text and a table. Compare the resulting order and structure with the original.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/Logics-Parsing) snapshot at 2026-12-30T14:29:16Z recorded 1459 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-12](https://github.com/alibaba/Logics-Parsing/commit/40a1a43f3cd76636a83c191e9899e5300facbf07) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "logics-parsing",
    "name": "Logics-Parsing",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/Logics-Parsing",
    "repo_node_id": "R_kgDOPtta7Q",
    "category": "productivity",
    "summary": {
      "zh-CN": "解析图片和多页 PDF，输出 Markdown 正文、文档层级和原始标签。",
      "en": "Parse images and multi-page PDFs into Markdown content, hierarchical outlines and raw labels."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "解析图片和多页 PDF，输出 Markdown 正文、文档层级和原始标签。",
        "en": "Parse images and multi-page PDFs into Markdown content, hierarchical outlines and raw labels."
      },
      "source_url": "https://github.com/alibaba/Logics-Parsing/blob/40a1a43f3cd76636a83c191e9899e5300facbf07/README.md#L163"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/Logics-Parsing/commit/40a1a43f3cd76636a83c191e9899e5300facbf07",
        "occurred_at": "2026-12-12T03:40:33Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/alibaba/Logics-Parsing/blob/40a1a43f3cd76636a83c191e9899e5300facbf07/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/Logics-Parsing/blob/40a1a43f3cd76636a83c191e9899e5300facbf07/README.md#L163"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/Logics-Parsing"
      }
    ],
    "ai_profile": {
      "subdomain": "documents-office-publishing",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "document-parsing",
        "outline-extraction"
      ],
      "inputs": [
        "image",
        "pdf-document"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python inference_v3.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/Logics-Parsing",
    "stargazers_count": 1459,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/Logics-Parsing",
    "repo_node_id": "R_kgDOPtta7Q",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
