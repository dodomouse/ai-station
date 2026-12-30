# snmalloc

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/snmalloc](https://github.com/microsoft/snmalloc)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1998 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

为多线程程序接入消息传递分配器，管理跨线程内存回收。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/snmalloc/blob/28004f0ef67aef24d2d8a63af9f3e8727abfc283/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 C++ + Linux。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`LD_PRELOAD`](https://github.com/microsoft/snmalloc/blob/28004f0ef67aef24d2d8a63af9f3e8727abfc283/README.md#L5) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/snmalloc) 在 2026-12-30T14:30:51Z 记录了 1998 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-15T13:45:48Z · commit](https://github.com/microsoft/snmalloc/commit/28004f0ef67aef24d2d8a63af9f3e8727abfc283)。

本次为文档复核，未安装或运行上游项目。

## English

Integrate a message-passing allocator and handle cross-thread deallocation.

### Features

- [Upstream reference](https://github.com/microsoft/snmalloc/blob/28004f0ef67aef24d2d8a63af9f3e8727abfc283/README.md) · C/C++ SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses C++ + Linux.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`LD_PRELOAD`](https://github.com/microsoft/snmalloc/blob/28004f0ef67aef24d2d8a63af9f3e8727abfc283/README.md#L5) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/snmalloc) recorded 1998 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-15T13:45:48Z](https://github.com/microsoft/snmalloc/commit/28004f0ef67aef24d2d8a63af9f3e8727abfc283).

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
    "id": "snmalloc",
    "name": "snmalloc",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/snmalloc",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjQ4NzQyODU=",
    "category": "development",
    "summary": {
      "zh-CN": "为多线程程序接入消息传递分配器，管理跨线程内存回收。",
      "en": "Integrate a message-passing allocator and handle cross-thread deallocation."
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
        "zh-CN": "为多线程程序接入消息传递分配器，管理跨线程内存回收。上游示例或接入说明见 LD_PRELOAD。",
        "en": "Integrate a message-passing allocator and handle cross-thread deallocation. See LD_PRELOAD in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/snmalloc/blob/28004f0ef67aef24d2d8a63af9f3e8727abfc283/README.md#L5"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/snmalloc/commit/28004f0ef67aef24d2d8a63af9f3e8727abfc283",
        "occurred_at": "2026-12-15T13:45:48Z",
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
        "url": "https://github.com/microsoft/snmalloc/blob/28004f0ef67aef24d2d8a63af9f3e8727abfc283/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/snmalloc/blob/28004f0ef67aef24d2d8a63af9f3e8727abfc283/README.md#L5"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/snmalloc"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "integrate-message-passing-allocator-handle-cross-thread-deallocation",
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
    "full_name": "microsoft/snmalloc",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjQ4NzQyODU=",
    "stargazers_count": 1998,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/snmalloc"
  }
}
```

</details>
