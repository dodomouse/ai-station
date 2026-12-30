# ios-webkit-debug-proxy

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/ios-webkit-debug-proxy](https://github.com/google/ios-webkit-debug-proxy)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6223 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

把 iOS WebKit 调试会话转接到开发工具，检查网页状态。

### 主要功能

- 可从[上游文档](https://github.com/google/ios-webkit-debug-proxy/blob/2e63a8c06c17cef6958ba5abf84929478ca9bc1e/README.md)了解命令行。
- **输入与输出**　网页 → 页面元素

### 环境要求

示例使用 macOS + iOS + Homebrew。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`brew install ios-webkit-debug-proxy`](https://github.com/google/ios-webkit-debug-proxy/blob/2e63a8c06c17cef6958ba5abf84929478ca9bc1e/README.md#L14) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/ios-webkit-debug-proxy) 在 2026-12-30T14:29:23Z 记录了 6223 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-11T00:00:55Z · commit](https://github.com/google/ios-webkit-debug-proxy/commit/2e63a8c06c17cef6958ba5abf84929478ca9bc1e)。

本次为文档复核，未安装或运行上游项目。

## English

Bridge iOS WebKit sessions to developer tools and inspect page state.

### Features

- [Upstream reference](https://github.com/google/ios-webkit-debug-proxy/blob/2e63a8c06c17cef6958ba5abf84929478ca9bc1e/README.md) · CLI
- **Inputs and outputs**　pages → DOM elements

### Requirements

The example uses macOS + iOS + Homebrew.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`brew install ios-webkit-debug-proxy`](https://github.com/google/ios-webkit-debug-proxy/blob/2e63a8c06c17cef6958ba5abf84929478ca9bc1e/README.md#L14) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/ios-webkit-debug-proxy) recorded 6223 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-11T00:00:55Z](https://github.com/google/ios-webkit-debug-proxy/commit/2e63a8c06c17cef6958ba5abf84929478ca9bc1e).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ios-webkit-debug-proxy",
    "name": "ios-webkit-debug-proxy",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/ios-webkit-debug-proxy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4MTY1MTYx",
    "category": "development",
    "summary": {
      "zh-CN": "把 iOS WebKit 调试会话转接到开发工具，检查网页状态。",
      "en": "Bridge iOS WebKit sessions to developer tools and inspect page state."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把 iOS WebKit 调试会话转接到开发工具，检查网页状态。上游示例或接入说明见 brew install ios-webkit-debug-proxy。",
        "en": "Bridge iOS WebKit sessions to developer tools and inspect page state. See brew install ios-webkit-debug-proxy in the upstream reference."
      },
      "source_url": "https://github.com/google/ios-webkit-debug-proxy/blob/2e63a8c06c17cef6958ba5abf84929478ca9bc1e/README.md#L14"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/ios-webkit-debug-proxy/commit/2e63a8c06c17cef6958ba5abf84929478ca9bc1e",
        "occurred_at": "2026-11-11T00:00:55Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/ios-webkit-debug-proxy/blob/2e63a8c06c17cef6958ba5abf84929478ca9bc1e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/ios-webkit-debug-proxy/blob/2e63a8c06c17cef6958ba5abf84929478ca9bc1e/README.md#L14"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/ios-webkit-debug-proxy"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "bridge-ios-webkit-sessions-developer-tools-inspect-page-state",
        "developer-tooling"
      ],
      "inputs": [
        "url-webpage"
      ],
      "outputs": [
        "browser-dom"
      ],
      "platforms": [
        "macos",
        "ios"
      ],
      "constraints": [],
      "callable_entrypoint": "brew install ios-webkit-debug-proxy"
    }
  },
  "snapshot": {
    "full_name": "google/ios-webkit-debug-proxy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4MTY1MTYx",
    "stargazers_count": 6223,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/ios-webkit-debug-proxy"
  }
}
```

</details>
