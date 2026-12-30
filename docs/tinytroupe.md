# TinyTroupe

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/TinyTroupe](https://github.com/microsoft/TinyTroupe)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 7802 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

定义具有不同人格的模拟角色，在共享环境中观察多轮互动。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/TinyTroupe/blob/8449140d1fef6be67660baff49eb4f68dead0782/README.md)了解Python接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Python + LLM。

### 使用限制

角色反应来自模型生成，不能直接代表真实用户调查。

### 开始使用

1. 参照 [`TinyPerson`](https://github.com/microsoft/TinyTroupe/blob/8449140d1fef6be67660baff49eb4f68dead0782/README.md#L17) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/TinyTroupe) 在 2026-12-30T14:29:26Z 记录了 7802 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-12T23:53:25Z · commit](https://github.com/microsoft/TinyTroupe/commit/8449140d1fef6be67660baff49eb4f68dead0782)。

本次为文档复核，未安装或运行上游项目。

## English

Define simulated personalities and observe multi-turn interactions in a shared environment.

### Features

- [Upstream reference](https://github.com/microsoft/TinyTroupe/blob/8449140d1fef6be67660baff49eb4f68dead0782/README.md) · Python SDK
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Python + LLM.

### Limitations

Model-generated personas cannot establish real user preferences.

### Getting started

1. Open the upstream instructions at [`TinyPerson`](https://github.com/microsoft/TinyTroupe/blob/8449140d1fef6be67660baff49eb4f68dead0782/README.md#L17) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/TinyTroupe) recorded 7802 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-12T23:53:25Z](https://github.com/microsoft/TinyTroupe/commit/8449140d1fef6be67660baff49eb4f68dead0782).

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
    "id": "tinytroupe",
    "name": "TinyTroupe",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/TinyTroupe",
    "repo_node_id": "R_kgDOLk_bfA",
    "category": "ai",
    "summary": {
      "zh-CN": "定义具有不同人格的模拟角色，在共享环境中观察多轮互动。",
      "en": "Define simulated personalities and observe multi-turn interactions in a shared environment."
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
        "zh-CN": "定义具有不同人格的模拟角色，在共享环境中观察多轮互动。上游示例或接入说明见 TinyPerson。",
        "en": "Define simulated personalities and observe multi-turn interactions in a shared environment. See TinyPerson in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/TinyTroupe/blob/8449140d1fef6be67660baff49eb4f68dead0782/README.md#L17"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/TinyTroupe/commit/8449140d1fef6be67660baff49eb4f68dead0782",
        "occurred_at": "2026-12-12T23:53:25Z",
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
        "url": "https://github.com/microsoft/TinyTroupe/blob/8449140d1fef6be67660baff49eb4f68dead0782/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/TinyTroupe/blob/8449140d1fef6be67660baff49eb4f68dead0782/README.md#L17"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/TinyTroupe"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "define-simulated-personalities-observe-multi-turn-interactions-shared-envir",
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
    "full_name": "microsoft/TinyTroupe",
    "repo_node_id": "R_kgDOLk_bfA",
    "stargazers_count": 7802,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/TinyTroupe"
  }
}
```

</details>
