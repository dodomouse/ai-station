# UI Layouts

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ui-layouts/uilayouts](https://github.com/ui-layouts/uilayouts)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4020 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:13Z |

## 中文

### 主要功能

为 React 页面添加动画数字、时间线、轮播和图片交互效果。

智能体可从组件示例提取 TSX，用 `cn` 合并样式，并按屏幕宽度调整布局。

### 环境与限制

项目需配置 Tailwind CSS。示例中的 `useMediaQuery` 依赖浏览器的 `matchMedia`，服务端渲染时应在客户端读取。

### 开始使用

运行 `npm install motion clsx tailwind-merge`，按 README 添加 `cn`。从[组件库](https://www.ui-layouts.com/components/motion-number)复制数字动效，改变数值检查过渡。

[示例与用法](https://github.com/ui-layouts/uilayouts/blob/2da20b7a260daf700c2db4c1ea34b9e64a22825d/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 1 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/ui-layouts/uilayouts) 在 2026-12-31T02:10:13Z 记录了 4,020 Star，达到 1,000 Star 门槛。[2026-12-21 · 提交](https://github.com/ui-layouts/uilayouts/commit/2da20b7a260daf700c2db4c1ea34b9e64a22825d)在近三个日历月内。合并了动画标签页指示器的调整。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Add animated counters, timelines, carousels and image interactions to React pages.

An agent can adapt the TSX examples, merge classes with `cn` and vary the layout by viewport width.

### Requirements and limitations

Configure Tailwind CSS. The sample `useMediaQuery` hook relies on browser-side `matchMedia`, so read it on the client when using server rendering.

### Getting started

Run `npm install motion clsx tailwind-merge` and add the README’s `cn` helper. Copy the [number example](https://www.ui-layouts.com/components/motion-number) and change its value to preview the transition.

[Usage reference](https://github.com/ui-layouts/uilayouts/blob/2da20b7a260daf700c2db4c1ea34b9e64a22825d/README.md)

### Review and sources

Listed as [item 1 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/ui-layouts/uilayouts) reported 4,020 stars at 2026-12-31T02:10:13Z, meeting the 1,000-star threshold. The [commit on 2026-12-21](https://github.com/ui-layouts/uilayouts/commit/2da20b7a260daf700c2db4c1ea34b9e64a22825d) falls within the three-month review window. The merge adjusted the animated tab indicator. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "uilayouts",
    "name": "UI Layouts",
    "repository": "ui-layouts/uilayouts",
    "repo_node_id": "R_kgDOMiBTuA",
    "category": "development",
    "summary": {
      "zh-CN": "为 React 页面添加动画数字、时间线、轮播和图片交互效果。",
      "en": "Add animated counters, timelines, carousels and image interactions to React pages."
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
        "zh-CN": "智能体可从组件示例提取 TSX，用 `cn` 合并样式，并按屏幕宽度调整布局。",
        "en": "An agent can adapt the TSX examples, merge classes with `cn` and vary the layout by viewport width."
      },
      "source_url": "https://github.com/ui-layouts/uilayouts/blob/2da20b7a260daf700c2db4c1ea34b9e64a22825d/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ui-layouts/uilayouts/commit/2da20b7a260daf700c2db4c1ea34b9e64a22825d",
        "occurred_at": "2026-12-21T14:07:54Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并了动画标签页指示器的调整。",
          "en": "The merge adjusted the animated tab indicator."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/ui-layouts/uilayouts/blob/2da20b7a260daf700c2db4c1ea34b9e64a22825d/README.md"
      },
      {
        "title": "工具版本 / Toolchain",
        "url": "https://github.com/ui-layouts/uilayouts/blob/2da20b7a260daf700c2db4c1ea34b9e64a22825d/package.json"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/ui-layouts/uilayouts"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #1",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "react-components",
        "motion-animation",
        "responsive-layout"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code",
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "https://www.ui-layouts.com/components",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "ui-layouts/uilayouts",
    "stargazers_count": 4020,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/ui-layouts/uilayouts",
    "repo_node_id": "R_kgDOMiBTuA",
    "last_success_at": "2026-12-31T02:10:13Z"
  }
}
```

</details>
