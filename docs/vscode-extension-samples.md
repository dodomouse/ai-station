# vscode-extension-samples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-extension-samples](https://github.com/microsoft/vscode-extension-samples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 10215 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

复用 VS Code 扩展示例，注册并调试自定义编辑器命令。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-extension-samples/blob/ea85cf9019d7d777b666445e6988a712096e0cd9/README.md)了解技术资料。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 VS Code + Node.js。

### 使用限制

功能取决于编辑器版本和当前工作区配置，扩展还可能需要额外的语言服务。

### 开始使用

1. 参照 [`helloworld-sample`](https://github.com/microsoft/vscode-extension-samples/blob/ea85cf9019d7d777b666445e6988a712096e0cd9/README.md#L27) 核对所需文件和配置。
2. 用示例项目打开工作区，触发一次操作并核对改动或诊断。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-extension-samples) 在 2026-12-30T14:29:26Z 记录了 10215 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-27T06:36:12Z · commit](https://github.com/microsoft/vscode-extension-samples/commit/ea85cf9019d7d777b666445e6988a712096e0cd9)。

本次为文档复核，未安装或运行上游项目。

## English

Reuse VS Code extension samples and debug a custom editor command.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-extension-samples/blob/ea85cf9019d7d777b666445e6988a712096e0cd9/README.md) · documentation
- **Inputs and outputs**　code → code

### Requirements

The example uses VS Code + Node.js.

### Limitations

Features depend on the editor version and workspace settings. Extensions may need additional language services.

### Getting started

1. Open the upstream instructions at [`helloworld-sample`](https://github.com/microsoft/vscode-extension-samples/blob/ea85cf9019d7d777b666445e6988a712096e0cd9/README.md#L27) and check the settings for that revision.
2. Open a sample workspace and inspect the edits or diagnostics from one operation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-extension-samples) recorded 10215 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-27T06:36:12Z](https://github.com/microsoft/vscode-extension-samples/commit/ea85cf9019d7d777b666445e6988a712096e0cd9).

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
    "id": "vscode-extension-samples",
    "name": "vscode-extension-samples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-extension-samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NTYwMzUxMg==",
    "category": "development",
    "summary": {
      "zh-CN": "复用 VS Code 扩展示例，注册并调试自定义编辑器命令。",
      "en": "Reuse VS Code extension samples and debug a custom editor command."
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
        "zh-CN": "复用 VS Code 扩展示例，注册并调试自定义编辑器命令。上游示例或接入说明见 helloworld-sample。",
        "en": "Reuse VS Code extension samples and debug a custom editor command. See helloworld-sample in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-extension-samples/blob/ea85cf9019d7d777b666445e6988a712096e0cd9/README.md#L27"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-extension-samples/commit/ea85cf9019d7d777b666445e6988a712096e0cd9",
        "occurred_at": "2026-11-27T06:36:12Z",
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
        "url": "https://github.com/microsoft/vscode-extension-samples/blob/ea85cf9019d7d777b666445e6988a712096e0cd9/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-extension-samples/blob/ea85cf9019d7d777b666445e6988a712096e0cd9/README.md#L27"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-extension-samples"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "reuse-vs-code-extension-samples-debug-custom-editor-command",
        "editor-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/vscode-extension-samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NTYwMzUxMg==",
    "stargazers_count": 10215,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-extension-samples"
  }
}
```

</details>
