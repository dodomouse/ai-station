# tcmalloc

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/tcmalloc](https://github.com/google/tcmalloc)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5432 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

给原生服务接入线程缓存分配器，管理高并发内存分配。

### 主要功能

- 可从[上游文档](https://github.com/google/tcmalloc/blob/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 C++ + Bazel。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`malloc()`](https://github.com/google/tcmalloc/blob/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a/README.md#L5) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/tcmalloc) 在 2026-12-30T14:29:23Z 记录了 5432 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T05:50:58Z · commit](https://github.com/google/tcmalloc/commit/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a)。

本次为文档复核，未安装或运行上游项目。

## English

Integrate a thread-caching allocator and handle concurrent memory allocation.

### Features

- [Upstream reference](https://github.com/google/tcmalloc/blob/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a/README.md) · C/C++ SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses C++ + Bazel.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`malloc()`](https://github.com/google/tcmalloc/blob/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a/README.md#L5) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/tcmalloc) recorded 5432 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T05:50:58Z](https://github.com/google/tcmalloc/commit/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a).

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
    "id": "tcmalloc",
    "name": "tcmalloc",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/tcmalloc",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDQwMDk5ODg=",
    "category": "development",
    "summary": {
      "zh-CN": "给原生服务接入线程缓存分配器，管理高并发内存分配。",
      "en": "Integrate a thread-caching allocator and handle concurrent memory allocation."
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
        "zh-CN": "给原生服务接入线程缓存分配器，管理高并发内存分配。上游示例或接入说明见 malloc()。",
        "en": "Integrate a thread-caching allocator and handle concurrent memory allocation. See malloc() in the upstream reference."
      },
      "source_url": "https://github.com/google/tcmalloc/blob/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a/README.md#L5"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/tcmalloc/commit/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a",
        "occurred_at": "2026-12-30T05:50:58Z",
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
        "url": "https://github.com/google/tcmalloc/blob/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/tcmalloc/blob/b6e14190f97a03e70b73b07c9cab7bcd6dbbaa9a/README.md#L5"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/tcmalloc"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "integrate-thread-caching-allocator-handle-concurrent-memory-allocation",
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
    "full_name": "google/tcmalloc",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDQwMDk5ODg=",
    "stargazers_count": 5432,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/tcmalloc"
  }
}
```

</details>
