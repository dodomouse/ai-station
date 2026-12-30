# playwright

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/playwright](https://github.com/microsoft/playwright)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 103873 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在多种浏览器中执行端到端测试，记录断言和页面截图。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/playwright/blob/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9/README.md)了解命令行、JS/TS接口。
- **输入与输出**　网页 → 页面元素 / 图像

### 环境要求

示例使用 Node.js + Playwright browsers。

### 使用限制

浏览器版本要与驱动匹配。动态页面应根据元素状态等待，避免固定延时。

### 开始使用

1. 参照 [`npm init playwright@latest`](https://github.com/microsoft/playwright/blob/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9/README.md#L15) 核对所需文件和配置。
2. 打开测试页面，定位一个元素并对页面变化做断言。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/playwright) 在 2026-12-30T14:29:26Z 记录了 103873 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:27:40Z · commit](https://github.com/microsoft/playwright/commit/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9)。

本次为文档复核，未安装或运行上游项目。

## English

Run end-to-end tests across browsers and capture assertions and screenshots.

### Features

- [Upstream reference](https://github.com/microsoft/playwright/blob/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9/README.md) · CLI, JS/TS SDK
- **Inputs and outputs**　pages → DOM elements / images

### Requirements

The example uses Node.js + Playwright browsers.

### Limitations

Match the browser to the driver. Wait for element state on dynamic pages instead of using fixed delays.

### Getting started

1. Open the upstream instructions at [`npm init playwright@latest`](https://github.com/microsoft/playwright/blob/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9/README.md#L15) and check the settings for that revision.
2. Open a test page, locate one element and assert the resulting page state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/playwright) recorded 103873 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:27:40Z](https://github.com/microsoft/playwright/commit/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9).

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
    "id": "playwright",
    "name": "playwright",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/playwright",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjE5ODE4OTE=",
    "category": "automation",
    "summary": {
      "zh-CN": "在多种浏览器中执行端到端测试，记录断言和页面截图。",
      "en": "Run end-to-end tests across browsers and capture assertions and screenshots."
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
        "zh-CN": "在多种浏览器中执行端到端测试，记录断言和页面截图。上游示例或接入说明见 npm init playwright@latest。",
        "en": "Run end-to-end tests across browsers and capture assertions and screenshots. See npm init playwright@latest in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/playwright/blob/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9/README.md#L15"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/playwright/commit/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9",
        "occurred_at": "2026-12-30T14:27:40Z",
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
        "url": "https://github.com/microsoft/playwright/blob/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/playwright/blob/e6f96d0a6eeee95cc767d7d4bbc390c686e6d0c9/README.md#L15"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/playwright"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "run-end-end-tests-across-browsers-capture-assertions-screenshots",
        "browser-automation"
      ],
      "inputs": [
        "url-webpage"
      ],
      "outputs": [
        "browser-dom",
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [
        "requires-browser-runtime"
      ],
      "callable_entrypoint": "npm init playwright@latest"
    }
  },
  "snapshot": {
    "full_name": "microsoft/playwright",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjE5ODE4OTE=",
    "stargazers_count": 103873,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/playwright"
  }
}
```

</details>
