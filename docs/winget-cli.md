# winget-cli

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/winget-cli](https://github.com/microsoft/winget-cli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 26782 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

从软件源查找安装包，通过命令行安装指定 Windows 软件。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/winget-cli/blob/3cd30920bb9b603bf350f92ec8578a9be9d68543/README.md)了解命令行。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Windows + App Installer。

### 使用限制

操作受目标环境和账户权限限制，变更配置前先在隔离环境核对影响范围。

### 开始使用

1. 参照 [`winget install <package>`](https://github.com/microsoft/winget-cli/blob/3cd30920bb9b603bf350f92ec8578a9be9d68543/README.md#L99) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/winget-cli) 在 2026-12-30T14:29:26Z 记录了 26782 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T18:13:49Z · commit](https://github.com/microsoft/winget-cli/commit/3cd30920bb9b603bf350f92ec8578a9be9d68543)。

本次为文档复核，未安装或运行上游项目。

## English

Find packages in configured sources and install Windows software from the command line.

### Features

- [Upstream reference](https://github.com/microsoft/winget-cli/blob/3cd30920bb9b603bf350f92ec8578a9be9d68543/README.md) · CLI
- **Inputs and outputs**　text → text

### Requirements

The example uses Windows + App Installer.

### Limitations

The target environment and account permissions limit operations. Check the scope in isolation before making changes.

### Getting started

1. Open the upstream instructions at [`winget install <package>`](https://github.com/microsoft/winget-cli/blob/3cd30920bb9b603bf350f92ec8578a9be9d68543/README.md#L99) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/winget-cli) recorded 26782 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T18:13:49Z](https://github.com/microsoft/winget-cli/commit/3cd30920bb9b603bf350f92ec8578a9be9d68543).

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
    "id": "winget-cli",
    "name": "winget-cli",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/winget-cli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTcyNzUxMzA=",
    "category": "operations",
    "summary": {
      "zh-CN": "从软件源查找安装包，通过命令行安装指定 Windows 软件。",
      "en": "Find packages in configured sources and install Windows software from the command line."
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
        "zh-CN": "从软件源查找安装包，通过命令行安装指定 Windows 软件。上游示例或接入说明见 winget install <package>。",
        "en": "Find packages in configured sources and install Windows software from the command line. See winget install <package> in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/winget-cli/blob/3cd30920bb9b603bf350f92ec8578a9be9d68543/README.md#L99"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/winget-cli/commit/3cd30920bb9b603bf350f92ec8578a9be9d68543",
        "occurred_at": "2026-12-17T18:13:49Z",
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
        "url": "https://github.com/microsoft/winget-cli/blob/3cd30920bb9b603bf350f92ec8578a9be9d68543/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/winget-cli/blob/3cd30920bb9b603bf350f92ec8578a9be9d68543/README.md#L99"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/winget-cli"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "find-packages-configured-sources-install-windows-software-command-line",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/winget-cli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTcyNzUxMzA=",
    "stargazers_count": 26782,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/winget-cli"
  }
}
```

</details>
