# tsyringe

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/tsyringe](https://github.com/microsoft/tsyringe)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6016 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

用装饰器声明依赖关系，通过容器构造 TypeScript 对象。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/tsyringe/blob/78222334f49265ea2874fac2c73284345c1124d9/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 TypeScript + reflect-metadata。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`Example without interfaces`](https://github.com/microsoft/tsyringe/blob/78222334f49265ea2874fac2c73284345c1124d9/README.md#L39) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/tsyringe) 在 2026-12-30T14:29:26Z 记录了 6016 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-07T20:18:03Z · issue](https://github.com/microsoft/tsyringe/issues/289)。

本次为文档复核，未安装或运行上游项目。

## English

Declare dependencies with decorators and resolve TypeScript objects through a container.

### Features

- [Upstream reference](https://github.com/microsoft/tsyringe/blob/78222334f49265ea2874fac2c73284345c1124d9/README.md) · JS/TS SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses TypeScript + reflect-metadata.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`Example without interfaces`](https://github.com/microsoft/tsyringe/blob/78222334f49265ea2874fac2c73284345c1124d9/README.md#L39) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/tsyringe) recorded 6016 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-11-07T20:18:03Z](https://github.com/microsoft/tsyringe/issues/289).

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
    "id": "tsyringe",
    "name": "tsyringe",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/tsyringe",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTEwNDQwNjg=",
    "category": "development",
    "summary": {
      "zh-CN": "用装饰器声明依赖关系，通过容器构造 TypeScript 对象。",
      "en": "Declare dependencies with decorators and resolve TypeScript objects through a container."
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
        "zh-CN": "用装饰器声明依赖关系，通过容器构造 TypeScript 对象。上游示例或接入说明见 Example without interfaces。",
        "en": "Declare dependencies with decorators and resolve TypeScript objects through a container. See Example without interfaces in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/tsyringe/blob/78222334f49265ea2874fac2c73284345c1124d9/README.md#L39"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/microsoft/tsyringe/issues/289",
        "occurred_at": "2026-11-07T20:18:03Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/tsyringe/blob/78222334f49265ea2874fac2c73284345c1124d9/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/tsyringe/blob/78222334f49265ea2874fac2c73284345c1124d9/README.md#L39"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/tsyringe"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "declare-dependencies-decorators-resolve-typescript-objects-through-containe",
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
    "full_name": "microsoft/tsyringe",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTEwNDQwNjg=",
    "stargazers_count": 6016,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/tsyringe"
  }
}
```

</details>
