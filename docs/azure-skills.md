# azure-skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/azure-skills](https://github.com/microsoft/azure-skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1736 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

调用 Azure 部署技能分析工程，准备配置并在部署前校验。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/azure-skills/blob/e64f40c83efc03501dd1d264bc6d8a5df3eff10f/README.md)了解智能体技能。
- **输入与输出**　自然语言指令 → JSON/YAML

### 环境要求

示例使用 GitHub Copilot + Azure。

### 使用限制

宿主须能读取技能文件。执行前检查技能引用的脚本和外部服务。

### 开始使用

1. 参照 [`azure-prepare`](https://github.com/microsoft/azure-skills/blob/e64f40c83efc03501dd1d264bc6d8a5df3eff10f/README.md#L16) 核对所需文件和配置。
2. 在独立项目中只启用一项技能，用明确的请求检查生成文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/azure-skills) 在 2026-12-30T14:30:51Z 记录了 1736 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T20:01:25Z · commit](https://github.com/microsoft/azure-skills/commit/e64f40c83efc03501dd1d264bc6d8a5df3eff10f)。

本次为文档复核，未安装或运行上游项目。

## English

Inspect projects with Azure deployment skills and validate generated configuration.

### Features

- [Upstream reference](https://github.com/microsoft/azure-skills/blob/e64f40c83efc03501dd1d264bc6d8a5df3eff10f/README.md) · agent skill
- **Inputs and outputs**　prompts → JSON/YAML

### Requirements

The example uses GitHub Copilot + Azure.

### Limitations

The host must read the skill format. Review referenced scripts and services before execution.

### Getting started

1. Open the upstream instructions at [`azure-prepare`](https://github.com/microsoft/azure-skills/blob/e64f40c83efc03501dd1d264bc6d8a5df3eff10f/README.md#L16) and check the settings for that revision.
2. Enable one skill in a scratch project and check its output against a specific request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/azure-skills) recorded 1736 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T20:01:25Z](https://github.com/microsoft/azure-skills/commit/e64f40c83efc03501dd1d264bc6d8a5df3eff10f).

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
    "id": "azure-skills",
    "name": "azure-skills",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/azure-skills",
    "repo_node_id": "R_kgDORZuTog",
    "category": "ai",
    "summary": {
      "zh-CN": "调用 Azure 部署技能分析工程，准备配置并在部署前校验。",
      "en": "Inspect projects with Azure deployment skills and validate generated configuration."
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
        "zh-CN": "调用 Azure 部署技能分析工程，准备配置并在部署前校验。上游示例或接入说明见 azure-prepare。",
        "en": "Inspect projects with Azure deployment skills and validate generated configuration. See azure-prepare in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/azure-skills/blob/e64f40c83efc03501dd1d264bc6d8a5df3eff10f/README.md#L16"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/azure-skills/commit/e64f40c83efc03501dd1d264bc6d8a5df3eff10f",
        "occurred_at": "2026-12-28T20:01:25Z",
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
        "url": "https://github.com/microsoft/azure-skills/blob/e64f40c83efc03501dd1d264bc6d8a5df3eff10f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/azure-skills/blob/e64f40c83efc03501dd1d264bc6d8a5df3eff10f/README.md#L16"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/azure-skills"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "inspect-projects-azure-deployment-skills-validate-generated-configuration",
        "agent-skill-integration"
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
    "full_name": "microsoft/azure-skills",
    "repo_node_id": "R_kgDORZuTog",
    "stargazers_count": 1736,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/azure-skills"
  }
}
```

</details>
