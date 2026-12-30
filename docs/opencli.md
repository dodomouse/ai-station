# OpenCLI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[jackwener/OpenCLI](https://github.com/jackwener/OpenCLI)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 32854 |
| 评估时间 / Evaluated at | 2026-12-09T04:04:23.542383Z |

## 中文

OpenCLI 是一个面向 AI 代理的通用浏览器自动化 CLI，把你已登录的 Chrome 变成确定性的命令接口。它内置 170 多个站点适配器，也可让代理通过 `opencli browser` 原语导航、点击、填写、提取与截图任意网页，无需导出 cookie，也不产生内置 LLM token 开销。

它帮助 AI 完成任务的方式是提供 JSON 命令契约与代理技能：安装技能后，代理可用自然语言完成网页操作；工程师也能用技能编写新适配器。

### 主要功能

- 内置适配器覆盖 Bilibili、知乎、小红书、Reddit、HackerNews、Twitter/X 等大量站点，命令默认输出 JSON。
- `opencli browser` 提供 open、state、click、type、fill、extract、network、screenshot 等原语，按 `--session` 隔离页面。
- 三个代理技能：opencli-browser（临时操作网页）、opencli-adapter-author（编写适配器）、opencli-autofix（修复失效适配器）、opencli-usage（命令速查）。
- 通过 Browser Bridge 扩展与本地守护进程连接 Chrome/Chromium，不导出 cookie。
- 支持多 Chrome 配置别名、站点会话池、下载图片/视频/文章等扩展能力。

### 环境要求

- 必需：npm 安装方式需要 Node.js ≥ 20.18.1；Chrome/Chromium 与 Browser Bridge 扩展（Chrome Web Store 安装或手动加载解压目录）；本地守护进程按需自动启动。桌面用户可用 OpenCLIApp 代替手动安装。
- 可选：macOS/Windows 推荐 OpenCLIApp，CLI/CI/服务器用 npm 全局安装；多配置别名；视频下载需 `yt-dlp`；高级场景可用 CDP endpoint、超时与会话池等环境变量。
- 凭据：复用浏览器中已登录的会话，不导出 cookie；站点登录由用户在浏览器完成，无需额外 API 密钥。

### 使用限制

- 页面操作必须显式指定 `--session <name>`；原生 Chrome 调用不需要会话。
- 依赖扩展与本地守护进程；扩展过旧时部分清理动作会失败并给出警告。
- 视频下载需先安装 `yt-dlp`；各平台可下载的内容类型不同。
- 命令契约改为 JSON 输出并调整了部分 CLI 语法；JS 适配器仍保留 `cli({...})`、`func(args)` 写法。
- 内置适配器覆盖 170+ 站点，新站点需要适配器编写流程。

### 开始使用

1. 安装 OpenCLIApp（macOS/Windows），或执行 `npm install -g @jackwener/opencli`（Node.js ≥ 20.18.1）。
2. 从 Chrome Web Store 安装 Browser Bridge 扩展，或下载 Release 中的 zip 并以开发者模式加载。
3. 运行 `opencli doctor` 验证连接。
4. 试跑 `opencli list` 与 `opencli hackernews top --limit 5`。
5. 面向代理：运行 `npx skills add jackwener/opencli --skill opencli-browser`，然后用自然语言描述任务。
6. 可选：用 `opencli profile list/rename/use` 管理多个 Chrome 配置；设置 `OPENCLI_CLOSE_OWNED_TAB=1` 清理临时标签。

### 来源

近三个月活动：[2026-12-08 · commit](https://github.com/jackwener/OpenCLI/commit/5ee6512a74cb67cad88e2e5f41c31dac0e22effa)（文档与 llms.txt 更新）。Star 快照 32854，评估时间 2026-12-09T04:04:23Z。本次为文档复核，未安装或运行上游项目。

- [Official README](https://github.com/jackwener/OpenCLI/blob/main/README.md)
- [npm package](https://www.npmjs.com/package/@jackwener/opencli)
- [Website](https://opencli.info)

## English

OpenCLI is a general-purpose browser automation CLI for AI agents. It turns your logged-in Chrome into a deterministic command surface, with 170+ built-in site adapters and `opencli browser` primitives to navigate, click, fill, extract, and screenshot any page without exporting cookies or adding built-in LLM token overhead.

It supports AI tasks through a JSON command contract and agent skills: once installed, an agent can perform web tasks described in natural language, and engineers can author new adapters with the adapter-author skill.

### Features

- Built-in adapters for Bilibili, Zhihu, Xiaohongshu, Reddit, HackerNews, Twitter/X, and many more, with JSON output by default.
- `opencli browser` primitives including open, state, click, type, fill, extract, network, screenshot, scoped by `--session`.
- Skills for browser use, adapter authoring, adapter autofix, and command reference.
- Connects to Chrome/Chromium via a Browser Bridge extension plus a local daemon; no cookie export.
- Optional profile aliasing, site session pooling, and media/article downloads.

### Requirements

- Required: Node.js >= 20.18.1 for npm installs; Chrome/Chromium plus the Browser Bridge extension (Chrome Web Store or manual unpacked load); the local daemon auto-starts. Desktop users can use OpenCLIApp instead.
- Optional: OpenCLIApp is recommended for macOS/Windows desktop, npm global for CLI/CI/servers; profile aliasing; `yt-dlp` for video downloads; advanced environment variables for CDP endpoint, timeouts, and session pooling.
- Credentials: reuses the logged-in browser session without exporting cookies; site login is done by the user in the browser, so no extra API key is needed.

### Limitations

- Page operations require an explicit `--session <name>`; native Chrome calls need no session.
- Depends on the extension and local daemon; older extensions may fail cleanup actions with a warning.
- Video downloads require `yt-dlp`; downloadable content varies by platform.
- The command contract uses JSON output and changed some CLI syntax; JS adapters keep `cli({...})` and `func(args)`.
- Built-in adapters cover 170+ sites; new sites require the adapter authoring flow.

### Getting started

1. Install OpenCLIApp (macOS/Windows), or run `npm install -g @jackwener/opencli` (Node.js >= 20.18.1).
2. Install the Browser Bridge extension from the Chrome Web Store, or download the release zip and load it unpacked in developer mode.
3. Run `opencli doctor` to verify setup.
4. Try `opencli list` and `opencli hackernews top --limit 5`.
5. For agents, run `npx skills add jackwener/opencli --skill opencli-browser`, then describe tasks in natural language.
6. Optional: manage profiles with `opencli profile list/rename/use`; set `OPENCLI_CLOSE_OWNED_TAB=1` to clean up temporary tabs.

### Sources

Recent activity: [2026-12-08 · commit](https://github.com/jackwener/OpenCLI/commit/5ee6512a74cb67cad88e2e5f41c31dac0e22effa) (docs and llms.txt update). Star snapshot 32854, evaluated at 2026-12-09T04:04:23Z. Documentation review; the upstream project was not installed or run.

- [Official README](https://github.com/jackwener/OpenCLI/blob/main/README.md)
- [npm package](https://www.npmjs.com/package/@jackwener/opencli)
- [Website](https://opencli.info)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/jackwener/OpenCLI/commit/5ee6512a74cb67cad88e2e5f41c31dac0e22effa) (2026-12-08T06:47:38Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-09T04:04:23.542383Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "opencli",
    "name": "OpenCLI",
    "repository": "jackwener/OpenCLI",
    "repo_node_id": "R_kgDORnOeDA",
    "category": "automation",
    "summary": {
      "zh-CN": "结合 Chrome 桥接扩展与智能体技能的浏览器自动化 CLI（opencli），免导出 Cookie 复用登录态，提供 170+ 站点 JSON 命令。",
      "en": "Browser-automation CLI (opencli), Chrome bridge extension, and Agent Skills turning a logged-in Chrome session into deterministic JSON commands across 170+ websites."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-09T04:04:23.542383Z",
        "en": "2026-12-09T04:04:23.542383Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通用浏览器自动化 CLI，让 AI 代理通过已登录的 Chrome 操作网站并生成站点适配器。",
        "en": "A general browser-automation CLI for AI agents to operate websites through logged-in Chrome."
      },
      "source_url": "https://github.com/jackwener/OpenCLI/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/jackwener/OpenCLI/commit/5ee6512a74cb67cad88e2e5f41c31dac0e22effa",
        "occurred_at": "2026-12-08T06:47:38Z",
        "reviewed_at": "2026-12-09T04:04:23.542383Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/jackwener/OpenCLI/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "browser-web-automation",
      "interfaces": [
        "cli",
        "browser-extension",
        "agent-skill",
        "desktop-app"
      ],
      "capabilities": [
        "logged-in-chrome-cli-automation",
        "site-specific-json-adapters",
        "session-isolated-dom-interaction",
        "adapter-authoring-autofix-skills"
      ],
      "inputs": [
        "url-webpage",
        "browser-dom",
        "text"
      ],
      "outputs": [
        "json-yaml",
        "image",
        "markdown"
      ],
      "platforms": [
        "macos",
        "windows",
        "linux",
        "browser"
      ],
      "callable_entrypoint": "opencli doctor",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "jackwener/OpenCLI",
    "repo_node_id": "R_kgDORnOeDA",
    "stargazers_count": 32854,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-09T04:04:23.542383Z",
    "source_url": "https://api.github.com/repos/jackwener/OpenCLI"
  }
}
```

</details>
