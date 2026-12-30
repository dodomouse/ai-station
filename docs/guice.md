# guice

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/guice](https://github.com/google/guice)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 12746 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

定义 Java 依赖注入关系，由容器构建对象图。

### 主要功能

- 可从[上游文档](https://github.com/google/guice/blob/140e7c5b20aea956e095247b276439903ed5978e/README.md)了解技术资料。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Java + Guice。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`jakarta.inject`](https://github.com/google/guice/blob/140e7c5b20aea956e095247b276439903ed5978e/README.md#L5) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/guice) 在 2026-12-30T14:29:23Z 记录了 12746 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T20:26:19Z · commit](https://github.com/google/guice/commit/140e7c5b20aea956e095247b276439903ed5978e)。

本次为文档复核，未安装或运行上游项目。

## English

Declare Java dependency bindings and construct object graphs through injection.

### Features

- [Upstream reference](https://github.com/google/guice/blob/140e7c5b20aea956e095247b276439903ed5978e/README.md) · documentation
- **Inputs and outputs**　code → code

### Requirements

The example uses Java + Guice.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`jakarta.inject`](https://github.com/google/guice/blob/140e7c5b20aea956e095247b276439903ed5978e/README.md#L5) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/guice) recorded 12746 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T20:26:19Z](https://github.com/google/guice/commit/140e7c5b20aea956e095247b276439903ed5978e).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "guice",
    "name": "guice",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/guice",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDI3NTU0NQ==",
    "category": "development",
    "summary": {
      "zh-CN": "定义 Java 依赖注入关系，由容器构建对象图。",
      "en": "Declare Java dependency bindings and construct object graphs through injection."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "定义 Java 依赖注入关系，由容器构建对象图。上游示例或接入说明见 jakarta.inject。",
        "en": "Declare Java dependency bindings and construct object graphs through injection. See jakarta.inject in the upstream reference."
      },
      "source_url": "https://github.com/google/guice/blob/140e7c5b20aea956e095247b276439903ed5978e/README.md#L5"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/guice/commit/140e7c5b20aea956e095247b276439903ed5978e",
        "occurred_at": "2026-12-28T20:26:19Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/guice/blob/140e7c5b20aea956e095247b276439903ed5978e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/guice/blob/140e7c5b20aea956e095247b276439903ed5978e/README.md#L5"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/guice"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "declare-java-dependency-bindings-construct-object-graphs-through-injection",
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
    "full_name": "google/guice",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDI3NTU0NQ==",
    "stargazers_count": 12746,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/guice"
  }
}
```

</details>
