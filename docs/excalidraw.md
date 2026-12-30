# Excalidraw

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[excalidraw/excalidraw](https://github.com/excalidraw/excalidraw)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 138032 |
| 评估时间 / Evaluated at | 2026-12-25T07:11:55Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:09:04Z |

## 中文

用手绘风格的协作白板把文字转成可编辑的图表，支持导出 PNG、SVG 和场景文件。

在 Excalidraw.com 上可以让 AI 根据文字绘图，或把线框图转成代码。也可以粘贴智能体生成的 Mermaid 定义，逐个调整图形和连线。

**环境要求** 网页版可直接在浏览器里使用。嵌入 React 应用时需要 React DOM、组件样式和设有高度的父容器。

**使用限制** 网页版提供的生成式 AI 和实时协作功能没有随 npm 编辑器组件一起提供。

**开始使用** 打开 [Excalidraw](https://excalidraw.com)，粘贴一段 Mermaid 流程图，调整节点后保存为 `.excalidraw` 文件，方便继续编辑。

**近期活动** [2026-12-22 · c2afe49](https://github.com/excalidraw/excalidraw/commit/c2afe49b0c37eef1983e65fc6a4a15d873a1fd0c) 修正了套索选区轮廓起点处的缺口。

## English

Turn text into editable diagrams on a collaborative whiteboard and export PNG, SVG or scene files.

Excalidraw.com uses AI to turn text into diagrams or wireframes into code. Paste agent-generated Mermaid to edit individual shapes and connectors.

**Requirements** Use the hosted app in a browser. Embedding the React editor requires React DOM, the component stylesheet and a parent container with a defined height.

**Limitations** The npm editor package omits the hosted app’s generative AI and live collaboration features.

**Getting started** Open [Excalidraw](https://excalidraw.com), paste a Mermaid flowchart, reposition the nodes and save an editable `.excalidraw` file.

**Recent activity** [2026-12-22 · c2afe49](https://github.com/excalidraw/excalidraw/commit/c2afe49b0c37eef1983e65fc6a4a15d873a1fd0c) The editor now draws a continuous lasso outline.

## Review evidence

2026-12-25 的 GitHub 快照记录了 138,032 Star，达到总量门槛。本次仅核对文档和仓库记录，未安装或运行上游项目。

The GitHub snapshot on 2026-12-25 recorded 138,032 stars, meeting the total-star threshold. This review covered documentation and repository records only. The software was not installed or run.

- [官方说明 / Official README](https://github.com/excalidraw/excalidraw/blob/c2afe49b0c37eef1983e65fc6a4a15d873a1fd0c/README.md)
- [仓库数据 / Repository metadata](https://api.github.com/repos/excalidraw/excalidraw)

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
    "id": "excalidraw",
    "name": "Excalidraw",
    "repository": "excalidraw/excalidraw",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzEyODM0NTI=",
    "category": "media",
    "summary": {
      "zh-CN": "手绘风格白板网页应用与可嵌入 React 组件，支持将文本或智能体生成的 Mermaid 转为可编辑图表并导出 .excalidraw、PNG 与 SVG。",
      "en": "Browser whiteboard and React editor component that turns text or agent-generated Mermaid into editable hand-drawn diagrams, .excalidraw scene files, PNG, and SVG."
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
        "zh-CN": "在 Excalidraw.com 上可以让 AI 根据文字绘图，或把线框图转成代码。也可以粘贴智能体生成的 Mermaid 定义，逐个调整图形和连线。",
        "en": "Excalidraw.com uses AI to turn text into diagrams or wireframes into code. Paste agent-generated Mermaid to edit individual shapes and connectors."
      },
      "source_url": "https://github.com/excalidraw/excalidraw/blob/c2afe49b0c37eef1983e65fc6a4a15d873a1fd0c/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/excalidraw/excalidraw/commit/c2afe49b0c37eef1983e65fc6a4a15d873a1fd0c",
        "occurred_at": "2026-12-22T15:33:51Z",
        "reviewed_at": "2026-12-25T07:11:55Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修正了套索选区轮廓起点处的缺口。",
          "en": "The editor now draws a continuous lasso outline."
        }
      }
    ],
    "sources": [
      {
        "title": "官方说明 / Official README",
        "url": "https://github.com/excalidraw/excalidraw/blob/c2afe49b0c37eef1983e65fc6a4a15d873a1fd0c/README.md"
      },
      {
        "title": "仓库数据 / Repository metadata",
        "url": "https://api.github.com/repos/excalidraw/excalidraw"
      }
    ],
    "ai_profile": {
      "subdomain": "diagrams-visualization",
      "interfaces": [
        "web-ui",
        "js-ts-sdk"
      ],
      "capabilities": [
        "hand-drawn-whiteboard-diagramming",
        "mermaid-to-diagram-import",
        "editable-scene-authoring",
        "svg-png-diagram-export",
        "embeddable-react-canvas"
      ],
      "inputs": [
        "text",
        "markdown",
        "json-yaml"
      ],
      "outputs": [
        "svg-diagram",
        "image",
        "json-yaml"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "excalidraw/excalidraw",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzEyODM0NTI=",
    "stargazers_count": 138032,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:09:04Z",
    "source_url": "https://api.github.com/repos/excalidraw/excalidraw"
  }
}
```

</details>
