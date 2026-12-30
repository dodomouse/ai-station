# sandboxed-api

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/sandboxed-api](https://github.com/google/sandboxed-api)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1784 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

为原生库生成隔离接口，将调用放入独立沙箱。

### 主要功能

- 可从[上游文档](https://github.com/google/sandboxed-api/blob/26368500c0018a614f7a91cc73045cefe2b2512c/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Linux + C++ + Bazel。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`bazel`](https://github.com/google/sandboxed-api/blob/26368500c0018a614f7a91cc73045cefe2b2512c/README.md#L58) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/sandboxed-api) 在 2026-12-30T14:30:46Z 记录了 1784 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T17:30:41Z · commit](https://github.com/google/sandboxed-api/commit/26368500c0018a614f7a91cc73045cefe2b2512c)。

本次为文档复核，未安装或运行上游项目。

## English

Generate isolation interfaces and run native library calls in separate sandboxes.

### Features

- [Upstream reference](https://github.com/google/sandboxed-api/blob/26368500c0018a614f7a91cc73045cefe2b2512c/README.md) · C/C++ SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses Linux + C++ + Bazel.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`bazel`](https://github.com/google/sandboxed-api/blob/26368500c0018a614f7a91cc73045cefe2b2512c/README.md#L58) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/sandboxed-api) recorded 1784 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T17:30:41Z](https://github.com/google/sandboxed-api/commit/26368500c0018a614f7a91cc73045cefe2b2512c).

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
    "id": "sandboxed-api",
    "name": "sandboxed-api",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/sandboxed-api",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzQzMTM4NTI=",
    "category": "development",
    "summary": {
      "zh-CN": "为原生库生成隔离接口，将调用放入独立沙箱。",
      "en": "Generate isolation interfaces and run native library calls in separate sandboxes."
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
        "zh-CN": "为原生库生成隔离接口，将调用放入独立沙箱。上游示例或接入说明见 bazel。",
        "en": "Generate isolation interfaces and run native library calls in separate sandboxes. See bazel in the upstream reference."
      },
      "source_url": "https://github.com/google/sandboxed-api/blob/26368500c0018a614f7a91cc73045cefe2b2512c/README.md#L58"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/sandboxed-api/commit/26368500c0018a614f7a91cc73045cefe2b2512c",
        "occurred_at": "2026-12-28T17:30:41Z",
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
        "url": "https://github.com/google/sandboxed-api/blob/26368500c0018a614f7a91cc73045cefe2b2512c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/sandboxed-api/blob/26368500c0018a614f7a91cc73045cefe2b2512c/README.md#L58"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/sandboxed-api"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "generate-isolation-interfaces-run-native-library-calls-separate-sandboxes",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/sandboxed-api",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzQzMTM4NTI=",
    "stargazers_count": 1784,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/sandboxed-api"
  }
}
```

</details>
