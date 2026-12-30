# s2n-tls

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/s2n-tls](https://github.com/aws/s2n-tls)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4799 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在 C 应用中创建 TLS 连接，通过库接口协商加密通信。

### 主要功能

- 可从[上游文档](https://github.com/aws/s2n-tls/blob/f916eceb97f8cb298264b1fedfbe6bca9813c9df/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 C + CMake + s2n-tls。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`s2n_connection_new(S2N_SERVER)`](https://github.com/aws/s2n-tls/blob/f916eceb97f8cb298264b1fedfbe6bca9813c9df/README.md#L91) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/s2n-tls) 在 2026-12-30T14:29:18Z 记录了 4799 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T09:05:42Z · commit](https://github.com/aws/s2n-tls/commit/f916eceb97f8cb298264b1fedfbe6bca9813c9df)。

本次为文档复核，未安装或运行上游项目。

## English

Create TLS connections in C applications and negotiate encrypted communication through a library.

### Features

- [Upstream reference](https://github.com/aws/s2n-tls/blob/f916eceb97f8cb298264b1fedfbe6bca9813c9df/README.md) · C/C++ SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses C + CMake + s2n-tls.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`s2n_connection_new(S2N_SERVER)`](https://github.com/aws/s2n-tls/blob/f916eceb97f8cb298264b1fedfbe6bca9813c9df/README.md#L91) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/s2n-tls) recorded 4799 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T09:05:42Z](https://github.com/aws/s2n-tls/commit/f916eceb97f8cb298264b1fedfbe6bca9813c9df).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:47:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "s2n-tls",
    "name": "s2n-tls",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/s2n-tls",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTI4NzA3Ng==",
    "category": "development",
    "summary": {
      "zh-CN": "在 C 应用中创建 TLS 连接，通过库接口协商加密通信。",
      "en": "Create TLS connections in C applications and negotiate encrypted communication through a library."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:47:50Z",
        "en": "2026-12-30T14:47:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 C 应用中创建 TLS 连接，通过库接口协商加密通信。上游示例或接入说明见 s2n_connection_new(S2N_SERVER)。",
        "en": "Create TLS connections in C applications and negotiate encrypted communication through a library. See s2n_connection_new(S2N_SERVER) in the upstream reference."
      },
      "source_url": "https://github.com/aws/s2n-tls/blob/f916eceb97f8cb298264b1fedfbe6bca9813c9df/README.md#L91"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/s2n-tls/commit/f916eceb97f8cb298264b1fedfbe6bca9813c9df",
        "occurred_at": "2026-12-29T09:05:42Z",
        "reviewed_at": "2026-12-30T14:47:50Z",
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
        "url": "https://github.com/aws/s2n-tls/blob/f916eceb97f8cb298264b1fedfbe6bca9813c9df/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/s2n-tls/blob/f916eceb97f8cb298264b1fedfbe6bca9813c9df/README.md#L91"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/s2n-tls"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "create-tls-connections-c-applications-negotiate-encrypted-communication-thr",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/s2n-tls",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTI4NzA3Ng==",
    "stargazers_count": 4799,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/s2n-tls"
  }
}
```

</details>
