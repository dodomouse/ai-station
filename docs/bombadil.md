# Bombadil

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[antithesishq/bombadil](https://github.com/antithesishq/bombadil)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4538 |
| 评估时间 / Evaluated at | 2026-12-31T05:59:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:56:11Z |

## 中文

### 主要功能

自动操作网页或终端界面，检查应用状态是否满足预设规则，并记录出错前后的操作。

智能体可用 TypeScript 编写界面规则，例如限制同时显示的通知数量。浏览器测试会记录规则违反情况，开发者可对照操作前后的截图检查状态变化。

### 环境与限制

[本地开发](https://antithesishq.github.io/bombadil/browser/2-getting-started.html)支持 macOS 和 Linux，浏览器测试默认使用 Chrome 或 Chromium。输出路径必须是文件名，父目录需已存在。

### 开始使用

在本地 3000 端口启动使用测试数据的页面，按[安装说明](https://antithesishq.github.io/bombadil/browser/2.1-installation.html)运行 `npm install --save-dev @antithesishq/bombadil`。运行 `npx bombadil browser test --time-limit=1m http://127.0.0.1:3000/ --output-path ui.trace`，再用 `npx bombadil browser inspect ui.trace` [查看操作时间线](https://antithesishq.github.io/bombadil/browser/2.3-your-first-test.html)。

[示例与用法](https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/README.md)

### 收录与来源

发现来源为[@libhhv 的帖子](https://x.com/libhhv/status/2137916304212574469)。[GitHub API](https://api.github.com/repos/antithesishq/bombadil) 在 2026-12-31T05:56:11Z 记录了 4,538 Star，达到 1,000 Star 门槛。[2026-12-21 · 提交](https://github.com/antithesishq/bombadil/commit/7e3056c32f31b85a186230ad52d779778df79b29)在近三个日历月内。该提交减少了浏览器插桩过程中对响应正文的不必要复制。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Exercise web or terminal interfaces, check application state against specified properties and trace the actions leading to a failure.

An agent can write TypeScript properties such as a limit on visible notifications. Browser tests log violations and let developers compare screenshots before and after each action.

### Requirements and limitations

[Local development](https://antithesishq.github.io/bombadil/browser/2-getting-started.html) supports macOS and Linux. Browser tests use Chrome or Chromium by default. The trace path must name a file in an existing directory.

### Getting started

Serve a local page with test data on port 3000. Follow the [installation guide](https://antithesishq.github.io/bombadil/browser/2.1-installation.html) and run `npm install --save-dev @antithesishq/bombadil`. Run `npx bombadil browser test --time-limit=1m http://127.0.0.1:3000/ --output-path ui.trace`, then [inspect the timeline](https://antithesishq.github.io/bombadil/browser/2.3-your-first-test.html) with `npx bombadil browser inspect ui.trace`.

[Usage reference](https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/README.md)

### Review and sources

Found through [@libhhv’s post](https://x.com/libhhv/status/2137916304212574469). The [GitHub API](https://api.github.com/repos/antithesishq/bombadil) reported 4,538 stars at 2026-12-31T05:56:11Z, meeting the 1,000-star threshold. The [commit on 2026-12-21](https://github.com/antithesishq/bombadil/commit/7e3056c32f31b85a186230ad52d779778df79b29) falls within the three-month review window. This commit removed unnecessary copies of response bodies during browser instrumentation. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:59:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "bombadil",
    "name": "Bombadil",
    "repository": "antithesishq/bombadil",
    "repo_node_id": "R_kgDOQqfe8g",
    "category": "development",
    "summary": {
      "zh-CN": "自动操作网页或终端界面，检查应用状态是否满足预设规则，并记录出错前后的操作。",
      "en": "Exercise web or terminal interfaces, check application state against specified properties and trace the actions leading to a failure."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:59:36Z",
        "en": "2026-12-31T05:59:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可用 TypeScript 编写界面规则，例如限制同时显示的通知数量。浏览器测试会记录规则违反情况，开发者可对照操作前后的截图检查状态变化。",
        "en": "An agent can write TypeScript properties such as a limit on visible notifications. Browser tests log violations and let developers compare screenshots before and after each action."
      },
      "source_url": "https://antithesishq.github.io/bombadil/browser/2.3-your-first-test.html"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/antithesishq/bombadil/commit/7e3056c32f31b85a186230ad52d779778df79b29",
        "occurred_at": "2026-12-21T16:09:34Z",
        "reviewed_at": "2026-12-31T05:59:36Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交减少了浏览器插桩过程中对响应正文的不必要复制。",
          "en": "This commit removed unnecessary copies of response bodies during browser instrumentation."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/README.md"
      },
      {
        "title": "2-getting-started.html",
        "url": "https://antithesishq.github.io/bombadil/browser/2-getting-started.html"
      },
      {
        "title": "2.1-installation.html",
        "url": "https://antithesishq.github.io/bombadil/browser/2.1-installation.html"
      },
      {
        "title": "2.3-your-first-test.html",
        "url": "https://antithesishq.github.io/bombadil/browser/2.3-your-first-test.html"
      },
      {
        "title": "3.7.1-invariant-max-notification-count.html",
        "url": "https://antithesishq.github.io/bombadil/browser/3.7.1-invariant-max-notification-count.html"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/antithesishq/bombadil"
      },
      {
        "title": "发现来源 / Discovery",
        "url": "https://x.com/libhhv/status/2137916304212574469"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "property-based-testing",
        "ui-testing",
        "test-trace-inspection"
      ],
      "inputs": [
        "url-webpage",
        "source-code"
      ],
      "outputs": [
        "image",
        "text"
      ],
      "platforms": [
        "macos",
        "linux"
      ],
      "callable_entrypoint": "npx bombadil browser test --time-limit=1m http://127.0.0.1:3000/ --output-path ui.trace",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "antithesishq/bombadil",
    "stargazers_count": 4538,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/antithesishq/bombadil",
    "repo_node_id": "R_kgDOQqfe8g",
    "last_success_at": "2026-12-31T05:56:11Z"
  }
}
```

</details>
