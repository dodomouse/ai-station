# UFO

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/UFO](https://github.com/microsoft/UFO)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 10274 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

协调桌面智能体处理跨应用任务，按屏幕状态选择下一步操作。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/UFO/blob/eae3c0a8d168c47cb10df0652e293e092eda1078/README.md)了解命令行。
- **输入与输出**　自然语言指令 / 桌面画面 → 文本 / 桌面画面

### 环境要求

示例使用 Python + UFO Galaxy。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`python -m galaxy --interactive`](https://github.com/microsoft/UFO/blob/eae3c0a8d168c47cb10df0652e293e092eda1078/README.md#L294) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/UFO) 在 2026-12-30T14:29:26Z 记录了 10274 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-14T04:20:48Z · commit](https://github.com/microsoft/UFO/commit/eae3c0a8d168c47cb10df0652e293e092eda1078)。

本次为文档复核，未安装或运行上游项目。

## English

Coordinate desktop agents across applications and select actions from screen state.

### Features

- [Upstream reference](https://github.com/microsoft/UFO/blob/eae3c0a8d168c47cb10df0652e293e092eda1078/README.md) · CLI
- **Inputs and outputs**　prompts / screenshots → text / screenshots

### Requirements

The example uses Python + UFO Galaxy.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`python -m galaxy --interactive`](https://github.com/microsoft/UFO/blob/eae3c0a8d168c47cb10df0652e293e092eda1078/README.md#L294) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/UFO) recorded 10274 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-14T04:20:48Z](https://github.com/microsoft/UFO/commit/eae3c0a8d168c47cb10df0652e293e092eda1078).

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
    "id": "ufo",
    "name": "UFO",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/UFO",
    "repo_node_id": "R_kgDOLCBXOw",
    "category": "automation",
    "summary": {
      "zh-CN": "协调桌面智能体处理跨应用任务，按屏幕状态选择下一步操作。",
      "en": "Coordinate desktop agents across applications and select actions from screen state."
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
        "zh-CN": "协调桌面智能体处理跨应用任务，按屏幕状态选择下一步操作。上游示例或接入说明见 python -m galaxy --interactive。",
        "en": "Coordinate desktop agents across applications and select actions from screen state. See python -m galaxy --interactive in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/UFO/blob/eae3c0a8d168c47cb10df0652e293e092eda1078/README.md#L294"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/UFO/commit/eae3c0a8d168c47cb10df0652e293e092eda1078",
        "occurred_at": "2026-10-14T04:20:48Z",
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
        "url": "https://github.com/microsoft/UFO/blob/eae3c0a8d168c47cb10df0652e293e092eda1078/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/UFO/blob/eae3c0a8d168c47cb10df0652e293e092eda1078/README.md#L294"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/UFO"
      }
    ],
    "ai_profile": {
      "subdomain": "desktop-mobile-automation",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "coordinate-desktop-agents-across-applications-select-actions-screen-state",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt",
        "desktop-screen"
      ],
      "outputs": [
        "text",
        "desktop-screen"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "python -m galaxy --interactive"
    }
  },
  "snapshot": {
    "full_name": "microsoft/UFO",
    "repo_node_id": "R_kgDOLCBXOw",
    "stargazers_count": 10274,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/UFO"
  }
}
```

</details>
