# Figma to Code

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[bernaferrari/FigmaToCode](https://github.com/bernaferrari/FigmaToCode)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5341 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:19Z |

## 中文

### 主要功能

将 Figma 图层转换为可编辑的 HTML、React、Tailwind CSS、Flutter、SwiftUI 或 Jetpack Compose 代码。

智能体可用 MCP 工具 `inspect_design` 检查图层，通过 `extract_tokens` 提取设计变量，再调用 `convert_design` 生成代码并检查警告。

### 环境与限制

源码示例需要 Node.js 24 和 pnpm 11。选区 JSON 可离线转换，读取 Figma 链接需要文件访问权限和 `FIGMA_TOKEN`。REST 导出的图片使用占位符。

### 开始使用

在仓库根目录依次运行 `pnpm install`、`pnpm --filter @figma-to-code/core build` 和 `node packages/cli/src/cli.js convert apps/web/public/agents/sample.json --target react-tailwind --json`，检查输出的 JSX、配套文件和诊断信息。

[示例与用法](https://github.com/bernaferrari/FigmaToCode/blob/d279a7149cc305da2b8fad8072b7a230068a0395/apps/web/public/agents/guide.md) · [README](https://github.com/bernaferrari/FigmaToCode/blob/d279a7149cc305da2b8fad8072b7a230068a0395/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 20 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/bernaferrari/FigmaToCode) 在 2026-12-31T02:10:19Z 记录了 5,341 Star，达到 1,000 Star 门槛。[2026-12-16 · 提交](https://github.com/bernaferrari/FigmaToCode/commit/d279a7149cc305da2b8fad8072b7a230068a0395)在近三个日历月内。该提交通过 SDK、CLI、MCP 和 HTTP API 开放转换器，并改进了 Tailwind 间距和矢量导出。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Convert Figma layers into editable HTML, React, Tailwind CSS, Flutter, SwiftUI or Jetpack Compose code.

Agents can inspect layers with `inspect_design`, extract design tokens with `extract_tokens` and use `convert_design` to generate code and review warnings over MCP.

### Requirements and limitations

The source example uses Node.js 24 and pnpm 11. Selection JSON converts offline. Figma links require file access and `FIGMA_TOKEN`. REST exports use image placeholders.

### Getting started

From the repository root, run `pnpm install`, `pnpm --filter @figma-to-code/core build` and `node packages/cli/src/cli.js convert apps/web/public/agents/sample.json --target react-tailwind --json`. Inspect the JSX, companion files and diagnostics.

[Usage reference](https://github.com/bernaferrari/FigmaToCode/blob/d279a7149cc305da2b8fad8072b7a230068a0395/apps/web/public/agents/guide.md) · [README](https://github.com/bernaferrari/FigmaToCode/blob/d279a7149cc305da2b8fad8072b7a230068a0395/README.md)

### Review and sources

Listed as [item 20 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/bernaferrari/FigmaToCode) reported 5,341 stars at 2026-12-31T02:10:19Z, meeting the 1,000-star threshold. The [commit on 2026-12-16](https://github.com/bernaferrari/FigmaToCode/commit/d279a7149cc305da2b8fad8072b7a230068a0395) falls within the three-month review window. This commit exposed the converter through the SDK, CLI, MCP and HTTP API and improved Tailwind spacing and vector export. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "figmatocode",
    "name": "Figma to Code",
    "repository": "bernaferrari/FigmaToCode",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzM1ODU5NjA=",
    "category": "development",
    "summary": {
      "zh-CN": "将 Figma 图层转换为可编辑的 HTML、React、Tailwind CSS、Flutter、SwiftUI 或 Jetpack Compose 代码。",
      "en": "Convert Figma layers into editable HTML, React, Tailwind CSS, Flutter, SwiftUI or Jetpack Compose code."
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
        "zh-CN": "智能体可用 MCP 工具 `inspect_design` 检查图层，通过 `extract_tokens` 提取设计变量，再调用 `convert_design` 生成代码并检查警告。",
        "en": "Agents can inspect layers with `inspect_design`, extract design tokens with `extract_tokens` and use `convert_design` to generate code and review warnings over MCP."
      },
      "source_url": "https://github.com/bernaferrari/FigmaToCode/blob/d279a7149cc305da2b8fad8072b7a230068a0395/apps/web/public/agents/guide.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/bernaferrari/FigmaToCode/commit/d279a7149cc305da2b8fad8072b7a230068a0395",
        "occurred_at": "2026-12-16T20:12:54Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交通过 SDK、CLI、MCP 和 HTTP API 开放转换器，并改进了 Tailwind 间距和矢量导出。",
          "en": "This commit exposed the converter through the SDK, CLI, MCP and HTTP API and improved Tailwind spacing and vector export."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/bernaferrari/FigmaToCode/blob/d279a7149cc305da2b8fad8072b7a230068a0395/README.md"
      },
      {
        "title": "apps/web/public/agents/guide.md",
        "url": "https://github.com/bernaferrari/FigmaToCode/blob/d279a7149cc305da2b8fad8072b7a230068a0395/apps/web/public/agents/guide.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/bernaferrari/FigmaToCode"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #20",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "cli",
        "mcp-server",
        "agent-skill",
        "js-ts-sdk",
        "http-api"
      ],
      "capabilities": [
        "figma-to-code",
        "design-token-extraction",
        "react-code-generation"
      ],
      "inputs": [
        "json-yaml",
        "url-webpage"
      ],
      "outputs": [
        "source-code",
        "html-css",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "node packages/cli/src/cli.js convert apps/web/public/agents/sample.json --target react-tailwind --json",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "bernaferrari/FigmaToCode",
    "stargazers_count": 5341,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/bernaferrari/FigmaToCode",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzM1ODU5NjA=",
    "last_success_at": "2026-12-31T02:10:19Z"
  }
}
```

</details>
