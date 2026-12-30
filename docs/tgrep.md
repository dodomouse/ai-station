# tgrep

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/tgrep](https://github.com/microsoft/tgrep)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3570 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

为大型源码库构建三元组索引，按正则表达式返回匹配行。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/tgrep/blob/c29abaed8b4db560db7642f06156e996034defff/README.md)了解命令行。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 tgrep CLI。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`tgrep serve .`](https://github.com/microsoft/tgrep/blob/c29abaed8b4db560db7642f06156e996034defff/README.md#L14) 核对所需文件和配置。
2. 在小仓库建立索引，按 fn main 搜索并用状态命令检查索引是否更新。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/tgrep) 在 2026-12-30T14:30:51Z 记录了 3570 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-24T07:38:12Z · commit](https://github.com/microsoft/tgrep/commit/c29abaed8b4db560db7642f06156e996034defff)。

本次为文档复核，未安装或运行上游项目。

## English

Build a trigram index over source trees and return regex matches.

### Features

- [Upstream reference](https://github.com/microsoft/tgrep/blob/c29abaed8b4db560db7642f06156e996034defff/README.md) · CLI
- **Inputs and outputs**　code → text

### Requirements

The example uses tgrep CLI.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`tgrep serve .`](https://github.com/microsoft/tgrep/blob/c29abaed8b4db560db7642f06156e996034defff/README.md#L14) and check the settings for that revision.
2. Index a small repository, search for fn main and inspect the refresh status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/tgrep) recorded 3570 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-24T07:38:12Z](https://github.com/microsoft/tgrep/commit/c29abaed8b4db560db7642f06156e996034defff).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "tgrep",
    "name": "tgrep",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/tgrep",
    "repo_node_id": "R_kgDOR4-tJA",
    "category": "development",
    "summary": {
      "zh-CN": "为大型源码库构建三元组索引，按正则表达式返回匹配行。",
      "en": "Build a trigram index over source trees and return regex matches."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为大型源码库构建三元组索引，按正则表达式返回匹配行。上游示例或接入说明见 tgrep serve .。",
        "en": "Build a trigram index over source trees and return regex matches. See tgrep serve . in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/tgrep/blob/c29abaed8b4db560db7642f06156e996034defff/README.md#L14"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/tgrep/commit/c29abaed8b4db560db7642f06156e996034defff",
        "occurred_at": "2026-12-24T07:38:12Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/tgrep/blob/c29abaed8b4db560db7642f06156e996034defff/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/tgrep/blob/c29abaed8b4db560db7642f06156e996034defff/README.md#L14"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/tgrep"
      }
    ],
    "ai_profile": {
      "subdomain": "code-search-ast-graph",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "build-trigram-index-over-source-trees-return-regex-matches",
        "developer-tooling"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "tgrep serve ."
    }
  },
  "snapshot": {
    "full_name": "microsoft/tgrep",
    "repo_node_id": "R_kgDOR4-tJA",
    "stargazers_count": 3570,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/tgrep"
  }
}
```

</details>
