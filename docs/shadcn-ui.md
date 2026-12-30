# shadcn/ui

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[shadcn-ui/ui](https://github.com/shadcn-ui/ui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 132002 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:25.392257Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:02:20.008674Z |

## 中文

shadcn/ui 的 CLI 根据项目配置和组件名，把按钮、卡片、对话框等可编辑源码加入前端项目，支持搜索组件注册表和预览文件差异。

编程智能体可以读取 `components.json` 和已安装组件清单，先复用现有组件，再补齐设置页缺少的控件。

### 主要功能

`npx shadcn@latest info --json` 返回配置和组件清单。可按关键词搜索注册表，按预设初始化项目，或比较本地文件与上游版本。

### 环境要求

快照中的 shadcn 4.24.1 需要 Node.js 20.18.1 或更高版本。在项目目录运行命令，按包管理器选用 npx、pnpm 或 Bun，下载组件时需能访问对应注册表。

### 使用限制

组件源码可能已有本地修改。更新前用 `npx shadcn@latest add button --diff button.tsx` 检查差异，保留定制内容。`@latest` 解析出的版本可能与快照不同。

### 开始使用

在已初始化的 npm 项目中，用 `npx shadcn@latest add button --dry-run` 预览涉及的文件。确认需要三个控件后运行 `npx shadcn@latest add button card dialog`，检查写入项目的组件源码。

### 收录与来源

[2026-12-28 · Commit 00d00f6](https://github.com/shadcn-ui/ui/commit/00d00f6a6c64c5854dcfa5be1351d9f00c57383c) · 将 tw-animate-css 依赖更新至 1.5.0（#13265）。

[GitHub API](https://api.github.com/repos/shadcn-ui/ui) 在 2026-12-30T04:02:20.008674Z 记录了 132002 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。

[README](https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/README.md) · [skills/shadcn/SKILL.md](https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/skills/shadcn/SKILL.md) · [packages/shadcn/package.json](https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/packages/shadcn/package.json)

## English

The shadcn/ui CLI reads project settings and component names to add editable button, card and dialog source files, search registries and preview file changes.

A coding agent can inspect `components.json` and the installed component list to reuse existing controls and add missing ones for a settings page.

### Features

`npx shadcn@latest info --json` returns project settings and installed components. Search registries by keyword, initialize a project from a preset or compare a local file with its upstream version.

### Requirements

The snapshot of shadcn 4.24.1 requires Node.js 20.18.1 or later. Run commands in the project using its package runner (npx, pnpm or Bun) with access to the chosen registry.

### Limitations

Local components may contain custom edits. Inspect `npx shadcn@latest add button --diff button.tsx` before updating to preserve those changes. `@latest` may resolve to a different version than the snapshot.

### Getting started

In an initialized npm project, preview affected files with `npx shadcn@latest add button --dry-run`. If all three controls are needed, run `npx shadcn@latest add button card dialog` and inspect the component sources added to the project.

### Review and sources

[2026-12-28 · Commit 00d00f6](https://github.com/shadcn-ui/ui/commit/00d00f6a6c64c5854dcfa5be1351d9f00c57383c) · Updated the tw-animate-css dependency to 1.5.0 (#13265).

The [GitHub API](https://api.github.com/repos/shadcn-ui/ui) snapshot at 2026-12-30T04:02:20.008674Z recorded 132002 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/README.md) · [skills/shadcn/SKILL.md](https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/skills/shadcn/SKILL.md) · [packages/shadcn/package.json](https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/packages/shadcn/package.json)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:25.392257Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "shadcn-ui",
    "name": "shadcn/ui",
    "repository": "shadcn-ui/ui",
    "repo_node_id": "R_kgDOIuCgEw",
    "category": "development",
    "summary": {
      "zh-CN": "shadcn/ui 的 CLI 根据项目配置和组件名，把按钮、卡片、对话框等可编辑源码加入前端项目，支持搜索组件注册表和预览文件差异。",
      "en": "The shadcn/ui CLI reads project settings and component names to add editable button, card and dialog source files, search registries and preview file changes."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:25.392257Z",
        "en": "2026-12-30T04:02:25.392257Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编程智能体可以读取 `components.json` 和已安装组件清单，先复用现有组件，再补齐设置页缺少的控件。",
        "en": "A coding agent can inspect `components.json` and the installed component list to reuse existing controls and add missing ones for a settings page."
      },
      "source_url": "https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/skills/shadcn/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-28T23:12:15Z",
        "url": "https://github.com/shadcn-ui/ui/commit/00d00f6a6c64c5854dcfa5be1351d9f00c57383c",
        "detail": "chore(deps): move tw-animate-css to 1.5.0 (#13265)",
        "reviewed_at": "2026-12-30T04:02:25.392257Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "将 tw-animate-css 依赖更新至 1.5.0（#13265）。",
          "en": "Updated the tw-animate-css dependency to 1.5.0 (#13265)."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/README.md"
      },
      {
        "title": "skills/shadcn/SKILL.md",
        "url": "https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/skills/shadcn/SKILL.md"
      },
      {
        "title": "packages/shadcn/package.json",
        "url": "https://github.com/shadcn-ui/ui/blob/00d00f6a6c64c5854dcfa5be1351d9f00c57383c/packages/shadcn/package.json"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/shadcn-ui/ui"
      },
      {
        "title": "X 发现来源 / X discovery 1",
        "url": "https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "component-registry-search",
        "component-source-installation",
        "component-diff-preview",
        "design-system-presets"
      ],
      "inputs": [
        "text",
        "json-yaml",
        "source-code"
      ],
      "outputs": [
        "source-code",
        "json-yaml",
        "git-diff"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx shadcn@latest add button card dialog",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "shadcn-ui/ui",
    "repo_node_id": "R_kgDOIuCgEw",
    "stargazers_count": 132002,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:20.008674Z",
    "source_url": "https://api.github.com/repos/shadcn-ui/ui"
  }
}
```

</details>
