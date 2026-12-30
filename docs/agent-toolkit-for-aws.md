# agent-toolkit-for-aws

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3880 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

为编程助手安装 AWS 插件和 MCP 工具，查询服务并准备云资源配置。

### 主要功能

- 可从[上游文档](https://github.com/aws/agent-toolkit-for-aws/blob/aab2ced90d3e14d020b6d8924112920268eceb08/README.md)了解智能体技能、MCP服务。
- **输入与输出**　自然语言指令 → JSON/YAML

### 环境要求

示例使用 Claude Code + AWS。

### 使用限制

宿主须能读取技能文件。执行前检查技能引用的脚本和外部服务。

### 开始使用

1. 参照 [`/plugin install aws-core@anthropic-plugin-directory`](https://github.com/aws/agent-toolkit-for-aws/blob/aab2ced90d3e14d020b6d8924112920268eceb08/README.md#L31) 核对所需文件和配置。
2. 在独立项目中只启用一项技能，用明确的请求检查生成文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/agent-toolkit-for-aws) 在 2026-12-30T14:29:18Z 记录了 3880 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T08:31:18Z · commit](https://github.com/aws/agent-toolkit-for-aws/commit/aab2ced90d3e14d020b6d8924112920268eceb08)。

本次为文档复核，未安装或运行上游项目。

## English

Install AWS plugins and MCP tools for service queries and cloud configuration.

### Features

- [Upstream reference](https://github.com/aws/agent-toolkit-for-aws/blob/aab2ced90d3e14d020b6d8924112920268eceb08/README.md) · agent skill, MCP server
- **Inputs and outputs**　prompts → JSON/YAML

### Requirements

The example uses Claude Code + AWS.

### Limitations

The host must read the skill format. Review referenced scripts and services before execution.

### Getting started

1. Open the upstream instructions at [`/plugin install aws-core@anthropic-plugin-directory`](https://github.com/aws/agent-toolkit-for-aws/blob/aab2ced90d3e14d020b6d8924112920268eceb08/README.md#L31) and check the settings for that revision.
2. Enable one skill in a scratch project and check its output against a specific request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/agent-toolkit-for-aws) recorded 3880 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T08:31:18Z](https://github.com/aws/agent-toolkit-for-aws/commit/aab2ced90d3e14d020b6d8924112920268eceb08).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "agent-toolkit-for-aws",
    "name": "agent-toolkit-for-aws",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/agent-toolkit-for-aws",
    "repo_node_id": "R_kgDOSKiaLg",
    "category": "ai",
    "summary": {
      "zh-CN": "为编程助手安装 AWS 插件和 MCP 工具，查询服务并准备云资源配置。",
      "en": "Install AWS plugins and MCP tools for service queries and cloud configuration."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为编程助手安装 AWS 插件和 MCP 工具，查询服务并准备云资源配置。上游示例或接入说明见 /plugin install aws-core@anthropic-plugin-directory。",
        "en": "Install AWS plugins and MCP tools for service queries and cloud configuration. See /plugin install aws-core@anthropic-plugin-directory in the upstream reference."
      },
      "source_url": "https://github.com/aws/agent-toolkit-for-aws/blob/aab2ced90d3e14d020b6d8924112920268eceb08/README.md#L31"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/agent-toolkit-for-aws/commit/aab2ced90d3e14d020b6d8924112920268eceb08",
        "occurred_at": "2026-12-30T08:31:18Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/aws/agent-toolkit-for-aws/blob/aab2ced90d3e14d020b6d8924112920268eceb08/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/agent-toolkit-for-aws/blob/aab2ced90d3e14d020b6d8924112920268eceb08/README.md#L31"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/agent-toolkit-for-aws"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "mcp-server"
      ],
      "capabilities": [
        "install-aws-plugins-mcp-tools-service-queries-cloud-configuration",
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
      "callable_entrypoint": "/plugin install aws-core@anthropic-plugin-directory"
    }
  },
  "snapshot": {
    "full_name": "aws/agent-toolkit-for-aws",
    "repo_node_id": "R_kgDOSKiaLg",
    "stargazers_count": 3880,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/agent-toolkit-for-aws"
  }
}
```

</details>
