# language-server-protocol

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/language-server-protocol](https://github.com/microsoft/language-server-protocol)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 13122 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

统一编辑器与语言服务之间的请求，按源码位置取得悬浮信息。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/language-server-protocol/blob/f0e04f524315ea1e9d431437c6a566abdc1b59cb/_specifications/lsp/3.17/specification.md)了解技术资料。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 LSP 3.17 + JSON-RPC。

### 使用限制

初始化时协商能力，客户端只能依赖服务端声明支持的请求。

### 开始使用

1. 参照 [`textDocument/hover`](https://github.com/microsoft/language-server-protocol/blob/f0e04f524315ea1e9d431437c6a566abdc1b59cb/_specifications/lsp/3.17/specification.md#L391) 核对所需文件和配置。
2. 在初始化时核对服务端能力，然后用文档 URI 和源码位置请求悬浮信息。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/language-server-protocol) 在 2026-12-30T14:29:26Z 记录了 13122 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-16T15:41:31Z · commit](https://github.com/microsoft/language-server-protocol/commit/f0e04f524315ea1e9d431437c6a566abdc1b59cb)。

本次为文档复核，未安装或运行上游项目。

## English

Standardize editor requests and retrieve hover details at a source position.

### Features

- [Upstream reference](https://github.com/microsoft/language-server-protocol/blob/f0e04f524315ea1e9d431437c6a566abdc1b59cb/_specifications/lsp/3.17/specification.md) · documentation
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses LSP 3.17 + JSON-RPC.

### Limitations

Negotiate capabilities at initialization and use requests advertised by the server.

### Getting started

1. Open the upstream instructions at [`textDocument/hover`](https://github.com/microsoft/language-server-protocol/blob/f0e04f524315ea1e9d431437c6a566abdc1b59cb/_specifications/lsp/3.17/specification.md#L391) and check the settings for that revision.
2. Check server capabilities during initialization and request hover information for a document URI and position.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/language-server-protocol) recorded 13122 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-16T15:41:31Z](https://github.com/microsoft/language-server-protocol/commit/f0e04f524315ea1e9d431437c6a566abdc1b59cb).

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
    "id": "language-server-protocol",
    "name": "language-server-protocol",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/language-server-protocol",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTkwNzY0OQ==",
    "category": "development",
    "summary": {
      "zh-CN": "统一编辑器与语言服务之间的请求，按源码位置取得悬浮信息。",
      "en": "Standardize editor requests and retrieve hover details at a source position."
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
        "zh-CN": "统一编辑器与语言服务之间的请求，按源码位置取得悬浮信息。上游示例或接入说明见 textDocument/hover。",
        "en": "Standardize editor requests and retrieve hover details at a source position. See textDocument/hover in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/language-server-protocol/blob/f0e04f524315ea1e9d431437c6a566abdc1b59cb/_specifications/lsp/3.17/specification.md#L391"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/language-server-protocol/commit/f0e04f524315ea1e9d431437c6a566abdc1b59cb",
        "occurred_at": "2026-12-16T15:41:31Z",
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
        "url": "https://github.com/microsoft/language-server-protocol/blob/f0e04f524315ea1e9d431437c6a566abdc1b59cb/_specifications/lsp/3.17/specification.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/language-server-protocol/blob/f0e04f524315ea1e9d431437c6a566abdc1b59cb/_specifications/lsp/3.17/specification.md#L391"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/language-server-protocol"
      }
    ],
    "ai_profile": {
      "subdomain": "code-search-ast-graph",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "standardize-editor-requests-retrieve-hover-details-at-source-position",
        "software-integration"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/language-server-protocol",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTkwNzY0OQ==",
    "stargazers_count": 13122,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/language-server-protocol"
  }
}
```

</details>
