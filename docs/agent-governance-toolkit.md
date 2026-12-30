# Agent Governance Toolkit

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6877 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

为智能体操作应用策略，依据规则判断工具调用是否允许。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/agent-governance-toolkit/blob/fff735d1c5ca1b9e8d6b954ff909466e76980f53/README.md)了解Python接口、JS/TS接口。
- **输入与输出**　JSON/YAML → 文本

### 环境要求

示例使用 Python + AgentMesh。

### 使用限制

策略只约束接入检查的调用路径，需分别验证允许和拒绝两类样例。

### 开始使用

1. 参照 [`from agentmesh.governance import govern`](https://github.com/microsoft/agent-governance-toolkit/blob/fff735d1c5ca1b9e8d6b954ff909466e76980f53/README.md#L94) 核对所需文件和配置。
2. 为一个模拟操作分别设置允许与拒绝规则，检查两种决策。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/agent-governance-toolkit) 在 2026-12-30T14:29:26Z 记录了 6877 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T00:30:32Z · commit](https://github.com/microsoft/agent-governance-toolkit/commit/fff735d1c5ca1b9e8d6b954ff909466e76980f53)。

本次为文档复核，未安装或运行上游项目。

## English

Apply policies to agent actions and check whether tool calls are allowed.

### Features

- [Upstream reference](https://github.com/microsoft/agent-governance-toolkit/blob/fff735d1c5ca1b9e8d6b954ff909466e76980f53/README.md) · Python SDK, JS/TS SDK
- **Inputs and outputs**　JSON/YAML → text

### Requirements

The example uses Python + AgentMesh.

### Limitations

Policies cover instrumented paths. Test both allowed and denied cases.

### Getting started

1. Open the upstream instructions at [`from agentmesh.governance import govern`](https://github.com/microsoft/agent-governance-toolkit/blob/fff735d1c5ca1b9e8d6b954ff909466e76980f53/README.md#L94) and check the settings for that revision.
2. Apply allow and deny rules to a mock action and compare the decisions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/agent-governance-toolkit) recorded 6877 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T00:30:32Z](https://github.com/microsoft/agent-governance-toolkit/commit/fff735d1c5ca1b9e8d6b954ff909466e76980f53).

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
    "id": "agent-governance-toolkit",
    "name": "Agent Governance Toolkit",
    "aliases": {
      "zh-CN": [],
      "en": [
        "agent-governance-toolkit"
      ]
    },
    "repository": "microsoft/agent-governance-toolkit",
    "repo_node_id": "R_kgDORc2-Kw",
    "category": "ai",
    "summary": {
      "zh-CN": "为智能体操作应用策略，依据规则判断工具调用是否允许。",
      "en": "Apply policies to agent actions and check whether tool calls are allowed."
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
        "zh-CN": "为智能体操作应用策略，依据规则判断工具调用是否允许。上游示例或接入说明见 from agentmesh.governance import govern。",
        "en": "Apply policies to agent actions and check whether tool calls are allowed. See from agentmesh.governance import govern in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/agent-governance-toolkit/blob/fff735d1c5ca1b9e8d6b954ff909466e76980f53/README.md#L94"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/agent-governance-toolkit/commit/fff735d1c5ca1b9e8d6b954ff909466e76980f53",
        "occurred_at": "2026-12-23T00:30:32Z",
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
        "url": "https://github.com/microsoft/agent-governance-toolkit/blob/fff735d1c5ca1b9e8d6b954ff909466e76980f53/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/agent-governance-toolkit/blob/fff735d1c5ca1b9e8d6b954ff909466e76980f53/README.md#L94"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/agent-governance-toolkit"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "python-sdk",
        "js-ts-sdk"
      ],
      "capabilities": [
        "apply-policies-agent-actions-check-whether-tool-calls-are-allowed",
        "model-evaluation"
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
      "callable_entrypoint": "from agentmesh.governance import govern"
    }
  },
  "snapshot": {
    "full_name": "microsoft/agent-governance-toolkit",
    "repo_node_id": "R_kgDORc2-Kw",
    "stargazers_count": 6877,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/agent-governance-toolkit"
  }
}
```

</details>
