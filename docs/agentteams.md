# AgentTeams

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[agentscope-ai/AgentTeams](https://github.com/agentscope-ai/AgentTeams)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6454 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

由管理智能体分派任务，在共享工作区跟踪多个执行者的消息、文件和任务回放。

### 环境要求

示例环境为 Docker, Make, AgentTeams。安装与配置参见[对应版本的项目说明](https://github.com/agentscope-ai/AgentTeams/blob/f07c3495bebde96b161316fa3f6579e7f3b43900/README.md)。

### 使用限制

先部署管理与工作容器并配置模型，回放命令需提供 TASK 参数。

### 开始使用

1. 打开[上游用法](https://github.com/agentscope-ai/AgentTeams/blob/f07c3495bebde96b161316fa3f6579e7f3b43900/README.md#L502)，按示例准备输入和参数。入口为 `make replay`。
2. 给一个测试成员分配只读任务，逐项核对消息历史、执行过程与返回文件。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/agentscope-ai/AgentTeams)于 2026-12-30T14:29:16Z 记录 6454 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/agentscope-ai/AgentTeams/commit/f07c3495bebde96b161316fa3f6579e7f3b43900)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Delegate tasks to workers and inspect shared files, conversations and task replays in a managed agent team.

### Requirements

The example uses Docker, Make, AgentTeams. See the [project guide at the reviewed revision](https://github.com/agentscope-ai/AgentTeams/blob/f07c3495bebde96b161316fa3f6579e7f3b43900/README.md) for setup details.

### Limitations

Deploy the manager and worker containers and configure a model before passing TASK to the replay command.

### Getting started

1. Follow the [upstream example](https://github.com/agentscope-ai/AgentTeams/blob/f07c3495bebde96b161316fa3f6579e7f3b43900/README.md#L502) to prepare the inputs and arguments for `make replay`.
2. Give one worker a read-only task and review its message history, actions and returned files.

### Review and sources

The [GitHub API](https://api.github.com/repos/agentscope-ai/AgentTeams) snapshot at 2026-12-30T14:29:16Z recorded 6454 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/agentscope-ai/AgentTeams/commit/f07c3495bebde96b161316fa3f6579e7f3b43900) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "agentteams",
    "name": "AgentTeams",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "agentscope-ai/AgentTeams",
    "repo_node_id": "R_kgDORVdxmQ",
    "category": "ai",
    "summary": {
      "zh-CN": "由管理智能体分派任务，在共享工作区跟踪多个执行者的消息、文件和任务回放。",
      "en": "Delegate tasks to workers and inspect shared files, conversations and task replays in a managed agent team."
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
        "zh-CN": "由管理智能体分派任务，在共享工作区跟踪多个执行者的消息、文件和任务回放。",
        "en": "Delegate tasks to workers and inspect shared files, conversations and task replays in a managed agent team."
      },
      "source_url": "https://github.com/agentscope-ai/AgentTeams/blob/f07c3495bebde96b161316fa3f6579e7f3b43900/README.md#L502"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/agentscope-ai/AgentTeams/commit/f07c3495bebde96b161316fa3f6579e7f3b43900",
        "occurred_at": "2026-12-30T14:04:11Z",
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
        "url": "https://github.com/agentscope-ai/AgentTeams/blob/f07c3495bebde96b161316fa3f6579e7f3b43900/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/agentscope-ai/AgentTeams/blob/f07c3495bebde96b161316fa3f6579e7f3b43900/README.md#L502"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/agentscope-ai/AgentTeams"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "docker-service",
        "web-ui"
      ],
      "capabilities": [
        "multi-agent-collaboration",
        "task-replay"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "docker"
      ],
      "callable_entrypoint": "make replay",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "agentscope-ai/AgentTeams",
    "stargazers_count": 6454,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/agentscope-ai/AgentTeams",
    "repo_node_id": "R_kgDORVdxmQ",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
