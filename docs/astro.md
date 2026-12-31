# Astro

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[withastro/astro](https://github.com/withastro/astro)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 65063 |
| 评估时间 / Evaluated at | 2026-12-31T05:19:10Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:17:06Z |

## 中文

### 主要功能

把 Astro 模板和 Markdown 内容构建成网站，按文件路径生成页面路由。

智能体可在 `src/pages/` 添加文档页，将图片放入 `public/`，再用 `npm run build` 生成可部署的 `dist/` 目录。

### 环境与限制

本次核对的[包配置](https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/packages/astro/package.json)要求 Node.js 22.23.4+，使用 npm 时要求 9.6.5+。共享组件应放在页面目录之外，避免生成多余路由。

### 开始使用

运行 `npm create astro@latest -- --template minimal`，按提示安装依赖。进入新项目，编辑 `src/pages/index.astro`，运行 `npm run dev`，在 `http://localhost:4321` 预览。

[示例与用法](https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/examples/minimal/README.md) · [README](https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 3 项](https://x.com/Diko6677/status/2138200269473382865)。[GitHub API](https://api.github.com/repos/withastro/astro) 在 2026-12-31T05:17:06Z 记录了 65,063 Star，达到 1,000 Star 门槛。[2026-12-30 · 提交](https://github.com/withastro/astro/commit/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b)在近三个日历月内。该提交说明了 Vite 插件如何识别增量构建中的内容数据模块。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Build websites from Astro templates and Markdown content, with routes derived from file paths.

An agent can add documentation pages under `src/pages/` and images under `public/`, then run `npm run build` to generate a deployable `dist/` directory.

### Requirements and limitations

The reviewed [package manifest](https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/packages/astro/package.json) requires Node.js 22.23.4+ and, for npm users, npm 9.6.5+. Keep shared components outside the pages directory to avoid extra routes.

### Getting started

Run `npm create astro@latest -- --template minimal` and install dependencies when prompted. Enter the project, edit `src/pages/index.astro`, run `npm run dev` and preview `http://localhost:4321`.

[Usage reference](https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/examples/minimal/README.md) · [README](https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/README.md)

### Review and sources

Listed as [item 3 in @Diko6677’s post](https://x.com/Diko6677/status/2138200269473382865). The [GitHub API](https://api.github.com/repos/withastro/astro) reported 65,063 stars at 2026-12-31T05:17:06Z, meeting the 1,000-star threshold. The [commit on 2026-12-30](https://github.com/withastro/astro/commit/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b) falls within the three-month review window. This commit documented the content data module marker for Vite plugins in incremental builds. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "astro",
    "name": "Astro",
    "repository": "withastro/astro",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNDgwNjAyMjc=",
    "category": "development",
    "summary": {
      "zh-CN": "把 Astro 模板和 Markdown 内容构建成网站，按文件路径生成页面路由。",
      "en": "Build websites from Astro templates and Markdown content, with routes derived from file paths."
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
        "zh-CN": "智能体可在 `src/pages/` 添加文档页，将图片放入 `public/`，再用 `npm run build` 生成可部署的 `dist/` 目录。",
        "en": "An agent can add documentation pages under `src/pages/` and images under `public/`, then run `npm run build` to generate a deployable `dist/` directory."
      },
      "source_url": "https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/examples/minimal/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/withastro/astro/commit/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b",
        "occurred_at": "2026-12-30T21:36:24Z",
        "reviewed_at": "2026-12-31T05:19:10Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交说明了 Vite 插件如何识别增量构建中的内容数据模块。",
          "en": "This commit documented the content data module marker for Vite plugins in incremental builds."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/README.md"
      },
      {
        "title": "examples/minimal/README.md",
        "url": "https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/examples/minimal/README.md"
      },
      {
        "title": "packages/astro/package.json",
        "url": "https://github.com/withastro/astro/blob/e586f14a5fa3c509b2e2ce1719ec40d98a26ee3b/packages/astro/package.json"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/withastro/astro"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #3",
        "url": "https://x.com/Diko6677/status/2138200269473382865"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "static-site-generation",
        "file-based-routing",
        "markdown-rendering"
      ],
      "inputs": [
        "source-code",
        "markdown"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npm create astro@latest -- --template minimal",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "withastro/astro",
    "stargazers_count": 65063,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/withastro/astro",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNDgwNjAyMjc=",
    "last_success_at": "2026-12-31T05:17:06Z"
  }
}
```

</details>
