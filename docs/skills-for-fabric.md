# Skills for Fabric

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/skills-for-fabric](https://github.com/microsoft/skills-for-fabric)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1461 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

安装 Fabric 数据技能，让智能体辅助处理分析项目。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/skills-for-fabric/blob/25648a4efe364a302bf07940c8792ea98aab4047/README.md)了解智能体技能。
- **输入与输出**　自然语言指令 → JSON/YAML

### 环境要求

示例使用 Copilot + Microsoft Fabric。

### 使用限制

宿主须能读取技能文件。执行前检查技能引用的脚本和外部服务。

### 开始使用

1. 参照 [`/plugin install fabric-skills@fabric-collection`](https://github.com/microsoft/skills-for-fabric/blob/25648a4efe364a302bf07940c8792ea98aab4047/README.md#L16) 核对所需文件和配置。
2. 在独立项目中只启用一项技能，用明确的请求检查生成文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/skills-for-fabric) 在 2026-12-30T14:30:54Z 记录了 1461 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-20T12:57:11Z · commit](https://github.com/microsoft/skills-for-fabric/commit/25648a4efe364a302bf07940c8792ea98aab4047)。

本次为文档复核，未安装或运行上游项目。

## English

Install Fabric skills and help agents work with analytics projects.

### Features

- [Upstream reference](https://github.com/microsoft/skills-for-fabric/blob/25648a4efe364a302bf07940c8792ea98aab4047/README.md) · agent skill
- **Inputs and outputs**　prompts → JSON/YAML

### Requirements

The example uses Copilot + Microsoft Fabric.

### Limitations

The host must read the skill format. Review referenced scripts and services before execution.

### Getting started

1. Open the upstream instructions at [`/plugin install fabric-skills@fabric-collection`](https://github.com/microsoft/skills-for-fabric/blob/25648a4efe364a302bf07940c8792ea98aab4047/README.md#L16) and check the settings for that revision.
2. Enable one skill in a scratch project and check its output against a specific request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/skills-for-fabric) recorded 1461 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-20T12:57:11Z](https://github.com/microsoft/skills-for-fabric/commit/25648a4efe364a302bf07940c8792ea98aab4047).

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
    "id": "skills-for-fabric",
    "name": "Skills for Fabric",
    "aliases": {
      "zh-CN": [],
      "en": [
        "skills-for-fabric"
      ]
    },
    "repository": "microsoft/skills-for-fabric",
    "repo_node_id": "R_kgDORSkhGA",
    "category": "ai",
    "summary": {
      "zh-CN": "安装 Fabric 数据技能，让智能体辅助处理分析项目。",
      "en": "Install Fabric skills and help agents work with analytics projects."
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
        "zh-CN": "安装 Fabric 数据技能，让智能体辅助处理分析项目。上游示例或接入说明见 /plugin install fabric-skills@fabric-collection。",
        "en": "Install Fabric skills and help agents work with analytics projects. See /plugin install fabric-skills@fabric-collection in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/skills-for-fabric/blob/25648a4efe364a302bf07940c8792ea98aab4047/README.md#L16"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/skills-for-fabric/commit/25648a4efe364a302bf07940c8792ea98aab4047",
        "occurred_at": "2026-12-20T12:57:11Z",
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
        "url": "https://github.com/microsoft/skills-for-fabric/blob/25648a4efe364a302bf07940c8792ea98aab4047/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/skills-for-fabric/blob/25648a4efe364a302bf07940c8792ea98aab4047/README.md#L16"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/skills-for-fabric"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "install-fabric-skills-help-agents-work-analytics-projects",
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
    "full_name": "microsoft/skills-for-fabric",
    "repo_node_id": "R_kgDORSkhGA",
    "stargazers_count": 1461,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/skills-for-fabric"
  }
}
```

</details>
