# vscode-react-native

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-react-native](https://github.com/microsoft/vscode-react-native)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2738 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

启动 React Native 调试会话，检查移动应用的运行状态。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-react-native/blob/ac36be82694057f88712c6d9818e8b72421fd08c/README.md)了解编辑器扩展。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 VS Code + React Native。

### 使用限制

功能取决于编辑器版本和当前工作区配置，扩展还可能需要额外的语言服务。

### 开始使用

1. 参照 [`react-native`](https://github.com/microsoft/vscode-react-native/blob/ac36be82694057f88712c6d9818e8b72421fd08c/README.md#L3) 核对所需文件和配置。
2. 用示例项目打开工作区，触发一次操作并核对改动或诊断。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-react-native) 在 2026-12-30T14:30:51Z 记录了 2738 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T05:39:44Z · commit](https://github.com/microsoft/vscode-react-native/commit/ac36be82694057f88712c6d9818e8b72421fd08c)。

本次为文档复核，未安装或运行上游项目。

## English

Launch React Native debugging sessions and inspect mobile application state.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-react-native/blob/ac36be82694057f88712c6d9818e8b72421fd08c/README.md) · IDE extension
- **Inputs and outputs**　code → text

### Requirements

The example uses VS Code + React Native.

### Limitations

Features depend on the editor version and workspace settings. Extensions may need additional language services.

### Getting started

1. Open the upstream instructions at [`react-native`](https://github.com/microsoft/vscode-react-native/blob/ac36be82694057f88712c6d9818e8b72421fd08c/README.md#L3) and check the settings for that revision.
2. Open a sample workspace and inspect the edits or diagnostics from one operation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-react-native) recorded 2738 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T05:39:44Z](https://github.com/microsoft/vscode-react-native/commit/ac36be82694057f88712c6d9818e8b72421fd08c).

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
    "id": "vscode-react-native",
    "name": "vscode-react-native",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-react-native",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDA2MDQyOQ==",
    "category": "development",
    "summary": {
      "zh-CN": "启动 React Native 调试会话，检查移动应用的运行状态。",
      "en": "Launch React Native debugging sessions and inspect mobile application state."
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
        "zh-CN": "启动 React Native 调试会话，检查移动应用的运行状态。上游示例或接入说明见 react-native。",
        "en": "Launch React Native debugging sessions and inspect mobile application state. See react-native in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-react-native/blob/ac36be82694057f88712c6d9818e8b72421fd08c/README.md#L3"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-react-native/commit/ac36be82694057f88712c6d9818e8b72421fd08c",
        "occurred_at": "2026-12-30T05:39:44Z",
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
        "url": "https://github.com/microsoft/vscode-react-native/blob/ac36be82694057f88712c6d9818e8b72421fd08c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-react-native/blob/ac36be82694057f88712c6d9818e8b72421fd08c/README.md#L3"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-react-native"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "ide-plugin"
      ],
      "capabilities": [
        "launch-react-native-debugging-sessions-inspect-mobile-application-state",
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
    "full_name": "microsoft/vscode-react-native",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDA2MDQyOQ==",
    "stargazers_count": 2738,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-react-native"
  }
}
```

</details>
