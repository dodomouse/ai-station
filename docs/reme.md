# ReMe

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[agentscope-ai/ReMe](https://github.com/agentscope-ai/ReMe)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3977 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

用文件服务保存和整理工作笔记，让后续智能体读取上次任务的交接内容。

### 环境要求

示例环境为 Python 3.11+, reme-ai。安装与配置参见[对应版本的项目说明](https://github.com/agentscope-ai/ReMe/blob/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2/README.md)。

### 使用限制

不同会话要连接同一服务，自动总结新对话还要选择模型和日志来源。

### 开始使用

1. 打开[上游用法](https://github.com/agentscope-ai/ReMe/blob/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2/README.md#L85)，按示例准备输入和参数。入口为 `reme start`。
2. 写入一条可识别的测试事实，在新一轮提问中核对检索结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/agentscope-ai/ReMe)于 2026-12-30T14:29:16Z 记录 3977 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/agentscope-ai/ReMe/commit/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Store and organize working notes through a file service so another agent can retrieve a task handoff.

### Requirements

The example uses Python 3.11+, reme-ai. See the [project guide at the reviewed revision](https://github.com/agentscope-ai/ReMe/blob/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2/README.md) for setup details.

### Limitations

Use the same service across sessions. Conversation summaries also require a model and selected log sources.

### Getting started

1. Follow the [upstream example](https://github.com/agentscope-ai/ReMe/blob/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2/README.md#L85) to prepare the inputs and arguments for `reme start`.
2. Store a distinctive test fact and check whether a subsequent query retrieves it.

### Review and sources

The [GitHub API](https://api.github.com/repos/agentscope-ai/ReMe) snapshot at 2026-12-30T14:29:16Z recorded 3977 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/agentscope-ai/ReMe/commit/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "reme",
    "name": "ReMe",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "agentscope-ai/ReMe",
    "repo_node_id": "R_kgDOMpyQsg",
    "category": "ai",
    "summary": {
      "zh-CN": "用文件服务保存和整理工作笔记，让后续智能体读取上次任务的交接内容。",
      "en": "Store and organize working notes through a file service so another agent can retrieve a task handoff."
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
        "zh-CN": "用文件服务保存和整理工作笔记，让后续智能体读取上次任务的交接内容。",
        "en": "Store and organize working notes through a file service so another agent can retrieve a task handoff."
      },
      "source_url": "https://github.com/agentscope-ai/ReMe/blob/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2/README.md#L85"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/agentscope-ai/ReMe/commit/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2",
        "occurred_at": "2026-12-29T08:15:24Z",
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
        "url": "https://github.com/agentscope-ai/ReMe/blob/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/agentscope-ai/ReMe/blob/3671e2cf17e7cb7f14b0bc080b536dcd36105bf2/README.md#L85"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/agentscope-ai/ReMe"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-memory-context",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "file-memory",
        "context-handoff"
      ],
      "inputs": [
        "markdown",
        "text"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "linux",
        "macos"
      ],
      "callable_entrypoint": "reme start",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "agentscope-ai/ReMe",
    "stargazers_count": 3977,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/agentscope-ai/ReMe",
    "repo_node_id": "R_kgDOMpyQsg",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
