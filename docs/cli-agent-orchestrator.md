# cli-agent-orchestrator

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/cli-agent-orchestrator](https://github.com/awslabs/cli-agent-orchestrator)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2071 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在独立终端会话中协调多个编程助手，分发和跟踪开发任务。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/cli-agent-orchestrator/blob/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85/README.md)了解命令行。
- **输入与输出**　自然语言指令 → 源代码

### 环境要求

示例使用 uv + coding CLIs。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`cao install code_supervisor`](https://github.com/awslabs/cli-agent-orchestrator/blob/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85/README.md#L99) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/cli-agent-orchestrator) 在 2026-12-30T14:29:18Z 记录了 2071 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:21:51Z · commit](https://github.com/awslabs/cli-agent-orchestrator/commit/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85)。

本次为文档复核，未安装或运行上游项目。

## English

Coordinate coding assistants across isolated terminals and track delegated work.

### Features

- [Upstream reference](https://github.com/awslabs/cli-agent-orchestrator/blob/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85/README.md) · CLI
- **Inputs and outputs**　prompts → code

### Requirements

The example uses uv + coding CLIs.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`cao install code_supervisor`](https://github.com/awslabs/cli-agent-orchestrator/blob/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85/README.md#L99) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/cli-agent-orchestrator) recorded 2071 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:21:51Z](https://github.com/awslabs/cli-agent-orchestrator/commit/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "cli-agent-orchestrator",
    "name": "cli-agent-orchestrator",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/cli-agent-orchestrator",
    "repo_node_id": "R_kgDOPUyhNQ",
    "category": "ai",
    "summary": {
      "zh-CN": "在独立终端会话中协调多个编程助手，分发和跟踪开发任务。",
      "en": "Coordinate coding assistants across isolated terminals and track delegated work."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在独立终端会话中协调多个编程助手，分发和跟踪开发任务。上游示例或接入说明见 cao install code_supervisor。",
        "en": "Coordinate coding assistants across isolated terminals and track delegated work. See cao install code_supervisor in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/cli-agent-orchestrator/blob/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85/README.md#L99"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/cli-agent-orchestrator/commit/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85",
        "occurred_at": "2026-12-30T14:21:51Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/awslabs/cli-agent-orchestrator/blob/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/cli-agent-orchestrator/blob/c10c8873ae7feaf4dce9ad0d4a936469f99a9b85/README.md#L99"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/cli-agent-orchestrator"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "coordinate-coding-assistants-across-isolated-terminals-track-delegated-work",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "cao install code_supervisor"
    }
  },
  "snapshot": {
    "full_name": "awslabs/cli-agent-orchestrator",
    "repo_node_id": "R_kgDOPUyhNQ",
    "stargazers_count": 2071,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/cli-agent-orchestrator"
  }
}
```

</details>
