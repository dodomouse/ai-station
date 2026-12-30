# adk-recipes

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/adk-recipes](https://github.com/google/adk-recipes)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 10852 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

复用可执行的 ADK 智能体示例，为零售商品搜索接入工具。

### 主要功能

- 可从[上游文档](https://github.com/google/adk-recipes/blob/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537/README.md)了解技术资料、Python接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Python + ADK。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`contrib/python/retail-product-search`](https://github.com/google/adk-recipes/blob/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537/README.md#L24) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/adk-recipes) 在 2026-12-30T14:29:23Z 记录了 10852 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T05:19:17Z · commit](https://github.com/google/adk-recipes/commit/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537)。

本次为文档复核，未安装或运行上游项目。

## English

Adapt runnable ADK recipes and connect tools for retail product search.

### Features

- [Upstream reference](https://github.com/google/adk-recipes/blob/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537/README.md) · documentation, Python SDK
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Python + ADK.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`contrib/python/retail-product-search`](https://github.com/google/adk-recipes/blob/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537/README.md#L24) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/adk-recipes) recorded 10852 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T05:19:17Z](https://github.com/google/adk-recipes/commit/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537).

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
    "id": "adk-recipes",
    "name": "adk-recipes",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/adk-recipes",
    "repo_node_id": "R_kgDOOSaYTw",
    "category": "ai",
    "summary": {
      "zh-CN": "复用可执行的 ADK 智能体示例，为零售商品搜索接入工具。",
      "en": "Adapt runnable ADK recipes and connect tools for retail product search."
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
        "zh-CN": "复用可执行的 ADK 智能体示例，为零售商品搜索接入工具。上游示例或接入说明见 contrib/python/retail-product-search。",
        "en": "Adapt runnable ADK recipes and connect tools for retail product search. See contrib/python/retail-product-search in the upstream reference."
      },
      "source_url": "https://github.com/google/adk-recipes/blob/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537/README.md#L24"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/adk-recipes/commit/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537",
        "occurred_at": "2026-12-30T05:19:17Z",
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
        "url": "https://github.com/google/adk-recipes/blob/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/adk-recipes/blob/4ffbe25f55ea3f4cfbaf4bd6368215f9fb792537/README.md#L24"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/adk-recipes"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "documentation-book",
        "python-sdk"
      ],
      "capabilities": [
        "adapt-runnable-adk-recipes-connect-tools-retail-product-search",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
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
    "full_name": "google/adk-recipes",
    "repo_node_id": "R_kgDOOSaYTw",
    "stargazers_count": 10852,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/adk-recipes"
  }
}
```

</details>
