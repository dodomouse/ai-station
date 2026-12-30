# WSL

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/WSL](https://github.com/microsoft/WSL)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 终端与 Shell / Terminal and shell |
| 状态 / Status | 已收录 / Included |
| Star | 34762 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在 Windows 上安装 Linux 子系统，为命令行开发和构建提供 Linux 环境。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/WSL/blob/a153610c76b82fd4729d43afb8fc41a092768114/README.md)了解命令行。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Windows + WSL。

### 使用限制

操作受目标环境和账户权限限制，变更配置前先在隔离环境核对影响范围。

### 开始使用

1. 参照 [`wsl --install`](https://github.com/microsoft/WSL/blob/a153610c76b82fd4729d43afb8fc41a092768114/README.md#L16) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/WSL) 在 2026-12-30T14:29:26Z 记录了 34762 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T02:31:21Z · commit](https://github.com/microsoft/WSL/commit/a153610c76b82fd4729d43afb8fc41a092768114)。

本次为文档复核，未安装或运行上游项目。

## English

Install a Linux subsystem on Windows and run Linux development and build tools.

### Features

- [Upstream reference](https://github.com/microsoft/WSL/blob/a153610c76b82fd4729d43afb8fc41a092768114/README.md) · CLI
- **Inputs and outputs**　text → text

### Requirements

The example uses Windows + WSL.

### Limitations

The target environment and account permissions limit operations. Check the scope in isolation before making changes.

### Getting started

1. Open the upstream instructions at [`wsl --install`](https://github.com/microsoft/WSL/blob/a153610c76b82fd4729d43afb8fc41a092768114/README.md#L16) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/WSL) recorded 34762 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T02:31:21Z](https://github.com/microsoft/WSL/commit/a153610c76b82fd4729d43afb8fc41a092768114).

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
    "id": "wsl",
    "name": "WSL",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/WSL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NTYyNjkzNQ==",
    "category": "terminal",
    "summary": {
      "zh-CN": "在 Windows 上安装 Linux 子系统，为命令行开发和构建提供 Linux 环境。",
      "en": "Install a Linux subsystem on Windows and run Linux development and build tools."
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
        "zh-CN": "在 Windows 上安装 Linux 子系统，为命令行开发和构建提供 Linux 环境。上游示例或接入说明见 wsl --install。",
        "en": "Install a Linux subsystem on Windows and run Linux development and build tools. See wsl --install in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/WSL/blob/a153610c76b82fd4729d43afb8fc41a092768114/README.md#L16"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/WSL/commit/a153610c76b82fd4729d43afb8fc41a092768114",
        "occurred_at": "2026-12-30T02:31:21Z",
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
        "url": "https://github.com/microsoft/WSL/blob/a153610c76b82fd4729d43afb8fc41a092768114/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/WSL/blob/a153610c76b82fd4729d43afb8fc41a092768114/README.md#L16"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/WSL"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "install-linux-subsystem-windows-run-linux-development-build-tools",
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
      "callable_entrypoint": "wsl --install"
    }
  },
  "snapshot": {
    "full_name": "microsoft/WSL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NTYyNjkzNQ==",
    "stargazers_count": 34762,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/WSL"
  }
}
```

</details>
