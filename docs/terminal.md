# terminal

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/terminal](https://github.com/microsoft/terminal)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 终端与 Shell / Terminal and shell |
| 状态 / Status | 已收录 / Included |
| Star | 105793 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在多标签终端组织开发环境，同时查看命令输出和智能体任务日志。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/terminal/blob/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6/README.md)了解桌面应用、命令行。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Windows + WinGet。

### 使用限制

终端负责承载命令行会话，所需解释器和开发工具需单独安装。

### 开始使用

1. 参照 [`winget install --id Microsoft.WindowsTerminal -e`](https://github.com/microsoft/terminal/blob/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6/README.md#L109) 核对所需文件和配置。
2. 新建两个标签页，分别运行构建命令和测试任务，核对各自的输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/terminal) 在 2026-12-30T14:29:26Z 记录了 105793 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:21:05Z · commit](https://github.com/microsoft/terminal/commit/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6)。

本次为文档复核，未安装或运行上游项目。

## English

Organize command sessions in tabs and monitor development output and agent logs.

### Features

- [Upstream reference](https://github.com/microsoft/terminal/blob/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6/README.md) · desktop app, CLI
- **Inputs and outputs**　text → text

### Requirements

The example uses Windows + WinGet.

### Limitations

Install the shell and development tools separately from the terminal host.

### Getting started

1. Open the upstream instructions at [`winget install --id Microsoft.WindowsTerminal -e`](https://github.com/microsoft/terminal/blob/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6/README.md#L109) and check the settings for that revision.
2. Run a build and a test in separate tabs and inspect the output of each.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/terminal) recorded 105793 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:21:05Z](https://github.com/microsoft/terminal/commit/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6).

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
    "id": "terminal",
    "name": "terminal",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/terminal",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDAwNjA5MTI=",
    "category": "terminal",
    "summary": {
      "zh-CN": "在多标签终端组织开发环境，同时查看命令输出和智能体任务日志。",
      "en": "Organize command sessions in tabs and monitor development output and agent logs."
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
        "zh-CN": "在多标签终端组织开发环境，同时查看命令输出和智能体任务日志。上游示例或接入说明见 winget install --id Microsoft.WindowsTerminal -e。",
        "en": "Organize command sessions in tabs and monitor development output and agent logs. See winget install --id Microsoft.WindowsTerminal -e in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/terminal/blob/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6/README.md#L109"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/terminal/commit/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6",
        "occurred_at": "2026-12-30T14:21:05Z",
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
        "url": "https://github.com/microsoft/terminal/blob/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/terminal/blob/4bb395e319cae4940e1afc0859ecf3a2ffcd88e6/README.md#L109"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/terminal"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "desktop-app",
        "cli"
      ],
      "capabilities": [
        "organize-command-sessions-tabs-monitor-development-output-agent-logs",
        "environment-automation"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "windows"
      ],
      "constraints": [
        "windows-only"
      ],
      "callable_entrypoint": "winget install --id Microsoft.WindowsTerminal -e"
    }
  },
  "snapshot": {
    "full_name": "microsoft/terminal",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDAwNjA5MTI=",
    "stargazers_count": 105793,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/terminal"
  }
}
```

</details>
