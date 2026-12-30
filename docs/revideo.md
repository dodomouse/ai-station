# Revideo

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[midrender/revideo](https://github.com/midrender/revideo)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4313 |
| 评估时间 / Evaluated at | 2026-12-25T07:38:00Z |

## 中文

Revideo 是基于 TypeScript 生成器语法的开源程序化视频渲染引擎（MIT 许可，仓库由 `redotvideo/revideo` 重定向迁移至 `midrender/revideo`），支持用代码编写场景并通过无头 API 批量渲染带同步音频的视频。

它直接服务于 AI 编程智能体的代码生成视频工作流：官方 README 明确指出，场景本身是纯 TypeScript 代码，Claude 或 Codex 等智能体可直接根据提示词编写 `makeScene2D` 场景，再调用 `renderVideo()` 无头 Node.js API 或渲染端点 CLI 产出 MP4、GIF 与帧序列。

### 主要功能

- TypeScript 生成器场景：使用 `makeScene2D` 组合图形、文字、`<Video/>` 与 `<Audio/>` 节点，以声明式与生成器流程控制动画时间轴。
- 无头程序化渲染：提供 `renderVideo()` 无头 Node.js API 及渲染端点 CLI，支持并行化渲染，并输出带同步音轨的 MP4、GIF 或图片帧序列。
- 面向 AI 智能体代码生成：官方 README 明确标注纯 TypeScript 场景可由 Claude 或 Codex 根据提示词直接生成，无需闭源商业许可或云端付费渲染 API。
- 浏览器实时预览：内置 React `<Player/>` 组件，支持在浏览器中预览场景并快速迭代。
- 项目脚手架：提供 `npm init @revideo@latest` 快速初始化标准 TypeScript 视频工程。

### 环境要求

- 需要 Node.js、无头 Chromium/浏览器运行时以及 FFmpeg。
- 可在本地环境或无服务器容器（如 Cloud Run）运行。
- 可通过设置环境变量 `DISABLE_TELEMETRY=true` 关闭匿名 PostHog 渲染计数遥测。

### 使用限制

- 仓库默认分支最近一次提交停留在 2026-07-15（v0.10.x 发布节奏），2026 年第四季度活跃记录仅体现为社区 issue 跟踪（如 2026-12-23 的 issue #402 报告了 FFmpeg 9.1 下无音轨视频因 `"Input format lavfi is not available"` 导致渲染失败的兼容性问题）。
- 渲染阶段依赖无头浏览器与 FFmpeg，部署环境需完整配置二者。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 运行 `npm init @revideo@latest` 初始化 Revideo TypeScript 视频项目。
2. 编写或让 Codex / Gemini 生成 `makeScene2D` TSX/TS 场景代码（包含图形、文字与 `<Video/>` / `<Audio/>` 素材）。
3. 在 Node.js 脚本中调用 `renderVideo()` 无头 API 或使用 Revideo 渲染端点 CLI 导出 MP4、GIF 或帧序列，也可通过 React `<Player/>` 在浏览器预览。

### 收录与来源

AI 任务用途已依据官方 README 与 GitHub 仓库元数据核对。Star 为 2026-12-25T07:37:00Z 的快照，数值 4313，达到总量 ≥1,000 条件。近期活动：[2026-12-23 · issue](https://github.com/midrender/revideo/issues/402)。本次为文档复核，未安装或运行上游项目；该 issue 仅证明复核窗口内存在活动，不代表运行验证。仓库采用 MIT 许可，许可不作为准入条件。

- [Official README](https://github.com/midrender/revideo/blob/main/README.md)
- [Official website](https://midrender.com/revideo)
- [Issue #402 (FFmpeg 9.1 silent-video note)](https://github.com/midrender/revideo/issues/402)
- [Release v0.10.2](https://github.com/midrender/revideo/releases/tag/v0.10.2)

## English

Revideo is an open-source, TypeScript generator-based programmatic video rendering engine (MIT license; repository redirected from `redotvideo/revideo` to `midrender/revideo`) that lets developers and agents author scenes in code and render videos headlessly with synchronized audio.

It directly supports AI coding-agent video workflows: the official README explicitly notes that a scene is plain TypeScript so Claude or Codex can produce one from a prompt, then invoke the headless `renderVideo()` Node.js API or render-endpoint CLI to export MP4, GIF, or frame sequences.

### Features

- TypeScript generator scenes: author animations with `makeScene2D`, combining vector shapes, typography, `<Video/>`, and `<Audio/>` components.
- Headless programmatic rendering: render MP4 (with synchronized audio), GIF, and frame sequences via the `renderVideo()` headless Node.js API or the Revideo CLI render endpoint with parallelized rendering support.
- Agent-friendly code generation: the README highlights that plain TypeScript scenes allow Claude or Codex to generate video code directly from prompts without commercial rendering lock-in or paid cloud APIs.
- Browser preview: includes a React `<Player/>` component for interactive in-browser preview during iteration.
- Project scaffolding: initialize a TypeScript project quickly with `npm init @revideo@latest`.

### Requirements

- Node.js, a headless Chromium/browser runtime, and FFmpeg.
- Runs locally or inside serverless containers (such as Cloud Run).
- Set `DISABLE_TELEMETRY=true` to opt out of anonymous PostHog render-count telemetry.

### Limitations

- The last default-branch commit was on 2026-07-15 (v0.10.x cadence); Q4 2026 activity is issue-only (for example, issue #402 on 2026-12-23 reports a silent-video rendering failure with FFmpeg 9.1: `"Input format lavfi is not available"`).
- Rendering requires both a headless browser runtime and FFmpeg.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Run `npm init @revideo@latest` to scaffold a Revideo TypeScript project.
2. Author—or have Codex / Gemini generate—`makeScene2D` TSX/TS scene files using shapes, text, `<Video/>`, and `<Audio/>`.
3. Call `renderVideo()` from Node.js or run the Revideo CLI render endpoint to render MP4, GIF, or frame sequences, and preview interactively with the React `<Player/>` component.

### Review and sources

The documented AI task use was reviewed against the official README and GitHub repository metadata. The Star snapshot at 2026-12-25T07:37:00Z is 4313, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-23 · issue](https://github.com/midrender/revideo/issues/402). This is a documentation review; the upstream software was not installed or run. The cited issue establishes activity within the review window, not runtime validation. The repository uses the MIT license; licensing is not an admission criterion.

- [Official README](https://github.com/midrender/revideo/blob/main/README.md)
- [Official website](https://midrender.com/revideo)
- [Issue #402 (FFmpeg 9.1 silent-video note)](https://github.com/midrender/revideo/issues/402)
- [Release v0.10.2](https://github.com/midrender/revideo/releases/tag/v0.10.2)

## Review evidence

本次依据 GitHub 官方文档与 API 快照复核，未安装或运行上游项目。

Reviewed against official GitHub documentation and API snapshots; upstream software was not installed or run.

- [GitHub activity](https://github.com/midrender/revideo/issues/402) (2026-12-23T19:11:07Z)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:38:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "revideo",
    "name": "Revideo",
    "repository": "midrender/revideo",
    "repo_node_id": "R_kgDOLenNtw",
    "category": "media",
    "summary": {
      "zh-CN": "基于 TypeScript 生成器的无头程序化视频渲染引擎，支持 Claude / Codex 生成场景并经 renderVideo() 导出 MP4。",
      "en": "TypeScript generator-based headless programmatic video rendering engine whose scenes can be generated by Claude or Codex and rendered via renderVideo()."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:38:00Z",
        "en": "2026-12-25T07:38:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "基于 TypeScript 生成器与 renderVideo() 无头 API 的程序化视频引擎，官方 README 明确支持 Claude 或 Codex 从提示词编写场景并渲染视频。",
        "en": "Programmatic video engine with TypeScript generator scenes and headless renderVideo() API; the official README explicitly notes Claude or Codex can author scenes from prompts."
      },
      "source_url": "https://github.com/midrender/revideo/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/midrender/revideo/issues/402",
        "occurred_at": "2026-12-23T19:11:07Z",
        "reviewed_at": "2026-12-25T07:38:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的社区 issue 活动，证明近 3 个日历月复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub issue establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/midrender/revideo/blob/main/README.md"
      },
      {
        "title": "Official website",
        "url": "https://midrender.com/revideo"
      },
      {
        "title": "Issue #402",
        "url": "https://github.com/midrender/revideo/issues/402"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk",
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "typescript-generator-video-scenes",
        "headless-mp4-gif-rendering",
        "audio-synced-animation",
        "react-player-live-preview"
      ],
      "inputs": [
        "source-code",
        "audio",
        "video",
        "image"
      ],
      "outputs": [
        "video",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "docker",
        "browser"
      ],
      "callable_entrypoint": "renderVideo()",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "midrender/revideo",
    "repo_node_id": "R_kgDOLenNtw",
    "stargazers_count": 4313,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:37:00Z",
    "source_url": "https://api.github.com/repos/midrender/revideo"
  }
}
```

</details>
