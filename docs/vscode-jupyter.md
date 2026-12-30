# vscode-jupyter

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-jupyter](https://github.com/microsoft/vscode-jupyter)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1551 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

在 VS Code 运行笔记本单元，查看内核返回的表格和图形。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-jupyter/blob/09c8ad5da42141f34919395496b9b076196c77e8/README.md)了解编辑器扩展。
- **输入与输出**　源代码 → 表格数据

### 环境要求

示例使用 VS Code + Jupyter kernel。

### 使用限制

功能取决于编辑器版本和当前工作区配置，扩展还可能需要额外的语言服务。

### 开始使用

1. 参照 [`Jupyter: Create New Jupyter Notebook`](https://github.com/microsoft/vscode-jupyter/blob/09c8ad5da42141f34919395496b9b076196c77e8/README.md#L36) 核对所需文件和配置。
2. 用示例项目打开工作区，触发一次操作并核对改动或诊断。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-jupyter) 在 2026-12-30T14:30:51Z 记录了 1551 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-10T23:58:25Z · commit](https://github.com/microsoft/vscode-jupyter/commit/09c8ad5da42141f34919395496b9b076196c77e8)。

本次为文档复核，未安装或运行上游项目。

## English

Run notebook cells inside VS Code and inspect tables and plots from a kernel.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-jupyter/blob/09c8ad5da42141f34919395496b9b076196c77e8/README.md) · IDE extension
- **Inputs and outputs**　code → tables

### Requirements

The example uses VS Code + Jupyter kernel.

### Limitations

Features depend on the editor version and workspace settings. Extensions may need additional language services.

### Getting started

1. Open the upstream instructions at [`Jupyter: Create New Jupyter Notebook`](https://github.com/microsoft/vscode-jupyter/blob/09c8ad5da42141f34919395496b9b076196c77e8/README.md#L36) and check the settings for that revision.
2. Open a sample workspace and inspect the edits or diagnostics from one operation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-jupyter) recorded 1551 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-10T23:58:25Z](https://github.com/microsoft/vscode-jupyter/commit/09c8ad5da42141f34919395496b9b076196c77e8).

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
    "id": "vscode-jupyter",
    "name": "vscode-jupyter",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-jupyter",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTQ1NDY1NjE=",
    "category": "development",
    "summary": {
      "zh-CN": "在 VS Code 运行笔记本单元，查看内核返回的表格和图形。",
      "en": "Run notebook cells inside VS Code and inspect tables and plots from a kernel."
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
        "zh-CN": "在 VS Code 运行笔记本单元，查看内核返回的表格和图形。上游示例或接入说明见 Jupyter: Create New Jupyter Notebook。",
        "en": "Run notebook cells inside VS Code and inspect tables and plots from a kernel. See Jupyter: Create New Jupyter Notebook in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-jupyter/blob/09c8ad5da42141f34919395496b9b076196c77e8/README.md#L36"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-jupyter/commit/09c8ad5da42141f34919395496b9b076196c77e8",
        "occurred_at": "2026-12-10T23:58:25Z",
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
        "url": "https://github.com/microsoft/vscode-jupyter/blob/09c8ad5da42141f34919395496b9b076196c77e8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-jupyter/blob/09c8ad5da42141f34919395496b9b076196c77e8/README.md#L36"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-jupyter"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "ide-plugin"
      ],
      "capabilities": [
        "run-notebook-cells-inside-vs-code-inspect-tables-plots-kernel",
        "editor-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/vscode-jupyter",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTQ1NDY1NjE=",
    "stargazers_count": 1551,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-jupyter"
  }
}
```

</details>
