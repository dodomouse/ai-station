# vscode-docs

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-docs](https://github.com/microsoft/vscode-docs)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 6727 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

学习为 VS Code 任务选择模型与工具，审阅智能体生成的跨文件改动。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-docs/blob/98fd20ed40dfda56a143a4f10fa7f244e70ad07a/docs/agents/overview.md)了解技术资料。
- **输入与输出**　Markdown → 源代码

### 环境要求

示例使用 VS Code + GitHub Copilot。

### 使用限制

各课的示例环境相互独立，先检查所选练习的依赖和服务凭据。

### 开始使用

1. 参照 [`Choose your models, agents, and tools`](https://github.com/microsoft/vscode-docs/blob/98fd20ed40dfda56a143a4f10fa7f244e70ad07a/docs/agents/overview.md#L113) 核对所需文件和配置。
2. 选一个小改动，先限定工具权限，再逐文件核对助手提交的修改建议。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-docs) 在 2026-12-30T14:29:26Z 记录了 6727 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-20T20:52:11Z · commit](https://github.com/microsoft/vscode-docs/commit/98fd20ed40dfda56a143a4f10fa7f244e70ad07a)。

本次为文档复核，未安装或运行上游项目。

## English

Choose models and tools in VS Code and review cross-file edits from coding agents.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-docs/blob/98fd20ed40dfda56a143a4f10fa7f244e70ad07a/docs/agents/overview.md) · documentation
- **Inputs and outputs**　Markdown → code

### Requirements

The example uses VS Code + GitHub Copilot.

### Limitations

Check dependencies and service credentials for the chosen exercise. Lessons can use different environments.

### Getting started

1. Open the upstream instructions at [`Choose your models, agents, and tools`](https://github.com/microsoft/vscode-docs/blob/98fd20ed40dfda56a143a4f10fa7f244e70ad07a/docs/agents/overview.md#L113) and check the settings for that revision.
2. Choose a small edit, limit tool permissions and inspect proposed changes file by file.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-docs) recorded 6727 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-20T20:52:11Z](https://github.com/microsoft/vscode-docs/commit/98fd20ed40dfda56a143a4f10fa7f244e70ad07a).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:51:41Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "vscode-docs",
    "name": "vscode-docs",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-docs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTQ0MzUzOQ==",
    "category": "knowledge",
    "summary": {
      "zh-CN": "学习为 VS Code 任务选择模型与工具，审阅智能体生成的跨文件改动。",
      "en": "Choose models and tools in VS Code and review cross-file edits from coding agents."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:51:41Z",
        "en": "2026-12-30T14:51:41Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "学习为 VS Code 任务选择模型与工具，审阅智能体生成的跨文件改动。上游示例或接入说明见 Choose your models, agents, and tools。",
        "en": "Choose models and tools in VS Code and review cross-file edits from coding agents. See Choose your models, agents, and tools in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-docs/blob/98fd20ed40dfda56a143a4f10fa7f244e70ad07a/docs/agents/overview.md#L113"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-docs/commit/98fd20ed40dfda56a143a4f10fa7f244e70ad07a",
        "occurred_at": "2026-12-20T20:52:11Z",
        "reviewed_at": "2026-12-30T14:51:41Z",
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
        "url": "https://github.com/microsoft/vscode-docs/blob/98fd20ed40dfda56a143a4f10fa7f244e70ad07a/docs/agents/overview.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-docs/blob/98fd20ed40dfda56a143a4f10fa7f244e70ad07a/docs/agents/overview.md#L113"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-docs"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "choose-models-tools-vs-code-review-cross-file-edits-coding-agents",
        "guided-programming-exercises"
      ],
      "inputs": [
        "markdown"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/vscode-docs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTQ0MzUzOQ==",
    "stargazers_count": 6727,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-docs"
  }
}
```

</details>
