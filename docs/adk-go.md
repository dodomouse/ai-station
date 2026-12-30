# ADK for Go

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/adk-go](https://github.com/google/adk-go)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 9150 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

用 Go 定义智能体工作流，编排模型与工具调用。

### 主要功能

- 可从[上游文档](https://github.com/google/adk-go/blob/3ca2e9434d95093d4312631485bd69dc65284341/README.md)了解Go接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Go + Google ADK。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`go get google.golang.org/adk/v2`](https://github.com/google/adk-go/blob/3ca2e9434d95093d4312631485bd69dc65284341/README.md#L49) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/adk-go) 在 2026-12-30T14:29:23Z 记录了 9150 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:30:07Z · commit](https://github.com/google/adk-go/commit/3ca2e9434d95093d4312631485bd69dc65284341)。

本次为文档复核，未安装或运行上游项目。

## English

Define Go agent workflows and orchestrate models and tools.

### Features

- [Upstream reference](https://github.com/google/adk-go/blob/3ca2e9434d95093d4312631485bd69dc65284341/README.md) · Go SDK
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Go + Google ADK.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`go get google.golang.org/adk/v2`](https://github.com/google/adk-go/blob/3ca2e9434d95093d4312631485bd69dc65284341/README.md#L49) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/adk-go) recorded 9150 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:30:07Z](https://github.com/google/adk-go/commit/3ca2e9434d95093d4312631485bd69dc65284341).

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
    "id": "adk-go",
    "name": "ADK for Go",
    "aliases": {
      "zh-CN": [],
      "en": [
        "adk-go"
      ]
    },
    "repository": "google/adk-go",
    "repo_node_id": "R_kgDOOk6zdQ",
    "category": "ai",
    "summary": {
      "zh-CN": "用 Go 定义智能体工作流，编排模型与工具调用。",
      "en": "Define Go agent workflows and orchestrate models and tools."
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
        "zh-CN": "用 Go 定义智能体工作流，编排模型与工具调用。上游示例或接入说明见 go get google.golang.org/adk/v2。",
        "en": "Define Go agent workflows and orchestrate models and tools. See go get google.golang.org/adk/v2 in the upstream reference."
      },
      "source_url": "https://github.com/google/adk-go/blob/3ca2e9434d95093d4312631485bd69dc65284341/README.md#L49"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/adk-go/commit/3ca2e9434d95093d4312631485bd69dc65284341",
        "occurred_at": "2026-12-30T14:30:07Z",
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
        "url": "https://github.com/google/adk-go/blob/3ca2e9434d95093d4312631485bd69dc65284341/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/adk-go/blob/3ca2e9434d95093d4312631485bd69dc65284341/README.md#L49"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/adk-go"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "define-go-agent-workflows-orchestrate-models-tools",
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
      "callable_entrypoint": "go get google.golang.org/adk/v2"
    }
  },
  "snapshot": {
    "full_name": "google/adk-go",
    "repo_node_id": "R_kgDOOk6zdQ",
    "stargazers_count": 9150,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/adk-go"
  }
}
```

</details>
