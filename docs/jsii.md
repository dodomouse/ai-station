# jsii

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/jsii](https://github.com/aws/jsii)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2869 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

为 JavaScript 类生成多语言绑定，在 Python、Java 或 .NET 中调用。

### 主要功能

- 可从[上游文档](https://github.com/aws/jsii/blob/18872f03b8e9a6cd168170932a50a331bf90e5b3/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 TypeScript + jsii。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`jsii runtime`](https://github.com/aws/jsii/blob/18872f03b8e9a6cd168170932a50a331bf90e5b3/README.md#L30) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/jsii) 在 2026-12-30T14:29:18Z 记录了 2869 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:57:50Z · commit](https://github.com/aws/jsii/commit/18872f03b8e9a6cd168170932a50a331bf90e5b3)。

本次为文档复核，未安装或运行上游项目。

## English

Generate bindings for JavaScript classes and invoke them from Python, Java or .NET.

### Features

- [Upstream reference](https://github.com/aws/jsii/blob/18872f03b8e9a6cd168170932a50a331bf90e5b3/README.md) · JS/TS SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses TypeScript + jsii.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`jsii runtime`](https://github.com/aws/jsii/blob/18872f03b8e9a6cd168170932a50a331bf90e5b3/README.md#L30) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/jsii) recorded 2869 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:57:50Z](https://github.com/aws/jsii/commit/18872f03b8e9a6cd168170932a50a331bf90e5b3).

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
    "id": "jsii",
    "name": "jsii",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/jsii",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDU4MDI4NDY=",
    "category": "development",
    "summary": {
      "zh-CN": "为 JavaScript 类生成多语言绑定，在 Python、Java 或 .NET 中调用。",
      "en": "Generate bindings for JavaScript classes and invoke them from Python, Java or .NET."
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
        "zh-CN": "为 JavaScript 类生成多语言绑定，在 Python、Java 或 .NET 中调用。上游示例或接入说明见 jsii runtime。",
        "en": "Generate bindings for JavaScript classes and invoke them from Python, Java or .NET. See jsii runtime in the upstream reference."
      },
      "source_url": "https://github.com/aws/jsii/blob/18872f03b8e9a6cd168170932a50a331bf90e5b3/README.md#L30"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/jsii/commit/18872f03b8e9a6cd168170932a50a331bf90e5b3",
        "occurred_at": "2026-12-30T13:57:50Z",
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
        "url": "https://github.com/aws/jsii/blob/18872f03b8e9a6cd168170932a50a331bf90e5b3/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/jsii/blob/18872f03b8e9a6cd168170932a50a331bf90e5b3/README.md#L30"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/jsii"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "generate-bindings-javascript-classes-invoke-them-python-java-or-net",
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
    "full_name": "aws/jsii",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDU4MDI4NDY=",
    "stargazers_count": 2869,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/jsii"
  }
}
```

</details>
