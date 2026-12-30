# Floating UI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[floating-ui/floating-ui](https://github.com/floating-ui/floating-ui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 33173 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:10.358656Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:03.692480Z |

## 中文

Floating UI 是用于工具提示、弹出层和下拉菜单的 JavaScript 定位库。DOM 接口按锚点和浮层尺寸计算坐标，React 包还提供交互组件。

编程智能体可把按钮和提示框节点传给 `computePosition`，将返回的 x、y 坐标写入 CSS，让提示框紧邻按钮。

### 主要功能

用 `flip` 在空间不足时换边，用 `shift` 平移浮层以减少裁切。React 版提供组合无障碍交互的 Hooks。

### 环境要求

浏览器项目运行 `npm install @floating-ui/dom`。React 项目按需要选择含交互的 `@floating-ui/react` 或仅负责定位的 `@floating-ui/react-dom`。

### 使用限制

计算时两个元素必须已渲染且可测量。先移除 `display: none`。单次计算后若页面滚动或尺寸变化，可用 `autoUpdate` 重新定位。

### 开始使用

用 `import {computePosition} from '@floating-ui/dom';` 导入函数。将提示框设为绝对定位，初始 top、left 为 0。在 `computePosition(button, tooltip)` 返回的 Promise 解析后，将 `tooltip.style.left` 和 `tooltip.style.top` 分别设为 x 和 y 对应的像素值。

### 收录与来源

[2026-12-27 · Commit 267c995](https://github.com/floating-ui/floating-ui/commit/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd) · 修正 React Native 中行内元素的溢出坐标（#3604）。

GitHub API 在 2026-12-30T04:01:03.692480Z 记录了 33173 Star，达到 1,000 Star 门槛。X 链接仅记录发现渠道。本次为文档复核，未安装或运行上游项目。

[README.md](https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/README.md) · [package.json](https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/package.json) · [website/pages/docs/computePosition.mdx](https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/website/pages/docs/computePosition.mdx) · [packages/dom/src/index.ts](https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/packages/dom/src/index.ts) · [GitHub API](https://api.github.com/repos/floating-ui/floating-ui) · [X 发现源 / Discovery 1](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## English

Floating UI is a JavaScript library for tooltips, popovers and dropdowns. Its DOM API computes coordinates from an anchor and a floating element. The React package also provides interaction components.

A coding agent can pass a button and tooltip node to `computePosition` and apply the returned x and y coordinates as CSS to place the tooltip next to the button.

### Features

Use `flip` to change sides when space runs out and `shift` to move the element inside the clipping area. React hooks support accessible interactions.

### Requirements

Run `npm install @floating-ui/dom` for a browser project. React apps can use `@floating-ui/react` for interactions or `@floating-ui/react-dom` for positioning alone.

### Limitations

Render both elements and remove `display: none` before measuring. Each call positions the element once. Use `autoUpdate` to recalculate on scroll or resize.

### Getting started

Use `import {computePosition} from '@floating-ui/dom';`. Give the tooltip absolute positioning with top and left initially zero. When the promise from `computePosition(button, tooltip)` resolves, set `tooltip.style.left` and `tooltip.style.top` to x and y in pixels, respectively.

### Review and sources

[2026-12-27 · Commit 267c995](https://github.com/floating-ui/floating-ui/commit/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd) · Corrected inline overflow coordinates in React Native (#3604).

The GitHub API snapshot at 2026-12-30T04:01:03.692480Z recorded 33173 stars, meeting the 1,000-star threshold. X links record discovery only. This is a documentation review; the upstream software was not installed or run.

[README.md](https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/README.md) · [package.json](https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/package.json) · [website/pages/docs/computePosition.mdx](https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/website/pages/docs/computePosition.mdx) · [packages/dom/src/index.ts](https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/packages/dom/src/index.ts) · [GitHub API](https://api.github.com/repos/floating-ui/floating-ui) · [X 发现源 / Discovery 1](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:10.358656Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "floating-ui",
    "name": "Floating UI",
    "repository": "floating-ui/floating-ui",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NDk5NDEwMw==",
    "category": "development",
    "summary": {
      "zh-CN": "Floating UI 是用于工具提示、弹出层和下拉菜单的 JavaScript 定位库。DOM 接口按锚点和浮层尺寸计算坐标，React 包还提供交互组件。",
      "en": "Floating UI is a JavaScript library for tooltips, popovers and dropdowns. Its DOM API computes coordinates from an anchor and a floating element. The React package also provides interaction components."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:10.358656Z",
        "en": "2026-12-30T04:01:10.358656Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编程智能体可把按钮和提示框节点传给 `computePosition`，将返回的 x、y 坐标写入 CSS，让提示框紧邻按钮。",
        "en": "A coding agent can pass a button and tooltip node to `computePosition` and apply the returned x and y coordinates as CSS to place the tooltip next to the button."
      },
      "source_url": "https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/website/pages/docs/computePosition.mdx"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/floating-ui/floating-ui/commit/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd",
        "occurred_at": "2026-12-27T08:44:23Z",
        "reviewed_at": "2026-12-30T04:01:10.358656Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修正 React Native 中行内元素的溢出坐标（#3604）。",
          "en": "Corrected inline overflow coordinates in React Native (#3604)."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/package.json"
      },
      {
        "title": "website/pages/docs/computePosition.mdx",
        "url": "https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/website/pages/docs/computePosition.mdx"
      },
      {
        "title": "packages/dom/src/index.ts",
        "url": "https://github.com/floating-ui/floating-ui/blob/267c995f139f2beabf9d38a2e3c5fa2f02ddaddd/packages/dom/src/index.ts"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/floating-ui/floating-ui"
      },
      {
        "title": "X 发现源 / Discovery 1",
        "url": "https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "anchor-position-calculation",
        "viewport-collision-avoidance",
        "scroll-resize-position-updates",
        "accessible-react-interactions"
      ],
      "inputs": [
        "browser-dom",
        "html-css"
      ],
      "outputs": [
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import {computePosition} from '@floating-ui/dom';",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "floating-ui/floating-ui",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NDk5NDEwMw==",
    "stargazers_count": 33173,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:03.692480Z",
    "source_url": "https://api.github.com/repos/floating-ui/floating-ui"
  }
}
```

</details>
