# ChatUI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/ChatUI](https://github.com/alibaba/ChatUI)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4470 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

为对话应用维护消息列表和输入状态，用气泡组件展示用户和助手的回答。

### 环境要求

示例环境为 React, @chatui/core。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/ChatUI/blob/06c3126ad25a0735c9b48f40582075371ad04cf3/README.md)。

### 使用限制

示例负责界面交互，实际模型请求需接到 onSend 处理函数。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/ChatUI/blob/06c3126ad25a0735c9b48f40582075371ad04cf3/README.md#L58)，按示例准备输入和参数。入口为 `useMessages`。
2. 挂载最小示例，修改一项输入，检查页面渲染结果和事件回调。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/ChatUI)于 2026-12-30T14:29:16Z 记录 4470 Star，达到 1,000 Star 的收录门槛。[2026-10-12 的提交](https://github.com/alibaba/ChatUI/commit/06c3126ad25a0735c9b48f40582075371ad04cf3)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Manage conversation state and display user and assistant messages in React chat bubbles.

### Requirements

The example uses React, @chatui/core. See the [project guide at the reviewed revision](https://github.com/alibaba/ChatUI/blob/06c3126ad25a0735c9b48f40582075371ad04cf3/README.md) for setup details.

### Limitations

Connect model requests to the onSend handler to replace the example UI behavior.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/ChatUI/blob/06c3126ad25a0735c9b48f40582075371ad04cf3/README.md#L58) to prepare the inputs and arguments for `useMessages`.
2. Mount a minimal example, change one input and inspect the rendered view and event callback.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/ChatUI) snapshot at 2026-12-30T14:29:16Z recorded 4470 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-12](https://github.com/alibaba/ChatUI/commit/06c3126ad25a0735c9b48f40582075371ad04cf3) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "chatui",
    "name": "ChatUI",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/ChatUI",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODQ4NjQxNzY=",
    "category": "development",
    "summary": {
      "zh-CN": "为对话应用维护消息列表和输入状态，用气泡组件展示用户和助手的回答。",
      "en": "Manage conversation state and display user and assistant messages in React chat bubbles."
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
        "zh-CN": "为对话应用维护消息列表和输入状态，用气泡组件展示用户和助手的回答。",
        "en": "Manage conversation state and display user and assistant messages in React chat bubbles."
      },
      "source_url": "https://github.com/alibaba/ChatUI/blob/06c3126ad25a0735c9b48f40582075371ad04cf3/README.md#L58"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/ChatUI/commit/06c3126ad25a0735c9b48f40582075371ad04cf3",
        "occurred_at": "2026-10-12T02:53:57Z",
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
        "url": "https://github.com/alibaba/ChatUI/blob/06c3126ad25a0735c9b48f40582075371ad04cf3/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/ChatUI/blob/06c3126ad25a0735c9b48f40582075371ad04cf3/README.md#L58"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/ChatUI"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "chat-ui",
        "message-state"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "useMessages",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/ChatUI",
    "stargazers_count": 4470,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/ChatUI",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODQ4NjQxNzY=",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
