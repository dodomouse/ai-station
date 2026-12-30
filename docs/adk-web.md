# adk-web

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/adk-web](https://github.com/google/adk-web)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1093 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

用可视化工作区调试智能体会话，查看工具调用与事件。

### 主要功能

- 可从[上游文档](https://github.com/google/adk-web/blob/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c/README.md)了解Web界面。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Google ADK + browser。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`adk web`](https://github.com/google/adk-web/blob/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c/README.md#L1) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/adk-web) 在 2026-12-30T14:30:46Z 记录了 1093 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T18:39:22Z · commit](https://github.com/google/adk-web/commit/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c)。

本次为文档复核，未安装或运行上游项目。

## English

Debug agent sessions visually and inspect tool calls and events.

### Features

- [Upstream reference](https://github.com/google/adk-web/blob/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c/README.md) · web UI
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Google ADK + browser.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`adk web`](https://github.com/google/adk-web/blob/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c/README.md#L1) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/adk-web) recorded 1093 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T18:39:22Z](https://github.com/google/adk-web/commit/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c).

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
    "id": "adk-web",
    "name": "adk-web",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/adk-web",
    "repo_node_id": "R_kgDOOk6zgg",
    "category": "ai",
    "summary": {
      "zh-CN": "用可视化工作区调试智能体会话，查看工具调用与事件。",
      "en": "Debug agent sessions visually and inspect tool calls and events."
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
        "zh-CN": "用可视化工作区调试智能体会话，查看工具调用与事件。上游示例或接入说明见 adk web。",
        "en": "Debug agent sessions visually and inspect tool calls and events. See adk web in the upstream reference."
      },
      "source_url": "https://github.com/google/adk-web/blob/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c/README.md#L1"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/adk-web/commit/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c",
        "occurred_at": "2026-12-18T18:39:22Z",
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
        "url": "https://github.com/google/adk-web/blob/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/adk-web/blob/33b24b46069d4c9f7fa8aeba5f7728c3fcbb057c/README.md#L1"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/adk-web"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "debug-agent-sessions-visually-inspect-tool-calls-events",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/adk-web",
    "repo_node_id": "R_kgDOOk6zgg",
    "stargazers_count": 1093,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/adk-web"
  }
}
```

</details>
