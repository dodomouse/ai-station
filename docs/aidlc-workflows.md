# aidlc-workflows

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 7632 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

按开发阶段引导编程助手，把需求拆分为可验证的交付步骤。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/aidlc-workflows/blob/bc22e1b6905527a5c8b23ee1e0792a752b170eb1/README.md)了解命令行、智能体技能。
- **输入与输出**　自然语言指令 → Markdown / 源代码

### 环境要求

示例使用 AI-DLC + Codex CLI。

### 使用限制

宿主须能读取技能文件。执行前检查技能引用的脚本和外部服务。

### 开始使用

1. 参照 [`aidlc`](https://github.com/awslabs/aidlc-workflows/blob/bc22e1b6905527a5c8b23ee1e0792a752b170eb1/README.md#L20) 核对所需文件和配置。
2. 在独立项目中只启用一项技能，用明确的请求检查生成文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/aidlc-workflows) 在 2026-12-30T14:29:18Z 记录了 7632 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T17:32:43Z · commit](https://github.com/awslabs/aidlc-workflows/commit/bc22e1b6905527a5c8b23ee1e0792a752b170eb1)。

本次为文档复核，未安装或运行上游项目。

## English

Guide coding assistants through development stages and turn requirements into verifiable delivery steps.

### Features

- [Upstream reference](https://github.com/awslabs/aidlc-workflows/blob/bc22e1b6905527a5c8b23ee1e0792a752b170eb1/README.md) · CLI, agent skill
- **Inputs and outputs**　prompts → Markdown / code

### Requirements

The example uses AI-DLC + Codex CLI.

### Limitations

The host must read the skill format. Review referenced scripts and services before execution.

### Getting started

1. Open the upstream instructions at [`aidlc`](https://github.com/awslabs/aidlc-workflows/blob/bc22e1b6905527a5c8b23ee1e0792a752b170eb1/README.md#L20) and check the settings for that revision.
2. Enable one skill in a scratch project and check its output against a specific request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/aidlc-workflows) recorded 7632 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T17:32:43Z](https://github.com/awslabs/aidlc-workflows/commit/bc22e1b6905527a5c8b23ee1e0792a752b170eb1).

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
    "id": "aidlc-workflows",
    "name": "aidlc-workflows",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/aidlc-workflows",
    "repo_node_id": "R_kgDOQVR38w",
    "category": "ai",
    "summary": {
      "zh-CN": "按开发阶段引导编程助手，把需求拆分为可验证的交付步骤。",
      "en": "Guide coding assistants through development stages and turn requirements into verifiable delivery steps."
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
        "zh-CN": "按开发阶段引导编程助手，把需求拆分为可验证的交付步骤。上游示例或接入说明见 aidlc。",
        "en": "Guide coding assistants through development stages and turn requirements into verifiable delivery steps. See aidlc in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/aidlc-workflows/blob/bc22e1b6905527a5c8b23ee1e0792a752b170eb1/README.md#L20"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/aidlc-workflows/commit/bc22e1b6905527a5c8b23ee1e0792a752b170eb1",
        "occurred_at": "2026-12-29T17:32:43Z",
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
        "url": "https://github.com/awslabs/aidlc-workflows/blob/bc22e1b6905527a5c8b23ee1e0792a752b170eb1/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/aidlc-workflows/blob/bc22e1b6905527a5c8b23ee1e0792a752b170eb1/README.md#L20"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/aidlc-workflows"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "guide-coding-assistants-through-development-stages-turn-requirements-verifi",
        "agent-skill-integration"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "markdown",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "awslabs/aidlc-workflows",
    "repo_node_id": "R_kgDOQVR38w",
    "stargazers_count": 7632,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/aidlc-workflows"
  }
}
```

</details>
