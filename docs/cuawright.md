# CUAWright

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/CUAWright](https://github.com/microsoft/CUAWright)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 6137 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

将网页操作目标转换为 Playwright 脚本，复用已验证的浏览器步骤。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/CUAWright/blob/35dbcf389ce2d9a77eb22f539c79a1274ea53559/README.md)了解命令行。
- **输入与输出**　自然语言指令 / 网页 → 源代码

### 环境要求

示例使用 Python ≥ 3.10 + Playwright + Chromium。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`cuawright web`](https://github.com/microsoft/CUAWright/blob/35dbcf389ce2d9a77eb22f539c79a1274ea53559/README.md#L4) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/CUAWright) 在 2026-12-30T14:29:26Z 记录了 6137 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-27T03:02:22Z · commit](https://github.com/microsoft/CUAWright/commit/35dbcf389ce2d9a77eb22f539c79a1274ea53559)。

本次为文档复核，未安装或运行上游项目。

## English

Translate web tasks into Playwright scripts and reuse verified browser steps.

### Features

- [Upstream reference](https://github.com/microsoft/CUAWright/blob/35dbcf389ce2d9a77eb22f539c79a1274ea53559/README.md) · CLI
- **Inputs and outputs**　prompts / pages → code

### Requirements

The example uses Python ≥ 3.10 + Playwright + Chromium.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`cuawright web`](https://github.com/microsoft/CUAWright/blob/35dbcf389ce2d9a77eb22f539c79a1274ea53559/README.md#L4) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/CUAWright) recorded 6137 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-27T03:02:22Z](https://github.com/microsoft/CUAWright/commit/35dbcf389ce2d9a77eb22f539c79a1274ea53559).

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
    "id": "cuawright",
    "name": "CUAWright",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/CUAWright",
    "repo_node_id": "R_kgDOR8ntig",
    "category": "automation",
    "summary": {
      "zh-CN": "将网页操作目标转换为 Playwright 脚本，复用已验证的浏览器步骤。",
      "en": "Translate web tasks into Playwright scripts and reuse verified browser steps."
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
        "zh-CN": "将网页操作目标转换为 Playwright 脚本，复用已验证的浏览器步骤。上游示例或接入说明见 cuawright web。",
        "en": "Translate web tasks into Playwright scripts and reuse verified browser steps. See cuawright web in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/CUAWright/blob/35dbcf389ce2d9a77eb22f539c79a1274ea53559/README.md#L4"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/CUAWright/commit/35dbcf389ce2d9a77eb22f539c79a1274ea53559",
        "occurred_at": "2026-10-27T03:02:22Z",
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
        "url": "https://github.com/microsoft/CUAWright/blob/35dbcf389ce2d9a77eb22f539c79a1274ea53559/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/CUAWright/blob/35dbcf389ce2d9a77eb22f539c79a1274ea53559/README.md#L4"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/CUAWright"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "translate-web-tasks-playwright-scripts-reuse-verified-browser-steps",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt",
        "url-webpage"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "cuawright web"
    }
  },
  "snapshot": {
    "full_name": "microsoft/CUAWright",
    "repo_node_id": "R_kgDOR8ntig",
    "stargazers_count": 6137,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/CUAWright"
  }
}
```

</details>
