# ai-dev-gallery

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/ai-dev-gallery](https://github.com/microsoft/ai-dev-gallery)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1535 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

浏览并运行本地 AI 模型示例，导出独立 C# 项目。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/ai-dev-gallery/blob/63df4fbfca52e61db772fd72b05ff1d55402925d/README.md)了解桌面应用。
- **输入与输出**　模型权重 → 源代码

### 环境要求

示例使用 Windows + Visual Studio。

### 使用限制

功能取决于编辑器版本和当前工作区配置，扩展还可能需要额外的语言服务。

### 开始使用

1. 参照 [`AIDevGallery`](https://github.com/microsoft/ai-dev-gallery/blob/63df4fbfca52e61db772fd72b05ff1d55402925d/README.md#L42) 核对所需文件和配置。
2. 用示例项目打开工作区，触发一次操作并核对改动或诊断。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/ai-dev-gallery) 在 2026-12-30T14:30:51Z 记录了 1535 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T07:20:24Z · commit](https://github.com/microsoft/ai-dev-gallery/commit/63df4fbfca52e61db772fd72b05ff1d55402925d)。

本次为文档复核，未安装或运行上游项目。

## English

Run local AI model samples and export standalone C# projects.

### Features

- [Upstream reference](https://github.com/microsoft/ai-dev-gallery/blob/63df4fbfca52e61db772fd72b05ff1d55402925d/README.md) · desktop app
- **Inputs and outputs**　weights → code

### Requirements

The example uses Windows + Visual Studio.

### Limitations

Features depend on the editor version and workspace settings. Extensions may need additional language services.

### Getting started

1. Open the upstream instructions at [`AIDevGallery`](https://github.com/microsoft/ai-dev-gallery/blob/63df4fbfca52e61db772fd72b05ff1d55402925d/README.md#L42) and check the settings for that revision.
2. Open a sample workspace and inspect the edits or diagnostics from one operation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/ai-dev-gallery) recorded 1535 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T07:20:24Z](https://github.com/microsoft/ai-dev-gallery/commit/63df4fbfca52e61db772fd72b05ff1d55402925d).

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
    "id": "ai-dev-gallery",
    "name": "ai-dev-gallery",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/ai-dev-gallery",
    "repo_node_id": "R_kgDONLeJFg",
    "category": "development",
    "summary": {
      "zh-CN": "浏览并运行本地 AI 模型示例，导出独立 C# 项目。",
      "en": "Run local AI model samples and export standalone C# projects."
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
        "zh-CN": "浏览并运行本地 AI 模型示例，导出独立 C# 项目。上游示例或接入说明见 AIDevGallery。",
        "en": "Run local AI model samples and export standalone C# projects. See AIDevGallery in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/ai-dev-gallery/blob/63df4fbfca52e61db772fd72b05ff1d55402925d/README.md#L42"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/ai-dev-gallery/commit/63df4fbfca52e61db772fd72b05ff1d55402925d",
        "occurred_at": "2026-12-18T07:20:24Z",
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
        "url": "https://github.com/microsoft/ai-dev-gallery/blob/63df4fbfca52e61db772fd72b05ff1d55402925d/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/ai-dev-gallery/blob/63df4fbfca52e61db772fd72b05ff1d55402925d/README.md#L42"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/ai-dev-gallery"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "desktop-app"
      ],
      "capabilities": [
        "run-local-ai-model-samples-export-standalone-c-projects",
        "editor-integration"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "source-code"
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
    "full_name": "microsoft/ai-dev-gallery",
    "repo_node_id": "R_kgDONLeJFg",
    "stargazers_count": 1535,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/ai-dev-gallery"
  }
}
```

</details>
