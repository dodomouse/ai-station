# Tailwind CSS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 99376 |
| 评估时间 / Evaluated at | 2026-12-31T05:19:10Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:17:06Z |

## 中文

### 主要功能

扫描网页和组件源码中的工具类，生成布局、颜色和响应式样式所需的 CSS。

智能体可在模板中组合工具类，再用 [CLI](https://tailwindcss.com/docs/installation/tailwind-cli) 监听文件变化并更新样式表。

### 环境与限制

下例需要 Node.js 和 npm。[扫描器](https://tailwindcss.com/docs/detecting-classes-in-source-files)按文本匹配完整类名，动态拼接的类名可能遗漏。将组件属性映射到完整类名可避免此问题。

### 开始使用

运行 `npm install tailwindcss @tailwindcss/cli`，在 `src/input.css` 写入 `@import "tailwindcss";`。运行 `npx @tailwindcss/cli -i ./src/input.css -o ./src/output.css --watch`，在 `src/index.html` 引入 `./output.css` 并给标题添加 `text-3xl font-bold`。

[示例与用法](https://github.com/tailwindlabs/tailwindcss/blob/4a74dde2ee972de7f58548ac6f8b626ffc19f002/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 4 项](https://x.com/Diko6677/status/2138200269473382865)。[GitHub API](https://api.github.com/repos/tailwindlabs/tailwindcss) 在 2026-12-31T05:17:06Z 记录了 99,376 Star，达到 1,000 Star 门槛。[2026-12-09 · 提交](https://github.com/tailwindlabs/tailwindcss/commit/4a74dde2ee972de7f58548ac6f8b626ffc19f002)在近三个日历月内。该提交合并了更新日志片段。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Scan page and component source for utility classes and generate CSS for layout, colors and responsive styles.

An agent can compose utilities in templates and use the [CLI](https://tailwindcss.com/docs/installation/tailwind-cli) to rebuild the stylesheet as files change.

### Requirements and limitations

The example uses Node.js and npm. The [scanner](https://tailwindcss.com/docs/detecting-classes-in-source-files) matches complete names in plain text. Map props to full class names to avoid missing styles from dynamically assembled strings.

### Getting started

Run `npm install tailwindcss @tailwindcss/cli` and put `@import "tailwindcss";` in `src/input.css`. Run `npx @tailwindcss/cli -i ./src/input.css -o ./src/output.css --watch`. Link `./output.css` from `src/index.html` and add `text-3xl font-bold` to a heading.

[Usage reference](https://github.com/tailwindlabs/tailwindcss/blob/4a74dde2ee972de7f58548ac6f8b626ffc19f002/README.md)

### Review and sources

Listed as [item 4 in @Diko6677’s post](https://x.com/Diko6677/status/2138200269473382865). The [GitHub API](https://api.github.com/repos/tailwindlabs/tailwindcss) reported 99,376 stars at 2026-12-31T05:17:06Z, meeting the 1,000-star threshold. The [commit on 2026-12-09](https://github.com/tailwindlabs/tailwindcss/commit/4a74dde2ee972de7f58548ac6f8b626ffc19f002) falls within the three-month review window. The commit compiled changelog fragments. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "tailwindcss",
    "name": "Tailwind CSS",
    "repository": "tailwindlabs/tailwindcss",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDYwMTczNDM=",
    "category": "development",
    "summary": {
      "zh-CN": "扫描网页和组件源码中的工具类，生成布局、颜色和响应式样式所需的 CSS。",
      "en": "Scan page and component source for utility classes and generate CSS for layout, colors and responsive styles."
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
        "zh-CN": "智能体可在模板中组合工具类，再用 CLI 监听文件变化并更新样式表。",
        "en": "An agent can compose utilities in templates and use the CLI to rebuild the stylesheet as files change."
      },
      "source_url": "https://tailwindcss.com/docs/installation/tailwind-cli"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/tailwindlabs/tailwindcss/commit/4a74dde2ee972de7f58548ac6f8b626ffc19f002",
        "occurred_at": "2026-12-09T17:26:50Z",
        "reviewed_at": "2026-12-31T05:19:10Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交合并了更新日志片段。",
          "en": "The commit compiled changelog fragments."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/tailwindlabs/tailwindcss/blob/4a74dde2ee972de7f58548ac6f8b626ffc19f002/README.md"
      },
      {
        "title": "packages/@tailwindcss-cli/src/index.ts",
        "url": "https://github.com/tailwindlabs/tailwindcss/blob/4a74dde2ee972de7f58548ac6f8b626ffc19f002/packages/@tailwindcss-cli/src/index.ts"
      },
      {
        "title": "tailwind-cli",
        "url": "https://tailwindcss.com/docs/installation/tailwind-cli"
      },
      {
        "title": "detecting-classes-in-source-files",
        "url": "https://tailwindcss.com/docs/detecting-classes-in-source-files"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/tailwindlabs/tailwindcss"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #4",
        "url": "https://x.com/Diko6677/status/2138200269473382865"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "css-generation",
        "responsive-design",
        "utility-first-css"
      ],
      "inputs": [
        "source-code",
        "html-css"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx @tailwindcss/cli -i ./src/input.css -o ./src/output.css --watch",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "tailwindlabs/tailwindcss",
    "stargazers_count": 99376,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/tailwindlabs/tailwindcss",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDYwMTczNDM=",
    "last_success_at": "2026-12-31T05:17:06Z"
  }
}
```

</details>
