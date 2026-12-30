# typespec

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/typespec](https://github.com/microsoft/typespec)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5993 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

声明服务接口与数据模型，编译生成 OpenAPI 规范。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/typespec/blob/cb4d0c474e903e97153f29b16d11339674a636f4/README.md)了解命令行。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Node.js + TypeSpec。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`tsp compile main.tsp --emit @typespec/openapi3`](https://github.com/microsoft/typespec/blob/cb4d0c474e903e97153f29b16d11339674a636f4/README.md#L88) 核对所需文件和配置。
2. 用一个只读路由编译 main.tsp，检查 OpenAPI 文档里的请求和响应类型。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/typespec) 在 2026-12-30T14:29:26Z 记录了 5993 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T21:41:42Z · commit](https://github.com/microsoft/typespec/commit/cb4d0c474e903e97153f29b16d11339674a636f4)。

本次为文档复核，未安装或运行上游项目。

## English

Declare service interfaces and compile data models into OpenAPI specifications.

### Features

- [Upstream reference](https://github.com/microsoft/typespec/blob/cb4d0c474e903e97153f29b16d11339674a636f4/README.md) · CLI
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Node.js + TypeSpec.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`tsp compile main.tsp --emit @typespec/openapi3`](https://github.com/microsoft/typespec/blob/cb4d0c474e903e97153f29b16d11339674a636f4/README.md#L88) and check the settings for that revision.
2. Compile main.tsp with a read-only route and check request and response types in the OpenAPI document.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/typespec) recorded 5993 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T21:41:42Z](https://github.com/microsoft/typespec/commit/cb4d0c474e903e97153f29b16d11339674a636f4).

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
    "id": "typespec",
    "name": "typespec",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/typespec",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODE4NTcyMjY=",
    "category": "development",
    "summary": {
      "zh-CN": "声明服务接口与数据模型，编译生成 OpenAPI 规范。",
      "en": "Declare service interfaces and compile data models into OpenAPI specifications."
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
        "zh-CN": "声明服务接口与数据模型，编译生成 OpenAPI 规范。上游示例或接入说明见 tsp compile main.tsp --emit @typespec/openapi3。",
        "en": "Declare service interfaces and compile data models into OpenAPI specifications. See tsp compile main.tsp --emit @typespec/openapi3 in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/typespec/blob/cb4d0c474e903e97153f29b16d11339674a636f4/README.md#L88"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/typespec/commit/cb4d0c474e903e97153f29b16d11339674a636f4",
        "occurred_at": "2026-12-29T21:41:42Z",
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
        "url": "https://github.com/microsoft/typespec/blob/cb4d0c474e903e97153f29b16d11339674a636f4/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/typespec/blob/cb4d0c474e903e97153f29b16d11339674a636f4/README.md#L88"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/typespec"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "declare-service-interfaces-compile-data-models-openapi-specifications",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "tsp compile main.tsp --emit @typespec/openapi3"
    }
  },
  "snapshot": {
    "full_name": "microsoft/typespec",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODE4NTcyMjY=",
    "stargazers_count": 5993,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/typespec"
  }
}
```

</details>
