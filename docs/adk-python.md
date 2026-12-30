# ADK for Python

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/adk-python](https://github.com/google/adk-python)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 22889 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

用 Python 定义根智能体与工具，从终端运行并评估会话。

### 主要功能

- 可从[上游文档](https://github.com/google/adk-python/blob/c59d01d63b1fa5549a1637be1512047c7167d9eb/README.md)了解命令行、Python接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Python + Google ADK。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`adk run path/to/my_agent`](https://github.com/google/adk-python/blob/c59d01d63b1fa5549a1637be1512047c7167d9eb/README.md#L180) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/adk-python) 在 2026-12-30T14:29:23Z 记录了 22889 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T08:45:18Z · commit](https://github.com/google/adk-python/commit/c59d01d63b1fa5549a1637be1512047c7167d9eb)。

本次为文档复核，未安装或运行上游项目。

## English

Define a Python root agent and run tool-enabled sessions from the terminal.

### Features

- [Upstream reference](https://github.com/google/adk-python/blob/c59d01d63b1fa5549a1637be1512047c7167d9eb/README.md) · CLI, Python SDK
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Python + Google ADK.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`adk run path/to/my_agent`](https://github.com/google/adk-python/blob/c59d01d63b1fa5549a1637be1512047c7167d9eb/README.md#L180) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/adk-python) recorded 22889 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T08:45:18Z](https://github.com/google/adk-python/commit/c59d01d63b1fa5549a1637be1512047c7167d9eb).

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
    "id": "adk-python",
    "name": "ADK for Python",
    "aliases": {
      "zh-CN": [],
      "en": [
        "adk-python"
      ]
    },
    "repository": "google/adk-python",
    "repo_node_id": "R_kgDOOSaYQw",
    "category": "ai",
    "summary": {
      "zh-CN": "用 Python 定义根智能体与工具，从终端运行并评估会话。",
      "en": "Define a Python root agent and run tool-enabled sessions from the terminal."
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
        "zh-CN": "用 Python 定义根智能体与工具，从终端运行并评估会话。上游示例或接入说明见 adk run path/to/my_agent。",
        "en": "Define a Python root agent and run tool-enabled sessions from the terminal. See adk run path/to/my_agent in the upstream reference."
      },
      "source_url": "https://github.com/google/adk-python/blob/c59d01d63b1fa5549a1637be1512047c7167d9eb/README.md#L180"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/adk-python/commit/c59d01d63b1fa5549a1637be1512047c7167d9eb",
        "occurred_at": "2026-12-30T08:45:18Z",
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
        "url": "https://github.com/google/adk-python/blob/c59d01d63b1fa5549a1637be1512047c7167d9eb/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/adk-python/blob/c59d01d63b1fa5549a1637be1512047c7167d9eb/README.md#L180"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/adk-python"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "define-python-root-agent-run-tool-enabled-sessions-terminal",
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
    "full_name": "google/adk-python",
    "repo_node_id": "R_kgDOOSaYQw",
    "stargazers_count": 22889,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/adk-python"
  }
}
```

</details>
