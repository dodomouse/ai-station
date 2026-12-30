# mimalloc

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/mimalloc](https://github.com/microsoft/mimalloc)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 13675 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在原生程序中替换内存分配器，控制堆内存分配与释放。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/mimalloc/blob/2ee7ccfd8929cb22178d678b9855fdf1b10327b0/readme.md)了解C/C++接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 C/C++ + CMake。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`mi_malloc`](https://github.com/microsoft/mimalloc/blob/2ee7ccfd8929cb22178d678b9855fdf1b10327b0/readme.md#L105) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/mimalloc) 在 2026-12-30T14:29:26Z 记录了 13675 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T00:15:49Z · commit](https://github.com/microsoft/mimalloc/commit/2ee7ccfd8929cb22178d678b9855fdf1b10327b0)。

本次为文档复核，未安装或运行上游项目。

## English

Replace the native memory allocator and manage heap allocation and release.

### Features

- [Upstream reference](https://github.com/microsoft/mimalloc/blob/2ee7ccfd8929cb22178d678b9855fdf1b10327b0/readme.md) · C/C++ SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses C/C++ + CMake.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`mi_malloc`](https://github.com/microsoft/mimalloc/blob/2ee7ccfd8929cb22178d678b9855fdf1b10327b0/readme.md#L105) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/mimalloc) recorded 13675 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T00:15:49Z](https://github.com/microsoft/mimalloc/commit/2ee7ccfd8929cb22178d678b9855fdf1b10327b0).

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
    "id": "mimalloc",
    "name": "mimalloc",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/mimalloc",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTI4MDUzMzU=",
    "category": "development",
    "summary": {
      "zh-CN": "在原生程序中替换内存分配器，控制堆内存分配与释放。",
      "en": "Replace the native memory allocator and manage heap allocation and release."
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
        "zh-CN": "在原生程序中替换内存分配器，控制堆内存分配与释放。上游示例或接入说明见 mi_malloc。",
        "en": "Replace the native memory allocator and manage heap allocation and release. See mi_malloc in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/mimalloc/blob/2ee7ccfd8929cb22178d678b9855fdf1b10327b0/readme.md#L105"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/mimalloc/commit/2ee7ccfd8929cb22178d678b9855fdf1b10327b0",
        "occurred_at": "2026-12-23T00:15:49Z",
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
        "url": "https://github.com/microsoft/mimalloc/blob/2ee7ccfd8929cb22178d678b9855fdf1b10327b0/readme.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/mimalloc/blob/2ee7ccfd8929cb22178d678b9855fdf1b10327b0/readme.md#L105"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/mimalloc"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "replace-native-memory-allocator-manage-heap-allocation-release",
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
    "full_name": "microsoft/mimalloc",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTI4MDUzMzU=",
    "stargazers_count": 13675,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/mimalloc"
  }
}
```

</details>
