# Agensh

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/Agensh](https://github.com/microsoft/Agensh)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2257 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

将复杂开发任务拆给多个智能体，通过任务链接观察协作进度。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/Agensh/blob/c52a3cd57b49dbaf2a71300323634cce671f222c/README.md)了解智能体技能。
- **输入与输出**　自然语言指令 → 源代码

### 环境要求

示例使用 Linux + Claude Code。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`/agensh`](https://github.com/microsoft/Agensh/blob/c52a3cd57b49dbaf2a71300323634cce671f222c/README.md#L4) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/Agensh) 在 2026-12-30T14:30:51Z 记录了 2257 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T06:14:48Z · commit](https://github.com/microsoft/Agensh/commit/c52a3cd57b49dbaf2a71300323634cce671f222c)。

本次为文档复核，未安装或运行上游项目。

## English

Divide development work across agents and track their progress through task links.

### Features

- [Upstream reference](https://github.com/microsoft/Agensh/blob/c52a3cd57b49dbaf2a71300323634cce671f222c/README.md) · agent skill
- **Inputs and outputs**　prompts → code

### Requirements

The example uses Linux + Claude Code.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`/agensh`](https://github.com/microsoft/Agensh/blob/c52a3cd57b49dbaf2a71300323634cce671f222c/README.md#L4) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/Agensh) recorded 2257 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T06:14:48Z](https://github.com/microsoft/Agensh/commit/c52a3cd57b49dbaf2a71300323634cce671f222c).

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
    "id": "agensh",
    "name": "Agensh",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/Agensh",
    "repo_node_id": "R_kgDOUFjvIA",
    "category": "ai",
    "summary": {
      "zh-CN": "将复杂开发任务拆给多个智能体，通过任务链接观察协作进度。",
      "en": "Divide development work across agents and track their progress through task links."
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
        "zh-CN": "将复杂开发任务拆给多个智能体，通过任务链接观察协作进度。上游示例或接入说明见 /agensh。",
        "en": "Divide development work across agents and track their progress through task links. See /agensh in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/Agensh/blob/c52a3cd57b49dbaf2a71300323634cce671f222c/README.md#L4"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/Agensh/commit/c52a3cd57b49dbaf2a71300323634cce671f222c",
        "occurred_at": "2026-12-30T06:14:48Z",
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
        "url": "https://github.com/microsoft/Agensh/blob/c52a3cd57b49dbaf2a71300323634cce671f222c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/Agensh/blob/c52a3cd57b49dbaf2a71300323634cce671f222c/README.md#L4"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/Agensh"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "divide-development-work-across-agents-track-their-progress-through-task-lin",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/Agensh",
    "repo_node_id": "R_kgDOUFjvIA",
    "stargazers_count": 2257,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/Agensh"
  }
}
```

</details>
