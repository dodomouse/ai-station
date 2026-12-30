# Shannon

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 53527 |
| 评估时间 / Evaluated at | 2026-12-14T04:00:23.143361Z |

## 中文

Shannon 是 Keygraph 开发的自主 AI 渗透测试代理，面向 Web 应用与 API。它先分析源代码识别攻击路径，再用浏览器自动化和命令行工具对运行中的应用执行真实利用；只有能被可复现概念验证证实的漏洞才进入报告，即「无利用，不报告」。本仓库是可从本地命令行运行的完整开源版本。

它帮助 AI 完成安全测试任务：从单个命令出发，自动完成侦察、代码分析、利用与报告，并可接入 CI/CD 对每次发布做验证。

### 主要功能

- 高级代码分析：绘制架构、信任边界、接口、数据流与关键资产，再对可信攻击路径展开针对性调查。
- 自主利用：对运行目标执行真实 PoC，覆盖注入、XSS、SSRF、失效的身份认证与越权等 OWASP 重点问题。
- 认证测试：支持凭据、登录流程、TOTP、邮件认证、关注范围与交战规则配置。
- 多格式报告：输出 PDF、Markdown、JSON 与 SARIF 2.1.0；利用模式下默认生成 SARIF。
- CI/CD 集成：提供官方 GitHub Action 与 GitLab CI/CD 组件，保留报告产物，并可依据已利用漏洞的严重级别设置发布门禁；仅 status 为 exploited 的发现计入门禁。
- 可恢复工作区：中断的扫描可续跑，不重复已完成工作；每次扫描在带隔离工作区的临时 Docker 容器中运行。
- 提供方无关与 BYOK：支持 Anthropic、OpenAI、AWS Bedrock 等，也可通过自定义 base URL 指向代理或 LLM 网关，或用 Ollama、vLLM、LM Studio 的本地模型。
- 隐私设计：在你的基础设施内运行，结果存于本地，模型请求直连所选端点。

### 环境要求

- 必需：Docker（运行 worker 容器）；Node.js 22 或以上（推荐的 npx 流程）；一个模型提供方的凭据（自带密钥，任选其一，例如 Anthropic、OpenAI、AWS Bedrock，无需配置所有提供方密钥）。
- 必需：按提供方要求完成网络安全用途的合规确认；Anthropic 与 OpenAI 会对安全负载启用实时防护，xAI 模型目前会拒绝安全任务且无验证计划，官方标注为暂不支持。
- 可选：本地或自托管模型（Ollama、vLLM、LM Studio）与自定义 base URL/网关配置；CI/CD 集成需要私有仓库、带 Docker 与 Compose v2 的 runner，以及以 secrets 形式保存的模型凭据；也可用 Codex/Claude Code 订阅替代 API 计费。
- 目标应用需提供源代码；无源码的黑盒测试属于 Pro/Enterprise 版本，开源版不覆盖。

### 使用限制

- Shannon 会主动执行利用，仅应对你拥有或已获书面授权的应用与环境运行，不得用于生产系统。
- 它定位为辅助专业渗透测试人员，不能替代人工判断；报告可被 CI 门禁计数的是成功利用的漏洞，代码分析假设本身不会阻断流水线。
- 开源版本地运行；黑盒测试、SCA 与密钥扫描、发现管理、修复 PR、Jira 与访问控制属于 Pro/Enterprise/社区计划。
- xAI 模型当前不受支持；不同运行之间耗时与发现可能不同，重要代码建议重复扫描。

### 开始使用

1. 安装 Docker 与 Node.js 22+，选择一个模型提供方并准备其凭据，按提供方指引完成网络安全用途确认。
2. 运行 npx @keygraph/shannon@latest setup，用交互向导配置凭据。
3. 对已授权目标运行 npx @keygraph/shannon@latest start -u 目标 URL -r 仓库路径；Shannon 从 Docker Hub 拉取 worker 镜像，挂载只读仓库，并把结果写入本地工作区。
4. 查看 PDF/Markdown/JSON/SARIF 报告，仅依据有可复现 PoC 的发现采取行动。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-14 的快照（53,527），达到总量 ≥1,000 条件。

近期活动：[2026-12-02 · commit](https://github.com/KeygraphHQ/shannon/commit/ccd96a286f635c6d1d7ccab1e353f7146ed81fc0)。

本次为文档复核，未安装、运行或对目标执行扫描。许可不作为准入条件。

- [Official README](https://github.com/KeygraphHQ/shannon/blob/main/README.md)
- [AI providers](https://github.com/KeygraphHQ/shannon/blob/main/docs/ai-providers.md)
- [Configuration](https://github.com/KeygraphHQ/shannon/blob/main/docs/configuration.md)

## English

Shannon is an autonomous AI pentester by Keygraph for web applications and APIs. It analyzes source code to identify attack paths, then uses browser automation and command-line tools to execute real exploits against the running application. Only vulnerabilities backed by a reproducible proof of concept reach the report: no exploit, no report. This repository is the complete open-source agent you run from your own command line.

It helps AI complete security-testing tasks: from a single command it runs reconnaissance, analysis, exploitation, and reporting, and it can gate releases in CI/CD.

### Features

- Advanced code analysis: maps architecture, trust boundaries, interfaces, data flows, and critical assets before opening targeted investigations.
- Autonomous exploitation: runs real PoCs against the live target, covering OWASP-focused injection, XSS, SSRF, broken authentication, and broken authorization.
- Authenticated testing: credentials, login flows, TOTP, email auth, focus areas, and rules of engagement.
- Multi-format reports: PDF, Markdown, JSON, and SARIF 2.1.0; SARIF is on by default for exploit-mode scans.
- CI/CD integrations: official GitHub Action and GitLab CI/CD component preserve report artifacts and can gate releases on exploited severity; only findings with status exploited count toward the gate.
- Resumable workspaces: interrupted scans resume without redoing work; each scan runs in an ephemeral Docker container with an isolated workspace.
- Provider agnostic and BYOK: Anthropic, OpenAI, AWS Bedrock and others, a custom base URL to a proxy or LLM gateway, or local models via Ollama, vLLM, or LM Studio.
- Private by design: runs in your infrastructure, stores results locally, and sends model requests straight to your chosen endpoint.

### Requirements

- Required: Docker (worker container); Node.js 22+ (recommended npx workflow); one model-provider credential (BYOK — pick one such as Anthropic, OpenAI, or AWS Bedrock; you do not need keys for all providers).
- Required: complete your provider cyber-safeguard guidance; Anthropic and OpenAI apply real-time safeguards to security workloads, and xAI currently refuses security tasks with no verification program, so it is unsupported for now.
- Optional: local/self-hosted models (Ollama, vLLM, LM Studio) and custom base URL or gateway configuration; CI/CD needs a private repo, a runner with Docker and Compose v2, and a provider credential stored as a secret; Codex/Claude Code subscriptions can replace API credits.
- The target needs available source code; black-box testing without source is a Pro/Enterprise feature.

### Limitations

- Shannon actively executes exploits: run it only against systems you own or are explicitly authorized to test, never against production.
- It complements, rather than replaces, expert pentesters; only successfully exploited findings count toward CI gates, and code-analysis hypotheses alone do not fail a pipeline.
- The open-source edition runs locally; black-box pentesting, SCA and secrets scanning, findings management, fix PRs, Jira, and access control belong to Pro/Enterprise/Community.
- xAI models are unsupported at present; timing and findings vary between runs, so repeat scans for high-stakes code.

### Getting started

1. Install Docker and Node.js 22+, choose a model provider, prepare its credential, and complete its cyber-use guidance.
2. Run npx @keygraph/shannon@latest setup and configure credentials through the interactive wizard.
3. Run npx @keygraph/shannon@latest start -u target-url -r repo-path against an authorized target; Shannon pulls the worker image, mounts the repo read-only, and writes results locally.
4. Review the PDF/Markdown/JSON/SARIF reports and act only on findings with a reproducible PoC.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-14 is 53,527, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-02 · commit](https://github.com/KeygraphHQ/shannon/commit/ccd96a286f635c6d1d7ccab1e353f7146ed81fc0).

This is a documentation review; the tool was not installed, run, or pointed at any target. Licensing is not an admission criterion.

- [Official README](https://github.com/KeygraphHQ/shannon/blob/main/README.md)
- [AI providers](https://github.com/KeygraphHQ/shannon/blob/main/docs/ai-providers.md)
- [Configuration](https://github.com/KeygraphHQ/shannon/blob/main/docs/configuration.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/KeygraphHQ/shannon/commit/ccd96a286f635c6d1d7ccab1e353f7146ed81fc0) (2026-12-02T08:47:22Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-14T04:00:23.143361Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "shannon",
    "name": "Shannon",
    "repository": "KeygraphHQ/shannon",
    "repo_node_id": "R_kgDOP3uEcg",
    "category": "development",
    "summary": {
      "zh-CN": "自主 AI 渗透测试代理，分析源代码并对运行中的 Web 应用与 API 执行真实利用，仅报告有可复现 PoC 的漏洞。",
      "en": "Autonomous AI pentester that analyzes source code and executes real exploits against running web apps and APIs, reporting only PoC-confirmed vulnerabilities."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-14T04:00:23.143361Z",
        "en": "2026-12-14T04:00:23.143361Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "自主 AI 渗透测试代理，分析源代码并对运行中的 Web 应用与 API 执行真实利用，仅报告有可复现 PoC 的漏洞。",
        "en": "Autonomous AI pentester that analyzes source code and executes real exploits against running web apps and APIs, reporting only PoC-confirmed vulnerabilities."
      },
      "source_url": "https://github.com/KeygraphHQ/shannon/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/KeygraphHQ/shannon/commit/ccd96a286f635c6d1d7ccab1e353f7146ed81fc0",
        "occurred_at": "2026-12-02T08:47:22Z",
        "reviewed_at": "2026-12-14T04:00:23.143361Z",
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
        "url": "https://github.com/KeygraphHQ/shannon/blob/main/README.md"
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
        "docker-service"
      ],
      "capabilities": [
        "whitebox-security-code-analysis",
        "autonomous-web-api-exploitation",
        "poc-verified-vulnerability-reporting",
        "sarif-cicd-security-gating"
      ],
      "inputs": [
        "source-code",
        "url-webpage"
      ],
      "outputs": [
        "json-yaml",
        "markdown",
        "pdf-document"
      ],
      "platforms": [
        "cross-platform",
        "docker"
      ],
      "callable_entrypoint": "npx @keygraph/shannon@latest",
      "constraints": [
        "requires-docker",
        "requires-api-key",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "KeygraphHQ/shannon",
    "repo_node_id": "R_kgDOP3uEcg",
    "stargazers_count": 53527,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-14T04:00:23.143361Z",
    "source_url": "https://api.github.com/repos/KeygraphHQ/shannon"
  }
}
```

</details>
