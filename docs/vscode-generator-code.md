# vscode-generator-code

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-generator-code](https://github.com/microsoft/vscode-generator-code)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1644 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

为 VS Code 扩展生成项目骨架，准备清单和调试配置。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-generator-code/blob/691ff983e56e5212c51ddf56414d0b7765aef3d6/README.md)了解命令行。
- **输入与输出**　文本 → 源代码

### 环境要求

示例使用 Node.js + Yeoman。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`npm install -g yo generator-code`](https://github.com/microsoft/vscode-generator-code/blob/691ff983e56e5212c51ddf56414d0b7765aef3d6/README.md#L16) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-generator-code) 在 2026-12-30T14:30:51Z 记录了 1644 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-14T22:09:36Z · commit](https://github.com/microsoft/vscode-generator-code/commit/691ff983e56e5212c51ddf56414d0b7765aef3d6)。

本次为文档复核，未安装或运行上游项目。

## English

Scaffold VS Code extensions and generate manifests and debug configuration.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-generator-code/blob/691ff983e56e5212c51ddf56414d0b7765aef3d6/README.md) · CLI
- **Inputs and outputs**　text → code

### Requirements

The example uses Node.js + Yeoman.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`npm install -g yo generator-code`](https://github.com/microsoft/vscode-generator-code/blob/691ff983e56e5212c51ddf56414d0b7765aef3d6/README.md#L16) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-generator-code) recorded 1644 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-14T22:09:36Z](https://github.com/microsoft/vscode-generator-code/commit/691ff983e56e5212c51ddf56414d0b7765aef3d6).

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
    "id": "vscode-generator-code",
    "name": "vscode-generator-code",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-generator-code",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MzE1NjgxOA==",
    "category": "development",
    "summary": {
      "zh-CN": "为 VS Code 扩展生成项目骨架，准备清单和调试配置。",
      "en": "Scaffold VS Code extensions and generate manifests and debug configuration."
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
        "zh-CN": "为 VS Code 扩展生成项目骨架，准备清单和调试配置。上游示例或接入说明见 npm install -g yo generator-code。",
        "en": "Scaffold VS Code extensions and generate manifests and debug configuration. See npm install -g yo generator-code in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-generator-code/blob/691ff983e56e5212c51ddf56414d0b7765aef3d6/README.md#L16"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-generator-code/commit/691ff983e56e5212c51ddf56414d0b7765aef3d6",
        "occurred_at": "2026-12-14T22:09:36Z",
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
        "url": "https://github.com/microsoft/vscode-generator-code/blob/691ff983e56e5212c51ddf56414d0b7765aef3d6/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-generator-code/blob/691ff983e56e5212c51ddf56414d0b7765aef3d6/README.md#L16"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-generator-code"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "scaffold-vs-code-extensions-generate-manifests-debug-configuration",
        "developer-tooling"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install -g yo generator-code"
    }
  },
  "snapshot": {
    "full_name": "microsoft/vscode-generator-code",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MzE1NjgxOA==",
    "stargazers_count": 1644,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-generator-code"
  }
}
```

</details>
