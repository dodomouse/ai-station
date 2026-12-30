# debug-adapter-protocol

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/debug-adapter-protocol](https://github.com/microsoft/debug-adapter-protocol)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1803 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

在编辑器与调试器间交换标准消息，统一断点与执行控制。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/debug-adapter-protocol/blob/331d48971b70b3e5c825760b43e389ca5671d347/README.md)了解技术资料。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 DAP client + adapter。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`debugAdapterProtocol.json`](https://github.com/microsoft/debug-adapter-protocol/blob/331d48971b70b3e5c825760b43e389ca5671d347/README.md#L6) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/debug-adapter-protocol) 在 2026-12-30T14:30:51Z 记录了 1803 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-25T19:23:39Z · commit](https://github.com/microsoft/debug-adapter-protocol/commit/331d48971b70b3e5c825760b43e389ca5671d347)。

本次为文档复核，未安装或运行上游项目。

## English

Exchange standard debugger messages and coordinate breakpoints and execution.

### Features

- [Upstream reference](https://github.com/microsoft/debug-adapter-protocol/blob/331d48971b70b3e5c825760b43e389ca5671d347/README.md) · documentation
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses DAP client + adapter.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`debugAdapterProtocol.json`](https://github.com/microsoft/debug-adapter-protocol/blob/331d48971b70b3e5c825760b43e389ca5671d347/README.md#L6) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/debug-adapter-protocol) recorded 1803 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-25T19:23:39Z](https://github.com/microsoft/debug-adapter-protocol/commit/331d48971b70b3e5c825760b43e389ca5671d347).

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
    "id": "debug-adapter-protocol",
    "name": "debug-adapter-protocol",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/debug-adapter-protocol",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4MDY0MDI0OQ==",
    "category": "development",
    "summary": {
      "zh-CN": "在编辑器与调试器间交换标准消息，统一断点与执行控制。",
      "en": "Exchange standard debugger messages and coordinate breakpoints and execution."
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
        "zh-CN": "在编辑器与调试器间交换标准消息，统一断点与执行控制。上游示例或接入说明见 debugAdapterProtocol.json。",
        "en": "Exchange standard debugger messages and coordinate breakpoints and execution. See debugAdapterProtocol.json in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/debug-adapter-protocol/blob/331d48971b70b3e5c825760b43e389ca5671d347/README.md#L6"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/debug-adapter-protocol/commit/331d48971b70b3e5c825760b43e389ca5671d347",
        "occurred_at": "2026-12-25T19:23:39Z",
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
        "url": "https://github.com/microsoft/debug-adapter-protocol/blob/331d48971b70b3e5c825760b43e389ca5671d347/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/debug-adapter-protocol/blob/331d48971b70b3e5c825760b43e389ca5671d347/README.md#L6"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/debug-adapter-protocol"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "exchange-standard-debugger-messages-coordinate-breakpoints-execution",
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
    "full_name": "microsoft/debug-adapter-protocol",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4MDY0MDI0OQ==",
    "stargazers_count": 1803,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/debug-adapter-protocol"
  }
}
```

</details>
