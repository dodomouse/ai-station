# Context7

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[upstash/context7](https://github.com/upstash/context7)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 67138 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:30.937817Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:23.594087Z |

## 中文

Context7 通过 MCP 或 ctx7 CLI 按库名、版本和开发问题查找 API 文档，把相关说明和代码示例交给编程智能体。

智能体可先用 `resolve-library-id` 确认目标库，再用 `query-docs` 查找与项目依赖版本相符的接口和示例。

### 主要功能

CLI 的 `ctx7 library <name> <query>` 返回候选库及 ID。已有 ID 时可直接使用 `ctx7 docs <libraryId> <query>`。MCP 查询还可指定编程语言，优先返回该语言的代码。

### 环境要求

ctx7 CLI 要求 Node.js 22.13 或更高版本。`npx ctx7 setup` 通过 OAuth 配置 CLI 技能或 MCP。手动接入可用 `https://mcp.context7.com/mcp`。登录可提高请求限额。

### 使用限制

指定版本缺失时可能返回最接近的版本，使用示例前应核对接口。检索依赖在线服务，仓库未包含私有的 API 后端、解析和抓取引擎。

### 开始使用

要查 Next.js 16 的代理配置，调用 MCP 工具 `query-docs`，传入 `{"libraryId":"/vercel/next.js","query":"How do I set up a Next.js 16 proxy?","version":"16"}`。从返回的文档和代码片段中核对代理写法与适用版本。

### 收录与来源

[2026-12-29 · Commit 65ac339](https://github.com/upstash/context7/commit/65ac339ddf799c02914a36870121e204a86fdd76) · CTX7-4998 调整了 ctx7 setup 解析链接目标的方式，使其与系统行为一致。

[GitHub API](https://api.github.com/repos/upstash/context7) 在 2026-12-30T04:00:23.594087Z 记录了 67138 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。

[README](https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/README.md) · [skills/context7-cli/SKILL.md](https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/skills/context7-cli/SKILL.md) · [skills/context7-mcp/SKILL.md](https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/skills/context7-mcp/SKILL.md) · [package.json](https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/package.json)

## English

Context7 searches API documentation by library, version and development question over MCP or the ctx7 CLI, returning relevant passages and code examples to a coding agent.

An agent can identify the intended library with `resolve-library-id`, then call `query-docs` for API details and examples matching a project dependency.

### Features

The CLI command `ctx7 library <name> <query>` returns candidate libraries and IDs. With a known ID, use `ctx7 docs <libraryId> <query>` directly. MCP queries can prioritize examples in a specified programming language.

### Requirements

The ctx7 CLI requires Node.js 22.13 or later. `npx ctx7 setup` uses OAuth to configure CLI skills or MCP. Manual clients can use `https://mcp.context7.com/mcp`. Signing in increases rate limits.

### Limitations

When an exact version is unavailable, results may come from the closest match. Check API compatibility before using examples. Lookup relies on an online service whose private API backend, parser and crawler are outside the repository.

### Getting started

For Next.js 16 proxy configuration, call the MCP tool `query-docs` with `{"libraryId":"/vercel/next.js","query":"How do I set up a Next.js 16 proxy?","version":"16"}`. Check the proxy syntax and applicable version in the returned passages and snippets.

### Review and sources

[2026-12-29 · Commit 65ac339](https://github.com/upstash/context7/commit/65ac339ddf799c02914a36870121e204a86fdd76) · CTX7-4998 aligned link target resolution in ctx7 setup with system behavior.

The [GitHub API](https://api.github.com/repos/upstash/context7) snapshot at 2026-12-30T04:00:23.594087Z recorded 67138 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/README.md) · [skills/context7-cli/SKILL.md](https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/skills/context7-cli/SKILL.md) · [skills/context7-mcp/SKILL.md](https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/skills/context7-mcp/SKILL.md) · [package.json](https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/package.json)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:30.937817Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "context7",
    "name": "Context7",
    "repository": "upstash/context7",
    "repo_node_id": "R_kgDOOPWeNQ",
    "category": "development",
    "summary": {
      "zh-CN": "Context7 通过 MCP 或 ctx7 CLI 按库名、版本和开发问题查找 API 文档，把相关说明和代码示例交给编程智能体。",
      "en": "Context7 searches API documentation by library, version and development question over MCP or the ctx7 CLI, returning relevant passages and code examples to a coding agent."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:30.937817Z",
        "en": "2026-12-30T04:00:30.937817Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可先用 `resolve-library-id` 确认目标库，再用 `query-docs` 查找与项目依赖版本相符的接口和示例。",
        "en": "An agent can identify the intended library with `resolve-library-id`, then call `query-docs` for API details and examples matching a project dependency."
      },
      "source_url": "https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-29T09:45:43Z",
        "url": "https://github.com/upstash/context7/commit/65ac339ddf799c02914a36870121e204a86fdd76",
        "detail": "CTX7-4998: Resolve link targets the way the system does in ctx7 setup…",
        "reviewed_at": "2026-12-30T04:00:30.937817Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "CTX7-4998 调整了 ctx7 setup 解析链接目标的方式，使其与系统行为一致。",
          "en": "CTX7-4998 aligned link target resolution in ctx7 setup with system behavior."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/README.md"
      },
      {
        "title": "skills/context7-cli/SKILL.md",
        "url": "https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/skills/context7-cli/SKILL.md"
      },
      {
        "title": "skills/context7-mcp/SKILL.md",
        "url": "https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/skills/context7-mcp/SKILL.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/upstash/context7/blob/65ac339ddf799c02914a36870121e204a86fdd76/package.json"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/upstash/context7"
      },
      {
        "title": "X 发现来源 / X discovery 1",
        "url": "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top"
      },
      {
        "title": "X 发现来源 / X discovery 2",
        "url": "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "mcp-servers-bridges",
      "interfaces": [
        "mcp-server",
        "cli",
        "agent-skill",
        "js-ts-sdk"
      ],
      "capabilities": [
        "library-id-resolution",
        "version-specific-documentation-search",
        "code-example-retrieval"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "text",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "https://mcp.context7.com/mcp",
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "upstash/context7",
    "repo_node_id": "R_kgDOOPWeNQ",
    "stargazers_count": 67138,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:23.594087Z",
    "source_url": "https://api.github.com/repos/upstash/context7"
  }
}
```

</details>
