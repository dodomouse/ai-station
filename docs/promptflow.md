# promptflow

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/promptflow](https://github.com/microsoft/promptflow)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 11305 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

串联提示与 Python 工具，测试聊天流程并比较评测结果。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/README.md)了解命令行、Python接口。
- **输入与输出**　自然语言指令 → 文本 / 表格数据

### 环境要求

示例使用 Python + promptflow-tools。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`pf flow init --flow ./my_chatbot --type chat`](https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/README.md#L66) 核对所需文件和配置。
2. 在生成的 my_chatbot 目录配置连接，输入一轮对话并核对各节点结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/promptflow) 在 2026-12-30T14:29:26Z 记录了 11305 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-19T17:31:45Z · commit](https://github.com/microsoft/promptflow/commit/33a68c9d3cf349d7fdfad1f41969af27543c0406)。

本次为文档复核，未安装或运行上游项目。

## English

Chain prompts and Python tools and evaluate chat flows.

### Features

- [Upstream reference](https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/README.md) · CLI, Python SDK
- **Inputs and outputs**　prompts → text / tables

### Requirements

The example uses Python + promptflow-tools.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`pf flow init --flow ./my_chatbot --type chat`](https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/README.md#L66) and check the settings for that revision.
2. Configure connections in my_chatbot and inspect node outputs for one conversation turn.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/promptflow) recorded 11305 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-19T17:31:45Z](https://github.com/microsoft/promptflow/commit/33a68c9d3cf349d7fdfad1f41969af27543c0406).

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
    "id": "promptflow",
    "name": "promptflow",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/promptflow",
    "repo_node_id": "R_kgDOJ15Eog",
    "category": "ai",
    "summary": {
      "zh-CN": "串联提示与 Python 工具，测试聊天流程并比较评测结果。",
      "en": "Chain prompts and Python tools and evaluate chat flows."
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
        "zh-CN": "串联提示与 Python 工具，测试聊天流程并比较评测结果。上游示例或接入说明见 pf flow init --flow ./my_chatbot --type chat。",
        "en": "Chain prompts and Python tools and evaluate chat flows. See pf flow init --flow ./my_chatbot --type chat in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/README.md#L66"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/promptflow/commit/33a68c9d3cf349d7fdfad1f41969af27543c0406",
        "occurred_at": "2026-10-19T17:31:45Z",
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
        "url": "https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/promptflow/blob/33a68c9d3cf349d7fdfad1f41969af27543c0406/README.md#L66"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/promptflow"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "chain-prompts-python-tools-evaluate-chat-flows",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "pf flow init --flow ./my_chatbot --type chat"
    }
  },
  "snapshot": {
    "full_name": "microsoft/promptflow",
    "repo_node_id": "R_kgDOJ15Eog",
    "stargazers_count": 11305,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/promptflow"
  }
}
```

</details>
