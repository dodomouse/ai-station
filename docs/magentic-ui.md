# MagenticLite

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/magentic-ui](https://github.com/microsoft/magentic-ui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 10147 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

用 MagenticLite 操作浏览器和本地文件，在交互界面审阅执行过程。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/magentic-ui/blob/7904a8396e418295458cc0c8a51000c5e14e73a9/README.md)了解Web界面。
- **输入与输出**　自然语言指令 / 网页 → 文本

### 环境要求

示例使用 macOS 或 Windows WSL，Python 3.12。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`magentic-ui --port 8081`](https://github.com/microsoft/magentic-ui/blob/7904a8396e418295458cc0c8a51000c5e14e73a9/README.md#L74) 核对所需文件和配置。
2. 先在本机界面发起单个网页任务，检查访问记录和生成的文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/magentic-ui) 在 2026-12-30T14:29:26Z 记录了 10147 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-16T20:20:32Z · commit](https://github.com/microsoft/magentic-ui/commit/7904a8396e418295458cc0c8a51000c5e14e73a9)。

本次为文档复核，未安装或运行上游项目。

## English

Run browser and file tasks with MagenticLite and review execution in an interactive interface.

### Features

- [Upstream reference](https://github.com/microsoft/magentic-ui/blob/7904a8396e418295458cc0c8a51000c5e14e73a9/README.md) · web UI
- **Inputs and outputs**　prompts / pages → text

### Requirements

The example uses macOS or Windows WSL with Python 3.12.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`magentic-ui --port 8081`](https://github.com/microsoft/magentic-ui/blob/7904a8396e418295458cc0c8a51000c5e14e73a9/README.md#L74) and check the settings for that revision.
2. Start a single web task in the local interface and review the browsing history and files.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/magentic-ui) recorded 10147 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-16T20:20:32Z](https://github.com/microsoft/magentic-ui/commit/7904a8396e418295458cc0c8a51000c5e14e73a9).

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
    "id": "magentic-ui",
    "name": "MagenticLite",
    "aliases": {
      "zh-CN": [],
      "en": [
        "magentic-ui"
      ]
    },
    "repository": "microsoft/magentic-ui",
    "repo_node_id": "R_kgDOOlAmNA",
    "category": "automation",
    "summary": {
      "zh-CN": "用 MagenticLite 操作浏览器和本地文件，在交互界面审阅执行过程。",
      "en": "Run browser and file tasks with MagenticLite and review execution in an interactive interface."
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
        "zh-CN": "用 MagenticLite 操作浏览器和本地文件，在交互界面审阅执行过程。上游示例或接入说明见 magentic-ui --port 8081。",
        "en": "Run browser and file tasks with MagenticLite and review execution in an interactive interface. See magentic-ui --port 8081 in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/magentic-ui/blob/7904a8396e418295458cc0c8a51000c5e14e73a9/README.md#L74"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/magentic-ui/commit/7904a8396e418295458cc0c8a51000c5e14e73a9",
        "occurred_at": "2026-11-16T20:20:32Z",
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
        "url": "https://github.com/microsoft/magentic-ui/blob/7904a8396e418295458cc0c8a51000c5e14e73a9/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/magentic-ui/blob/7904a8396e418295458cc0c8a51000c5e14e73a9/README.md#L74"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/magentic-ui"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "run-browser-file-tasks-magenticlite-review-execution-interactive-interface",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt",
        "url-webpage"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "macos",
        "windows"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/magentic-ui",
    "repo_node_id": "R_kgDOOlAmNA",
    "stargazers_count": 10147,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/magentic-ui"
  }
}
```

</details>
