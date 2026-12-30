# vscode-cpptools

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-cpptools](https://github.com/microsoft/vscode-cpptools)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6202 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在编辑器中补全和调试 C/C++，定位编译配置问题。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-cpptools/blob/5eb1cfab60e584978bb7bb6ea5f31fa38d829900/README.md)了解编辑器扩展。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 VS Code + C/C++ compiler。

### 使用限制

该扩展不包含编译器，需要单独配置工具链。

### 开始使用

1. 参照 [`Code Samples`](https://github.com/microsoft/vscode-cpptools/blob/5eb1cfab60e584978bb7bb6ea5f31fa38d829900/README.md#L3) 核对所需文件和配置。
2. 用示例项目打开工作区，触发一次操作并核对改动或诊断。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-cpptools) 在 2026-12-30T14:29:26Z 记录了 6202 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T16:54:42Z · commit](https://github.com/microsoft/vscode-cpptools/commit/5eb1cfab60e584978bb7bb6ea5f31fa38d829900)。

本次为文档复核，未安装或运行上游项目。

## English

Complete and debug C/C++ code and diagnose build configuration issues.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-cpptools/blob/5eb1cfab60e584978bb7bb6ea5f31fa38d829900/README.md) · IDE extension
- **Inputs and outputs**　code → text

### Requirements

The example uses VS Code + C/C++ compiler.

### Limitations

Install a separate compiler and configure the toolchain.

### Getting started

1. Open the upstream instructions at [`Code Samples`](https://github.com/microsoft/vscode-cpptools/blob/5eb1cfab60e584978bb7bb6ea5f31fa38d829900/README.md#L3) and check the settings for that revision.
2. Open a sample workspace and inspect the edits or diagnostics from one operation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-cpptools) recorded 6202 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T16:54:42Z](https://github.com/microsoft/vscode-cpptools/commit/5eb1cfab60e584978bb7bb6ea5f31fa38d829900).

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
    "id": "vscode-cpptools",
    "name": "vscode-cpptools",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-cpptools",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NDgwMDM0Ng==",
    "category": "development",
    "summary": {
      "zh-CN": "在编辑器中补全和调试 C/C++，定位编译配置问题。",
      "en": "Complete and debug C/C++ code and diagnose build configuration issues."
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
        "zh-CN": "在编辑器中补全和调试 C/C++，定位编译配置问题。上游示例或接入说明见 Code Samples。",
        "en": "Complete and debug C/C++ code and diagnose build configuration issues. See Code Samples in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-cpptools/blob/5eb1cfab60e584978bb7bb6ea5f31fa38d829900/README.md#L3"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-cpptools/commit/5eb1cfab60e584978bb7bb6ea5f31fa38d829900",
        "occurred_at": "2026-12-29T16:54:42Z",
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
        "url": "https://github.com/microsoft/vscode-cpptools/blob/5eb1cfab60e584978bb7bb6ea5f31fa38d829900/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-cpptools/blob/5eb1cfab60e584978bb7bb6ea5f31fa38d829900/README.md#L3"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-cpptools"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "ide-plugin"
      ],
      "capabilities": [
        "complete-debug-c-c-code-diagnose-build-configuration-issues",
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
    "full_name": "microsoft/vscode-cpptools",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NDgwMDM0Ng==",
    "stargazers_count": 6202,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-cpptools"
  }
}
```

</details>
