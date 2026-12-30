# Visual Studio Code

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode](https://github.com/microsoft/vscode)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 194864 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

编辑和调试项目代码，借助内置扩展提供语言服务。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode/blob/19d8695c7850ce9de247e151530a3effdb22649f/README.md)了解桌面应用、编辑器扩展。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Windows、macOS 或 Linux。

### 使用限制

功能取决于编辑器版本和当前工作区配置，扩展还可能需要额外的语言服务。

### 开始使用

1. 参照 [`extensions`](https://github.com/microsoft/vscode/blob/19d8695c7850ce9de247e151530a3effdb22649f/README.md#L51) 核对所需文件和配置。
2. 打开包含两种语言的仓库，检查内置扩展如何提供语法和代码片段。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode) 在 2026-12-30T14:29:26Z 记录了 194864 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T03:51:48Z · commit](https://github.com/microsoft/vscode/commit/19d8695c7850ce9de247e151530a3effdb22649f)。

本次为文档复核，未安装或运行上游项目。

## English

Edit and debug project code and load language services through built-in extensions.

### Features

- [Upstream reference](https://github.com/microsoft/vscode/blob/19d8695c7850ce9de247e151530a3effdb22649f/README.md) · desktop app, IDE extension
- **Inputs and outputs**　code → code

### Requirements

The example uses Windows, macOS or Linux.

### Limitations

Features depend on the editor version and workspace settings. Extensions may need additional language services.

### Getting started

1. Open the upstream instructions at [`extensions`](https://github.com/microsoft/vscode/blob/19d8695c7850ce9de247e151530a3effdb22649f/README.md#L51) and check the settings for that revision.
2. Open a multilingual repository and inspect the grammars and snippets supplied by built-in extensions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode) recorded 194864 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T03:51:48Z](https://github.com/microsoft/vscode/commit/19d8695c7850ce9de247e151530a3effdb22649f).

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
    "id": "vscode",
    "name": "Visual Studio Code",
    "aliases": {
      "zh-CN": [],
      "en": [
        "vscode"
      ]
    },
    "repository": "microsoft/vscode",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTg4MTkwMA==",
    "category": "development",
    "summary": {
      "zh-CN": "编辑和调试项目代码，借助内置扩展提供语言服务。",
      "en": "Edit and debug project code and load language services through built-in extensions."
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
        "zh-CN": "编辑和调试项目代码，借助内置扩展提供语言服务。上游示例或接入说明见 extensions。",
        "en": "Edit and debug project code and load language services through built-in extensions. See extensions in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode/blob/19d8695c7850ce9de247e151530a3effdb22649f/README.md#L51"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode/commit/19d8695c7850ce9de247e151530a3effdb22649f",
        "occurred_at": "2026-12-30T03:51:48Z",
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
        "url": "https://github.com/microsoft/vscode/blob/19d8695c7850ce9de247e151530a3effdb22649f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode/blob/19d8695c7850ce9de247e151530a3effdb22649f/README.md#L51"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "desktop-app",
        "ide-plugin"
      ],
      "capabilities": [
        "edit-debug-project-code-load-language-services-through-built-extensions",
        "editor-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/vscode",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MTg4MTkwMA==",
    "stargazers_count": 194864,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode"
  }
}
```

</details>
