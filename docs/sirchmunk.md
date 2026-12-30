# sirchmunk

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[modelscope/sirchmunk](https://github.com/modelscope/sirchmunk)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1398 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

用自然语言查询本地源码与文档，返回附带出处的回答和检索记录。

### 环境要求

示例环境为 Python, sirchmunk。安装与配置参见[对应版本的项目说明](https://github.com/modelscope/sirchmunk/blob/2a9b98e998b4d87762fd35c0faa79c72393b6fd8/README.md)。

### 使用限制

仅文件名模式无法验证正文结论，深度检索要配置模型和可读目录。

### 开始使用

1. 打开[上游用法](https://github.com/modelscope/sirchmunk/blob/2a9b98e998b4d87762fd35c0faa79c72393b6fd8/README.md#L361)，按示例准备输入和参数。入口为 `sirchmunk search`。
2. 准备一条有已知答案的查询，核对返回记录与预期结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/modelscope/sirchmunk)于 2026-12-30T14:29:16Z 记录 1398 Star，达到 1,000 Star 的收录门槛。[2026-10-23 的提交](https://github.com/modelscope/sirchmunk/commit/2a9b98e998b4d87762fd35c0faa79c72393b6fd8)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Search source trees and documents in natural language and return answers with linked evidence and retrieval traces.

### Requirements

The example uses Python, sirchmunk. See the [project guide at the reviewed revision](https://github.com/modelscope/sirchmunk/blob/2a9b98e998b4d87762fd35c0faa79c72393b6fd8/README.md) for setup details.

### Limitations

Filename-only searches cannot verify file contents. Configure a model and readable paths for deep retrieval.

### Getting started

1. Follow the [upstream example](https://github.com/modelscope/sirchmunk/blob/2a9b98e998b4d87762fd35c0faa79c72393b6fd8/README.md#L361) to prepare the inputs and arguments for `sirchmunk search`.
2. Check the returned records against a query with a known answer.

### Review and sources

The [GitHub API](https://api.github.com/repos/modelscope/sirchmunk) snapshot at 2026-12-30T14:29:16Z recorded 1398 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-23](https://github.com/modelscope/sirchmunk/commit/2a9b98e998b4d87762fd35c0faa79c72393b6fd8) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "sirchmunk",
    "name": "sirchmunk",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "modelscope/sirchmunk",
    "repo_node_id": "R_kgDOQxJi4w",
    "category": "data",
    "summary": {
      "zh-CN": "用自然语言查询本地源码与文档，返回附带出处的回答和检索记录。",
      "en": "Search source trees and documents in natural language and return answers with linked evidence and retrieval traces."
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
        "zh-CN": "用自然语言查询本地源码与文档，返回附带出处的回答和检索记录。",
        "en": "Search source trees and documents in natural language and return answers with linked evidence and retrieval traces."
      },
      "source_url": "https://github.com/modelscope/sirchmunk/blob/2a9b98e998b4d87762fd35c0faa79c72393b6fd8/README.md#L361"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/modelscope/sirchmunk/commit/2a9b98e998b4d87762fd35c0faa79c72393b6fd8",
        "occurred_at": "2026-10-23T10:57:33Z",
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
        "url": "https://github.com/modelscope/sirchmunk/blob/2a9b98e998b4d87762fd35c0faa79c72393b6fd8/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/modelscope/sirchmunk/blob/2a9b98e998b4d87762fd35c0faa79c72393b6fd8/README.md#L361"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/modelscope/sirchmunk"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "cli",
        "python-sdk",
        "mcp-server"
      ],
      "capabilities": [
        "file-search",
        "evidence-retrieval"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "sirchmunk search",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "modelscope/sirchmunk",
    "stargazers_count": 1398,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/modelscope/sirchmunk",
    "repo_node_id": "R_kgDOQxJi4w",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
