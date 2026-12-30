# RulesEngine

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/RulesEngine](https://github.com/microsoft/RulesEngine)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4385 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

从配置加载业务规则，对输入对象执行表达式并返回判定结果。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/RulesEngine/blob/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d/README.md)了解技术资料。
- **输入与输出**　JSON/YAML → 文本

### 环境要求

示例使用 .NET + NuGet。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`ExecuteAllRulesAsync`](https://github.com/microsoft/RulesEngine/blob/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d/README.md#L75) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/RulesEngine) 在 2026-12-30T14:30:51Z 记录了 4385 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:14:08Z · commit](https://github.com/microsoft/RulesEngine/commit/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d)。

本次为文档复核，未安装或运行上游项目。

## English

Load business rules from configuration and evaluate expressions against input objects.

### Features

- [Upstream reference](https://github.com/microsoft/RulesEngine/blob/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d/README.md) · documentation
- **Inputs and outputs**　JSON/YAML → text

### Requirements

The example uses .NET + NuGet.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`ExecuteAllRulesAsync`](https://github.com/microsoft/RulesEngine/blob/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d/README.md#L75) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/RulesEngine) recorded 4385 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:14:08Z](https://github.com/microsoft/RulesEngine/commit/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d).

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
    "id": "rulesengine",
    "name": "RulesEngine",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/RulesEngine",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTk2Mjg3MDg=",
    "category": "development",
    "summary": {
      "zh-CN": "从配置加载业务规则，对输入对象执行表达式并返回判定结果。",
      "en": "Load business rules from configuration and evaluate expressions against input objects."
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
        "zh-CN": "从配置加载业务规则，对输入对象执行表达式并返回判定结果。上游示例或接入说明见 ExecuteAllRulesAsync。",
        "en": "Load business rules from configuration and evaluate expressions against input objects. See ExecuteAllRulesAsync in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/RulesEngine/blob/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d/README.md#L75"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/RulesEngine/commit/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d",
        "occurred_at": "2026-12-30T14:14:08Z",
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
        "url": "https://github.com/microsoft/RulesEngine/blob/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/RulesEngine/blob/355f4e62d435fd0dc0ac1cad16b8e0c9ff114e7d/README.md#L75"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/RulesEngine"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "load-business-rules-configuration-evaluate-expressions-against-input-object",
        "software-integration"
      ],
      "inputs": [
        "json-yaml"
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
    "full_name": "microsoft/RulesEngine",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTk2Mjg3MDg=",
    "stargazers_count": 4385,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/RulesEngine"
  }
}
```

</details>
