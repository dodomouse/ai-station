# llrt

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/llrt](https://github.com/awslabs/llrt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 8882 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

使用轻量 JavaScript 运行时执行无服务器函数，减少启动开销。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/llrt/blob/4f57744339cd4ab8ab9e70443b178e0895f713d0/README.md)了解命令行、JS/TS接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Rust + Cargo + JavaScript。

### 使用限制

运行时仍处实验阶段，需逐项检查应用依赖的 Node.js API。

### 开始使用

1. 参照 [`cargo install llrt`](https://github.com/awslabs/llrt/blob/4f57744339cd4ab8ab9e70443b178e0895f713d0/README.md#L25) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/llrt) 在 2026-12-30T14:29:18Z 记录了 8882 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T21:13:46Z · commit](https://github.com/awslabs/llrt/commit/4f57744339cd4ab8ab9e70443b178e0895f713d0)。

本次为文档复核，未安装或运行上游项目。

## English

Execute serverless functions with a lightweight JavaScript runtime designed for low startup cost.

### Features

- [Upstream reference](https://github.com/awslabs/llrt/blob/4f57744339cd4ab8ab9e70443b178e0895f713d0/README.md) · CLI, JS/TS SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses Rust + Cargo + JavaScript.

### Limitations

The runtime is experimental. Check each required Node.js API for compatibility.

### Getting started

1. Open the upstream instructions at [`cargo install llrt`](https://github.com/awslabs/llrt/blob/4f57744339cd4ab8ab9e70443b178e0895f713d0/README.md#L25) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/llrt) recorded 8882 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T21:13:46Z](https://github.com/awslabs/llrt/commit/4f57744339cd4ab8ab9e70443b178e0895f713d0).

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
    "id": "llrt",
    "name": "llrt",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/llrt",
    "repo_node_id": "R_kgDOKWAQIg",
    "category": "development",
    "summary": {
      "zh-CN": "使用轻量 JavaScript 运行时执行无服务器函数，减少启动开销。",
      "en": "Execute serverless functions with a lightweight JavaScript runtime designed for low startup cost."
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
        "zh-CN": "使用轻量 JavaScript 运行时执行无服务器函数，减少启动开销。上游示例或接入说明见 cargo install llrt。",
        "en": "Execute serverless functions with a lightweight JavaScript runtime designed for low startup cost. See cargo install llrt in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/llrt/blob/4f57744339cd4ab8ab9e70443b178e0895f713d0/README.md#L25"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/llrt/commit/4f57744339cd4ab8ab9e70443b178e0895f713d0",
        "occurred_at": "2026-12-28T21:13:46Z",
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
        "url": "https://github.com/awslabs/llrt/blob/4f57744339cd4ab8ab9e70443b178e0895f713d0/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/llrt/blob/4f57744339cd4ab8ab9e70443b178e0895f713d0/README.md#L25"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/llrt"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "execute-serverless-functions-lightweight-javascript-runtime-designed-low-st",
        "software-integration"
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
      "callable_entrypoint": "cargo install llrt"
    }
  },
  "snapshot": {
    "full_name": "awslabs/llrt",
    "repo_node_id": "R_kgDOKWAQIg",
    "stargazers_count": 8882,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/llrt"
  }
}
```

</details>
