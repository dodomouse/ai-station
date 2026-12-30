# vscode-vsce

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-vsce](https://github.com/microsoft/vscode-vsce)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1063 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

检查 VS Code 扩展工程，将源码和清单打包成 VSIX。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-vsce/blob/e18091b0a81e8c21dc15e37fe01ce0adf5390253/README.md)了解命令行。
- **输入与输出**　源代码 → 二进制文件

### 环境要求

示例使用 Node.js + npm。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`npx @vscode/vsce --version`](https://github.com/microsoft/vscode-vsce/blob/e18091b0a81e8c21dc15e37fe01ce0adf5390253/README.md#L58) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-vsce) 在 2026-12-30T14:30:54Z 记录了 1063 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T15:45:30Z · commit](https://github.com/microsoft/vscode-vsce/commit/e18091b0a81e8c21dc15e37fe01ce0adf5390253)。

本次为文档复核，未安装或运行上游项目。

## English

Inspect VS Code extension projects and package sources and metadata as VSIX.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-vsce/blob/e18091b0a81e8c21dc15e37fe01ce0adf5390253/README.md) · CLI
- **Inputs and outputs**　code → binaries

### Requirements

The example uses Node.js + npm.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`npx @vscode/vsce --version`](https://github.com/microsoft/vscode-vsce/blob/e18091b0a81e8c21dc15e37fe01ce0adf5390253/README.md#L58) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-vsce) recorded 1063 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T15:45:30Z](https://github.com/microsoft/vscode-vsce/commit/e18091b0a81e8c21dc15e37fe01ce0adf5390253).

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
    "id": "vscode-vsce",
    "name": "vscode-vsce",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-vsce",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MjkyNjIwOQ==",
    "category": "development",
    "summary": {
      "zh-CN": "检查 VS Code 扩展工程，将源码和清单打包成 VSIX。",
      "en": "Inspect VS Code extension projects and package sources and metadata as VSIX."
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
        "zh-CN": "检查 VS Code 扩展工程，将源码和清单打包成 VSIX。上游示例或接入说明见 npx @vscode/vsce --version。",
        "en": "Inspect VS Code extension projects and package sources and metadata as VSIX. See npx @vscode/vsce --version in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-vsce/blob/e18091b0a81e8c21dc15e37fe01ce0adf5390253/README.md#L58"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-vsce/commit/e18091b0a81e8c21dc15e37fe01ce0adf5390253",
        "occurred_at": "2026-12-17T15:45:30Z",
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
        "url": "https://github.com/microsoft/vscode-vsce/blob/e18091b0a81e8c21dc15e37fe01ce0adf5390253/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-vsce/blob/e18091b0a81e8c21dc15e37fe01ce0adf5390253/README.md#L58"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-vsce"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "inspect-vs-code-extension-projects-package-sources-metadata-vsix",
        "developer-tooling"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "npx @vscode/vsce --version"
    }
  },
  "snapshot": {
    "full_name": "microsoft/vscode-vsce",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MjkyNjIwOQ==",
    "stargazers_count": 1063,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-vsce"
  }
}
```

</details>
