# foundry-dev-tools

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/foundry-dev-tools](https://github.com/microsoft/foundry-dev-tools)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2061 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

通过侧栏设计和配置托管智能体，测试并部署到 Microsoft Foundry。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/foundry-dev-tools/blob/46d109d8264b97108b62ae8610eb0c37cfebed7f/README.md)了解编辑器扩展。
- **输入与输出**　自然语言指令 → JSON/YAML

### 环境要求

示例使用 GitHub Copilot + Foundry Canvas。

### 使用限制

功能取决于编辑器版本和当前工作区配置，扩展还可能需要额外的语言服务。

### 开始使用

1. 参照 [`Foundry Canvas`](https://github.com/microsoft/foundry-dev-tools/blob/46d109d8264b97108b62ae8610eb0c37cfebed7f/README.md#L13) 核对所需文件和配置。
2. 用示例项目打开工作区，触发一次操作并核对改动或诊断。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/foundry-dev-tools) 在 2026-12-30T14:30:51Z 记录了 2061 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T07:10:03Z · commit](https://github.com/microsoft/foundry-dev-tools/commit/46d109d8264b97108b62ae8610eb0c37cfebed7f)。

本次为文档复核，未安装或运行上游项目。

## English

Design hosted agents in a side panel and test deployments to Microsoft Foundry.

### Features

- [Upstream reference](https://github.com/microsoft/foundry-dev-tools/blob/46d109d8264b97108b62ae8610eb0c37cfebed7f/README.md) · IDE extension
- **Inputs and outputs**　prompts → JSON/YAML

### Requirements

The example uses GitHub Copilot + Foundry Canvas.

### Limitations

Features depend on the editor version and workspace settings. Extensions may need additional language services.

### Getting started

1. Open the upstream instructions at [`Foundry Canvas`](https://github.com/microsoft/foundry-dev-tools/blob/46d109d8264b97108b62ae8610eb0c37cfebed7f/README.md#L13) and check the settings for that revision.
2. Open a sample workspace and inspect the edits or diagnostics from one operation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/foundry-dev-tools) recorded 2061 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T07:10:03Z](https://github.com/microsoft/foundry-dev-tools/commit/46d109d8264b97108b62ae8610eb0c37cfebed7f).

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
    "id": "foundry-dev-tools",
    "name": "foundry-dev-tools",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/foundry-dev-tools",
    "repo_node_id": "R_kgDOK3hGPA",
    "category": "development",
    "summary": {
      "zh-CN": "通过侧栏设计和配置托管智能体，测试并部署到 Microsoft Foundry。",
      "en": "Design hosted agents in a side panel and test deployments to Microsoft Foundry."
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
        "zh-CN": "通过侧栏设计和配置托管智能体，测试并部署到 Microsoft Foundry。上游示例或接入说明见 Foundry Canvas。",
        "en": "Design hosted agents in a side panel and test deployments to Microsoft Foundry. See Foundry Canvas in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/foundry-dev-tools/blob/46d109d8264b97108b62ae8610eb0c37cfebed7f/README.md#L13"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/foundry-dev-tools/commit/46d109d8264b97108b62ae8610eb0c37cfebed7f",
        "occurred_at": "2026-12-28T07:10:03Z",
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
        "url": "https://github.com/microsoft/foundry-dev-tools/blob/46d109d8264b97108b62ae8610eb0c37cfebed7f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/foundry-dev-tools/blob/46d109d8264b97108b62ae8610eb0c37cfebed7f/README.md#L13"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/foundry-dev-tools"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "ide-plugin"
      ],
      "capabilities": [
        "design-hosted-agents-side-panel-test-deployments-microsoft-foundry",
        "editor-integration"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/foundry-dev-tools",
    "repo_node_id": "R_kgDOK3hGPA",
    "stargazers_count": 2061,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/foundry-dev-tools"
  }
}
```

</details>
