# FASTER

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/FASTER](https://github.com/microsoft/FASTER)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 6638 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在应用中嵌入并发键值缓存和持久日志，按键读取状态。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/FASTER/blob/332ea7da532a688acf648ee60c4f63a1caeaf1f7/README.md)了解C/C++接口、技术资料。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 C# + NuGet。

### 使用限制

上游已停止主动维护，建议评估后续项目 Garnet。

### 开始使用

1. 参照 [`Microsoft.FASTER.Core`](https://github.com/microsoft/FASTER/blob/332ea7da532a688acf648ee60c4f63a1caeaf1f7/README.md#L5) 核对所需文件和配置。
2. 写入一小组已知数据，再读回并核对内容。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/FASTER) 在 2026-12-30T14:29:26Z 记录了 6638 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-02T00:35:26Z · commit](https://github.com/microsoft/FASTER/commit/332ea7da532a688acf648ee60c4f63a1caeaf1f7)。

本次为文档复核，未安装或运行上游项目。

## English

Embed concurrent key-value caches and persistent logs to retrieve application state.

### Features

- [Upstream reference](https://github.com/microsoft/FASTER/blob/332ea7da532a688acf648ee60c4f63a1caeaf1f7/README.md) · C/C++ SDK, documentation
- **Inputs and outputs**　text → text

### Requirements

The example uses C# + NuGet.

### Limitations

Upstream has stopped active maintenance and points users to Garnet.

### Getting started

1. Open the upstream instructions at [`Microsoft.FASTER.Core`](https://github.com/microsoft/FASTER/blob/332ea7da532a688acf648ee60c4f63a1caeaf1f7/README.md#L5) and check the settings for that revision.
2. Write a small set of known values and verify them on readback.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/FASTER) recorded 6638 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-02T00:35:26Z](https://github.com/microsoft/FASTER/commit/332ea7da532a688acf648ee60c4f63a1caeaf1f7).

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
    "id": "faster",
    "name": "FASTER",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/FASTER",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDMyNTMwMjA=",
    "category": "data",
    "summary": {
      "zh-CN": "在应用中嵌入并发键值缓存和持久日志，按键读取状态。",
      "en": "Embed concurrent key-value caches and persistent logs to retrieve application state."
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
        "zh-CN": "在应用中嵌入并发键值缓存和持久日志，按键读取状态。上游示例或接入说明见 Microsoft.FASTER.Core。",
        "en": "Embed concurrent key-value caches and persistent logs to retrieve application state. See Microsoft.FASTER.Core in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/FASTER/blob/332ea7da532a688acf648ee60c4f63a1caeaf1f7/README.md#L5"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/FASTER/commit/332ea7da532a688acf648ee60c4f63a1caeaf1f7",
        "occurred_at": "2026-10-02T00:35:26Z",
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
        "url": "https://github.com/microsoft/FASTER/blob/332ea7da532a688acf648ee60c4f63a1caeaf1f7/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/FASTER/blob/332ea7da532a688acf648ee60c4f63a1caeaf1f7/README.md#L5"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/FASTER"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "c-cpp-sdk",
        "documentation-book"
      ],
      "capabilities": [
        "embed-concurrent-key-value-caches-persistent-logs-retrieve-application-stat",
        "data-storage"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/FASTER",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDMyNTMwMjA=",
    "stargazers_count": 6638,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/FASTER"
  }
}
```

</details>
