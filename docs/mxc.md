# mxc

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/mxc](https://github.com/microsoft/mxc)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3321 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

为模型生成的程序配置隔离策略，在指定容器后端执行任务。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/mxc/blob/4fc94718fdc1233229be5c2b206a7bed4fff27f8/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Node.js ≥ 24 + npm。

### 使用限制

各系统的隔离后端不同，应逐项核对挂载目录和网络权限。

### 开始使用

1. 参照 [`@microsoft/mxc-sdk/v1`](https://github.com/microsoft/mxc/blob/4fc94718fdc1233229be5c2b206a7bed4fff27f8/README.md#L89) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/mxc) 在 2026-12-30T14:30:51Z 记录了 3321 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T17:52:41Z · commit](https://github.com/microsoft/mxc/commit/4fc94718fdc1233229be5c2b206a7bed4fff27f8)。

本次为文档复核，未安装或运行上游项目。

## English

Choose isolation policies and run generated code through containment backends.

### Features

- [Upstream reference](https://github.com/microsoft/mxc/blob/4fc94718fdc1233229be5c2b206a7bed4fff27f8/README.md) · JS/TS SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses Node.js ≥ 24 + npm.

### Limitations

Containment varies by platform. Review mounts and network permissions per backend.

### Getting started

1. Open the upstream instructions at [`@microsoft/mxc-sdk/v1`](https://github.com/microsoft/mxc/blob/4fc94718fdc1233229be5c2b206a7bed4fff27f8/README.md#L89) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/mxc) recorded 3321 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T17:52:41Z](https://github.com/microsoft/mxc/commit/4fc94718fdc1233229be5c2b206a7bed4fff27f8).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "mxc",
    "name": "mxc",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/mxc",
    "repo_node_id": "R_kgDORKXRjw",
    "category": "development",
    "summary": {
      "zh-CN": "为模型生成的程序配置隔离策略，在指定容器后端执行任务。",
      "en": "Choose isolation policies and run generated code through containment backends."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为模型生成的程序配置隔离策略，在指定容器后端执行任务。上游示例或接入说明见 @microsoft/mxc-sdk/v1。",
        "en": "Choose isolation policies and run generated code through containment backends. See @microsoft/mxc-sdk/v1 in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/mxc/blob/4fc94718fdc1233229be5c2b206a7bed4fff27f8/README.md#L89"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/mxc/commit/4fc94718fdc1233229be5c2b206a7bed4fff27f8",
        "occurred_at": "2026-12-28T17:52:41Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/mxc/blob/4fc94718fdc1233229be5c2b206a7bed4fff27f8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/mxc/blob/4fc94718fdc1233229be5c2b206a7bed4fff27f8/README.md#L89"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/mxc"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "choose-isolation-policies-run-generated-code-through-containment-backends",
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
    "full_name": "microsoft/mxc",
    "repo_node_id": "R_kgDORKXRjw",
    "stargazers_count": 3321,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/mxc"
  }
}
```

</details>
