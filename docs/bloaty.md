# bloaty

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/bloaty](https://github.com/google/bloaty)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5593 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

拆解二进制文件体积，按编译单元定位空间占用。

### 主要功能

- 可从[上游文档](https://github.com/google/bloaty/blob/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec/README.md)了解命令行。
- **输入与输出**　二进制文件 → 表格数据

### 环境要求

示例使用 CMake + Bloaty。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`bloaty -d compileunits`](https://github.com/google/bloaty/blob/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec/README.md#L11) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/bloaty) 在 2026-12-30T14:29:23Z 记录了 5593 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T22:37:57Z · commit](https://github.com/google/bloaty/commit/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec)。

本次为文档复核，未安装或运行上游项目。

## English

Break down binary sizes and attribute space usage to compilation units.

### Features

- [Upstream reference](https://github.com/google/bloaty/blob/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec/README.md) · CLI
- **Inputs and outputs**　binaries → tables

### Requirements

The example uses CMake + Bloaty.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`bloaty -d compileunits`](https://github.com/google/bloaty/blob/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec/README.md#L11) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/bloaty) recorded 5593 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T22:37:57Z](https://github.com/google/bloaty/commit/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "bloaty",
    "name": "bloaty",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/bloaty",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MzEwMTU1OA==",
    "category": "development",
    "summary": {
      "zh-CN": "拆解二进制文件体积，按编译单元定位空间占用。",
      "en": "Break down binary sizes and attribute space usage to compilation units."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "拆解二进制文件体积，按编译单元定位空间占用。上游示例或接入说明见 bloaty -d compileunits。",
        "en": "Break down binary sizes and attribute space usage to compilation units. See bloaty -d compileunits in the upstream reference."
      },
      "source_url": "https://github.com/google/bloaty/blob/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec/README.md#L11"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/bloaty/commit/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec",
        "occurred_at": "2026-12-18T22:37:57Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/bloaty/blob/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/bloaty/blob/fc6fbfaba8c187d3d476a8eb99b484f5c6daf4ec/README.md#L11"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/bloaty"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "break-down-binary-sizes-attribute-space-usage-compilation-units",
        "developer-tooling"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/bloaty",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MzEwMTU1OA==",
    "stargazers_count": 5593,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/bloaty"
  }
}
```

</details>
