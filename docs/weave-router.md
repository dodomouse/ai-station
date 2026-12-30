# Weave Router

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[weave-os/router](https://github.com/weave-os/router)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6339 |
| 评估时间 / Evaluated at | 2026-12-13T04:00:23.758969Z |

## 中文

Weave Router 是一个按每个 API 请求选择模型的代理，兼容 Anthropic、OpenAI 与 Gemini API。它用 HMM 分类器策略从启用的模型中挑选目标，支持流式输出、工具调用与视觉输入，既可用托管服务，也可自带提供方密钥自行部署。

它帮助智能体系统把提示路由到合适的模型，仅替换接口地址即可在编码工具或自有应用中使用。

### 主要功能

- 将请求转发到所选模型，兼容 Anthropic Messages、OpenAI Chat Completions、OpenAI Responses 与 Gemini 接口；`POST /v1/route` 只返回路由决策，不调用模型。
- 用 HMM 分类器策略在启用模型间选择，支持流式、工具调用与视觉请求。
- 可通过 `npx @weave-os/router` 配置 Claude Code、Codex、Copilot、OpenCode、Pi 等工具；也支持 FreeHand 自带工具链的 OpenAI Responses 提供方。
- 自托管时由 router、分类器与 Postgres 组成；多副本部署可用 Pub/Sub 做缓存失效，并支持 OpenTelemetry 追踪。

### 环境要求

- 托管方式：Node 18 或更高版本，通过 `npx @weave-os/router` 安装；需要 Weave 控制台或安装页面生成的路由密钥（`rk_…`）。
- 自托管方式：Docker、Go 1.26 或更高版本、一个提供方 API 密钥以及本地仓库；在 `.env.local` 写入 `OPENROUTER_API_KEY` 与 `ROUTER_ADMIN_PASSWORD` 后执行 `make full-setup`，路由器监听 `localhost:8080`，面板在 `/ui/`。
- 管理员密码可选：不填时推理仍可用，但面板管理被禁用；提供方密钥与路由密钥分开保存。
- 可选：`make up-hmm` 切换到冻结的自托管 HMM 边车（默认仍需兼容的嵌入服务，文档以 Google 嵌入 API 为例）；多副本部署需要 Pub/Sub。

### 使用限制

- `make full-setup` 使用 stub 分类器与固定凭据，仅用于本机试用，README 明确不要用于生产部署。
- 自托管 HMM 是冻结的简化版本，不含托管服务的训练、在线学习与注册表；README 建议用托管路由获得最佳效果。
- Cursor 从自身服务器调用基础地址，无法访问本机 `localhost` 路由器，需用托管或公网可达的自托管地址；其 Tab 补全与 Apply 仍走 Cursor 自有模型，BYOK 需要付费席位。
- 成本节省幅度（40–70%）与 <50ms 路由来自项目描述，未在本目录中实机复测。

### 开始使用

1. 托管：运行 `npx @weave-os/router` 并按提示操作，从 Weave 控制台获取路由密钥；需要时加 `--claude`、`--codex`、`--copilot`、`--opencode` 或 `--pi` 直接配置对应工具。
2. 自托管：克隆仓库，在 `.env.local` 写入 `OPENROUTER_API_KEY` 与 `ROUTER_ADMIN_PASSWORD`，执行 `make full-setup`，然后打开 `http://localhost:8080` 与 `/ui/`；设置时打印的 `rk_…` 路由密钥用于客户端认证。
3. 需要真实分类器时执行 `make up-hmm` 换入冻结的 HMM 边车；生产部署另按自托管指南配置。

### 收录与来源

AI 任务用途依据官方 README 核对。Star 快照为 2026-12-13T04:00:23.758969Z 的 6339，满足总量 ≥1,000 条件。近期活动：[2026-12-13 · commit](https://github.com/weave-os/router/commit/193ce0592d40f043ac84ef1fafd85e1874a80a84)（修复订阅额度耗尽时的费用错误提示）。

本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/weave-os/router/blob/main/README.md)
- [install/README.md](https://github.com/weave-os/router/blob/main/install/README.md)
- [self-hosted production guide](https://github.com/weave-os/router/blob/main/docs/SELF_HOSTED.md)

## English

Weave Router is a proxy that selects a model for each API request. It works with Anthropic, OpenAI, and Gemini APIs, uses an HMM classifier policy to choose among enabled models, and supports streaming, tool calls, and vision. You can use the hosted router or self-host it with your own provider keys.

It helps agentic systems route each prompt to a suitable model, requiring only an endpoint change to work with coding tools or your own application.

### Features

- Forwards requests to the chosen model across Anthropic Messages, OpenAI Chat Completions, OpenAI Responses, and Gemini endpoints; `POST /v1/route` returns a routing decision without calling a model.
- Uses an HMM classifier policy to choose among enabled models and supports streaming, tool calls, and vision requests.
- Configures Claude Code, Codex, Copilot, OpenCode, and Pi via `npx @weave-os/router`; also supports the OpenAI Responses provider for FreeHand bring-your-own-harness setups.
- Self-hosted stack comprises the router, a classifier, and Postgres; multi-replica deployments can use Pub/Sub for cache invalidation, and OpenTelemetry tracing is supported.

### Requirements

- Hosted: Node 18 or later via `npx @weave-os/router`; a router key (`rk_…`) from the Weave dashboard or setup page is needed.
- Self-hosted: Docker, Go 1.26 or later, a provider API key, and a local checkout; set `OPENROUTER_API_KEY` and `ROUTER_ADMIN_PASSWORD` in `.env.local` and run `make full-setup`. The router listens at `localhost:8080` with the dashboard at `/ui/`.
- The admin password is optional: inference still works without it, but dashboard administration is disabled. Provider keys and router keys are stored separately.
- Optional: `make up-hmm` switches to a frozen self-hosted HMM sidecar (still needing a compatible embedding service, with Google's embedding API as the documented example); multi-replica deployments need Pub/Sub.

### Limitations

- `make full-setup` uses a stub classifier and fixed credentials for local trials only; the README states it must not be used for production.
- The self-hosted HMM is a frozen, barebones version without the managed service's training, online learning, or registry; the README recommends the managed router for the best experience.
- Cursor calls the base URL from its own servers and cannot reach a local `localhost` router, so use the hosted or a publicly reachable self-hosted URL; its tab completion and Apply stay on Cursor's own models, and BYOK needs a paid Cursor seat.
- The cost-saving (40–70%) and <50ms routing figures come from the project description and were not re-tested here.

### Getting started

1. Hosted: run `npx @weave-os/router` and follow the prompts, getting a router key from the Weave dashboard; optionally add `--claude`, `--codex`, `--copilot`, `--opencode`, or `--pi` to configure a tool directly.
2. Self-hosted: clone the repository, set `OPENROUTER_API_KEY` and `ROUTER_ADMIN_PASSWORD` in `.env.local`, run `make full-setup`, then open `http://localhost:8080` and `/ui/`; the `rk_…` key printed during setup authenticates clients.
3. To use a real classifier instead of the stub, run `make up-hmm` to swap in the frozen HMM sidecar; follow the self-hosting guide for production.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-13T04:00:23.758969Z is 6339, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-13 · commit](https://github.com/weave-os/router/commit/193ce0592d40f043ac84ef1fafd85e1874a80a84) (fix for explaining exhausted subscription allowance in funding errors).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/weave-os/router/blob/main/README.md)
- [install/README.md](https://github.com/weave-os/router/blob/main/install/README.md)
- [self-hosted production guide](https://github.com/weave-os/router/blob/main/docs/SELF_HOSTED.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/weave-os/router/commit/193ce0592d40f043ac84ef1fafd85e1874a80a84) (2026-12-13T02:54:04Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-13T04:00:23.758969Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "weave-router",
    "name": "Weave Router",
    "repository": "weave-os/router",
    "repo_node_id": "R_kgDOSOJLZQ",
    "category": "ai",
    "summary": {
      "zh-CN": "兼容 Anthropic、OpenAI 与 Gemini 接口的模型路由代理与 CLI，通过 HMM 分类器按请求动态选模以降低智能体调用成本。",
      "en": "OpenAI-, Anthropic-, and Gemini-compatible LLM router proxy and CLI (npx @weave-os/router) using HMM classification to pick cost-optimal models per agent request."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-13T04:00:23.758969Z",
        "en": "2026-12-13T04:00:23.758969Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向智能体系统的模型路由代理，按请求在 Anthropic、OpenAI、Gemini 模型间选择以降低成本。",
        "en": "Model router for agentic systems that selects among Anthropic, OpenAI, and Gemini models per request to reduce cost."
      },
      "source_url": "https://github.com/weave-os/router/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/weave-os/router/commit/193ce0592d40f043ac84ef1fafd85e1874a80a84",
        "occurred_at": "2026-12-13T02:54:04Z",
        "reviewed_at": "2026-12-13T04:00:23.758969Z",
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
        "url": "https://github.com/weave-os/router/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "http-api",
        "cli",
        "docker-service",
        "web-ui"
      ],
      "capabilities": [
        "per-request-llm-cost-routing",
        "openai-anthropic-gemini-proxy",
        "hmm-prompt-complexity-classification",
        "coding-agent-router-configuration"
      ],
      "inputs": [
        "natural-language-prompt",
        "image",
        "json-yaml"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "docker"
      ],
      "callable_entrypoint": "npx @weave-os/router",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "weave-os/router",
    "repo_node_id": "R_kgDOSOJLZQ",
    "stargazers_count": 6339,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-13T04:00:23.758969Z",
    "source_url": "https://api.github.com/repos/weave-os/router"
  }
}
```

</details>
