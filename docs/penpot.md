# Penpot

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[penpot/penpot](https://github.com/penpot/penpot)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 63972 |
| 评估时间 / Evaluated at | 2026-12-31T05:19:10Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:17:06Z |

## 中文

### 主要功能

在浏览器中协作设计响应式界面和交互原型，复用组件、变体与设计令牌。

智能体可通过 MCP 读取设计信息，结合 Inspect 面板中的 CSS、HTML 和 SVG 将设计稿转成前端组件。

### 环境与限制

可使用托管版，也可用 Docker 或 Kubernetes 自行部署。通过 API 接入需要访问令牌，高级团队管理功能属于付费企业版。

### 开始使用

打开[在线编辑器](https://design.penpot.app)，新建文件，用 Flex 布局排列按钮和文字。选中按钮，在 Inspect 面板中查看 CSS，再与网页中的按钮样式对照。

[示例与用法](https://github.com/penpot/penpot/blob/1c868a6bf3bff543d555206f5776f910f1efaeb1/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 1 项](https://x.com/Diko6677/status/2138200269473382865)。[GitHub API](https://api.github.com/repos/penpot/penpot) 在 2026-12-31T05:17:06Z 记录了 63,972 Star，达到 1,000 Star 门槛。[2026-12-30 · 提交](https://github.com/penpot/penpot/commit/1c868a6bf3bff543d555206f5776f910f1efaeb1)在近三个日历月内。该提交更新了行高和字间距的数字输入控件。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Collaborate on responsive layouts and interactive prototypes in the browser using shared components, variants and design tokens.

An agent can read design information through MCP and use CSS, HTML and SVG from the Inspect panel to implement frontend components.

### Requirements and limitations

Use the hosted service or self-host with Docker or Kubernetes. API integrations require an access token. Advanced team administration requires the paid Enterprise plan.

### Getting started

Open the [editor](https://design.penpot.app), create a file and arrange a button and text in a Flex layout. Select the button and compare its CSS in Inspect with the web implementation.

[Usage reference](https://github.com/penpot/penpot/blob/1c868a6bf3bff543d555206f5776f910f1efaeb1/README.md)

### Review and sources

Listed as [item 1 in @Diko6677’s post](https://x.com/Diko6677/status/2138200269473382865). The [GitHub API](https://api.github.com/repos/penpot/penpot) reported 63,972 stars at 2026-12-31T05:17:06Z, meeting the 1,000-star threshold. The [commit on 2026-12-30](https://github.com/penpot/penpot/commit/1c868a6bf3bff543d555206f5776f910f1efaeb1) falls within the three-month review window. This commit updated the numeric inputs for line height and letter spacing. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:19:10Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "penpot",
    "name": "Penpot",
    "repository": "penpot/penpot",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0ODc2OTI0MQ==",
    "category": "development",
    "summary": {
      "zh-CN": "在浏览器中协作设计响应式界面和交互原型，复用组件、变体与设计令牌。",
      "en": "Collaborate on responsive layouts and interactive prototypes in the browser using shared components, variants and design tokens."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:19:10Z",
        "en": "2026-12-31T05:19:10Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可通过 MCP 读取设计信息，结合 Inspect 面板中的 CSS、HTML 和 SVG 将设计稿转成前端组件。",
        "en": "An agent can read design information through MCP and use CSS, HTML and SVG from the Inspect panel to implement frontend components."
      },
      "source_url": "https://github.com/penpot/penpot/blob/1c868a6bf3bff543d555206f5776f910f1efaeb1/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/penpot/penpot/commit/1c868a6bf3bff543d555206f5776f910f1efaeb1",
        "occurred_at": "2026-12-30T16:09:09Z",
        "reviewed_at": "2026-12-31T05:19:10Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交更新了行高和字间距的数字输入控件。",
          "en": "This commit updated the numeric inputs for line height and letter spacing."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/penpot/penpot/blob/1c868a6bf3bff543d555206f5776f910f1efaeb1/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/penpot/penpot"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #1",
        "url": "https://x.com/Diko6677/status/2138200269473382865"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "web-ui",
        "mcp-server"
      ],
      "capabilities": [
        "ui-design",
        "prototyping",
        "design-tokens",
        "design-to-code"
      ],
      "inputs": [
        "svg-diagram",
        "text"
      ],
      "outputs": [
        "html-css",
        "svg-diagram"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "https://design.penpot.app",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "penpot/penpot",
    "stargazers_count": 63972,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/penpot/penpot",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0ODc2OTI0MQ==",
    "last_success_at": "2026-12-31T05:17:06Z"
  }
}
```

</details>
