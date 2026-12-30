# winappCli

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/winappCli](https://github.com/microsoft/winappCli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1442 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

通过命令行创建 Windows 应用工程，管理打包与开发配置。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/winappCli/blob/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a/README.md)了解命令行。
- **输入与输出**　文本 → 源代码

### 环境要求

示例使用 Windows + Node.js。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`npx winapp --help`](https://github.com/microsoft/winappCli/blob/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a/README.md#L230) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/winappCli) 在 2026-12-30T14:30:54Z 记录了 1442 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T18:25:57Z · commit](https://github.com/microsoft/winappCli/commit/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a)。

本次为文档复核，未安装或运行上游项目。

## English

Create Windows application projects and manage packaging and development settings.

### Features

- [Upstream reference](https://github.com/microsoft/winappCli/blob/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a/README.md) · CLI
- **Inputs and outputs**　text → code

### Requirements

The example uses Windows + Node.js.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`npx winapp --help`](https://github.com/microsoft/winappCli/blob/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a/README.md#L230) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/winappCli) recorded 1442 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T18:25:57Z](https://github.com/microsoft/winappCli/commit/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a).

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
    "id": "winappcli",
    "name": "winappCli",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/winappCli",
    "repo_node_id": "R_kgDOPVnnaw",
    "category": "development",
    "summary": {
      "zh-CN": "通过命令行创建 Windows 应用工程，管理打包与开发配置。",
      "en": "Create Windows application projects and manage packaging and development settings."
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
        "zh-CN": "通过命令行创建 Windows 应用工程，管理打包与开发配置。上游示例或接入说明见 npx winapp --help。",
        "en": "Create Windows application projects and manage packaging and development settings. See npx winapp --help in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/winappCli/blob/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a/README.md#L230"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/winappCli/commit/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a",
        "occurred_at": "2026-12-29T18:25:57Z",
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
        "url": "https://github.com/microsoft/winappCli/blob/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/winappCli/blob/0f04aa08865731b0d8862cf3ba208b1d4abd0c8a/README.md#L230"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/winappCli"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "create-windows-application-projects-manage-packaging-development-settings",
        "developer-tooling"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "windows"
      ],
      "constraints": [
        "windows-only"
      ],
      "callable_entrypoint": "npx winapp --help"
    }
  },
  "snapshot": {
    "full_name": "microsoft/winappCli",
    "repo_node_id": "R_kgDOPVnnaw",
    "stargazers_count": 1442,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/winappCli"
  }
}
```

</details>
