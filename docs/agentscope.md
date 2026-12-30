# agentscope

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 38166 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

用 Python 给智能体接入模型、工具与 MCP 服务，在交互控制台观察执行过程。

### 环境要求

示例环境为 Python 3.11+, AgentScope。安装与配置参见[对应版本的项目说明](https://github.com/agentscope-ai/agentscope/blob/818e574b50e29e6336da88c00e70a3e049cb0e19/README.md)。

### 使用限制

示例通过 DASHSCOPE_API_KEY 访问模型，换用其他服务时需同步更换客户端。

### 开始使用

1. 打开[上游用法](https://github.com/agentscope-ai/agentscope/blob/818e574b50e29e6336da88c00e70a3e049cb0e19/README.md#L174)，按示例准备输入和参数。入口为 `await launch_console(agent)`。
2. 先给智能体一个只读任务，对照工具调用记录检查最终回答。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/agentscope-ai/agentscope)于 2026-12-30T14:29:16Z 记录 38166 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/agentscope-ai/agentscope/commit/818e574b50e29e6336da88c00e70a3e049cb0e19)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Connect Python agents to models, tools and MCP services and inspect execution in a console.

### Requirements

The example uses Python 3.11+, AgentScope. See the [project guide at the reviewed revision](https://github.com/agentscope-ai/agentscope/blob/818e574b50e29e6336da88c00e70a3e049cb0e19/README.md) for setup details.

### Limitations

The example reads DASHSCOPE_API_KEY. Change the client when using another provider.

### Getting started

1. Follow the [upstream example](https://github.com/agentscope-ai/agentscope/blob/818e574b50e29e6336da88c00e70a3e049cb0e19/README.md#L174) to prepare the inputs and arguments for `await launch_console(agent)`.
2. Start with a read-only task and trace the final answer back to the tool calls.

### Review and sources

The [GitHub API](https://api.github.com/repos/agentscope-ai/agentscope) snapshot at 2026-12-30T14:29:16Z recorded 38166 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/agentscope-ai/agentscope/commit/818e574b50e29e6336da88c00e70a3e049cb0e19) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "agentscope",
    "name": "agentscope",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "agentscope-ai/agentscope",
    "repo_node_id": "R_kgDOLD3BMA",
    "category": "ai",
    "summary": {
      "zh-CN": "用 Python 给智能体接入模型、工具与 MCP 服务，在交互控制台观察执行过程。",
      "en": "Connect Python agents to models, tools and MCP services and inspect execution in a console."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 Python 给智能体接入模型、工具与 MCP 服务，在交互控制台观察执行过程。",
        "en": "Connect Python agents to models, tools and MCP services and inspect execution in a console."
      },
      "source_url": "https://github.com/agentscope-ai/agentscope/blob/818e574b50e29e6336da88c00e70a3e049cb0e19/README.md#L174"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/agentscope-ai/agentscope/commit/818e574b50e29e6336da88c00e70a3e049cb0e19",
        "occurred_at": "2026-12-29T10:49:20Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/agentscope-ai/agentscope/blob/818e574b50e29e6336da88c00e70a3e049cb0e19/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/agentscope-ai/agentscope/blob/818e574b50e29e6336da88c00e70a3e049cb0e19/README.md#L174"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/agentscope-ai/agentscope"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "agent-development",
        "tool-orchestration"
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
      "callable_entrypoint": "await launch_console(agent)",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "agentscope-ai/agentscope",
    "stargazers_count": 38166,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/agentscope-ai/agentscope",
    "repo_node_id": "R_kgDOLD3BMA",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
