# Composio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ComposioHQ/composio](https://github.com/ComposioHQ/composio)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 31823 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:52.215316Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:43.957959Z |

## 中文

Composio 通过 Python、TypeScript SDK、CLI 和托管 MCP 接口连接智能体与外部应用，按用户建立会话，查找工具并执行已授权的操作。

例如，邮件助手接收“总结我今天的邮件”，在当前用户授权的邮箱中检索邮件，最后由智能体返回文字摘要。

### 主要功能

默认会话在运行时发现工具、处理授权并执行调用。可保存 `session.session_id`，后续通过 `composio.use()` 复用。MCP 客户端可连接已启用 MCP 的会话地址 `session.mcp.url`。

### 环境要求

Python 示例需运行 `pip install composio composio-openai-agents openai-agents`，配置 `COMPOSIO_API_KEY`、模型服务和邮箱授权。

### 使用限制

会话依赖在线服务和已连接账号。请将示例用户 ID 换成实际用户标识，并限制可用工具和邮箱，避免跨用户复用会话。

### 开始使用

按 README 导入 `from composio import Composio` 和 OpenAI Agents 适配器。用 `composio = Composio(provider=OpenAIAgentsProvider())` 初始化，再用 `session = composio.create(user_id="user_123")` 建立会话。将 `session.tools()` 交给 Agent，用 `Runner.run_sync` 提交邮件摘要请求，从 `result.final_output` 读取摘要。

### 收录与来源

[2026-12-29 · Commit 0eb52f8](https://github.com/ComposioHQ/composio/commit/0eb52f8e725f3029f4623ef67a5ec2937f8cd037) · CLI 构建加入 `--trim` 参数并调整脚本运行方式。

GitHub API 在 2026-12-30T04:00:43.957959Z 记录了 31823 Star，达到 1,000 Star 门槛。X 链接仅记录发现渠道。本次为文档复核，未安装或运行上游项目。

[README.md](https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/README.md) · [pyproject.toml](https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/pyproject.toml) · [python/composio/__init__.py](https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/python/composio/__init__.py) · [GitHub API](https://api.github.com/repos/ComposioHQ/composio) · [X 发现源 / Discovery 1](https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top)

## English

Composio connects agents to external apps through Python and TypeScript SDKs, a CLI and hosted MCP. Agents discover tools and perform authorized actions in user-specific sessions.

For example, an assistant can take a request to summarize today’s emails, retrieve messages from the current user’s authorized mailbox and return a text digest.

### Features

By default, sessions discover, authenticate and execute tools at runtime. Save `session.session_id` and reuse it with `composio.use()` across turns. MCP clients can connect to `session.mcp.url` for an MCP-enabled session.

### Requirements

For Python, run `pip install composio composio-openai-agents openai-agents`. Configure `COMPOSIO_API_KEY`, model access and mailbox authorization.

### Limitations

Sessions depend on online services and connected accounts. Replace the sample user ID, restrict available tools and mailboxes, and keep each session tied to one user.

### Getting started

Follow the README to import `from composio import Composio` and the OpenAI Agents adapter. Initialize `composio = Composio(provider=OpenAIAgentsProvider())` and create `session = composio.create(user_id="user_123")`. Pass `session.tools()` to the Agent, submit the email request with `Runner.run_sync` and read the digest from `result.final_output`.

### Review and sources

[2026-12-29 · Commit 0eb52f8](https://github.com/ComposioHQ/composio/commit/0eb52f8e725f3029f4623ef67a5ec2937f8cd037) · The CLI build added `--trim` and changed how scripts run.

The GitHub API snapshot at 2026-12-30T04:00:43.957959Z recorded 31823 stars, meeting the 1,000-star threshold. X links record discovery only. This is a documentation review; the upstream software was not installed or run.

[README.md](https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/README.md) · [pyproject.toml](https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/pyproject.toml) · [python/composio/__init__.py](https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/python/composio/__init__.py) · [GitHub API](https://api.github.com/repos/ComposioHQ/composio) · [X 发现源 / Discovery 1](https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:52.215316Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "composio",
    "name": "Composio",
    "repository": "ComposioHQ/composio",
    "repo_node_id": "R_kgDOLW_YDA",
    "category": "automation",
    "summary": {
      "zh-CN": "Composio 通过 Python、TypeScript SDK、CLI 和托管 MCP 接口连接智能体与外部应用，按用户建立会话，查找工具并执行已授权的操作。",
      "en": "Composio connects agents to external apps through Python and TypeScript SDKs, a CLI and hosted MCP. Agents discover tools and perform authorized actions in user-specific sessions."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:52.215316Z",
        "en": "2026-12-30T04:00:52.215316Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "例如，邮件助手接收“总结我今天的邮件”，在当前用户授权的邮箱中检索邮件，最后由智能体返回文字摘要。",
        "en": "For example, an assistant can take a request to summarize today’s emails, retrieve messages from the current user’s authorized mailbox and return a text digest."
      },
      "source_url": "https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ComposioHQ/composio/commit/0eb52f8e725f3029f4623ef67a5ec2937f8cd037",
        "occurred_at": "2026-12-29T23:07:25Z",
        "reviewed_at": "2026-12-30T04:00:52.215316Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "CLI 构建加入 `--trim` 参数并调整脚本运行方式。",
          "en": "The CLI build added `--trim` and changed how scripts run."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/README.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/pyproject.toml"
      },
      {
        "title": "python/composio/__init__.py",
        "url": "https://github.com/ComposioHQ/composio/blob/0eb52f8e725f3029f4623ef67a5ec2937f8cd037/python/composio/__init__.py"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/ComposioHQ/composio"
      },
      {
        "title": "X 发现源 / Discovery 1",
        "url": "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk",
        "js-ts-sdk",
        "cli",
        "mcp-server"
      ],
      "capabilities": [
        "user-scoped-tool-sessions",
        "runtime-tool-discovery",
        "managed-app-authentication",
        "hosted-mcp-access",
        "cross-app-tool-execution"
      ],
      "inputs": [
        "natural-language-prompt",
        "text",
        "json-yaml"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "from composio import Composio",
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "ComposioHQ/composio",
    "repo_node_id": "R_kgDOLW_YDA",
    "stargazers_count": 31823,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:43.957959Z",
    "source_url": "https://api.github.com/repos/ComposioHQ/composio"
  }
}
```

</details>
