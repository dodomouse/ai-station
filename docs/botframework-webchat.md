# BotFramework-WebChat

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/BotFramework-WebChat](https://github.com/microsoft/BotFramework-WebChat)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1786 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

把机器人会话嵌入网页，定制消息显示与输入控件。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/BotFramework-WebChat/blob/bd3bbc79b01436115a64ddbc03368d075a511b77/README.md)了解JS/TS接口。
- **输入与输出**　自然语言指令 → HTML/CSS

### 环境要求

示例使用 Node.js + Azure Bot Service。

### 使用限制

宿主框架和渲染环境会影响组件行为。需要在目标环境检查布局和交互。

### 开始使用

1. 参照 [`npm install botframework-webchat`](https://github.com/microsoft/BotFramework-WebChat/blob/bd3bbc79b01436115a64ddbc03368d075a511b77/README.md#L108) 核对所需文件和配置。
2. 在示例页面挂载一个组件，传入数据并检查交互。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/BotFramework-WebChat) 在 2026-12-30T14:30:51Z 记录了 1786 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T19:04:07Z · commit](https://github.com/microsoft/BotFramework-WebChat/commit/bd3bbc79b01436115a64ddbc03368d075a511b77)。

本次为文档复核，未安装或运行上游项目。

## English

Embed bot conversations in websites and customize message and input controls.

### Features

- [Upstream reference](https://github.com/microsoft/BotFramework-WebChat/blob/bd3bbc79b01436115a64ddbc03368d075a511b77/README.md) · JS/TS SDK
- **Inputs and outputs**　prompts → HTML/CSS

### Requirements

The example uses Node.js + Azure Bot Service.

### Limitations

The host framework and renderer affect component behavior. Check layout and interaction in the target environment.

### Getting started

1. Open the upstream instructions at [`npm install botframework-webchat`](https://github.com/microsoft/BotFramework-WebChat/blob/bd3bbc79b01436115a64ddbc03368d075a511b77/README.md#L108) and check the settings for that revision.
2. Mount one component in a sample view, supply data and check interactions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/BotFramework-WebChat) recorded 1786 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T19:04:07Z](https://github.com/microsoft/BotFramework-WebChat/commit/bd3bbc79b01436115a64ddbc03368d075a511b77).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "botframework-webchat",
    "name": "BotFramework-WebChat",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/BotFramework-WebChat",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2Mjg0MzkzMg==",
    "category": "development",
    "summary": {
      "zh-CN": "把机器人会话嵌入网页，定制消息显示与输入控件。",
      "en": "Embed bot conversations in websites and customize message and input controls."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把机器人会话嵌入网页，定制消息显示与输入控件。上游示例或接入说明见 npm install botframework-webchat。",
        "en": "Embed bot conversations in websites and customize message and input controls. See npm install botframework-webchat in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/BotFramework-WebChat/blob/bd3bbc79b01436115a64ddbc03368d075a511b77/README.md#L108"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/BotFramework-WebChat/commit/bd3bbc79b01436115a64ddbc03368d075a511b77",
        "occurred_at": "2026-12-28T19:04:07Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/BotFramework-WebChat/blob/bd3bbc79b01436115a64ddbc03368d075a511b77/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/BotFramework-WebChat/blob/bd3bbc79b01436115a64ddbc03368d075a511b77/README.md#L108"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/BotFramework-WebChat"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "embed-bot-conversations-websites-customize-message-input-controls",
        "ui-component-rendering"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install botframework-webchat"
    }
  },
  "snapshot": {
    "full_name": "microsoft/BotFramework-WebChat",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2Mjg0MzkzMg==",
    "stargazers_count": 1786,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/BotFramework-WebChat"
  }
}
```

</details>
