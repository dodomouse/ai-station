# Microsoft Copilot SDK

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/copilot-sdk](https://github.com/microsoft/copilot-sdk)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 10809 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在应用中启动 Copilot 会话，委托规划、工具调用和文件编辑。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/copilot-sdk/blob/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e/README.md)了解JS/TS接口、Python接口。
- **输入与输出**　自然语言指令 → 文本 / 源代码

### 环境要求

示例使用 Node.js + Copilot SDK。

### 使用限制

需要 Copilot 订阅或受支持的自带密钥配置，运行时打包方式因语言而异。

### 开始使用

1. 参照 [`npm install @microsoft/copilot-sdk`](https://github.com/microsoft/copilot-sdk/blob/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e/README.md#L27) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/copilot-sdk) 在 2026-12-30T14:29:26Z 记录了 10809 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T01:35:42Z · commit](https://github.com/microsoft/copilot-sdk/commit/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e)。

本次为文档复核，未安装或运行上游项目。

## English

Embed Copilot sessions and delegate planning, tool calls and file edits.

### Features

- [Upstream reference](https://github.com/microsoft/copilot-sdk/blob/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e/README.md) · JS/TS SDK, Python SDK
- **Inputs and outputs**　prompts → text / code

### Requirements

The example uses Node.js + Copilot SDK.

### Limitations

Use a Copilot subscription or supported BYOK configuration. Runtime packaging differs by language.

### Getting started

1. Open the upstream instructions at [`npm install @microsoft/copilot-sdk`](https://github.com/microsoft/copilot-sdk/blob/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e/README.md#L27) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/copilot-sdk) recorded 10809 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T01:35:42Z](https://github.com/microsoft/copilot-sdk/commit/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e).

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
    "id": "copilot-sdk",
    "name": "Microsoft Copilot SDK",
    "aliases": {
      "zh-CN": [],
      "en": [
        "copilot-sdk"
      ]
    },
    "repository": "microsoft/copilot-sdk",
    "repo_node_id": "R_kgDOQ5Wxyg",
    "category": "ai",
    "summary": {
      "zh-CN": "在应用中启动 Copilot 会话，委托规划、工具调用和文件编辑。",
      "en": "Embed Copilot sessions and delegate planning, tool calls and file edits."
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
        "zh-CN": "在应用中启动 Copilot 会话，委托规划、工具调用和文件编辑。上游示例或接入说明见 npm install @microsoft/copilot-sdk。",
        "en": "Embed Copilot sessions and delegate planning, tool calls and file edits. See npm install @microsoft/copilot-sdk in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/copilot-sdk/blob/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e/README.md#L27"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/copilot-sdk/commit/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e",
        "occurred_at": "2026-12-30T01:35:42Z",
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
        "url": "https://github.com/microsoft/copilot-sdk/blob/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/copilot-sdk/blob/0eca029279ab39eaac6c2d8bc77f899a1cc04f1e/README.md#L27"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/copilot-sdk"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "js-ts-sdk",
        "python-sdk"
      ],
      "capabilities": [
        "embed-copilot-sessions-delegate-planning-tool-calls-file-edits",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install @microsoft/copilot-sdk"
    }
  },
  "snapshot": {
    "full_name": "microsoft/copilot-sdk",
    "repo_node_id": "R_kgDOQ5Wxyg",
    "stargazers_count": 10809,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/copilot-sdk"
  }
}
```

</details>
