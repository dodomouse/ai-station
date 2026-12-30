# aws-lambda-dotnet

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-lambda-dotnet](https://github.com/aws/aws-lambda-dotnet)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1667 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

将 .NET 函数打包为 Lambda 应用，处理云端事件。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-lambda-dotnet/blob/1cbfa70fc07e63cd4081e8b675d735ad91fc9950/README.md)了解命令行、技术资料。
- **输入与输出**　源代码 → 二进制文件

### 环境要求

示例使用 .NET + Amazon.Lambda.Tools。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`dotnet tool install -g Amazon.Lambda.Tools`](https://github.com/aws/aws-lambda-dotnet/blob/1cbfa70fc07e63cd4081e8b675d735ad91fc9950/README.md#L65) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-lambda-dotnet) 在 2026-12-30T14:29:18Z 记录了 1667 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T23:31:54Z · commit](https://github.com/aws/aws-lambda-dotnet/commit/1cbfa70fc07e63cd4081e8b675d735ad91fc9950)。

本次为文档复核，未安装或运行上游项目。

## English

Package .NET functions for Lambda and handle service events.

### Features

- [Upstream reference](https://github.com/aws/aws-lambda-dotnet/blob/1cbfa70fc07e63cd4081e8b675d735ad91fc9950/README.md) · CLI, documentation
- **Inputs and outputs**　code → binaries

### Requirements

The example uses .NET + Amazon.Lambda.Tools.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`dotnet tool install -g Amazon.Lambda.Tools`](https://github.com/aws/aws-lambda-dotnet/blob/1cbfa70fc07e63cd4081e8b675d735ad91fc9950/README.md#L65) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-lambda-dotnet) recorded 1667 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T23:31:54Z](https://github.com/aws/aws-lambda-dotnet/commit/1cbfa70fc07e63cd4081e8b675d735ad91fc9950).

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
    "id": "aws-lambda-dotnet",
    "name": "aws-lambda-dotnet",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-lambda-dotnet",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MzUxMDExOQ==",
    "category": "development",
    "summary": {
      "zh-CN": "将 .NET 函数打包为 Lambda 应用，处理云端事件。",
      "en": "Package .NET functions for Lambda and handle service events."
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
        "zh-CN": "将 .NET 函数打包为 Lambda 应用，处理云端事件。上游示例或接入说明见 dotnet tool install -g Amazon.Lambda.Tools。",
        "en": "Package .NET functions for Lambda and handle service events. See dotnet tool install -g Amazon.Lambda.Tools in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-lambda-dotnet/blob/1cbfa70fc07e63cd4081e8b675d735ad91fc9950/README.md#L65"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-lambda-dotnet/commit/1cbfa70fc07e63cd4081e8b675d735ad91fc9950",
        "occurred_at": "2026-12-28T23:31:54Z",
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
        "url": "https://github.com/aws/aws-lambda-dotnet/blob/1cbfa70fc07e63cd4081e8b675d735ad91fc9950/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-lambda-dotnet/blob/1cbfa70fc07e63cd4081e8b675d735ad91fc9950/README.md#L65"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-lambda-dotnet"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli",
        "documentation-book"
      ],
      "capabilities": [
        "package-net-functions-lambda-handle-service-events",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "dotnet tool install -g Amazon.Lambda.Tools"
    }
  },
  "snapshot": {
    "full_name": "aws/aws-lambda-dotnet",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MzUxMDExOQ==",
    "stargazers_count": 1667,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-lambda-dotnet"
  }
}
```

</details>
