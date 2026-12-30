# playwright-cli

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/playwright-cli](https://github.com/microsoft/playwright-cli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 16287 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

让编程智能体从终端驱动浏览器，读取页面快照并操作元素。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/playwright-cli/blob/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5/README.md)了解命令行、智能体技能。
- **输入与输出**　网页 → 页面元素

### 环境要求

示例使用 Node.js + Playwright。

### 使用限制

浏览器版本要与驱动匹配。动态页面应根据元素状态等待，避免固定延时。

### 开始使用

1. 参照 [`playwright-cli open https://demo.playwright.dev/todomvc/ --headed`](https://github.com/microsoft/playwright-cli/blob/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5/README.md#L64) 核对所需文件和配置。
2. 在 TodoMVC 演示页新增一条待办，再读取页面快照确认状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/playwright-cli) 在 2026-12-30T14:29:26Z 记录了 16287 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T00:14:04Z · commit](https://github.com/microsoft/playwright-cli/commit/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5)。

本次为文档复核，未安装或运行上游项目。

## English

Drive a browser from coding agents and interact with elements through page snapshots.

### Features

- [Upstream reference](https://github.com/microsoft/playwright-cli/blob/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5/README.md) · CLI, agent skill
- **Inputs and outputs**　pages → DOM elements

### Requirements

The example uses Node.js + Playwright.

### Limitations

Match the browser to the driver. Wait for element state on dynamic pages instead of using fixed delays.

### Getting started

1. Open the upstream instructions at [`playwright-cli open https://demo.playwright.dev/todomvc/ --headed`](https://github.com/microsoft/playwright-cli/blob/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5/README.md#L64) and check the settings for that revision.
2. Create one item in the TodoMVC demo and confirm its state in a fresh snapshot.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/playwright-cli) recorded 16287 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T00:14:04Z](https://github.com/microsoft/playwright-cli/commit/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5).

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
    "id": "playwright-cli",
    "name": "playwright-cli",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/playwright-cli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzM1NjIzNzk=",
    "category": "automation",
    "summary": {
      "zh-CN": "让编程智能体从终端驱动浏览器，读取页面快照并操作元素。",
      "en": "Drive a browser from coding agents and interact with elements through page snapshots."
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
        "zh-CN": "让编程智能体从终端驱动浏览器，读取页面快照并操作元素。上游示例或接入说明见 playwright-cli open https://demo.playwright.dev/todomvc/ --headed。",
        "en": "Drive a browser from coding agents and interact with elements through page snapshots. See playwright-cli open https://demo.playwright.dev/todomvc/ --headed in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/playwright-cli/blob/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5/README.md#L64"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/playwright-cli/commit/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5",
        "occurred_at": "2026-12-29T00:14:04Z",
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
        "url": "https://github.com/microsoft/playwright-cli/blob/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/playwright-cli/blob/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5/README.md#L64"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/playwright-cli"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "drive-browser-coding-agents-interact-elements-through-page-snapshots",
        "browser-automation"
      ],
      "inputs": [
        "url-webpage"
      ],
      "outputs": [
        "browser-dom"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [
        "requires-browser-runtime"
      ],
      "callable_entrypoint": "playwright-cli open https://demo.playwright.dev/todomvc/ --headed"
    }
  },
  "snapshot": {
    "full_name": "microsoft/playwright-cli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzM1NjIzNzk=",
    "stargazers_count": 16287,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/playwright-cli"
  }
}
```

</details>
