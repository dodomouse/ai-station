# amplifier

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/amplifier](https://github.com/microsoft/amplifier)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3130 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

在 AI 工作区组织项目，通过桌面或终端与助手协作。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/amplifier/blob/373895535ab94e2499476885fcd9ca06138c210f/README.md)了解桌面应用、命令行。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 macOS、Windows 11 或 Ubuntu。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`Get Amplifier`](https://github.com/microsoft/amplifier/blob/373895535ab94e2499476885fcd9ca06138c210f/README.md#L5) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/amplifier) 在 2026-12-30T14:30:51Z 记录了 3130 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T22:24:52Z · commit](https://github.com/microsoft/amplifier/commit/373895535ab94e2499476885fcd9ca06138c210f)。

本次为文档复核，未安装或运行上游项目。

## English

Organize projects in an AI workspace and interact through desktop or shell.

### Features

- [Upstream reference](https://github.com/microsoft/amplifier/blob/373895535ab94e2499476885fcd9ca06138c210f/README.md) · desktop app, CLI
- **Inputs and outputs**　prompts → text

### Requirements

The example uses macOS, Windows 11 or Ubuntu.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`Get Amplifier`](https://github.com/microsoft/amplifier/blob/373895535ab94e2499476885fcd9ca06138c210f/README.md#L5) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/amplifier) recorded 3130 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T22:24:52Z](https://github.com/microsoft/amplifier/commit/373895535ab94e2499476885fcd9ca06138c210f).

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
    "id": "amplifier",
    "name": "amplifier",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/amplifier",
    "repo_node_id": "R_kgDOPs8RUw",
    "category": "ai",
    "summary": {
      "zh-CN": "在 AI 工作区组织项目，通过桌面或终端与助手协作。",
      "en": "Organize projects in an AI workspace and interact through desktop or shell."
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
        "zh-CN": "在 AI 工作区组织项目，通过桌面或终端与助手协作。上游示例或接入说明见 Get Amplifier。",
        "en": "Organize projects in an AI workspace and interact through desktop or shell. See Get Amplifier in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/amplifier/blob/373895535ab94e2499476885fcd9ca06138c210f/README.md#L5"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/amplifier/commit/373895535ab94e2499476885fcd9ca06138c210f",
        "occurred_at": "2026-12-21T22:24:52Z",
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
        "url": "https://github.com/microsoft/amplifier/blob/373895535ab94e2499476885fcd9ca06138c210f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/amplifier/blob/373895535ab94e2499476885fcd9ca06138c210f/README.md#L5"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/amplifier"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "desktop-app",
        "cli"
      ],
      "capabilities": [
        "organize-projects-ai-workspace-interact-through-desktop-or-shell",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/amplifier",
    "repo_node_id": "R_kgDOPs8RUw",
    "stargazers_count": 3130,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/amplifier"
  }
}
```

</details>
