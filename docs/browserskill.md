# BrowserSkill

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/BrowserSkill](https://github.com/Tencent/BrowserSkill)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 11286 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

让智能体查看已授权浏览器会话中的页面结构，提取可交互元素并保存截图。

### 环境要求

示例环境为 BrowserSkill CLI, Chromium。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/BrowserSkill/blob/672d72a89d9d93f230b383cd011ab1c052dc8b10/README.md)。

### 使用限制

必须启动会话并传入实际 ID，读取范围取决于浏览器配置和当前登录权限。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/BrowserSkill/blob/672d72a89d9d93f230b383cd011ab1c052dc8b10/README.md#L194)，按示例准备输入和参数。入口为 `bsk observe --session <id>`。
2. 先在测试页面执行只读操作，核对所选元素与返回文本。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/BrowserSkill)于 2026-12-30T14:29:14Z 记录 11286 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/Tencent/BrowserSkill/commit/672d72a89d9d93f230b383cd011ab1c052dc8b10)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Inspect page structure in an authorized browser session, list interactive elements and capture screenshots for an agent.

### Requirements

The example uses BrowserSkill CLI, Chromium. See the [project guide at the reviewed revision](https://github.com/Tencent/BrowserSkill/blob/672d72a89d9d93f230b383cd011ab1c052dc8b10/README.md) for setup details.

### Limitations

Start a session and supply its actual ID. Access follows the selected browser profile and account permissions.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/BrowserSkill/blob/672d72a89d9d93f230b383cd011ab1c052dc8b10/README.md#L194) to prepare the inputs and arguments for `bsk observe --session <id>`.
2. Try a read-only operation on a test page and verify the selected element and returned text.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/BrowserSkill) snapshot at 2026-12-30T14:29:14Z recorded 11286 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/Tencent/BrowserSkill/commit/672d72a89d9d93f230b383cd011ab1c052dc8b10) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "browserskill",
    "name": "BrowserSkill",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/BrowserSkill",
    "repo_node_id": "R_kgDOTBhgGw",
    "category": "automation",
    "summary": {
      "zh-CN": "让智能体查看已授权浏览器会话中的页面结构，提取可交互元素并保存截图。",
      "en": "Inspect page structure in an authorized browser session, list interactive elements and capture screenshots for an agent."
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
        "zh-CN": "让智能体查看已授权浏览器会话中的页面结构，提取可交互元素并保存截图。",
        "en": "Inspect page structure in an authorized browser session, list interactive elements and capture screenshots for an agent."
      },
      "source_url": "https://github.com/Tencent/BrowserSkill/blob/672d72a89d9d93f230b383cd011ab1c052dc8b10/README.md#L194"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/BrowserSkill/commit/672d72a89d9d93f230b383cd011ab1c052dc8b10",
        "occurred_at": "2026-12-29T07:34:50Z",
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
        "url": "https://github.com/Tencent/BrowserSkill/blob/672d72a89d9d93f230b383cd011ab1c052dc8b10/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/BrowserSkill/blob/672d72a89d9d93f230b383cd011ab1c052dc8b10/README.md#L194"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/BrowserSkill"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "browser-observation",
        "page-capture"
      ],
      "inputs": [
        "url-webpage",
        "browser-dom"
      ],
      "outputs": [
        "text",
        "image"
      ],
      "platforms": [
        "browser",
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "bsk observe --session <id>",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent/BrowserSkill",
    "stargazers_count": 11286,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/BrowserSkill",
    "repo_node_id": "R_kgDOTBhgGw",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
