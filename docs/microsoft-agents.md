# Microsoft 365 Agents SDK

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/Agents](https://github.com/microsoft/Agents)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1135 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

为多个对话渠道接入智能体，处理会话事件和答复。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/Agents/blob/5457edb9e25900b261b402e0a6858a58caa52bea/README.md)了解JS/TS接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 JavaScript + Microsoft 365 Agents SDK。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`agents-for-js`](https://github.com/microsoft/Agents/blob/5457edb9e25900b261b402e0a6858a58caa52bea/README.md#L27) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/Agents) 在 2026-12-30T14:30:54Z 记录了 1135 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T19:55:17Z · commit](https://github.com/microsoft/Agents/commit/5457edb9e25900b261b402e0a6858a58caa52bea)。

本次为文档复核，未安装或运行上游项目。

## English

Integrate agents with messaging channels and handle conversation events.

### Features

- [Upstream reference](https://github.com/microsoft/Agents/blob/5457edb9e25900b261b402e0a6858a58caa52bea/README.md) · JS/TS SDK
- **Inputs and outputs**　prompts → text

### Requirements

The example uses JavaScript + Microsoft 365 Agents SDK.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`agents-for-js`](https://github.com/microsoft/Agents/blob/5457edb9e25900b261b402e0a6858a58caa52bea/README.md#L27) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/Agents) recorded 1135 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T19:55:17Z](https://github.com/microsoft/Agents/commit/5457edb9e25900b261b402e0a6858a58caa52bea).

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
    "id": "microsoft-agents",
    "name": "Microsoft 365 Agents SDK",
    "aliases": {
      "zh-CN": [],
      "en": [
        "Agents"
      ]
    },
    "repository": "microsoft/Agents",
    "repo_node_id": "R_kgDONKZSiw",
    "category": "ai",
    "summary": {
      "zh-CN": "为多个对话渠道接入智能体，处理会话事件和答复。",
      "en": "Integrate agents with messaging channels and handle conversation events."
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
        "zh-CN": "为多个对话渠道接入智能体，处理会话事件和答复。上游示例或接入说明见 agents-for-js。",
        "en": "Integrate agents with messaging channels and handle conversation events. See agents-for-js in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/Agents/blob/5457edb9e25900b261b402e0a6858a58caa52bea/README.md#L27"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/Agents/commit/5457edb9e25900b261b402e0a6858a58caa52bea",
        "occurred_at": "2026-12-28T19:55:17Z",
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
        "url": "https://github.com/microsoft/Agents/blob/5457edb9e25900b261b402e0a6858a58caa52bea/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/Agents/blob/5457edb9e25900b261b402e0a6858a58caa52bea/README.md#L27"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/Agents"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "integrate-agents-messaging-channels-handle-conversation-events",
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
    "full_name": "microsoft/Agents",
    "repo_node_id": "R_kgDONKZSiw",
    "stargazers_count": 1135,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/Agents"
  }
}
```

</details>
