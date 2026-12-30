# OpenHack

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[openhackai/OpenHack](https://github.com/openhackai/OpenHack)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5116 |
| 评估时间 / Evaluated at | 2026-12-23T04:00:12.755795Z |

## 中文

OpenHack 是本地 AI 安全扫描器，可审查源代码，并对用户已获授权运行的 Web 应用进行渗透测试。用户选择项目或目标、连接 AI 提供方后，可在浏览器面板或终端中查看与管理结果。

它通过 AI 代理完成代码库映射、候选问题挑战、证据判定与概念验证生成，帮助 AI 执行具体的安全审计与验证任务；扫描历史、发现、笔记与配置保存在本地工作区。

### 主要功能

- 源码扫描：映射代码库、分配聚焦审查、质疑每个候选发现并判断证据；确认的问题附带可供用户自行运行的概念验证。
- 渗透测试：在 Docker 沙箱中从外部测试运行中的 Web 应用，由独立代理复现发现并编写、运行概念验证；请求带有 `X-OpenHack-Engagement` 标识头。
- 浏览器面板包含助手、总览、扫描、统一发现收件箱、渗透测试、项目与设置，支持分类、笔记、手动状态与复制给编码代理。
- 终端命令支持 `openhack scan`、`openhack scans`、`openhack resume`、`openhack findings`、`openhack config` 与 `--json`、`--fail-on` 等选项。

### 环境要求

- 基础必需（v2.1.1，macOS 或 Linux）：安装脚本 `curl -fsSL https://install.openhack.com | sh` 将 `openhack` 装入 `~/.local/bin`，也可从 [GitHub Releases](https://github.com/openhackai/OpenHack/releases) 手动下载对应架构归档；独立可执行文件已包含 Bun 运行时、面板资源和渗透测试引擎，无需另行安装 Bun、Node.js、Python 或包依赖。Linux 归档面向 glibc，不支持 Alpine/musl；Windows 下载待发布方签名就绪后提供。
- 扫描必需：连接至少一个 AI 提供方并选定支持工具调用的模型。可按所选方式配置：API 密钥模式（OpenAI、Anthropic、Morph、OpenRouter、Together AI、Fireworks AI、Groq、DeepSeek、Mistral AI、xAI、Cerebras 或任意 OpenAI 兼容自定义端点），或安装并登录 Codex / Claude Code 官方 CLI 以复用订阅；无需同时配置全部提供方密钥。
- 仅渗透测试需要：运行中的 Docker（Docker Desktop、OrbStack 或 Colima），以及 OpenAI、Morph 或自定义/托管 OpenAI 兼容端点模型；Codex 或 Claude Code 订阅目前不能运行渗透测试。首次渗透测试前会下载引擎、代理沙箱与出口代理镜像。
- 可选：默认关闭的 OpenHack 登录邮箱验证需 `OPENHACK_ACCOUNT=1` 开启，用于为需要邮箱确认的注册流程提供接收地址。

### 使用限制

- 仅应测试自己拥有或已明确授权的系统；每次渗透测试记录授权信息，目标或范围变化时会要求再次确认。
- 源码扫描只读代码、不执行代码，但会把必要源码片段与路径发送给所选远程 AI 提供方，并非离线推理；结果属于 AI 审查而非运行时漏洞证明。源码扫描生成的概念验证不会由本地扫描器自动执行。
- 部分扫描标记为 Partial 时表示仍有未完成任务，不代表代码库无问题；扫描默认支出上限为 50 美元（可修改），订阅方式无法估算费用。
- 保存的 API 密钥以明文存于本地 `credentials.json`（受支持时仅所有者可读）；面板中的 OpenHack Pro 能力属于企业产品，并非本地扫描器已启用的集成。
- 订阅适配需使用支持 OpenHack 隔离参数的现行提供方 CLI，且每次工具往返都会再次调用 CLI，速度可能较慢。

### 开始使用

1. 在 macOS/Linux 运行安装脚本或从 [Releases](https://github.com/openhackai/OpenHack/releases) 下载匹配归档，必要时执行 `export PATH="$HOME/.local/bin:$PATH"`。
2. 运行 `openhack` 打开 `http://127.0.0.1:6969` 面板，按引导连接一个 AI 提供方（API 密钥或已登录的 Codex/Claude Code CLI）、选择模型、选择项目并启动源码扫描；也可按[官方 README](https://github.com/openhackai/OpenHack/blob/main/README.md) 使用 `export OPENAI_API_KEY=...` 后执行 `openhack scan /path/to/project --openai`。
3. 如需渗透测试，先确保 Docker 已运行且已连接 OpenAI、Morph 或 OpenAI 兼容端点，在面板 Pentests 中建立并跟踪授权任务。

### 收录与来源

Star 快照 5116（2026-12-23T04:00:12.755795Z），满足总量 ≥1,000 条件；近期活动：[2026-12-20 · commit](https://github.com/openhackai/OpenHack/commit/2789eadd8e41e8c15444a835f25f46a30a4cefe0)（Update README.md #93）。本次为文档复核，未安装或运行上游项目；许可不作为准入条件。

- [Official README](https://github.com/openhackai/OpenHack/blob/main/README.md)
- [GitHub Releases](https://github.com/openhackai/OpenHack/releases)

## English

OpenHack is a local AI security scanner that reviews source code and pentests running web apps you are authorized to test. After selecting a project or target and connecting an AI provider, you review findings in a browser dashboard or terminal.

Its agents map codebases, challenge candidate findings, judge evidence, and produce proofs of concept, helping AI perform concrete security review tasks. Scan history, findings, notes, and configuration stay in your local workspace.

### Features

- Source scans map the codebase, assign focused reviews, challenge each candidate finding, and judge the evidence; confirmed findings include a proof of concept you can run yourself.
- Pentests test a running web app from outside within a Docker sandbox, reproduce each finding with a separate agent, and write and run a proof of concept. Requests carry the `X-OpenHack-Engagement` header.
- The browser dashboard provides an assistant, project overview, scans, a unified findings inbox, pentests, projects, and settings with triage notes, manual status, and Copy for agent.
- Terminal commands include `openhack scan`, `openhack scans`, `openhack resume`, `openhack findings`, and `openhack config`, with options such as `--json` and `--fail-on`.

### Requirements

- Base requirement (v2.1.1, macOS or Linux): the installer `curl -fsSL https://install.openhack.com | sh` puts `openhack` in `~/.local/bin`, or download the matching archive from [GitHub Releases](https://github.com/openhackai/OpenHack/releases). The standalone executable bundles the Bun runtime, dashboard assets, and pentest engine, so no separate Bun, Node.js, Python, or package install is needed. Linux archives target glibc and do not support Alpine/musl; Windows downloads are deferred until publisher signing is ready.
- Required to scan: at least one connected AI provider and a model supporting tool calling. Choose API-key mode (OpenAI, Anthropic, Morph, OpenRouter, Together AI, Fireworks AI, Groq, DeepSeek, Mistral AI, xAI, Cerebras, or another OpenAI-compatible endpoint), or install and sign in to the official Codex or Claude Code CLI to reuse a subscription. You do not need every provider key.
- Pentests only: running Docker (Docker Desktop, OrbStack, or Colima) and a model from OpenAI, Morph, or a hosted/custom OpenAI-compatible endpoint; Codex or Claude Code subscriptions cannot run pentests yet. Three container images are downloaded before the first pentest.
- Optional: OpenHack sign-in for email verification is off by default and enabled with `OPENHACK_ACCOUNT=1` to receive verification codes and links for account flows.

### Limitations

- Only test systems you own or are authorized to test. Each engagement records authorization and asks for confirmation again when target or scope changes.
- Source scans read code without executing it, but send required source excerpts and paths to the chosen remote AI provider; this is not offline inference, and findings are AI reviews rather than proof of a runtime exploit. The local scanner does not run the source-scan proof of concept.
- A Partial scan marks unfinished work, not a clean codebase. Scans stop at a spend limit of $50 by default (configurable); subscriptions have no published price estimate.
- Saved API keys are plaintext in local `credentials.json` with owner-only permissions where supported. OpenHack Pro items in the dashboard belong to the enterprise product and are not enabled in the local scanner.
- Subscription adapters need a current provider CLI supporting OpenHack's isolation flags and can be slower because each tool round invokes the CLI again.

### Getting started

1. Install on macOS/Linux with the installer script or a matching archive from [Releases](https://github.com/openhackai/OpenHack/releases); add `export PATH="$HOME/.local/bin:$PATH"` if needed.
2. Run `openhack` to open `http://127.0.0.1:6969`, connect one provider (API key or signed-in Codex/Claude Code CLI), pick a model and project, and start a source scan. Terminal usage follows the [Official README](https://github.com/openhackai/OpenHack/blob/main/README.md), for example `export OPENAI_API_KEY=...` followed by `openhack scan /path/to/project --openai`.
3. For pentests, ensure Docker is running and an OpenAI, Morph, or OpenAI-compatible provider is connected, then create and follow an authorized engagement in the dashboard Pentests view.

### Review and sources

Star snapshot 5116 at 2026-12-23T04:00:12.755795Z, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-20 · commit](https://github.com/openhackai/OpenHack/commit/2789eadd8e41e8c15444a835f25f46a30a4cefe0) (Update README.md #93). This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

- [Official README](https://github.com/openhackai/OpenHack/blob/main/README.md)
- [GitHub Releases](https://github.com/openhackai/OpenHack/releases)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/openhackai/OpenHack/commit/2789eadd8e41e8c15444a835f25f46a30a4cefe0) (2026-12-20T22:42:41Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T04:00:12.755795Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openhack",
    "name": "OpenHack",
    "repository": "openhackai/OpenHack",
    "repo_node_id": "R_kgDOSlie6Q",
    "category": "development",
    "summary": {
      "zh-CN": "本地 AI 安全扫描 CLI 与 Web 面板，支持多代理源码漏洞审计及 Docker 沙箱内的已授权 Web 应用渗透测试与 PoC 证据复核。",
      "en": "Local AI security CLI (openhack scan) and web dashboard running multi-agent source vulnerability reviews and Docker-sandboxed web pentests with PoC verification."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T04:00:12.755795Z",
        "en": "2026-12-23T04:00:12.755795Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "本地 AI 安全扫描器，使用所选 AI 提供方对源码进行代理审查，并在 Docker 沙箱中对已授权 Web 应用执行渗透测试与证据复核。",
        "en": "Local AI security scanner that runs agent-based source reviews and Docker-sandboxed pentests against authorized web apps with a user-configured AI provider."
      },
      "source_url": "https://github.com/openhackai/OpenHack/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/openhackai/OpenHack/commit/2789eadd8e41e8c15444a835f25f46a30a4cefe0",
        "occurred_at": "2026-12-20T22:42:41Z",
        "reviewed_at": "2026-12-23T04:00:12.755795Z",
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
        "url": "https://github.com/openhackai/OpenHack/blob/main/README.md"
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
        "web-ui",
        "docker-service"
      ],
      "capabilities": [
        "agentic-source-vulnerability-review",
        "docker-sandboxed-web-pentesting",
        "adversarial-finding-verification",
        "poc-exploit-generation"
      ],
      "inputs": [
        "source-code",
        "url-webpage"
      ],
      "outputs": [
        "json-yaml",
        "markdown",
        "source-code"
      ],
      "platforms": [
        "macos",
        "linux",
        "docker"
      ],
      "callable_entrypoint": "openhack scan",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "openhackai/OpenHack",
    "repo_node_id": "R_kgDOSlie6Q",
    "stargazers_count": 5116,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T04:00:12.755795Z",
    "source_url": "https://api.github.com/repos/openhackai/OpenHack"
  }
}
```

</details>
