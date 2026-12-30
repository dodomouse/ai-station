# TypeScript

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/TypeScript](https://github.com/microsoft/TypeScript)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 112276 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

检查 TypeScript 类型，将源码编译成 JavaScript。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/TypeScript/blob/89f33179f4362995cc4a9d523e49493f52127b31/README.md)了解命令行、JS/TS接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Node.js + npm。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`npm install -D typescript`](https://github.com/microsoft/TypeScript/blob/89f33179f4362995cc4a9d523e49493f52127b31/README.md#L17) 核对所需文件和配置。
2. 在项目内安装编译器，给一个有类型标注的变量赋错类型，检查诊断后修正并编译。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/TypeScript) 在 2026-12-30T14:29:26Z 记录了 112276 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T15:39:37Z · commit](https://github.com/microsoft/TypeScript/commit/89f33179f4362995cc4a9d523e49493f52127b31)。

本次为文档复核，未安装或运行上游项目。

## English

Check TypeScript types and compile sources to JavaScript.

### Features

- [Upstream reference](https://github.com/microsoft/TypeScript/blob/89f33179f4362995cc4a9d523e49493f52127b31/README.md) · CLI, JS/TS SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses Node.js + npm.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`npm install -D typescript`](https://github.com/microsoft/TypeScript/blob/89f33179f4362995cc4a9d523e49493f52127b31/README.md#L17) and check the settings for that revision.
2. Install the project compiler, introduce a type mismatch, inspect the diagnostic and compile after correcting it.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/TypeScript) recorded 112276 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T15:39:37Z](https://github.com/microsoft/TypeScript/commit/89f33179f4362995cc4a9d523e49493f52127b31).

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
    "id": "typescript",
    "name": "TypeScript",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/TypeScript",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDkyOTAyNQ==",
    "category": "development",
    "summary": {
      "zh-CN": "检查 TypeScript 类型，将源码编译成 JavaScript。",
      "en": "Check TypeScript types and compile sources to JavaScript."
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
        "zh-CN": "检查 TypeScript 类型，将源码编译成 JavaScript。上游示例或接入说明见 npm install -D typescript。",
        "en": "Check TypeScript types and compile sources to JavaScript. See npm install -D typescript in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/TypeScript/blob/89f33179f4362995cc4a9d523e49493f52127b31/README.md#L17"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/TypeScript/commit/89f33179f4362995cc4a9d523e49493f52127b31",
        "occurred_at": "2026-12-23T15:39:37Z",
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
        "url": "https://github.com/microsoft/TypeScript/blob/89f33179f4362995cc4a9d523e49493f52127b31/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/TypeScript/blob/89f33179f4362995cc4a9d523e49493f52127b31/README.md#L17"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/TypeScript"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "check-typescript-types-compile-sources-javascript",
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
      "callable_entrypoint": "npm install -D typescript"
    }
  },
  "snapshot": {
    "full_name": "microsoft/TypeScript",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDkyOTAyNQ==",
    "stargazers_count": 112276,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/TypeScript"
  }
}
```

</details>
