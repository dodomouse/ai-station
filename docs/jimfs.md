# jimfs

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/jimfs](https://github.com/google/jimfs)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2567 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在内存中模拟文件系统，隔离 Java 文件操作测试。

### 主要功能

- 可从[上游文档](https://github.com/google/jimfs/blob/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13/README.md)了解技术资料。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Java + Jimfs。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`Jimfs`](https://github.com/google/jimfs/blob/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13/README.md#L1) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/jimfs) 在 2026-12-30T14:30:46Z 记录了 2567 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T22:02:50Z · commit](https://github.com/google/jimfs/commit/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13)。

本次为文档复核，未安装或运行上游项目。

## English

Create in-memory file systems and isolate Java file handling tests.

### Features

- [Upstream reference](https://github.com/google/jimfs/blob/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13/README.md) · documentation
- **Inputs and outputs**　code → code

### Requirements

The example uses Java + Jimfs.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`Jimfs`](https://github.com/google/jimfs/blob/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13/README.md#L1) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/jimfs) recorded 2567 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T22:02:50Z](https://github.com/google/jimfs/commit/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "jimfs",
    "name": "jimfs",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/jimfs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzc0NTEyNA==",
    "category": "development",
    "summary": {
      "zh-CN": "在内存中模拟文件系统，隔离 Java 文件操作测试。",
      "en": "Create in-memory file systems and isolate Java file handling tests."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在内存中模拟文件系统，隔离 Java 文件操作测试。上游示例或接入说明见 Jimfs。",
        "en": "Create in-memory file systems and isolate Java file handling tests. See Jimfs in the upstream reference."
      },
      "source_url": "https://github.com/google/jimfs/blob/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13/README.md#L1"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/jimfs/commit/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13",
        "occurred_at": "2026-12-21T22:02:50Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/jimfs/blob/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/jimfs/blob/00c9adc85be0ebe62fdfef785ef1ac9df68ffa13/README.md#L1"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/jimfs"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "create-memory-file-systems-isolate-java-file-handling-tests",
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
    "full_name": "google/jimfs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzc0NTEyNA==",
    "stargazers_count": 2567,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/jimfs"
  }
}
```

</details>
