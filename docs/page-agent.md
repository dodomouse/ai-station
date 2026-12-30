# page-agent

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/page-agent](https://github.com/alibaba/page-agent)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 29834 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

把自然语言指令转换为网页内的 DOM 操作，让用户通过对话控制页面。

### 环境要求

示例环境为 JavaScript, page-agent。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/page-agent/blob/d8dd334487cb2de14206aa8ca939a1613cd612dc/README.md)。

### 使用限制

需提供模型连接配置，在页面内执行时只能操作当前可访问的元素。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/page-agent/blob/d8dd334487cb2de14206aa8ca939a1613cd612dc/README.md#L87)，按示例准备输入和参数。入口为 `agent.execute`。
2. 先在测试页面执行只读操作，核对所选元素与返回文本。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/page-agent)于 2026-12-30T14:29:16Z 记录 29834 Star，达到 1,000 Star 的收录门槛。[2026-11-18 的提交](https://github.com/alibaba/page-agent/commit/d8dd334487cb2de14206aa8ca939a1613cd612dc)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Translate natural language into DOM actions to operate a web interface through conversation.

### Requirements

The example uses JavaScript, page-agent. See the [project guide at the reviewed revision](https://github.com/alibaba/page-agent/blob/d8dd334487cb2de14206aa8ca939a1613cd612dc/README.md) for setup details.

### Limitations

Configure a model connection. In-page actions depend on which elements are accessible.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/page-agent/blob/d8dd334487cb2de14206aa8ca939a1613cd612dc/README.md#L87) to prepare the inputs and arguments for `agent.execute`.
2. Try a read-only operation on a test page and verify the selected element and returned text.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/page-agent) snapshot at 2026-12-30T14:29:16Z recorded 29834 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-18](https://github.com/alibaba/page-agent/commit/d8dd334487cb2de14206aa8ca939a1613cd612dc) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "page-agent",
    "name": "page-agent",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/page-agent",
    "repo_node_id": "R_kgDOP1PUAQ",
    "category": "automation",
    "summary": {
      "zh-CN": "把自然语言指令转换为网页内的 DOM 操作，让用户通过对话控制页面。",
      "en": "Translate natural language into DOM actions to operate a web interface through conversation."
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
        "zh-CN": "把自然语言指令转换为网页内的 DOM 操作，让用户通过对话控制页面。",
        "en": "Translate natural language into DOM actions to operate a web interface through conversation."
      },
      "source_url": "https://github.com/alibaba/page-agent/blob/d8dd334487cb2de14206aa8ca939a1613cd612dc/README.md#L87"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/page-agent/commit/d8dd334487cb2de14206aa8ca939a1613cd612dc",
        "occurred_at": "2026-11-18T12:12:33Z",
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
        "url": "https://github.com/alibaba/page-agent/blob/d8dd334487cb2de14206aa8ca939a1613cd612dc/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/page-agent/blob/d8dd334487cb2de14206aa8ca939a1613cd612dc/README.md#L87"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/page-agent"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "dom-interaction",
        "browser-automation"
      ],
      "inputs": [
        "natural-language-prompt",
        "browser-dom"
      ],
      "outputs": [
        "browser-dom"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "agent.execute",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "alibaba/page-agent",
    "stargazers_count": 29834,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/page-agent",
    "repo_node_id": "R_kgDOP1PUAQ",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
