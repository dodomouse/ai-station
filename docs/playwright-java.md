# playwright-java

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/playwright-java](https://github.com/microsoft/playwright-java)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 1581 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

用 Java 控制多种浏览器，复现页面交互并验证结果。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/playwright-java/blob/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2/README.md)了解技术资料。
- **输入与输出**　网页 → 页面元素

### 环境要求

示例使用 Java + Playwright browsers。

### 使用限制

浏览器版本要与驱动匹配。动态页面应根据元素状态等待，避免固定延时。

### 开始使用

1. 参照 [`import com.microsoft.playwright.*`](https://github.com/microsoft/playwright-java/blob/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2/README.md#L30) 核对所需文件和配置。
2. 打开测试页面，定位一个元素并对页面变化做断言。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/playwright-java) 在 2026-12-30T14:30:51Z 记录了 1581 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T21:23:41Z · commit](https://github.com/microsoft/playwright-java/commit/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2)。

本次为文档复核，未安装或运行上游项目。

## English

Control browsers in Java and verify page interactions across engines.

### Features

- [Upstream reference](https://github.com/microsoft/playwright-java/blob/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2/README.md) · documentation
- **Inputs and outputs**　pages → DOM elements

### Requirements

The example uses Java + Playwright browsers.

### Limitations

Match the browser to the driver. Wait for element state on dynamic pages instead of using fixed delays.

### Getting started

1. Open the upstream instructions at [`import com.microsoft.playwright.*`](https://github.com/microsoft/playwright-java/blob/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2/README.md#L30) and check the settings for that revision.
2. Open a test page, locate one element and assert the resulting page state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/playwright-java) recorded 1581 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T21:23:41Z](https://github.com/microsoft/playwright-java/commit/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2).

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
    "id": "playwright-java",
    "name": "playwright-java",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/playwright-java",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTg2NDAwMjc=",
    "category": "automation",
    "summary": {
      "zh-CN": "用 Java 控制多种浏览器，复现页面交互并验证结果。",
      "en": "Control browsers in Java and verify page interactions across engines."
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
        "zh-CN": "用 Java 控制多种浏览器，复现页面交互并验证结果。上游示例或接入说明见 import com.microsoft.playwright.*。",
        "en": "Control browsers in Java and verify page interactions across engines. See import com.microsoft.playwright.* in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/playwright-java/blob/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2/README.md#L30"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/playwright-java/commit/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2",
        "occurred_at": "2026-12-28T21:23:41Z",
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
        "url": "https://github.com/microsoft/playwright-java/blob/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/playwright-java/blob/3dd3fa04920b5f00082bf4c2eb268379da6bf1f2/README.md#L30"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/playwright-java"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "control-browsers-java-verify-page-interactions-across-engines",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/playwright-java",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTg2NDAwMjc=",
    "stargazers_count": 1581,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/playwright-java"
  }
}
```

</details>
