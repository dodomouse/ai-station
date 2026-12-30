# WeSmartFlow

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/WeSmartFlow](https://github.com/Tencent/WeSmartFlow)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1068 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

将学习问题转成互动讲解、复习卡片和二维或三维教学视频。

### 环境要求

示例环境为 Python 3.10+, Node.js 24+, Chromium。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/WeSmartFlow/blob/046a2b46f1689d0b2ce0ec8cdad6fb629063f772/README.md)。

### 使用限制

配置文件须放在仓库根目录，渲染视频还需安装 Playwright 的 Chromium。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/WeSmartFlow/blob/046a2b46f1689d0b2ce0ec8cdad6fb629063f772/README.md#L321)，按示例准备输入和参数。入口为 `./start.sh`。
2. 输入一个概念问题，核对讲解卡片和演示步骤，再试做复习题。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/WeSmartFlow)于 2026-12-30T14:29:14Z 记录 1068 Star，达到 1,000 Star 的收录门槛。[2026-12-23 的提交](https://github.com/Tencent/WeSmartFlow/commit/046a2b46f1689d0b2ce0ec8cdad6fb629063f772)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Turn study questions into interactive explanations, review cards and rendered 2D or 3D lessons.

### Requirements

The example uses Python 3.10+, Node.js 24+, Chromium. See the [project guide at the reviewed revision](https://github.com/Tencent/WeSmartFlow/blob/046a2b46f1689d0b2ce0ec8cdad6fb629063f772/README.md) for setup details.

### Limitations

Keep the environment file at the repository root and install Playwright Chromium for video rendering.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/WeSmartFlow/blob/046a2b46f1689d0b2ce0ec8cdad6fb629063f772/README.md#L321) to prepare the inputs and arguments for `./start.sh`.
2. Ask about one concept, check the explanation and demonstration, then try a review question.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/WeSmartFlow) snapshot at 2026-12-30T14:29:14Z recorded 1068 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-23](https://github.com/Tencent/WeSmartFlow/commit/046a2b46f1689d0b2ce0ec8cdad6fb629063f772) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "wesmartflow",
    "name": "WeSmartFlow",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/WeSmartFlow",
    "repo_node_id": "R_kgDOSeNgXQ",
    "category": "knowledge",
    "summary": {
      "zh-CN": "将学习问题转成互动讲解、复习卡片和二维或三维教学视频。",
      "en": "Turn study questions into interactive explanations, review cards and rendered 2D or 3D lessons."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将学习问题转成互动讲解、复习卡片和二维或三维教学视频。",
        "en": "Turn study questions into interactive explanations, review cards and rendered 2D or 3D lessons."
      },
      "source_url": "https://github.com/Tencent/WeSmartFlow/blob/046a2b46f1689d0b2ce0ec8cdad6fb629063f772/README.md#L321"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/WeSmartFlow/commit/046a2b46f1689d0b2ce0ec8cdad6fb629063f772",
        "occurred_at": "2026-12-23T12:28:48Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent/WeSmartFlow/blob/046a2b46f1689d0b2ce0ec8cdad6fb629063f772/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/WeSmartFlow/blob/046a2b46f1689d0b2ce0ec8cdad6fb629063f772/README.md#L321"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/WeSmartFlow"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "ai-tutoring",
        "video-lessons"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "html-css",
        "video"
      ],
      "platforms": [
        "browser",
        "linux"
      ],
      "callable_entrypoint": "./start.sh",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/WeSmartFlow",
    "stargazers_count": 1068,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/WeSmartFlow",
    "repo_node_id": "R_kgDOSeNgXQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
