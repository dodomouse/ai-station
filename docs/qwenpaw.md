# QwenPaw

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[agentscope-ai/QwenPaw](https://github.com/agentscope-ai/QwenPaw)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 38829 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

在本机启动个人助手，配置模型和消息渠道来处理跨会话任务。

### 环境要求

示例环境为 Python 3.11–3.13, qwenpaw。安装与配置参见[对应版本的项目说明](https://github.com/agentscope-ai/QwenPaw/blob/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8/README.md)。

### 使用限制

先执行 qwenpaw init --defaults，默认初始化不能替代模型服务配置。

### 开始使用

1. 打开[上游用法](https://github.com/agentscope-ai/QwenPaw/blob/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8/README.md#L104)，按示例准备输入和参数。入口为 `qwenpaw app`。
2. 发送一条测试消息，再追问一次，核对回复与会话上下文。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/agentscope-ai/QwenPaw)于 2026-12-30T14:29:16Z 记录 38829 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/agentscope-ai/QwenPaw/commit/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Host a personal assistant locally and connect models and messaging channels for ongoing tasks.

### Requirements

The example uses Python 3.11–3.13, qwenpaw. See the [project guide at the reviewed revision](https://github.com/agentscope-ai/QwenPaw/blob/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8/README.md) for setup details.

### Limitations

Run qwenpaw init --defaults first and configure a working model provider separately.

### Getting started

1. Follow the [upstream example](https://github.com/agentscope-ai/QwenPaw/blob/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8/README.md#L104) to prepare the inputs and arguments for `qwenpaw app`.
2. Send a test message and a follow-up, then check the reply against the session context.

### Review and sources

The [GitHub API](https://api.github.com/repos/agentscope-ai/QwenPaw) snapshot at 2026-12-30T14:29:16Z recorded 38829 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/agentscope-ai/QwenPaw/commit/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "qwenpaw",
    "name": "QwenPaw",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "agentscope-ai/QwenPaw",
    "repo_node_id": "R_kgDORXVykw",
    "category": "ai",
    "summary": {
      "zh-CN": "在本机启动个人助手，配置模型和消息渠道来处理跨会话任务。",
      "en": "Host a personal assistant locally and connect models and messaging channels for ongoing tasks."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在本机启动个人助手，配置模型和消息渠道来处理跨会话任务。",
        "en": "Host a personal assistant locally and connect models and messaging channels for ongoing tasks."
      },
      "source_url": "https://github.com/agentscope-ai/QwenPaw/blob/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8/README.md#L104"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/agentscope-ai/QwenPaw/commit/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8",
        "occurred_at": "2026-12-30T10:56:29Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/agentscope-ai/QwenPaw/blob/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/agentscope-ai/QwenPaw/blob/f1489f0daef7396e40e1fb9b1ca8a9f9ce4266a8/README.md#L104"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/agentscope-ai/QwenPaw"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "personal-assistant",
        "channel-integration"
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
      "callable_entrypoint": "qwenpaw app",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "agentscope-ai/QwenPaw",
    "stargazers_count": 38829,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/agentscope-ai/QwenPaw",
    "repo_node_id": "R_kgDORXVykw",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
