# coreutils

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/coreutils](https://github.com/microsoft/coreutils)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 终端与 Shell / Terminal and shell |
| 状态 / Status | 已收录 / Included |
| Star | 5474 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在 Windows 安装常用文本和文件命令，通过管理器控制命令别名。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/coreutils/blob/b8c356bd596d93b49f1fa2f839982a151293f02d/README.md)了解命令行。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Windows + WinGet。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`winget install Microsoft.Coreutils`](https://github.com/microsoft/coreutils/blob/b8c356bd596d93b49f1fa2f839982a151293f02d/README.md#L34) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/coreutils) 在 2026-12-30T14:29:26Z 记录了 5474 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-16T20:34:45Z · commit](https://github.com/microsoft/coreutils/commit/b8c356bd596d93b49f1fa2f839982a151293f02d)。

本次为文档复核，未安装或运行上游项目。

## English

Install text and file utilities on Windows and manage command aliases.

### Features

- [Upstream reference](https://github.com/microsoft/coreutils/blob/b8c356bd596d93b49f1fa2f839982a151293f02d/README.md) · CLI
- **Inputs and outputs**　text → text

### Requirements

The example uses Windows + WinGet.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`winget install Microsoft.Coreutils`](https://github.com/microsoft/coreutils/blob/b8c356bd596d93b49f1fa2f839982a151293f02d/README.md#L34) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/coreutils) recorded 5474 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-16T20:34:45Z](https://github.com/microsoft/coreutils/commit/b8c356bd596d93b49f1fa2f839982a151293f02d).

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
    "id": "coreutils",
    "name": "coreutils",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/coreutils",
    "repo_node_id": "R_kgDOSeCojQ",
    "category": "terminal",
    "summary": {
      "zh-CN": "在 Windows 安装常用文本和文件命令，通过管理器控制命令别名。",
      "en": "Install text and file utilities on Windows and manage command aliases."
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
        "zh-CN": "在 Windows 安装常用文本和文件命令，通过管理器控制命令别名。上游示例或接入说明见 winget install Microsoft.Coreutils。",
        "en": "Install text and file utilities on Windows and manage command aliases. See winget install Microsoft.Coreutils in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/coreutils/blob/b8c356bd596d93b49f1fa2f839982a151293f02d/README.md#L34"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/coreutils/commit/b8c356bd596d93b49f1fa2f839982a151293f02d",
        "occurred_at": "2026-12-16T20:34:45Z",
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
        "url": "https://github.com/microsoft/coreutils/blob/b8c356bd596d93b49f1fa2f839982a151293f02d/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/coreutils/blob/b8c356bd596d93b49f1fa2f839982a151293f02d/README.md#L34"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/coreutils"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "install-text-file-utilities-windows-manage-command-aliases",
        "developer-tooling"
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
      "callable_entrypoint": "winget install Microsoft.Coreutils"
    }
  },
  "snapshot": {
    "full_name": "microsoft/coreutils",
    "repo_node_id": "R_kgDOSeCojQ",
    "stargazers_count": 5474,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/coreutils"
  }
}
```

</details>
