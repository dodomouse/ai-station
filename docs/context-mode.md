# Context Mode

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[mksglu/context-mode](https://github.com/mksglu/context-mode)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 35935 |
| 评估时间 / Evaluated at | 2026-12-11T04:00:18.437591Z |

## 中文

Context Mode 是面向编码智能体的本地插件，把工具输出留在本地 SQLite 索引中，只把智能体真正请求的部分送入上下文窗口，从而减少上下文占用。插件免费、在本地运行，使用数据留在用户机器上。它帮助编码智能体在读取文件、运行命令、抓取网页等场景中保留完整输出以供检索，而不是把全部原始字节塞进上下文。README 记录的基准中，对 10 KB 以上原始输出的 36 行样本，回复体积中位数减少 99.4%。

### 主要功能

- 在本地沙箱中运行工具调用，完整输出保存到 `~/.context-mode` 下每个项目一个的 `context.db` SQLite 索引，仅返回智能体需要的片段。
- 提供 Code Mode：智能体编写简短脚本在沙箱中处理数据，只有脚本打印的结果进入上下文。
- 通过 hook、MCP 工具和 Skills 接入 11 种编码智能体，包括 Claude Code、Codex、Gemini CLI、Qwen Code、Pi、OMP、OpenCode、Copilot CLI、Kiro、VS Code 和 ZCode。
- 安装后离线工作：沙箱运行、文件索引和检索都使用本地 SQLite 与本机运行时。
- 零遥测：插件把所有使用数据留在本机。

### 环境要求

- 必需：Node.js 24.15.0 或更高版本（来自 package.json 的 engines 字段）。
- 可选：Windows 上需要 Git for Windows，shell 工具在 Git Bash 中运行，`doctor` 会检查它。
- 插件本身本地运行，不需要模型 API 密钥；按所选智能体已有的配置使用。
- Context Mode Gateway 是单独的托管服务，自带账号与订阅，属于可选层级，不是基础安装的一部分。

### 使用限制

- 采用 source-available 的 ELv2 许可，不是常规开源许可。
- 索引按项目存放在 `~/.context-mode`，每个项目一个 `context.db`；沙箱与检索依赖本机运行时。
- Gateway 能力（长会话检索、跨会话共享记忆）属于单独托管服务，需单独账号，基础插件不提供。
- 基准数据为 README 自述，本次文档复核未实机重跑。

### 开始使用

1. 按所选智能体在 README 的 Install 小节复制对应命令；通用方式为 `npm i -g context-mode` 后执行 `context-mode setup`。必需依赖仅为 Node 24.15.0 以上。
2. 重启智能体，在其中运行 `/ctx-doctor` 检查各项目状态。
3. 用 README 的 Try it 提示词验证，例如抓取页面后用 `ctx_execute`、`ctx_index`、`ctx_search` 检索。

### 收录与来源

AI 任务用途已依据官方 README 核对：该插件直接服务于编码智能体，帮助其管理上下文窗口。Star 为 2026-12-11T04:00:18Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-12-11 · commit](https://github.com/mksglu/context-mode/commit/46924fac6703d6169e9268184703e59f4b52550b)。更新 README 统计、Star 图表与 npm 下载表格。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为准入条件。

- [Official README](https://github.com/mksglu/context-mode/blob/main/README.md)
- [npm package](https://www.npmjs.com/package/context-mode)
- [Context Mode docs](https://contextmode.ai/docs)

## English

Context Mode is a local plugin for coding agents that keeps tool output in a local SQLite index and feeds back only the part the agent asks for, reducing context-window usage. The plugin is free, runs locally, and keeps usage data on the user's machine. It helps coding agents retain complete output for retrieval when reading files, running commands, or fetching pages, instead of pushing all raw bytes into the context. In the README benchmark, on 36 rows with at least 10 KB of raw output, the median reply was 99.4% smaller.

### Features

- Runs tool calls in a local sandbox; full output is saved to a SQLite index at `~/.context-mode`, one `context.db` per project, and only the requested slices are returned.
- Provides Code Mode: the agent writes a short script that processes data in the sandbox, and only the script's printed output reaches the context.
- Hooks into 11 coding agents via hooks, MCP tools, and Skills: Claude Code, Codex, Gemini CLI, Qwen Code, Pi, OMP, OpenCode, Copilot CLI, Kiro, VS Code, and ZCode.
- Works offline after install; sandbox runs, indexing, and search use local SQLite and local runtimes.
- Zero telemetry; all usage data stays on the machine.

### Requirements

- Required: Node.js 24.15.0 or later, from the engines field in package.json.
- Optional on Windows: Git for Windows; shell tools run in Git Bash and `doctor` checks for it.
- The plugin itself runs locally and needs no model API key; use the chosen agent's existing configuration.
- Context Mode Gateway is a separate hosted service with its own account and subscription. It is an optional layer, not part of the basic install.

### Limitations

- Source-available under the ELv2 license, not a conventional open-source license.
- Indexes live in `~/.context-mode`, one `context.db` per project; sandbox and search depend on local runtimes.
- Gateway capabilities such as long-session recall and cross-session shared memory belong to the separate hosted service and require their own account.
- Benchmark figures are self-reported in the README and were not re-run in this documentation review.

### Getting started

1. Copy the agent-specific command from the README Install section. The generic route is `npm i -g context-mode` followed by `context-mode setup`. Only Node 24.15.0 or later is required.
2. Restart the agent and run `/ctx-doctor` in it.
3. Use a Try it prompt from the README to verify, for example fetching a page and querying it with `ctx_execute`, `ctx_index`, and `ctx_search`.

### Review and sources

The documented AI task use was reviewed: the plugin directly serves coding agents by managing their context windows. The Star snapshot at 2026-12-11T04:00:18Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-11 · commit](https://github.com/mksglu/context-mode/commit/46924fac6703d6169e9268184703e59f4b52550b), updating README stats, the star chart, and the npm downloads grid.

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/mksglu/context-mode/blob/main/README.md)
- [npm package](https://www.npmjs.com/package/context-mode)
- [Context Mode docs](https://contextmode.ai/docs)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/mksglu/context-mode/commit/46924fac6703d6169e9268184703e59f4b52550b) (2026-12-11T03:32:42Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-11T04:00:18.437591Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "context-mode",
    "name": "Context Mode",
    "repository": "mksglu/context-mode",
    "repo_node_id": "R_kgDORWiFDA",
    "category": "development",
    "summary": {
      "zh-CN": "面向编码智能体的本地插件，把工具输出留在本地 SQLite 索引中，只回传智能体需要的部分，从而减少上下文窗口占用。",
      "en": "A local plugin for coding agents that keeps tool output in a local SQLite index and feeds back only what the agent asks for, reducing context-window usage."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-11T04:00:18.437591Z",
        "en": "2026-12-11T04:00:18.437591Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向编码智能体的本地插件，把工具输出留在本地 SQLite 索引中，只回传智能体需要的部分，从而减少上下文窗口占用。",
        "en": "A local plugin for coding agents that keeps tool output in a local SQLite index and feeds back only what the agent asks for, reducing context-window usage."
      },
      "source_url": "https://github.com/mksglu/context-mode/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/mksglu/context-mode/commit/46924fac6703d6169e9268184703e59f4b52550b",
        "occurred_at": "2026-12-11T03:32:42Z",
        "reviewed_at": "2026-12-11T04:00:18.437591Z",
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
        "url": "https://github.com/mksglu/context-mode/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-memory-context",
      "interfaces": [
        "cli",
        "mcp-server",
        "agent-skill",
        "ide-plugin"
      ],
      "capabilities": [
        "tool-output-local-sqlite-indexing",
        "context-window-payload-compression",
        "sandboxed-code-mode-data-filtering",
        "multi-agent-hook-and-mcp-integration"
      ],
      "inputs": [
        "text",
        "source-code",
        "url-webpage",
        "json-yaml"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows",
        "cross-platform"
      ],
      "callable_entrypoint": "context-mode setup",
      "constraints": [
        "source-available-components",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "mksglu/context-mode",
    "repo_node_id": "R_kgDORWiFDA",
    "stargazers_count": 35935,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-11T04:00:18.437591Z",
    "source_url": "https://api.github.com/repos/mksglu/context-mode"
  }
}
```

</details>
