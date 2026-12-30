# aspire-samples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/aspire-samples](https://github.com/microsoft/aspire-samples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1211 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

复用 Aspire 的 Python 智能体样例，将 OpenAI 请求接入 FastAPI 服务。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/aspire-samples/blob/f4d56b5aa55ca724c41748eadb5944fd449160e8/README.md)了解技术资料、HTTP接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Python + FastAPI + TypeScript AppHost + Docker Compose。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`samples/python-openai-agent`](https://github.com/microsoft/aspire-samples/blob/f4d56b5aa55ca724c41748eadb5944fd449160e8/README.md#L67) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/aspire-samples) 在 2026-12-30T14:30:54Z 记录了 1211 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-10T17:39:44Z · commit](https://github.com/microsoft/aspire-samples/commit/f4d56b5aa55ca724c41748eadb5944fd449160e8)。

本次为文档复核，未安装或运行上游项目。

## English

Adapt an Aspire agent sample and expose OpenAI interactions through FastAPI.

### Features

- [Upstream reference](https://github.com/microsoft/aspire-samples/blob/f4d56b5aa55ca724c41748eadb5944fd449160e8/README.md) · documentation, HTTP API
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Python + FastAPI + TypeScript AppHost + Docker Compose.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`samples/python-openai-agent`](https://github.com/microsoft/aspire-samples/blob/f4d56b5aa55ca724c41748eadb5944fd449160e8/README.md#L67) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/aspire-samples) recorded 1211 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-10T17:39:44Z](https://github.com/microsoft/aspire-samples/commit/f4d56b5aa55ca724c41748eadb5944fd449160e8).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:51:41Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "aspire-samples",
    "name": "aspire-samples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/aspire-samples",
    "repo_node_id": "R_kgDOKksN5Q",
    "category": "ai",
    "summary": {
      "zh-CN": "复用 Aspire 的 Python 智能体样例，将 OpenAI 请求接入 FastAPI 服务。",
      "en": "Adapt an Aspire agent sample and expose OpenAI interactions through FastAPI."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:51:41Z",
        "en": "2026-12-30T14:51:41Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "复用 Aspire 的 Python 智能体样例，将 OpenAI 请求接入 FastAPI 服务。上游示例或接入说明见 samples/python-openai-agent。",
        "en": "Adapt an Aspire agent sample and expose OpenAI interactions through FastAPI. See samples/python-openai-agent in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/aspire-samples/blob/f4d56b5aa55ca724c41748eadb5944fd449160e8/README.md#L67"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/aspire-samples/commit/f4d56b5aa55ca724c41748eadb5944fd449160e8",
        "occurred_at": "2026-12-10T17:39:44Z",
        "reviewed_at": "2026-12-30T14:51:41Z",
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
        "url": "https://github.com/microsoft/aspire-samples/blob/f4d56b5aa55ca724c41748eadb5944fd449160e8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/aspire-samples/blob/f4d56b5aa55ca724c41748eadb5944fd449160e8/README.md#L67"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/aspire-samples"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "documentation-book",
        "http-api"
      ],
      "capabilities": [
        "adapt-aspire-agent-sample-expose-openai-interactions-through-fastapi",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/aspire-samples",
    "repo_node_id": "R_kgDOKksN5Q",
    "stargazers_count": 1211,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/aspire-samples"
  }
}
```

</details>
