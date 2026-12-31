# Canvas UI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[DavidHDev/canvas-ui](https://github.com/DavidHDev/canvas-ui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6206 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:13Z |

## 中文

### 主要功能

为可操作的网页内容添加液体、玻璃等 WebGL 或 WebGPU 效果。

智能体可通过 shadcn 拉取对应框架的源码，用 Live HTML 组件包裹已有链接和文字。

### 环境与限制

默认使用 WebGL 2。浏览器缺少 HTML-in-canvas 时，部分效果会退回到叠加层或普通 HTML。

### 开始使用

在配置好 shadcn 的 React 项目运行 `npx shadcn@latest add @canvas-ui/liquid-react`。从 `components/canvasui/Liquid` 导入 `Liquid`，包住一个链接并测试点击。

[示例与用法](https://github.com/DavidHDev/canvas-ui/blob/bf97df3d733ef3865af0fb06464b53876676b2b4/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 3 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/DavidHDev/canvas-ui) 在 2026-12-31T02:10:13Z 记录了 6,206 Star，达到 1,000 Star 门槛。[2026-12-27 · 提交](https://github.com/DavidHDev/canvas-ui/commit/bf97df3d733ef3865af0fb06464b53876676b2b4)在近三个日历月内。优化了长文档页面的滚动性能。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Apply WebGL or WebGPU liquid and glass effects to interactive web content.

Agents can fetch framework-specific source through shadcn and wrap links and text in Live HTML components.

### Requirements and limitations

The default build uses WebGL 2. Without HTML-in-canvas, some effects fall back to an overlay or plain HTML.

### Getting started

Run `npx shadcn@latest add @canvas-ui/liquid-react` in a shadcn React project. Import `Liquid` from `components/canvasui/Liquid`, wrap a link and test clicks.

[Usage reference](https://github.com/DavidHDev/canvas-ui/blob/bf97df3d733ef3865af0fb06464b53876676b2b4/README.md)

### Review and sources

Listed as [item 3 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/DavidHDev/canvas-ui) reported 6,206 stars at 2026-12-31T02:10:13Z, meeting the 1,000-star threshold. The [commit on 2026-12-27](https://github.com/DavidHDev/canvas-ui/commit/bf97df3d733ef3865af0fb06464b53876676b2b4) falls within the three-month review window. This change improved scrolling on long documentation pages. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "canvas-ui",
    "name": "Canvas UI",
    "repository": "DavidHDev/canvas-ui",
    "repo_node_id": "R_kgDOTaeOGg",
    "category": "development",
    "summary": {
      "zh-CN": "为可操作的网页内容添加液体、玻璃等 WebGL 或 WebGPU 效果。",
      "en": "Apply WebGL or WebGPU liquid and glass effects to interactive web content."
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
        "zh-CN": "智能体可通过 shadcn 拉取对应框架的源码，用 Live HTML 组件包裹已有链接和文字。",
        "en": "Agents can fetch framework-specific source through shadcn and wrap links and text in Live HTML components."
      },
      "source_url": "https://github.com/DavidHDev/canvas-ui/blob/bf97df3d733ef3865af0fb06464b53876676b2b4/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/DavidHDev/canvas-ui/commit/bf97df3d733ef3865af0fb06464b53876676b2b4",
        "occurred_at": "2026-12-27T11:50:04Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "优化了长文档页面的滚动性能。",
          "en": "This change improved scrolling on long documentation pages."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/DavidHDev/canvas-ui/blob/bf97df3d733ef3865af0fb06464b53876676b2b4/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/DavidHDev/canvas-ui"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #3",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "webgl-effects",
        "webgpu-effects",
        "react-components"
      ],
      "inputs": [
        "html-css",
        "source-code"
      ],
      "outputs": [
        "source-code",
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "npx shadcn@latest add @canvas-ui/liquid-react",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "DavidHDev/canvas-ui",
    "stargazers_count": 6206,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/DavidHDev/canvas-ui",
    "repo_node_id": "R_kgDOTaeOGg",
    "last_success_at": "2026-12-31T02:10:13Z"
  }
}
```

</details>
