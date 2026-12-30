# Claude Code Router

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[musistudio/claude-code-router](https://github.com/musistudio/claude-code-router)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 38758 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:21.618146Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:15.189531Z |

## 中文

Claude Code Router（CCR）为 Claude Code、Codex 等提供本地模型网关，可按规则转发 API 请求、切换备用模型并记录响应延迟与用量。

智能体向同一地址发送提示词并接收模型答复。开发者可从日志核对每次请求实际使用的服务商、模型和账号。

### 主要功能

支持 Anthropic Messages、OpenAI Chat 和 Responses 等协议。可按请求头或正文匹配规则，设置重试次数、凭据池和备用模型顺序。

### 环境要求

npm 版需要 Node.js 22 或更高版本和浏览器。按服务商要求准备可访问的模型端点和凭据。桌面版支持 macOS、Windows 和 Linux。

### 使用限制

本地网关会将请求交给选定的服务商。使用远程模型前需确认代码能否外发。Docker 默认将管理界面和网关路由合并在 3458 端口，区别于下方 CLI 配置。

### 开始使用

运行 `npm install -g @musistudio/claude-code-router@latest`，再运行 `ccr ui`。打开 `http://127.0.0.1:3458`，在 Providers 添加模型，在 Server 启动网关（默认 `http://127.0.0.1:3456`），为 Codex 应用配置。请 Codex 解释一段示例代码，在 Logs 核对路由和耗时。

### 收录与来源

[2026-11-21 · Commit 6b6ca0c](https://github.com/musistudio/claude-code-router/commit/6b6ca0cbc47398fb95d55cf01cc5734d45da1130) · 合并来自 `codex/docs-v3.1.6` 的 PR #1987。

GitHub API 在 2026-12-30T04:00:15.189531Z 记录了 38758 Star，达到 1,000 Star 门槛。X 链接仅记录发现渠道。本次为文档复核，未安装或运行上游项目。

[README.md](https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/README.md) · [package.json](https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/package.json) · [packages/cli/src/cli.ts](https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/packages/cli/src/cli.ts) · [GitHub API](https://api.github.com/repos/musistudio/claude-code-router) · [X 发现源 / Discovery 1](https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top) · [X 发现源 / Discovery 2](https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top)

## English

Claude Code Router (CCR) provides a local model gateway for Claude Code and Codex. It routes API requests, switches to fallback models and logs latency and token usage.

An agent sends prompts to one endpoint and receives model responses. Developers can check the provider, model and account used for each request in the logs.

### Features

CCR supports Anthropic Messages, OpenAI Chat and Responses. Rules can match headers or request bodies and apply retries, credential pools and ordered fallbacks.

### Requirements

The npm CLI needs Node.js 22 or later and a browser. Supply a reachable model endpoint and the credentials it requires. Desktop builds cover macOS, Windows and Linux.

### Limitations

Requests reach the selected provider. Check whether code may leave the machine before using a remote model. Docker serves both management and gateway routes on port 3458 by default. The CLI uses separate ports.

### Getting started

Run `npm install -g @musistudio/claude-code-router@latest` followed by `ccr ui`. Visit `http://127.0.0.1:3458`, add a model in Providers, start the gateway in Server (default `http://127.0.0.1:3456`) and apply a Codex profile. Ask Codex to explain a code sample and check the route and latency in Logs.

### Review and sources

[2026-11-21 · Commit 6b6ca0c](https://github.com/musistudio/claude-code-router/commit/6b6ca0cbc47398fb95d55cf01cc5734d45da1130) · Merged PR #1987 from `codex/docs-v3.1.6`.

The GitHub API snapshot at 2026-12-30T04:00:15.189531Z recorded 38758 stars, meeting the 1,000-star threshold. X links record discovery only. This is a documentation review; the upstream software was not installed or run.

[README.md](https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/README.md) · [package.json](https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/package.json) · [packages/cli/src/cli.ts](https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/packages/cli/src/cli.ts) · [GitHub API](https://api.github.com/repos/musistudio/claude-code-router) · [X 发现源 / Discovery 1](https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top) · [X 发现源 / Discovery 2](https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:21.618146Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "claude-code-router",
    "name": "Claude Code Router",
    "repository": "musistudio/claude-code-router",
    "repo_node_id": "R_kgDON-_mZQ",
    "category": "development",
    "summary": {
      "zh-CN": "Claude Code Router（CCR）为 Claude Code、Codex 等提供本地模型网关，可按规则转发 API 请求、切换备用模型并记录响应延迟与用量。",
      "en": "Claude Code Router (CCR) provides a local model gateway for Claude Code and Codex. It routes API requests, switches to fallback models and logs latency and token usage."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:21.618146Z",
        "en": "2026-12-30T04:00:21.618146Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体向同一地址发送提示词并接收模型答复。开发者可从日志核对每次请求实际使用的服务商、模型和账号。",
        "en": "An agent sends prompts to one endpoint and receives model responses. Developers can check the provider, model and account used for each request in the logs."
      },
      "source_url": "https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/musistudio/claude-code-router/commit/6b6ca0cbc47398fb95d55cf01cc5734d45da1130",
        "occurred_at": "2026-11-21T10:16:35Z",
        "reviewed_at": "2026-12-30T04:00:21.618146Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并来自 `codex/docs-v3.1.6` 的 PR #1987。",
          "en": "Merged PR #1987 from `codex/docs-v3.1.6`."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/package.json"
      },
      {
        "title": "packages/cli/src/cli.ts",
        "url": "https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/packages/cli/src/cli.ts"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/musistudio/claude-code-router"
      },
      {
        "title": "X 发现源 / Discovery 1",
        "url": "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top"
      },
      {
        "title": "X 发现源 / Discovery 2",
        "url": "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli",
        "desktop-app",
        "web-ui",
        "http-api",
        "docker-service"
      ],
      "capabilities": [
        "local-model-gateway",
        "agent-profile-routing",
        "ordered-model-fallback",
        "credential-pooling",
        "request-usage-logging"
      ],
      "inputs": [
        "natural-language-prompt",
        "json-yaml"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "macos",
        "windows",
        "linux",
        "docker"
      ],
      "callable_entrypoint": "ccr ui",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "musistudio/claude-code-router",
    "repo_node_id": "R_kgDON-_mZQ",
    "stargazers_count": 38758,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:15.189531Z",
    "source_url": "https://api.github.com/repos/musistudio/claude-code-router"
  }
}
```

</details>
