# AI-Engineering-Coach

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/AI-Engineering-Coach](https://github.com/microsoft/AI-Engineering-Coach)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4483 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

解析本机 AI 编程会话日志，在面板中查看使用模式与反馈。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/AI-Engineering-Coach/blob/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed/README.md)了解编辑器扩展。
- **输入与输出**　文本 → HTML/CSS

### 环境要求

示例使用 VS Code + Node.js。

### 使用限制

上游要求自行构建 VSIX，面板只反映本机已有的会话记录。

### 开始使用

1. 参照 [`AI Engineer Coach: Open Dashboard`](https://github.com/microsoft/AI-Engineering-Coach/blob/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed/README.md#L120) 核对所需文件和配置。
2. 打开本地仪表盘，选择一条已知会话并对照日志核查统计值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/AI-Engineering-Coach) 在 2026-12-30T14:29:26Z 记录了 4483 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-01T13:15:36Z · commit](https://github.com/microsoft/AI-Engineering-Coach/commit/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed)。

本次为文档复核，未安装或运行上游项目。

## English

Parse local AI coding logs and display usage patterns and feedback in a dashboard.

### Features

- [Upstream reference](https://github.com/microsoft/AI-Engineering-Coach/blob/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed/README.md) · IDE extension
- **Inputs and outputs**　text → HTML/CSS

### Requirements

The example uses VS Code + Node.js.

### Limitations

Build the VSIX locally. The dashboard reflects locally available session records.

### Getting started

1. Open the upstream instructions at [`AI Engineer Coach: Open Dashboard`](https://github.com/microsoft/AI-Engineering-Coach/blob/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed/README.md#L120) and check the settings for that revision.
2. Select a known session in the local dashboard and check the metrics against its log.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/AI-Engineering-Coach) recorded 4483 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-01T13:15:36Z](https://github.com/microsoft/AI-Engineering-Coach/commit/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed).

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
    "id": "ai-engineering-coach",
    "name": "AI-Engineering-Coach",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/AI-Engineering-Coach",
    "repo_node_id": "R_kgDOSWQFdA",
    "category": "development",
    "summary": {
      "zh-CN": "解析本机 AI 编程会话日志，在面板中查看使用模式与反馈。",
      "en": "Parse local AI coding logs and display usage patterns and feedback in a dashboard."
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
        "zh-CN": "解析本机 AI 编程会话日志，在面板中查看使用模式与反馈。上游示例或接入说明见 AI Engineer Coach: Open Dashboard。",
        "en": "Parse local AI coding logs and display usage patterns and feedback in a dashboard. See AI Engineer Coach: Open Dashboard in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/AI-Engineering-Coach/blob/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed/README.md#L120"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/AI-Engineering-Coach/commit/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed",
        "occurred_at": "2026-12-01T13:15:36Z",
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
        "url": "https://github.com/microsoft/AI-Engineering-Coach/blob/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/AI-Engineering-Coach/blob/f8117e9a53ddbcf09b7ddc4fa079d09b310c32ed/README.md#L120"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/AI-Engineering-Coach"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "ide-plugin"
      ],
      "capabilities": [
        "parse-local-ai-coding-logs-display-usage-patterns-feedback-dashboard",
        "editor-integration"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/AI-Engineering-Coach",
    "repo_node_id": "R_kgDOSWQFdA",
    "stargazers_count": 4483,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/AI-Engineering-Coach"
  }
}
```

</details>
