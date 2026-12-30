# schema-dts

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/schema-dts](https://github.com/google/schema-dts)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1280 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

用 Schema.org 类型约束 JSON-LD，检查网页结构化数据。

### 主要功能

- 可从[上游文档](https://github.com/google/schema-dts/blob/0dc1d1f518af5a727ada9d162c714ddf74710686/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 TypeScript + npm。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`npm install --save-dev schema-dts`](https://github.com/google/schema-dts/blob/0dc1d1f518af5a727ada9d162c714ddf74710686/README.md#L35) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/schema-dts) 在 2026-12-30T14:30:46Z 记录了 1280 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-01T19:13:30Z · commit](https://github.com/google/schema-dts/commit/0dc1d1f518af5a727ada9d162c714ddf74710686)。

本次为文档复核，未安装或运行上游项目。

## English

Type JSON-LD with Schema.org definitions and check structured web metadata.

### Features

- [Upstream reference](https://github.com/google/schema-dts/blob/0dc1d1f518af5a727ada9d162c714ddf74710686/README.md) · JS/TS SDK
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses TypeScript + npm.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`npm install --save-dev schema-dts`](https://github.com/google/schema-dts/blob/0dc1d1f518af5a727ada9d162c714ddf74710686/README.md#L35) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/schema-dts) recorded 1280 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-01T19:13:30Z](https://github.com/google/schema-dts/commit/0dc1d1f518af5a727ada9d162c714ddf74710686).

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
    "id": "schema-dts",
    "name": "schema-dts",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/schema-dts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTk3MzE1MjY=",
    "category": "development",
    "summary": {
      "zh-CN": "用 Schema.org 类型约束 JSON-LD，检查网页结构化数据。",
      "en": "Type JSON-LD with Schema.org definitions and check structured web metadata."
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
        "zh-CN": "用 Schema.org 类型约束 JSON-LD，检查网页结构化数据。上游示例或接入说明见 npm install --save-dev schema-dts。",
        "en": "Type JSON-LD with Schema.org definitions and check structured web metadata. See npm install --save-dev schema-dts in the upstream reference."
      },
      "source_url": "https://github.com/google/schema-dts/blob/0dc1d1f518af5a727ada9d162c714ddf74710686/README.md#L35"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/schema-dts/commit/0dc1d1f518af5a727ada9d162c714ddf74710686",
        "occurred_at": "2026-11-01T19:13:30Z",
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
        "url": "https://github.com/google/schema-dts/blob/0dc1d1f518af5a727ada9d162c714ddf74710686/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/schema-dts/blob/0dc1d1f518af5a727ada9d162c714ddf74710686/README.md#L35"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/schema-dts"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "type-json-ld-schema-org-definitions-check-structured-web-metadata",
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
      "callable_entrypoint": "npm install --save-dev schema-dts"
    }
  },
  "snapshot": {
    "full_name": "google/schema-dts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTk3MzE1MjY=",
    "stargazers_count": 1280,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/schema-dts"
  }
}
```

</details>
