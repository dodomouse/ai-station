# vscode-languageserver-node

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-languageserver-node](https://github.com/microsoft/vscode-languageserver-node)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1805 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

管理语言服务器中的文档状态，将编辑事件传给分析服务。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-languageserver-node/blob/8c3cad4a1460f9d874e698b595f8875dc3ebd80c/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Node.js + TypeScript。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`new TextDocuments(TextDocument)`](https://github.com/microsoft/vscode-languageserver-node/blob/8c3cad4a1460f9d874e698b595f8875dc3ebd80c/README.md#L345) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-languageserver-node) 在 2026-12-30T14:30:51Z 记录了 1805 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T21:45:46Z · commit](https://github.com/microsoft/vscode-languageserver-node/commit/8c3cad4a1460f9d874e698b595f8875dc3ebd80c)。

本次为文档复核，未安装或运行上游项目。

## English

Maintain document state in language servers and handle editor change events.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-languageserver-node/blob/8c3cad4a1460f9d874e698b595f8875dc3ebd80c/README.md) · JS/TS SDK
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Node.js + TypeScript.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`new TextDocuments(TextDocument)`](https://github.com/microsoft/vscode-languageserver-node/blob/8c3cad4a1460f9d874e698b595f8875dc3ebd80c/README.md#L345) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-languageserver-node) recorded 1805 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T21:45:46Z](https://github.com/microsoft/vscode-languageserver-node/commit/8c3cad4a1460f9d874e698b595f8875dc3ebd80c).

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
    "id": "vscode-languageserver-node",
    "name": "vscode-languageserver-node",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-languageserver-node",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTg2MTc2OA==",
    "category": "development",
    "summary": {
      "zh-CN": "管理语言服务器中的文档状态，将编辑事件传给分析服务。",
      "en": "Maintain document state in language servers and handle editor change events."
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
        "zh-CN": "管理语言服务器中的文档状态，将编辑事件传给分析服务。上游示例或接入说明见 new TextDocuments(TextDocument)。",
        "en": "Maintain document state in language servers and handle editor change events. See new TextDocuments(TextDocument) in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-languageserver-node/blob/8c3cad4a1460f9d874e698b595f8875dc3ebd80c/README.md#L345"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-languageserver-node/commit/8c3cad4a1460f9d874e698b595f8875dc3ebd80c",
        "occurred_at": "2026-12-18T21:45:46Z",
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
        "url": "https://github.com/microsoft/vscode-languageserver-node/blob/8c3cad4a1460f9d874e698b595f8875dc3ebd80c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-languageserver-node/blob/8c3cad4a1460f9d874e698b595f8875dc3ebd80c/README.md#L345"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-languageserver-node"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "maintain-document-state-language-servers-handle-editor-change-events",
        "software-integration"
      ],
      "inputs": [
        "source-code"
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
    "full_name": "microsoft/vscode-languageserver-node",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTg2MTc2OA==",
    "stargazers_count": 1805,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-languageserver-node"
  }
}
```

</details>
