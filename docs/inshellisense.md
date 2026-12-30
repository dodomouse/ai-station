# inshellisense

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/inshellisense](https://github.com/microsoft/inshellisense)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 终端与 Shell / Terminal and shell |
| 状态 / Status | 已收录 / Included |
| Star | 10823 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在终端解析当前命令，补全子命令与参数。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/inshellisense/blob/42b95084d364fe8bc0779ce175cd0a6b0e23a69f/README.md)了解命令行。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Node.js + npm。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`npm install -g @microsoft/inshellisense`](https://github.com/microsoft/inshellisense/blob/42b95084d364fe8bc0779ce175cd0a6b0e23a69f/README.md#L15) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/inshellisense) 在 2026-12-30T14:29:26Z 记录了 10823 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T22:41:05Z · commit](https://github.com/microsoft/inshellisense/commit/42b95084d364fe8bc0779ce175cd0a6b0e23a69f)。

本次为文档复核，未安装或运行上游项目。

## English

Parse shell commands and suggest subcommands and arguments.

### Features

- [Upstream reference](https://github.com/microsoft/inshellisense/blob/42b95084d364fe8bc0779ce175cd0a6b0e23a69f/README.md) · CLI
- **Inputs and outputs**　text → text

### Requirements

The example uses Node.js + npm.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`npm install -g @microsoft/inshellisense`](https://github.com/microsoft/inshellisense/blob/42b95084d364fe8bc0779ce175cd0a6b0e23a69f/README.md#L15) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/inshellisense) recorded 10823 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T22:41:05Z](https://github.com/microsoft/inshellisense/commit/42b95084d364fe8bc0779ce175cd0a6b0e23a69f).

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
    "id": "inshellisense",
    "name": "inshellisense",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/inshellisense",
    "repo_node_id": "R_kgDOKdoaeQ",
    "category": "terminal",
    "summary": {
      "zh-CN": "在终端解析当前命令，补全子命令与参数。",
      "en": "Parse shell commands and suggest subcommands and arguments."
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
        "zh-CN": "在终端解析当前命令，补全子命令与参数。上游示例或接入说明见 npm install -g @microsoft/inshellisense。",
        "en": "Parse shell commands and suggest subcommands and arguments. See npm install -g @microsoft/inshellisense in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/inshellisense/blob/42b95084d364fe8bc0779ce175cd0a6b0e23a69f/README.md#L15"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/inshellisense/commit/42b95084d364fe8bc0779ce175cd0a6b0e23a69f",
        "occurred_at": "2026-12-21T22:41:05Z",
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
        "url": "https://github.com/microsoft/inshellisense/blob/42b95084d364fe8bc0779ce175cd0a6b0e23a69f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/inshellisense/blob/42b95084d364fe8bc0779ce175cd0a6b0e23a69f/README.md#L15"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/inshellisense"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "parse-shell-commands-suggest-subcommands-arguments",
        "developer-tooling"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install -g @microsoft/inshellisense"
    }
  },
  "snapshot": {
    "full_name": "microsoft/inshellisense",
    "repo_node_id": "R_kgDOKdoaeQ",
    "stargazers_count": 10823,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/inshellisense"
  }
}
```

</details>
