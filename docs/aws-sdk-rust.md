# AWS SDK for Rust

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/aws-sdk-rust](https://github.com/awslabs/aws-sdk-rust)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3363 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

把 Smithy 生成的服务客户端集成到 Rust 项目，发送类型化 AWS 请求。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/aws-sdk-rust/blob/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f/README.md)了解Rust库。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Rust + Cargo。

### 使用限制

访问真实 AWS 服务需要凭据、区域和对应权限。请求可能产生费用。

### 开始使用

1. 参照 [`Rust examples`](https://github.com/awslabs/aws-sdk-rust/blob/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f/README.md#L16) 核对所需文件和配置。
2. 用测试账户执行只读请求，检查响应字段与分页信息。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/aws-sdk-rust) 在 2026-12-30T14:29:18Z 记录了 3363 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:26:39Z · commit](https://github.com/awslabs/aws-sdk-rust/commit/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f)。

本次为文档复核，未安装或运行上游项目。

## English

Integrate Smithy-generated service clients in Rust and send typed AWS requests.

### Features

- [Upstream reference](https://github.com/awslabs/aws-sdk-rust/blob/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f/README.md) · Rust crate
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Rust + Cargo.

### Limitations

Live AWS calls need credentials, a region and service permissions. Requests can incur charges.

### Getting started

1. Open the upstream instructions at [`Rust examples`](https://github.com/awslabs/aws-sdk-rust/blob/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f/README.md#L16) and check the settings for that revision.
2. Use a test account for a read-only request and inspect the response fields and pagination.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/aws-sdk-rust) recorded 3363 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:26:39Z](https://github.com/awslabs/aws-sdk-rust/commit/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f).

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
    "id": "aws-sdk-rust",
    "name": "AWS SDK for Rust",
    "aliases": {
      "zh-CN": [],
      "en": [
        "aws-sdk-rust"
      ]
    },
    "repository": "awslabs/aws-sdk-rust",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTcyODQ0NDg=",
    "category": "development",
    "summary": {
      "zh-CN": "把 Smithy 生成的服务客户端集成到 Rust 项目，发送类型化 AWS 请求。",
      "en": "Integrate Smithy-generated service clients in Rust and send typed AWS requests."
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
        "zh-CN": "把 Smithy 生成的服务客户端集成到 Rust 项目，发送类型化 AWS 请求。上游示例或接入说明见 Rust examples。",
        "en": "Integrate Smithy-generated service clients in Rust and send typed AWS requests. See Rust examples in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/aws-sdk-rust/blob/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f/README.md#L16"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/aws-sdk-rust/commit/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f",
        "occurred_at": "2026-12-29T19:26:39Z",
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
        "url": "https://github.com/awslabs/aws-sdk-rust/blob/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/aws-sdk-rust/blob/2a421c59ffe5cc1851fe423bad0e6192f39b9b4f/README.md#L16"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/aws-sdk-rust"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "rust-crate"
      ],
      "capabilities": [
        "integrate-smithy-generated-service-clients-rust-send-typed-aws-requests",
        "aws-service-integration"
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
      "constraints": [
        "online-service-dependent"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "awslabs/aws-sdk-rust",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTcyODQ0NDg=",
    "stargazers_count": 3363,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/aws-sdk-rust"
  }
}
```

</details>
