# rushstack

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/rushstack](https://github.com/microsoft/rushstack)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6517 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

编排多包仓库的依赖和构建顺序，统一执行工程任务。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/rushstack/blob/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe/README.md)了解命令行、JS/TS接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Node.js + Rush。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`rushjs.io`](https://github.com/microsoft/rushstack/blob/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe/README.md#L25) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/rushstack) 在 2026-12-30T14:29:26Z 记录了 6517 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T00:51:36Z · commit](https://github.com/microsoft/rushstack/commit/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe)。

本次为文档复核，未安装或运行上游项目。

## English

Coordinate monorepo dependencies and schedule builds across packages.

### Features

- [Upstream reference](https://github.com/microsoft/rushstack/blob/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe/README.md) · CLI, JS/TS SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses Node.js + Rush.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`rushjs.io`](https://github.com/microsoft/rushstack/blob/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe/README.md#L25) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/rushstack) recorded 6517 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T00:51:36Z](https://github.com/microsoft/rushstack/commit/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe).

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
    "id": "rushstack",
    "name": "rushstack",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/rushstack",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2OTYxODkwMg==",
    "category": "development",
    "summary": {
      "zh-CN": "编排多包仓库的依赖和构建顺序，统一执行工程任务。",
      "en": "Coordinate monorepo dependencies and schedule builds across packages."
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
        "zh-CN": "编排多包仓库的依赖和构建顺序，统一执行工程任务。上游示例或接入说明见 rushjs.io。",
        "en": "Coordinate monorepo dependencies and schedule builds across packages. See rushjs.io in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/rushstack/blob/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe/README.md#L25"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/rushstack/commit/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe",
        "occurred_at": "2026-12-30T00:51:36Z",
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
        "url": "https://github.com/microsoft/rushstack/blob/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/rushstack/blob/7f9a2ef73c3a0235ed4db95f3299f40bbd3f6fbe/README.md#L25"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/rushstack"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "coordinate-monorepo-dependencies-schedule-builds-across-packages",
        "developer-tooling"
      ],
      "inputs": [
        "source-code"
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
    "full_name": "microsoft/rushstack",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2OTYxODkwMg==",
    "stargazers_count": 6517,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/rushstack"
  }
}
```

</details>
