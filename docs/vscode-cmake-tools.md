# vscode-cmake-tools

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-cmake-tools](https://github.com/microsoft/vscode-cmake-tools)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1694 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

在 VS Code 中配置 CMake 项目，执行构建并检查诊断。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-cmake-tools/blob/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff/README.md)了解编辑器扩展。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 VS Code + CMake。

### 使用限制

功能取决于编辑器版本和当前工作区配置，扩展还可能需要额外的语言服务。

### 开始使用

1. 参照 [`cmake.cmakePath`](https://github.com/microsoft/vscode-cmake-tools/blob/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff/README.md#L65) 核对所需文件和配置。
2. 用示例项目打开工作区，触发一次操作并核对改动或诊断。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-cmake-tools) 在 2026-12-30T14:30:51Z 记录了 1694 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T00:07:52Z · commit](https://github.com/microsoft/vscode-cmake-tools/commit/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff)。

本次为文档复核，未安装或运行上游项目。

## English

Configure CMake projects in VS Code and inspect build diagnostics.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-cmake-tools/blob/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff/README.md) · IDE extension
- **Inputs and outputs**　code → text

### Requirements

The example uses VS Code + CMake.

### Limitations

Features depend on the editor version and workspace settings. Extensions may need additional language services.

### Getting started

1. Open the upstream instructions at [`cmake.cmakePath`](https://github.com/microsoft/vscode-cmake-tools/blob/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff/README.md#L65) and check the settings for that revision.
2. Open a sample workspace and inspect the edits or diagnostics from one operation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-cmake-tools) recorded 1694 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T00:07:52Z](https://github.com/microsoft/vscode-cmake-tools/commit/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff).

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
    "id": "vscode-cmake-tools",
    "name": "vscode-cmake-tools",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-cmake-tools",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NjQwNTM3NQ==",
    "category": "development",
    "summary": {
      "zh-CN": "在 VS Code 中配置 CMake 项目，执行构建并检查诊断。",
      "en": "Configure CMake projects in VS Code and inspect build diagnostics."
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
        "zh-CN": "在 VS Code 中配置 CMake 项目，执行构建并检查诊断。上游示例或接入说明见 cmake.cmakePath。",
        "en": "Configure CMake projects in VS Code and inspect build diagnostics. See cmake.cmakePath in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-cmake-tools/blob/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff/README.md#L65"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-cmake-tools/commit/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff",
        "occurred_at": "2026-12-23T00:07:52Z",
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
        "url": "https://github.com/microsoft/vscode-cmake-tools/blob/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-cmake-tools/blob/33e48f2a3631b9a888a1cf6233fea0a386f9f3ff/README.md#L65"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-cmake-tools"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "ide-plugin"
      ],
      "capabilities": [
        "configure-cmake-projects-vs-code-inspect-build-diagnostics",
        "editor-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/vscode-cmake-tools",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NjQwNTM3NQ==",
    "stargazers_count": 1694,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-cmake-tools"
  }
}
```

</details>
