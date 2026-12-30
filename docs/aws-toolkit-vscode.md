# aws-toolkit-vscode

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-toolkit-vscode](https://github.com/aws/aws-toolkit-vscode)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2000 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在 VS Code 调试 Lambda 函数，检查本地事件处理与日志。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-toolkit-vscode/blob/1a8ac741cf3158d60638ccaa4820f9024a740397/README.md)了解编辑器扩展。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 VS Code + AWS SAM CLI。

### 使用限制

功能取决于编辑器版本和当前工作区配置，扩展还可能需要额外的语言服务。

### 开始使用

1. 参照 [`SAM CLI`](https://github.com/aws/aws-toolkit-vscode/blob/1a8ac741cf3158d60638ccaa4820f9024a740397/README.md#L19) 核对所需文件和配置。
2. 用示例项目打开工作区，触发一次操作并核对改动或诊断。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-toolkit-vscode) 在 2026-12-30T14:29:18Z 记录了 2000 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T10:43:25Z · commit](https://github.com/aws/aws-toolkit-vscode/commit/1a8ac741cf3158d60638ccaa4820f9024a740397)。

本次为文档复核，未安装或运行上游项目。

## English

Debug Lambda functions in VS Code and inspect event handling and logs.

### Features

- [Upstream reference](https://github.com/aws/aws-toolkit-vscode/blob/1a8ac741cf3158d60638ccaa4820f9024a740397/README.md) · IDE extension
- **Inputs and outputs**　code → text

### Requirements

The example uses VS Code + AWS SAM CLI.

### Limitations

Features depend on the editor version and workspace settings. Extensions may need additional language services.

### Getting started

1. Open the upstream instructions at [`SAM CLI`](https://github.com/aws/aws-toolkit-vscode/blob/1a8ac741cf3158d60638ccaa4820f9024a740397/README.md#L19) and check the settings for that revision.
2. Open a sample workspace and inspect the edits or diagnostics from one operation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-toolkit-vscode) recorded 2000 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T10:43:25Z](https://github.com/aws/aws-toolkit-vscode/commit/1a8ac741cf3158d60638ccaa4820f9024a740397).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "aws-toolkit-vscode",
    "name": "aws-toolkit-vscode",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-toolkit-vscode",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDE3NTM0MTk=",
    "category": "development",
    "summary": {
      "zh-CN": "在 VS Code 调试 Lambda 函数，检查本地事件处理与日志。",
      "en": "Debug Lambda functions in VS Code and inspect event handling and logs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 VS Code 调试 Lambda 函数，检查本地事件处理与日志。上游示例或接入说明见 SAM CLI。",
        "en": "Debug Lambda functions in VS Code and inspect event handling and logs. See SAM CLI in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-toolkit-vscode/blob/1a8ac741cf3158d60638ccaa4820f9024a740397/README.md#L19"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-toolkit-vscode/commit/1a8ac741cf3158d60638ccaa4820f9024a740397",
        "occurred_at": "2026-12-30T10:43:25Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/aws/aws-toolkit-vscode/blob/1a8ac741cf3158d60638ccaa4820f9024a740397/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-toolkit-vscode/blob/1a8ac741cf3158d60638ccaa4820f9024a740397/README.md#L19"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-toolkit-vscode"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "ide-plugin"
      ],
      "capabilities": [
        "debug-lambda-functions-vs-code-inspect-event-handling-logs",
        "editor-integration"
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
    "full_name": "aws/aws-toolkit-vscode",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDE3NTM0MTk=",
    "stargazers_count": 2000,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-toolkit-vscode"
  }
}
```

</details>
