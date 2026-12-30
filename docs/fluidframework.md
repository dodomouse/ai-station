# FluidFramework

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/FluidFramework](https://github.com/microsoft/FluidFramework)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4958 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在协作应用中同步共享数据，让多个客户端实时看到修改。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/FluidFramework/blob/3aefa412350d5c3519a2234772ceae7153a4d71d/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Node.js + pnpm。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`@fluidframework/`](https://github.com/microsoft/FluidFramework/blob/3aefa412350d5c3519a2234772ceae7153a4d71d/README.md#L49) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/FluidFramework) 在 2026-12-30T14:29:26Z 记录了 4958 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T17:56:11Z · commit](https://github.com/microsoft/FluidFramework/commit/3aefa412350d5c3519a2234772ceae7153a4d71d)。

本次为文档复核，未安装或运行上游项目。

## English

Synchronize shared application data and propagate edits across clients.

### Features

- [Upstream reference](https://github.com/microsoft/FluidFramework/blob/3aefa412350d5c3519a2234772ceae7153a4d71d/README.md) · JS/TS SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses Node.js + pnpm.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`@fluidframework/`](https://github.com/microsoft/FluidFramework/blob/3aefa412350d5c3519a2234772ceae7153a4d71d/README.md#L49) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/FluidFramework) recorded 4958 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T17:56:11Z](https://github.com/microsoft/FluidFramework/commit/3aefa412350d5c3519a2234772ceae7153a4d71d).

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
    "id": "fluidframework",
    "name": "FluidFramework",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/FluidFramework",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDM4NDM2Njc=",
    "category": "development",
    "summary": {
      "zh-CN": "在协作应用中同步共享数据，让多个客户端实时看到修改。",
      "en": "Synchronize shared application data and propagate edits across clients."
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
        "zh-CN": "在协作应用中同步共享数据，让多个客户端实时看到修改。上游示例或接入说明见 @fluidframework/。",
        "en": "Synchronize shared application data and propagate edits across clients. See @fluidframework/ in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/FluidFramework/blob/3aefa412350d5c3519a2234772ceae7153a4d71d/README.md#L49"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/FluidFramework/commit/3aefa412350d5c3519a2234772ceae7153a4d71d",
        "occurred_at": "2026-12-29T17:56:11Z",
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
        "url": "https://github.com/microsoft/FluidFramework/blob/3aefa412350d5c3519a2234772ceae7153a4d71d/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/FluidFramework/blob/3aefa412350d5c3519a2234772ceae7153a4d71d/README.md#L49"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/FluidFramework"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "synchronize-shared-application-data-propagate-edits-across-clients",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/FluidFramework",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDM4NDM2Njc=",
    "stargazers_count": 4958,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/FluidFramework"
  }
}
```

</details>
