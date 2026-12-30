# go-winio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/go-winio](https://github.com/microsoft/go-winio)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1094 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

在 Go 服务中访问命名管道和文件句柄，实现 Windows 进程通信。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/go-winio/blob/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc/README.md)了解Go接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Windows + Go。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`named pipes`](https://github.com/microsoft/go-winio/blob/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc/README.md#L4) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/go-winio) 在 2026-12-30T14:30:54Z 记录了 1094 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-14T20:01:14Z · commit](https://github.com/microsoft/go-winio/commit/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc)。

本次为文档复核，未安装或运行上游项目。

## English

Access named pipes and file handles from Go for Windows interprocess communication.

### Features

- [Upstream reference](https://github.com/microsoft/go-winio/blob/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc/README.md) · Go SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses Windows + Go.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`named pipes`](https://github.com/microsoft/go-winio/blob/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc/README.md#L4) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/go-winio) recorded 1094 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-14T20:01:14Z](https://github.com/microsoft/go-winio/commit/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:47:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "go-winio",
    "name": "go-winio",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/go-winio",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDc1NDE5Nw==",
    "category": "development",
    "summary": {
      "zh-CN": "在 Go 服务中访问命名管道和文件句柄，实现 Windows 进程通信。",
      "en": "Access named pipes and file handles from Go for Windows interprocess communication."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:47:50Z",
        "en": "2026-12-30T14:47:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 Go 服务中访问命名管道和文件句柄，实现 Windows 进程通信。上游示例或接入说明见 named pipes。",
        "en": "Access named pipes and file handles from Go for Windows interprocess communication. See named pipes in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/go-winio/blob/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc/README.md#L4"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/go-winio/commit/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc",
        "occurred_at": "2026-10-14T20:01:14Z",
        "reviewed_at": "2026-12-30T14:47:50Z",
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
        "url": "https://github.com/microsoft/go-winio/blob/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/go-winio/blob/62629cf958d03fbc744fd4b6ca1ae6a19f5a79dc/README.md#L4"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/go-winio"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "access-named-pipes-file-handles-go-windows-interprocess-communication",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "windows"
      ],
      "constraints": [
        "windows-only"
      ],
      "callable_entrypoint": "named pipes"
    }
  },
  "snapshot": {
    "full_name": "microsoft/go-winio",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDc1NDE5Nw==",
    "stargazers_count": 1094,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/go-winio"
  }
}
```

</details>
