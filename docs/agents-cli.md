# agents-cli

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/agents-cli](https://github.com/google/agents-cli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6666 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

给编程助手配置智能体开发技能，辅助生成和测试代理工程。

### 主要功能

- 可从[上游文档](https://github.com/google/agents-cli/blob/e03bee121cbfe5761964b3ddbdc1ac252f45b756/README.md)了解命令行、智能体技能。
- **输入与输出**　自然语言指令 → 源代码

### 环境要求

示例使用 uv + Google Agents CLI。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`uvx google-agents-cli setup`](https://github.com/google/agents-cli/blob/e03bee121cbfe5761964b3ddbdc1ac252f45b756/README.md#L37) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/agents-cli) 在 2026-12-30T14:29:23Z 记录了 6666 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T10:13:31Z · commit](https://github.com/google/agents-cli/commit/e03bee121cbfe5761964b3ddbdc1ac252f45b756)。

本次为文档复核，未安装或运行上游项目。

## English

Configure coding assistants with skills for building and testing agents.

### Features

- [Upstream reference](https://github.com/google/agents-cli/blob/e03bee121cbfe5761964b3ddbdc1ac252f45b756/README.md) · CLI, agent skill
- **Inputs and outputs**　prompts → code

### Requirements

The example uses uv + Google Agents CLI.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`uvx google-agents-cli setup`](https://github.com/google/agents-cli/blob/e03bee121cbfe5761964b3ddbdc1ac252f45b756/README.md#L37) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/agents-cli) recorded 6666 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T10:13:31Z](https://github.com/google/agents-cli/commit/e03bee121cbfe5761964b3ddbdc1ac252f45b756).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "agents-cli",
    "name": "agents-cli",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/agents-cli",
    "repo_node_id": "R_kgDOR9TwcA",
    "category": "ai",
    "summary": {
      "zh-CN": "给编程助手配置智能体开发技能，辅助生成和测试代理工程。",
      "en": "Configure coding assistants with skills for building and testing agents."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "给编程助手配置智能体开发技能，辅助生成和测试代理工程。上游示例或接入说明见 uvx google-agents-cli setup。",
        "en": "Configure coding assistants with skills for building and testing agents. See uvx google-agents-cli setup in the upstream reference."
      },
      "source_url": "https://github.com/google/agents-cli/blob/e03bee121cbfe5761964b3ddbdc1ac252f45b756/README.md#L37"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/agents-cli/commit/e03bee121cbfe5761964b3ddbdc1ac252f45b756",
        "occurred_at": "2026-12-23T10:13:31Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/agents-cli/blob/e03bee121cbfe5761964b3ddbdc1ac252f45b756/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/agents-cli/blob/e03bee121cbfe5761964b3ddbdc1ac252f45b756/README.md#L37"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/agents-cli"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "configure-coding-assistants-skills-building-testing-agents",
        "developer-tooling"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "uvx google-agents-cli setup"
    }
  },
  "snapshot": {
    "full_name": "google/agents-cli",
    "repo_node_id": "R_kgDOR9TwcA",
    "stargazers_count": 6666,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/agents-cli"
  }
}
```

</details>
