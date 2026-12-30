# OpenDesign

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[nexu-io/open-design](https://github.com/nexu-io/open-design)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 113471 |
| 评估时间 / Evaluated at | 2026-12-25T07:11:55Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:09:12Z |

## 中文

让智能体依据设计规范制作网页原型、演示文稿和动态视频，支持预览和交付源文件。

可以从参考截图提取设计规则，保存为 `DESIGN.md`。智能体据此生成 HTML/CSS 原型，开发者可通过 MCP 读取项目中的样式和组件。

**环境要求** 桌面安装包支持 macOS 和 Windows x64。Linux 源码运行需要 Node.js 24 和 pnpm 10.33.x。

**使用限制** 本地自动检测依赖智能体命令在 `PATH` 中可用。没有文件工具的纯 API 模式只返回完整作品内容，无法直接写入项目文件。

**开始使用** 打开 [Studio](https://open-design.ai/)，输入落地页需求，选定设计方向后预览原型，再将 HTML/CSS 交给编码智能体继续开发。

**近期活动** [2026-12-25 · 43b970b](https://github.com/nexu-io/open-design/commit/43b970b4769fb848cb8e551e2b03a8d587cf3cfb) README 增加了 OpenDesign 1.0 的发布说明。

## English

Use agents and a shared design system to create and preview web prototypes, slide decks and motion videos.

Turn a reference screenshot into a reusable `DESIGN.md`. Agents can apply it to HTML/CSS prototypes and retrieve project styles and components through MCP.

**Requirements** Desktop builds support macOS and Windows x64. Running from source on Linux requires Node.js 24 and pnpm 10.33.x.

**Limitations** Local agent discovery relies on CLI tools on `PATH`. A plain API connection without file tools returns the complete artifact for you to save.

**Getting started** Open [Studio](https://open-design.ai/), describe a landing page, select a visual direction and preview the result. Hand the HTML and CSS to a coding agent for further development.

**Recent activity** [2026-12-25 · 43b970b](https://github.com/nexu-io/open-design/commit/43b970b4769fb848cb8e551e2b03a8d587cf3cfb) The README announced OpenDesign 1.0.

## Review evidence

2026-12-25 的 GitHub 快照记录了 113,471 Star，达到总量门槛。本次仅核对文档和仓库记录，未安装或运行上游项目。

The GitHub snapshot on 2026-12-25 recorded 113,471 stars, meeting the total-star threshold. This review covered documentation and repository records only. The software was not installed or run.

- [官方说明 / Official README](https://github.com/nexu-io/open-design/blob/43b970b4769fb848cb8e551e2b03a8d587cf3cfb/README.md)
- [仓库数据 / Repository metadata](https://api.github.com/repos/nexu-io/open-design)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:11:55Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "open-design",
    "name": "OpenDesign",
    "repository": "nexu-io/open-design",
    "repo_node_id": "R_kgDOSOgY8g",
    "category": "media",
    "summary": {
      "zh-CN": "支持桌面端、Web 与 MCP 接入的智能体设计工作台，从参考截图提取 DESIGN.md 规范并生成可预览的 HTML/CSS 原型、演示稿与视频。",
      "en": "Agentic design studio (desktop app, web UI, and MCP server) extracting DESIGN.md rules from screenshots to generate and preview HTML/CSS prototypes, decks, and videos."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:11:55Z",
        "en": "2026-12-25T07:11:55Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "可以从参考截图提取设计规则，保存为 `DESIGN.md`。智能体据此生成 HTML/CSS 原型，开发者可通过 MCP 读取项目中的样式和组件。",
        "en": "Turn a reference screenshot into a reusable `DESIGN.md`. Agents can apply it to HTML/CSS prototypes and retrieve project styles and components through MCP."
      },
      "source_url": "https://github.com/nexu-io/open-design/blob/43b970b4769fb848cb8e551e2b03a8d587cf3cfb/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/nexu-io/open-design/commit/43b970b4769fb848cb8e551e2b03a8d587cf3cfb",
        "occurred_at": "2026-12-25T06:04:32Z",
        "reviewed_at": "2026-12-25T07:11:55Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "README 增加了 OpenDesign 1.0 的发布说明。",
          "en": "The README announced OpenDesign 1.0."
        }
      }
    ],
    "sources": [
      {
        "title": "官方说明 / Official README",
        "url": "https://github.com/nexu-io/open-design/blob/43b970b4769fb848cb8e551e2b03a8d587cf3cfb/README.md"
      },
      {
        "title": "仓库数据 / Repository metadata",
        "url": "https://api.github.com/repos/nexu-io/open-design"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "desktop-app",
        "web-ui",
        "mcp-server"
      ],
      "capabilities": [
        "screenshot-to-design-md-extraction",
        "agentic-html-css-prototyping",
        "slide-deck-and-motion-preview",
        "mcp-design-token-retrieval"
      ],
      "inputs": [
        "natural-language-prompt",
        "image",
        "markdown"
      ],
      "outputs": [
        "html-css",
        "markdown",
        "video"
      ],
      "platforms": [
        "macos",
        "windows",
        "linux",
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "nexu-io/open-design",
    "repo_node_id": "R_kgDOSOgY8g",
    "stargazers_count": 113471,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:09:12Z",
    "source_url": "https://api.github.com/repos/nexu-io/open-design"
  }
}
```

</details>
