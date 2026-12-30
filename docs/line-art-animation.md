# line-art-animation

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1820 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:29.319419Z |

## 中文

line-art-animation 是面向编码智能体的手绘线条动画插件、本地 MCP 服务与零依赖 TypeScript SVG 组件库，支持生成具有行走/奔跑步态、弹簧与风摆物理、指针交互以及昼夜光影循环的纸墨风实时矢量动画，并可按确定性帧序列导出高清视频。

### 主要功能

- **零依赖 TypeScript SVG 核心库（`lib/`）**：内置墨线图元（`ink.ts`）、行走/奔跑步态求解器（`gait.ts`）、弹簧/钟摆/微风动力学（`motion.ts`）以及全天候昼夜调色板（`daynight.ts`）。
- **跨客户端智能体技能与本地 MCP 服务**：内置 `SKILL.md`、多平台插件清单（支持 Claude Code、Codex、GitHub Copilot CLI、VS Code、Cursor 与 Gemini CLI）以及离线 stdio MCP 服务 `mcp/server.mjs`（暴露 `list_kit_files` 与 `read_kit_file`）。
- **参考片段测量与视频导出**：`scripts/` 提供参考视频步态/动作测量与确定性浏览器逐帧采集工具，可将可交互 SVG 场景渲染为视频。

### 环境要求

- 智能体技能与本地 MCP 服务（`node mcp/server.mjs`）需要 Node.js 22.18 及以上版本，无需安装 npm 依赖或联网凭证即可离线运行。
- 运行交互式示例（`npm install && npm run dev`）需安装 npm 依赖；确定性逐帧抓取需要 Chrome 或 Chromium，视频编码与参考片段分析需要 FFmpeg。

### 使用限制

- 专精于二维手绘墨线矢量（SVG）角色与生活场景动画，不涉及三维网格渲染或写实视频生成。
- 导出视频文件或分析参考视频片段时，必须在可写工作目录中额外具备 Chrome/Chromium 与 FFmpeg。

### 开始使用

克隆仓库并确保 PATH 中安装 Node 22.18+ 后，可按客户端运行插件安装命令（如 Claude Code 执行 `claude plugin marketplace add "$PWD"` 与 `claude plugin install line-art-animation@line-art-animation-kit`，或直接以 `node` 启动 `mcp/server.mjs` 并运行 `node --test mcp/server.test.mjs` 自检）；也可执行 `npm install && npm run dev` 在浏览器预览 `examples/walker/` 与 `examples/village/`。

### 收录与来源

- 近期活动：[2026-11-28 · Commit f9be468](https://github.com/JDhruv14/line-art-animation/commit/f9be468823ce9efa763be038dca1a90077d2404e)（`Merge pull request #5 from sealad886/feat/line-art-animation-plugin`）。
- Star 快照：[GitHub API](https://api.github.com/repos/JDhruv14/line-art-animation) 于 `2026-12-30T04:01:22.601299Z` 记录 1820 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/README.md) · [SKILL.md](https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/SKILL.md) · [package.json](https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/package.json) · [index.html](https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/index.html)

## English

line-art-animation is a multi-client coding-agent skill, local stdio MCP server, and dependency-free TypeScript SVG library for building interactive ink-on-paper animated scenes with walking figures, physics, day/night cycles, and deterministic video export.

### Features

- **Dependency-free TypeScript SVG modules (`lib/`)**: Provides ink drawing primitives (`ink.ts`), a walk/run gait solver (`gait.ts`), springs/pendulums/wind motion (`motion.ts`), and time-of-day palettes (`daynight.ts`).
- **Agent skill and offline MCP server**: Ships `SKILL.md` and plugin manifests for Codex, Claude Code, GitHub Copilot CLI, VS Code, Cursor, and Gemini CLI, alongside `mcp/server.mjs` exposing `list_kit_files` and `read_kit_file` over stdio.
- **Reference clip matching and video capture**: Includes `scripts/` for measuring reference video clips and capturing deterministic SVG frames for FFmpeg encoding.

### Requirements

- Node.js 22.18 or newer is required; the skill and `node mcp/server.mjs` run offline without `npm install` or API credentials.
- Running the interactive Vite examples (`npm install && npm run dev`) requires npm packages; frame capture needs Chrome/Chromium, and video encoding or clip measurement requires FFmpeg.

### Limitations

- Purpose-built for 2D ink-on-paper SVG line-art illustrations and scene components rather than 3D or photorealistic video synthesis.
- Exporting rendered MP4 videos or analyzing reference clips requires a writable project directory with Chrome/Chromium and FFmpeg installed.

### Getting started

Clone the repository with Node 22.18+ available, install the plugin in your coding agent (for example `claude plugin marketplace add "$PWD"` and `claude plugin install line-art-animation@line-art-animation-kit`, or register `node mcp/server.mjs` directly and test with `node --test mcp/server.test.mjs`), or run `npm install && npm run dev` to explore the bundled examples.

### Review and sources

- Recent activity: [2026-11-28 · Commit f9be468](https://github.com/JDhruv14/line-art-animation/commit/f9be468823ce9efa763be038dca1a90077d2404e) (`Merge pull request #5 from sealad886/feat/line-art-animation-plugin`).
- Star snapshot: [GitHub API](https://api.github.com/repos/JDhruv14/line-art-animation) recorded 1820 stars at `2026-12-30T04:01:22.601299Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/README.md) · [SKILL.md](https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/SKILL.md) · [package.json](https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/package.json) · [index.html](https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/index.html)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:29.319419Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "line-art-animation",
    "name": "line-art-animation",
    "repository": "JDhruv14/line-art-animation",
    "repo_node_id": "R_kgDOVpKjqg",
    "category": "media",
    "summary": {
      "zh-CN": "面向编码智能体的手绘墨线 SVG 动画技能、本地 MCP 服务与零依赖 TypeScript 库，内置步态求解、昼夜循环与确定性逐帧视频导出。",
      "en": "Multi-client coding-agent skill, local stdio MCP server, and dependency-free TypeScript SVG library for interactive ink line-art animations with gait solving, day/night cycles, and video capture."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:29.319419Z",
        "en": "2026-12-30T04:01:29.319419Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "同时提供跨平台智能体插件（SKILL.md）、本地 stdio MCP 服务（mcp/server.mjs）与 TypeScript SVG 动画原语，支持智能体生成可交互线条插画与视频。",
        "en": "Provides SKILL.md agent plugins, an offline stdio MCP server (mcp/server.mjs), and TypeScript SVG animation primitives so coding agents can build interactive line-art scenes and videos."
      },
      "source_url": "https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/JDhruv14/line-art-animation/commit/f9be468823ce9efa763be038dca1a90077d2404e",
        "occurred_at": "2026-11-28T12:02:52Z",
        "reviewed_at": "2026-12-30T04:01:29.319419Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 f9be468：合入多客户端插件打包支持 PR #5。",
          "en": "Commit f9be468: Merge pull request #5 from sealad886/feat/line-art-animation-plugin."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/README.md"
      },
      {
        "title": "SKILL.md",
        "url": "https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/SKILL.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/JDhruv14/line-art-animation/blob/f9be468823ce9efa763be038dca1a90077d2404e/package.json"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "mcp-server",
        "js-ts-sdk",
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "svg-ink-line-art-scene-animation",
        "procedural-character-gait-and-physics",
        "day-night-cycle-interactive-illustration",
        "deterministic-browser-frame-video-capture",
        "local-stdio-mcp-animation-kit-server"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code",
        "video"
      ],
      "outputs": [
        "svg-diagram",
        "html-css",
        "video",
        "source-code"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "windows",
        "browser"
      ],
      "callable_entrypoint": "node mcp/server.mjs",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "JDhruv14/line-art-animation",
    "repo_node_id": "R_kgDOVpKjqg",
    "stargazers_count": 1820,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:22.601299Z",
    "source_url": "https://api.github.com/repos/JDhruv14/line-art-animation"
  }
}
```

</details>
