# Decepticon

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 9285 |
| 评估时间 / Evaluated at | 2026-12-09T04:04:19.377116Z |

## 中文

Decepticon 是一个面向授权红队测试的自主代理，按作战计划执行侦察、利用、权限提升、横向移动等攻击链，并把终端、浏览器、Ghidra、BloodHound 等能力集中到可自托管的 Web 工作区。项目正在移植到 Rust 并开发桌面应用。

它帮助 AI 完成任务的方式是提供可编排的安全测试代理与运行时：可通过 MCP 注册到 Claude Code / Codex 并配合操作指南技能使用，也可通过 pip SDK 作为客户端接入现有编排。

### 主要功能

- 自主代理按 OPPLAN 推进目标，每个目标使用独立上下文窗口；提供 Red/Blue 模式与可选 Plan 模式。
- 在持久 tmux 会话中运行交互式工具，自动检测提示符并继续后续命令。
- 管理面与沙箱面双网络设计；核心服务常驻，BloodHound CE、Sliver C2、REA/Ghidra 等专家负载按需启动。
- 作为 MCP server 注册到编码代理，并提供 `decepticon skill install` 操作指南。
- 通过 pip 安装客户端 SDK，`decepticon[neo4j]` 增加知识图谱攻击链工具。
- 提供 web 工作区 Docker 镜像与多档模型配置（按凭据构建主备回退链）。

### 环境要求

- 必需：Docker 与 Docker Compose v2；至少配置一个模型提供方凭据，或使用本地 Ollama；支持 macOS（Apple Silicon/Intel）、Linux（amd64/arm64）、Windows（amd64/arm64，PowerShell 原生或 WSL2）。
- 可选：专家负载（BloodHound CE、Sliver C2、REA/Ghidra）按需启动；`decepticon[neo4j]` 额外依赖；自托管 Web 工作区镜像；MCP 接入编码代理。
- 凭据：在 `decepticon onboard` 中按所选模型提供方配置 API 密钥或订阅 OAuth；本地 Ollama 不需要 API 密钥。SDK 运行仍需 LLM 代理与沙箱服务地址。

### 使用限制

- 仅限获得系统所有者明确书面授权的系统与网络使用；未授权访问违法，使用者自行承担责任。
- 当前版本为 OSS 发布；Rust 移植与桌面应用仍在进行，部分规划能力尚未完成。
- 通过 SDK 运行代理仍依赖运行的 LLM 代理与沙箱服务，需按其文档配置地址。
- README 中描述的新快捷操作包含 main 分支未发布改动；源码合并不会自动更新已安装镜像。

### 开始使用

1. 安装 Docker 与 Docker Compose v2。
2. 在 macOS/Linux/WSL2 执行 `curl -fsSL https://decepticon.red/install | bash`，或用 Windows PowerShell 的 `irm https://decepticon.red/install.ps1 | iex`。
3. 运行 `decepticon onboard` 配置提供方、API 密钥与模型档位。
4. 运行 `decepticon` 启动核心服务并进入终端 CLI。
5. 可选：用 `claude mcp add` / `codex mcp add` 注册 MCP 并执行 `decepticon skill install`；或用 `pip install decepticon` 安装 SDK。

### 来源

近三个月活动：[2026-12-08 · commit](https://github.com/BitterSecurity/Decepticon/commit/a3fa57b60a23b47c17afd15adfd63a49b78bb032)（自托管 Web 工作区预览文档）。Star 快照 9285，评估时间 2026-12-09T04:04:19Z。本次为文档复核，未安装或运行上游项目。

- [Official README](https://github.com/BitterSecurity/Decepticon/blob/main/README.md)
- [Documentation](https://docs.decepticon.red)

## English

Decepticon is an autonomous red-team agent that pursues an operator-approved engagement through reconnaissance, exploitation, privilege escalation, and lateral movement, with a self-hostable web workspace that brings together a terminal, browser, Ghidra, and BloodHound. The project is being ported to Rust with a desktop app in progress.

It supports AI tasks by providing orchestrable security-testing agents and runtime services: it can be registered as an MCP server in Claude Code or Codex with an operator guide skill, or consumed as a client SDK for custom orchestration.

### Features

- Specialist agents pursue objectives from an OPPLAN with a fresh context window per objective; Red/Blue modes and optional Plan mode.
- Interactive tools run inside persistent tmux sessions with automatic prompt detection.
- Two-network design separating the management plane from the sandbox plane; specialist workloads start on demand.
- MCP server registration for coding agents plus a `decepticon skill install` operator guide.
- pip client SDK, with `decepticon[neo4j]` adding knowledge-graph attack-chain tools.
- Self-hosted web workspace Docker image and tiered model profiles built from declared credentials.

### Requirements

- Required: Docker and Docker Compose v2; at least one model-provider credential or a local Ollama model. Supported on macOS (Apple Silicon/Intel), Linux (amd64/arm64), and Windows (amd64/arm64, native PowerShell or WSL2).
- Optional: specialist workloads (BloodHound CE, Sliver C2, REA/Ghidra) start on demand; the `decepticon[neo4j]` extra; the self-hosted web workspace image; MCP integration with coding agents.
- Credentials: configured per chosen provider in `decepticon onboard`; local Ollama needs no API key. SDK use still requires reachable LLM proxy and sandbox service URLs.

### Limitations

- Use only on systems and networks with explicit written authorization from the owner; unauthorized access is illegal and the user is solely responsible.
- This is the current OSS release; the Rust port and desktop app are in progress and some planned capabilities are not complete.
- SDK agents still need running LLM proxy and sandbox services, configured per the project docs.
- Shortcuts described in the README reflect current main, including unreleased changes; a source merge does not update installed images.

### Getting started

1. Install Docker and Docker Compose v2.
2. On macOS/Linux/WSL2 run `curl -fsSL https://decepticon.red/install | bash`, or use Windows PowerShell `irm https://decepticon.red/install.ps1 | iex`.
3. Run `decepticon onboard` to configure provider, API key, and model profile.
4. Run `decepticon` to start the core stack and enter the terminal CLI.
5. Optional: register MCP with `claude mcp add` / `codex mcp add` and run `decepticon skill install`; or install the SDK with `pip install decepticon`.

### Sources

Recent activity: [2026-12-08 · commit](https://github.com/BitterSecurity/Decepticon/commit/a3fa57b60a23b47c17afd15adfd63a49b78bb032) (self-hosted workspace preview docs). Star snapshot 9285, evaluated at 2026-12-09T04:04:19Z. Documentation review; the upstream project was not installed or run.

- [Official README](https://github.com/BitterSecurity/Decepticon/blob/main/README.md)
- [Documentation](https://docs.decepticon.red)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/BitterSecurity/Decepticon/commit/a3fa57b60a23b47c17afd15adfd63a49b78bb032) (2026-12-08T18:36:14Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-09T04:04:19.377116Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "decepticon",
    "name": "Decepticon",
    "repository": "BitterSecurity/Decepticon",
    "repo_node_id": "R_kgDOO3L3cg",
    "category": "ai",
    "summary": {
      "zh-CN": "基于 Docker 双网沙箱的授权红队自主测试代理，提供 CLI（decepticon）、MCP 服务、技能、Web 工作区与 Python SDK 执行安全测试链。",
      "en": "Docker-backed autonomous red-team CLI (`decepticon`), MCP server, skill, web workspace, and Python SDK executing OPPLAN security test chains in isolated tmux sandboxes."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-09T04:04:19.377116Z",
        "en": "2026-12-09T04:04:19.377116Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向授权红队测试的自主代理，可通过 MCP 接入编码代理，也可作为 SDK 使用。",
        "en": "An autonomous red-team agent for authorized testing, usable via MCP or as a Python SDK."
      },
      "source_url": "https://github.com/BitterSecurity/Decepticon/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/BitterSecurity/Decepticon/commit/a3fa57b60a23b47c17afd15adfd63a49b78bb032",
        "occurred_at": "2026-12-08T18:36:14Z",
        "reviewed_at": "2026-12-09T04:04:19.377116Z",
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
        "url": "https://github.com/BitterSecurity/Decepticon/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli",
        "mcp-server",
        "agent-skill",
        "python-sdk",
        "web-ui",
        "docker-service"
      ],
      "capabilities": [
        "opplan-driven-autonomous-red-teaming",
        "persistent-tmux-interactive-tool-execution",
        "dual-network-sandbox-workload-isolation",
        "neo4j-attack-chain-knowledge-graph"
      ],
      "inputs": [
        "url-webpage",
        "firmware-binary",
        "source-code",
        "natural-language-prompt"
      ],
      "outputs": [
        "markdown",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "macos",
        "apple-silicon",
        "windows",
        "docker"
      ],
      "callable_entrypoint": "decepticon",
      "constraints": [
        "requires-docker"
      ]
    }
  },
  "snapshot": {
    "full_name": "BitterSecurity/Decepticon",
    "repo_node_id": "R_kgDOO3L3cg",
    "stargazers_count": 9285,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-09T04:04:19.377116Z",
    "source_url": "https://api.github.com/repos/BitterSecurity/Decepticon"
  }
}
```

</details>
