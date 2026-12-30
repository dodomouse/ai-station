# Agenta

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Agenta-AI/agenta](https://github.com/Agenta-AI/agenta)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4915 |
| 评估时间 / Evaluated at | 2026-11-17T14:24:53.147199Z |
| 快照时间 / Snapshot recorded at | 2026-11-17T14:14:37.919Z |

## 中文

通过对话配置团队智能体，连接应用，并按计划或事件执行任务。

给 AI 提供应用工具、浏览器、共享文件和权限控制，完成团队运营与文档任务。

### 主要功能

- 通过对话创建智能体并接收改进反馈。
- 在网页、Slack、Telegram 或 WhatsApp 中使用智能体。
- 为工具设置读写权限和人工审批。

### 环境要求

- 选择 Agenta Cloud 或按自托管指南部署。
- 准备托管模型访问方式，或配置 Ollama 自托管模型。

### 使用限制

- Agenta 面向团队的自主任务，不是固定步骤的可视化流程编辑器。
- 连接聊天应用或业务系统时，需要配置各系统权限。

### 开始使用

1. 阅读[官方入门说明](https://github.com/Agenta-AI/agenta/blob/main/README.md#get-started)。
2. 按[自托管指南](https://agenta.ai/docs/self-host/quick-start)部署，或选择 Cloud。
3. 创建一个智能体，配置工具权限并测试任务。

### 收录与来源

AI 任务用途已依据官方文档核对。Star 为 2026-11-17T14:14:37.919Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-11-13 · commit](https://github.com/Agenta-AI/agenta/commit/8d6f0dff68eab619a4b5ae32970c342f005df74e)。Merge pull request #8276 from Agenta-AI/release/v0.128.13

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/Agenta-AI/agenta/blob/main/README.md)
- [GitHub 元数据 / GitHub metadata](https://api.github.com/repos/Agenta-AI/agenta)
- [官方入门说明 / getting-started instructions](https://github.com/Agenta-AI/agenta/blob/main/README.md#get-started)
- [自托管指南 / self-hosting guide](https://agenta.ai/docs/self-host/quick-start)

## English

Builds shared team agents through conversation, with connected apps and scheduled or event-triggered runs.

Gives agents app tools, a browser, shared files and permissions for team operations and document work.

### Features

- Create agents through conversation and refine them with feedback.
- Use agents in the web app, Slack, Telegram or WhatsApp.
- Set read/write permissions and human approvals for tools.

### Requirements

- Choose Agenta Cloud or follow the self-hosting guide.
- Provide access to a hosted model or configure a self-hosted model through Ollama.

### Limitations

- Agenta targets autonomous team tasks rather than a visual editor for fixed workflow steps.
- Chat and business-system integrations require permissions in those systems.

### Getting started

1. Read the [getting-started instructions](https://github.com/Agenta-AI/agenta/blob/main/README.md#get-started).
2. Follow the [self-hosting guide](https://agenta.ai/docs/self-host/quick-start), or choose Cloud.
3. Create an agent, configure tool permissions and test a task.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-11-17T14:14:37.919Z meets the total-Star threshold of 1,000.

Recent activity: [2026-11-13 · commit](https://github.com/Agenta-AI/agenta/commit/8d6f0dff68eab619a4b5ae32970c342f005df74e).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/Agenta-AI/agenta/blob/main/README.md)
- [GitHub 元数据 / GitHub metadata](https://api.github.com/repos/Agenta-AI/agenta)
- [官方入门说明 / getting-started instructions](https://github.com/Agenta-AI/agenta/blob/main/README.md#get-started)
- [自托管指南 / self-hosting guide](https://agenta.ai/docs/self-host/quick-start)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-11-17T14:24:53.147199Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "agenta",
    "name": "Agenta",
    "repository": "Agenta-AI/agenta",
    "repo_node_id": "R_kgDOJbjazA",
    "category": "ai",
    "summary": {
      "zh-CN": "支持自托管或云端的团队智能体 Web 平台，可通过对话创建智能体并接入 Slack/Telegram/WhatsApp，支持应用连接、读写权限与人工审批。",
      "en": "Self-hosted or cloud web workspace and chat-channel platform (Slack, Telegram, WhatsApp) for building shared team agents with app tools, permissions, and approvals."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-17T14:24:53.147199Z",
        "en": "2026-11-17T14:24:53.147199Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "给 AI 提供应用工具、浏览器、共享文件和权限控制，完成团队运营与文档任务。",
        "en": "Gives agents app tools, a browser, shared files and permissions for team operations and document work."
      },
      "source_url": "https://github.com/Agenta-AI/agenta/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Agenta-AI/agenta/commit/8d6f0dff68eab619a4b5ae32970c342f005df74e",
        "occurred_at": "2026-11-13T00:08:28Z",
        "reviewed_at": "2026-11-17T14:24:53.147199Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Merge pull request #8276 from Agenta-AI/release/v0.128.13 此记录用于证明窗口内活动。",
          "en": "The recorded commit establishes repository activity within the review window; it is not runtime validation or proof that a proposed change was merged."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/Agenta-AI/agenta/blob/main/README.md"
      },
      {
        "title": "GitHub 元数据 / GitHub metadata",
        "url": "https://api.github.com/repos/Agenta-AI/agenta"
      },
      {
        "title": "官方入门说明 / getting-started instructions",
        "url": "https://github.com/Agenta-AI/agenta/blob/main/README.md#get-started"
      },
      {
        "title": "自托管指南 / self-hosting guide",
        "url": "https://agenta.ai/docs/self-host/quick-start"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "web-ui",
        "docker-service",
        "http-api"
      ],
      "capabilities": [
        "conversational-team-agent-builder",
        "multi-channel-chat-deployment",
        "tool-permission-and-approval-gating",
        "scheduled-and-event-triggered-runs"
      ],
      "inputs": [
        "natural-language-prompt",
        "pdf-document",
        "url-webpage"
      ],
      "outputs": [
        "text",
        "markdown",
        "json-yaml"
      ],
      "platforms": [
        "docker",
        "browser",
        "linux"
      ],
      "callable_entrypoint": null,
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Agenta-AI/agenta",
    "repo_node_id": "R_kgDOJbjazA",
    "stargazers_count": 4915,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-11-17T14:14:37.919Z",
    "source_url": "https://api.github.com/repos/Agenta-AI/agenta"
  }
}
```

</details>
