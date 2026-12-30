# ADK for TypeScript

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/adk-js](https://github.com/google/adk-js)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1593 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

用 TypeScript 定义智能体和工具，运行交互式开发会话。

### 主要功能

- 可从[上游文档](https://github.com/google/adk-js/blob/6a2970a4211950abb1b9c895bc659681833e0728/README.md)了解JS/TS接口、命令行。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Node.js + npm。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`npm install @google/adk`](https://github.com/google/adk-js/blob/6a2970a4211950abb1b9c895bc659681833e0728/README.md#L58) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/adk-js) 在 2026-12-30T14:30:46Z 记录了 1593 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-26T20:43:35Z · commit](https://github.com/google/adk-js/commit/6a2970a4211950abb1b9c895bc659681833e0728)。

本次为文档复核，未安装或运行上游项目。

## English

Define TypeScript agents and tools and run interactive development sessions.

### Features

- [Upstream reference](https://github.com/google/adk-js/blob/6a2970a4211950abb1b9c895bc659681833e0728/README.md) · JS/TS SDK, CLI
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Node.js + npm.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`npm install @google/adk`](https://github.com/google/adk-js/blob/6a2970a4211950abb1b9c895bc659681833e0728/README.md#L58) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/adk-js) recorded 1593 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-26T20:43:35Z](https://github.com/google/adk-js/commit/6a2970a4211950abb1b9c895bc659681833e0728).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "adk-js",
    "name": "ADK for TypeScript",
    "aliases": {
      "zh-CN": [],
      "en": [
        "adk-js"
      ]
    },
    "repository": "google/adk-js",
    "repo_node_id": "R_kgDOPdobVw",
    "category": "ai",
    "summary": {
      "zh-CN": "用 TypeScript 定义智能体和工具，运行交互式开发会话。",
      "en": "Define TypeScript agents and tools and run interactive development sessions."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 TypeScript 定义智能体和工具，运行交互式开发会话。上游示例或接入说明见 npm install @google/adk。",
        "en": "Define TypeScript agents and tools and run interactive development sessions. See npm install @google/adk in the upstream reference."
      },
      "source_url": "https://github.com/google/adk-js/blob/6a2970a4211950abb1b9c895bc659681833e0728/README.md#L58"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/adk-js/commit/6a2970a4211950abb1b9c895bc659681833e0728",
        "occurred_at": "2026-12-26T20:43:35Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/adk-js/blob/6a2970a4211950abb1b9c895bc659681833e0728/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/adk-js/blob/6a2970a4211950abb1b9c895bc659681833e0728/README.md#L58"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/adk-js"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "js-ts-sdk",
        "cli"
      ],
      "capabilities": [
        "define-typescript-agents-tools-run-interactive-development-sessions",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install @google/adk"
    }
  },
  "snapshot": {
    "full_name": "google/adk-js",
    "repo_node_id": "R_kgDOPdobVw",
    "stargazers_count": 1593,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/adk-js"
  }
}
```

</details>
