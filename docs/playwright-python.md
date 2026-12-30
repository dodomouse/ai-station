# playwright-python

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/playwright-python](https://github.com/microsoft/playwright-python)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 15212 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

通过 Python 同步接口启动浏览器，执行页面交互和自动化断言。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/playwright-python/blob/2656b936674aa8cf0dfbd81efab33d64811cf620/README.md)了解Python接口。
- **输入与输出**　网页 → 页面元素

### 环境要求

示例使用 Python + Playwright browsers。

### 使用限制

浏览器版本要与驱动匹配。动态页面应根据元素状态等待，避免固定延时。

### 开始使用

1. 参照 [`from playwright.sync_api import sync_playwright`](https://github.com/microsoft/playwright-python/blob/2656b936674aa8cf0dfbd81efab33d64811cf620/README.md#L33) 核对所需文件和配置。
2. 打开测试页面，定位一个元素并对页面变化做断言。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/playwright-python) 在 2026-12-30T14:29:26Z 记录了 15212 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T02:11:41Z · commit](https://github.com/microsoft/playwright-python/commit/2656b936674aa8cf0dfbd81efab33d64811cf620)。

本次为文档复核，未安装或运行上游项目。

## English

Launch browsers through the Python sync API and automate page interactions and assertions.

### Features

- [Upstream reference](https://github.com/microsoft/playwright-python/blob/2656b936674aa8cf0dfbd81efab33d64811cf620/README.md) · Python SDK
- **Inputs and outputs**　pages → DOM elements

### Requirements

The example uses Python + Playwright browsers.

### Limitations

Match the browser to the driver. Wait for element state on dynamic pages instead of using fixed delays.

### Getting started

1. Open the upstream instructions at [`from playwright.sync_api import sync_playwright`](https://github.com/microsoft/playwright-python/blob/2656b936674aa8cf0dfbd81efab33d64811cf620/README.md#L33) and check the settings for that revision.
2. Open a test page, locate one element and assert the resulting page state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/playwright-python) recorded 15212 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T02:11:41Z](https://github.com/microsoft/playwright-python/commit/2656b936674aa8cf0dfbd81efab33d64811cf620).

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
    "id": "playwright-python",
    "name": "playwright-python",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/playwright-python",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzY0MTQzODI=",
    "category": "automation",
    "summary": {
      "zh-CN": "通过 Python 同步接口启动浏览器，执行页面交互和自动化断言。",
      "en": "Launch browsers through the Python sync API and automate page interactions and assertions."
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
        "zh-CN": "通过 Python 同步接口启动浏览器，执行页面交互和自动化断言。上游示例或接入说明见 from playwright.sync_api import sync_playwright。",
        "en": "Launch browsers through the Python sync API and automate page interactions and assertions. See from playwright.sync_api import sync_playwright in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/playwright-python/blob/2656b936674aa8cf0dfbd81efab33d64811cf620/README.md#L33"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/playwright-python/commit/2656b936674aa8cf0dfbd81efab33d64811cf620",
        "occurred_at": "2026-12-30T02:11:41Z",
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
        "url": "https://github.com/microsoft/playwright-python/blob/2656b936674aa8cf0dfbd81efab33d64811cf620/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/playwright-python/blob/2656b936674aa8cf0dfbd81efab33d64811cf620/README.md#L33"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/playwright-python"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "launch-browsers-through-python-sync-api-automate-page-interactions-assertio",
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
      "callable_entrypoint": "from playwright.sync_api import sync_playwright"
    }
  },
  "snapshot": {
    "full_name": "microsoft/playwright-python",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzY0MTQzODI=",
    "stargazers_count": 15212,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/playwright-python"
  }
}
```

</details>
