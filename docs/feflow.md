# feflow

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/feflow](https://github.com/Tencent/feflow)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1388 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

从命令行查看前端开发环境，管理扩展工具和工程配置。

### 环境要求

示例环境为 Node.js, npm, @feflow/cli。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/feflow/blob/434266cab2418b35e9249823fd952f7e2d89d9e8/README.md)。

### 使用限制

上游已公告计划于 2026-12-31 归档，选用前需确认维护状态。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/feflow/blob/434266cab2418b35e9249823fd952f7e2d89d9e8/README.md#L39)，按示例准备输入和参数。入口为 `fef info`。
2. 用 fef list 核对插件列表，再用 fef help 检查可用命令。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/feflow)于 2026-12-30T14:29:14Z 记录 1388 Star，达到 1,000 Star 的收录门槛。[2026-11-26 的提交](https://github.com/Tencent/feflow/commit/434266cab2418b35e9249823fd952f7e2d89d9e8)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Inspect frontend development settings and manage plugins and project tooling from the command line.

### Requirements

The example uses Node.js, npm, @feflow/cli. See the [project guide at the reviewed revision](https://github.com/Tencent/feflow/blob/434266cab2418b35e9249823fd952f7e2d89d9e8/README.md) for setup details.

### Limitations

Upstream announced an archive date of 2026-12-31. Check maintenance status before adoption.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/feflow/blob/434266cab2418b35e9249823fd952f7e2d89d9e8/README.md#L39) to prepare the inputs and arguments for `fef info`.
2. Review installed extensions with fef list and inspect available commands with fef help.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/feflow) snapshot at 2026-12-30T14:29:14Z recorded 1388 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-26](https://github.com/Tencent/feflow/commit/434266cab2418b35e9249823fd952f7e2d89d9e8) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "feflow",
    "name": "feflow",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/feflow",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4Mzg4NTMwMw==",
    "category": "development",
    "summary": {
      "zh-CN": "从命令行查看前端开发环境，管理扩展工具和工程配置。",
      "en": "Inspect frontend development settings and manage plugins and project tooling from the command line."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从命令行查看前端开发环境，管理扩展工具和工程配置。",
        "en": "Inspect frontend development settings and manage plugins and project tooling from the command line."
      },
      "source_url": "https://github.com/Tencent/feflow/blob/434266cab2418b35e9249823fd952f7e2d89d9e8/README.md#L39"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/feflow/commit/434266cab2418b35e9249823fd952f7e2d89d9e8",
        "occurred_at": "2026-11-26T13:56:30Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/Tencent/feflow/blob/434266cab2418b35e9249823fd952f7e2d89d9e8/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/feflow/blob/434266cab2418b35e9249823fd952f7e2d89d9e8/README.md#L39"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/feflow"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "frontend-tooling",
        "plugin-management"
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
      "callable_entrypoint": "fef info",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/feflow",
    "stargazers_count": 1388,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/feflow",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4Mzg4NTMwMw==",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
