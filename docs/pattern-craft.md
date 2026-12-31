# Pattern Craft

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[megh-bari/pattern-craft](https://github.com/megh-bari/pattern-craft)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3140 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:17Z |

## 中文

### 主要功能

预览背景图案与渐变，复制适用于 React 和 Tailwind CSS 的代码片段。

智能体可将选中的图案嵌入页面组件，按项目配色修改渐变，并在不同宽度下检查文字可读性。

### 环境与限制

本地运行图库需要 Node.js 18+。上游提供 JSX 和 Tailwind CSS 片段，纯 HTML 项目需要转换。

### 开始使用

在[图库](https://patterncraft.store)中打开图案预览，复制代码到页面容器。也可在仓库根目录依次运行 `npm install` 和 `npm run dev`，访问 `http://localhost:3000`。

[示例与用法](https://github.com/megh-bari/pattern-craft/blob/1550af7903f50b4f19a1b44786f27ca01f3ef6ab/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 12 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/megh-bari/pattern-craft) 在 2026-12-31T02:10:17Z 记录了 3,140 Star，达到 1,000 Star 门槛。[2026-11-13 · Issue](https://github.com/megh-bari/pattern-craft/issues/154)在近三个日历月内。用户报告了图案预览和复制按钮故障。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Preview background patterns and gradients and copy snippets for React and Tailwind CSS.

An agent can embed a pattern in a page component, adapt gradient colors to the project palette and check text legibility at different widths.

### Requirements and limitations

Running the gallery locally requires Node.js 18+. The snippets use JSX and Tailwind CSS and need adaptation for plain HTML.

### Getting started

Open a pattern in the [gallery](https://patterncraft.store) and copy its code into a page container. To preview locally, run `npm install` and `npm run dev` at the repository root and visit `http://localhost:3000`.

[Usage reference](https://github.com/megh-bari/pattern-craft/blob/1550af7903f50b4f19a1b44786f27ca01f3ef6ab/README.md)

### Review and sources

Listed as [item 12 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/megh-bari/pattern-craft) reported 3,140 stars at 2026-12-31T02:10:17Z, meeting the 1,000-star threshold. The [issue on 2026-11-13](https://github.com/megh-bari/pattern-craft/issues/154) falls within the three-month review window. A user reported problems with pattern previews and the copy button. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T02:14:48Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pattern-craft",
    "name": "Pattern Craft",
    "repository": "megh-bari/pattern-craft",
    "repo_node_id": "R_kgDOO3BMeA",
    "category": "development",
    "summary": {
      "zh-CN": "预览背景图案与渐变，复制适用于 React 和 Tailwind CSS 的代码片段。",
      "en": "Preview background patterns and gradients and copy snippets for React and Tailwind CSS."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T02:14:48Z",
        "en": "2026-12-31T02:14:48Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可将选中的图案嵌入页面组件，按项目配色修改渐变，并在不同宽度下检查文字可读性。",
        "en": "An agent can embed a pattern in a page component, adapt gradient colors to the project palette and check text legibility at different widths."
      },
      "source_url": "https://github.com/megh-bari/pattern-craft/blob/1550af7903f50b4f19a1b44786f27ca01f3ef6ab/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/megh-bari/pattern-craft/issues/154",
        "occurred_at": "2026-11-13T12:14:01Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "用户报告了图案预览和复制按钮故障。",
          "en": "A user reported problems with pattern previews and the copy button."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/megh-bari/pattern-craft/blob/1550af7903f50b4f19a1b44786f27ca01f3ef6ab/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/megh-bari/pattern-craft"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #12",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "background-patterns",
        "gradient-design",
        "react-components"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "source-code",
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "https://patterncraft.store",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "megh-bari/pattern-craft",
    "stargazers_count": 3140,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/megh-bari/pattern-craft",
    "repo_node_id": "R_kgDOO3BMeA",
    "last_success_at": "2026-12-31T02:10:17Z"
  }
}
```

</details>
