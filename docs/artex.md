# ARTEX

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[BaaRai/ARTEX](https://github.com/BaaRai/ARTEX)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 39386 |
| 评估时间 / Evaluated at | 2026-12-13T04:00:13.498170Z |

## 中文

ARTEX 是自托管的、由大模型驱动的自主渗透测试平台。规划器把目标拆成意图，工作器用真实工具执行，结果写入两张关联的图：资产图描述已知目标，探索图记录尝试过程。每条发现都绑定可证明它的 HTTP 请求与响应证据。

它让 AI 智能体在受控范围内完成安全测试任务：自主推进目标，同时保留人工审批、范围闸门与预算等制动措施。

### 主要功能

- 规划器按目标分解意图并检查覆盖缺口，工作器领取意图、调用真实工具（Kali / Bash / HTTP）执行并将资产、事实与发现写回图。
- 记录型 MITM 代理（:8788，带生成 CA）捕获请求与响应，浏览器扩展可采集需登录目标的会话；发现可绑定具体请求/响应与逐字证据，并判定是否为 verified。
- 自主制动：人工审批、按 argv 前缀的规则、范围/拒绝闸门、令牌与轮次预算、目标噪声治理，以及把工具输出标记为不可信数据的边界。
- 多提供方工作器：Anthropic、OpenAI、OpenAI 兼容中转或无需密钥的 Ollama，可为任务配置多个提供方并按顺序轮换与故障转移。
- 资产与覆盖：共享资产图按域/子域/服务/端点去重，覆盖账本与覆盖图显示已测与未测资产，并可从 ScopeSentry 同步资产。

### 环境要求

- 文档的快速上手使用 Docker 与 Docker Compose，并自启 PostgreSQL；面板、运行器与数据库由 compose 启动。
- 从源码构建需要 Go 与内嵌的 Next.js UI；README 说明发行版提供 linux/amd64 与 linux/arm64 多架构镜像。
- 至少需要一个模型提供方：自有的 Anthropic/OpenAI 兼容端点，或本地 Ollama。`.env` 必须设置 `POSTGRES_PASSWORD` 与 `ARTEX_RUNNER_TOKEN`；LLM 密钥仅在接入需要密钥的提供方时才填，使用 Ollama 可留空。
- 可选：`artex-worker` 与 `artex-egress-proxy` 是仅构建镜像，需要单独执行构建命令；Docker Desktop（Windows/macOS）需叠加 desktop overlay 才能保持隔离；浏览器扩展、可选共享浏览器与 ScopeSentry 同步均按需启用。

### 使用限制

- 发现来自模型对代码与流量的阅读，需核验后才可据以行动；README 只有绑定证据与逐字引用的发现才标记为 verified。
- 快速上手的 compose 栈使用固定凭据与 stub 分类器，仅用于本机试用；生产部署需另按自托管指南配置。
- 共享浏览器可选启用，默认关闭；README 提示 Linux 上 Chromium 以 `--no-sandbox` 运行，同一 executor UID 的进程在会话期间可读到 CDP 令牌，因此只应打开展开给该环境的页面，并保持镜像更新。
- 自主运行依赖审批、范围与预算约束；超出预算会进入强制收尾。ARTEX 是 Autumn-27/ARTEX 的社区延续，采用 AGPL-3.0。

### 开始使用

1. 克隆仓库并进入目录，复制 `.env.example` 为 `.env`，设置 `POSTGRES_PASSWORD`、`ARTEX_RUNNER_TOKEN`，按所选提供方决定是否填 LLM 密钥。
2. 执行 `docker compose build artex artex-runner` 与 `docker compose --profile build-only build artex-worker artex-egress-proxy`，再执行 `docker compose up -d` 启动 PostgreSQL、面板与运行器。
3. 打开 `http://localhost:8787`，用启动日志中的一次性 setup token 完成 `/setup`；首次创建任务时配置 LLM 提供方与并发工作器数。

### 收录与来源

AI 任务用途依据官方 README 核对。Star 快照为 2026-12-13T04:00:13.498170Z 的 39386，满足总量 ≥1,000 条件。近期活动：[2026-12-12 · commit](https://github.com/BaaRai/ARTEX/commit/ad8d12f8b18c9621a5ba92374dc6d07366f5af85)（合并 PR #1237）。

本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/BaaRai/ARTEX/blob/main/README.md)
- [INSTALL.md](https://github.com/BaaRai/ARTEX/blob/main/INSTALL.md)
- [SECURITY.md](https://github.com/BaaRai/ARTEX/blob/main/SECURITY.md)

## English

ARTEX is a self-hosted, LLM-driven autonomous penetration testing platform. A planner splits a goal into intents and workers execute them with real tools; results are written into two linked graphs, one for what is known about the target and one for how the test progressed. Each finding is bound to the HTTP request and response that justify it.

It lets AI agents complete security-testing tasks within controlled boundaries, advancing toward the goal while preserving human approvals, scope gates, and budgets.

### Features

- A planner decomposes goals into intents and checks for uncovered directions; workers claim an intent, run real tools (Kali / Bash / HTTP), and write assets, facts, and findings back into the graphs.
- A recording MITM proxy (:8788, with a generated CA) captures requests and responses; a browser extension captures sessions for authenticated targets. Findings can be tied to exact request/response pairs and verbatim evidence and marked verified.
- Autonomy brakes: human approvals, argv-prefix rules, scope/deny gates, token and turn budgets, a target-noise governor, and an untrusted-output boundary that frames tool results as data.
- Multi-provider workers: Anthropic, OpenAI, OpenAI-compatible relays, or keyless Ollama; tasks can chain multiple profiles with rotation and failover.
- Assets and coverage: a shared, deduplicated asset graph across domain/subdomain/service/endpoint, a coverage ledger and graph, and optional ScopeSentry asset sync.

### Requirements

- The documented quick start uses Docker and Docker Compose, which also starts PostgreSQL; the panel, runner, and database are started by compose.
- Building from source requires Go and the embedded Next.js UI; the README notes multi-arch release images for linux/amd64 and linux/arm64.
- At least one model provider is needed: your own Anthropic/OpenAI-compatible endpoint or local Ollama. `.env` must set `POSTGRES_PASSWORD` and `ARTEX_RUNNER_TOKEN`; an LLM key is only needed for providers that require one and can be left unset with Ollama.
- Optional: `artex-worker` and `artex-egress-proxy` are build-only services needing separate build commands; Docker Desktop (Windows/macOS) needs the desktop overlay for isolation; the browser extension, opt-in shared browser, and ScopeSentry sync are enabled as needed.

### Limitations

- Findings come from a model reading code and traffic and should be confirmed before action; only findings with bound proof and verbatim quotes are marked verified in the README.
- The quick-start compose stack uses fixed credentials and a stub classifier for local trials only; production deployment needs the separate self-hosting guide.
- The shared browser is opt-in and off by default; the README notes Chromium runs with `--no-sandbox` on Linux and that the per-run CDP token is readable by same-UID processes during a run, so only open pages you are willing to expose and keep the image current.
- Autonomous runs depend on approval, scope, and budget controls; tasks over budget enter a forced wrap-up. ARTEX is a community continuation of Autumn-27/ARTEX under AGPL-3.0.

### Getting started

1. Clone the repository, copy `.env.example` to `.env`, set `POSTGRES_PASSWORD` and `ARTEX_RUNNER_TOKEN`, and add an LLM key only if your chosen provider needs one.
2. Run `docker compose build artex artex-runner` and `docker compose --profile build-only build artex-worker artex-egress-proxy`, then `docker compose up -d` to start PostgreSQL, the panel, and the runner.
3. Open `http://localhost:8787` and complete `/setup` with the one-time setup token from the startup logs; configure LLM profiles and worker concurrency when creating the first task.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-13T04:00:13.498170Z is 39386, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-12 · commit](https://github.com/BaaRai/ARTEX/commit/ad8d12f8b18c9621a5ba92374dc6d07366f5af85) (merge of PR #1237).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/BaaRai/ARTEX/blob/main/README.md)
- [INSTALL.md](https://github.com/BaaRai/ARTEX/blob/main/INSTALL.md)
- [SECURITY.md](https://github.com/BaaRai/ARTEX/blob/main/SECURITY.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/BaaRai/ARTEX/commit/ad8d12f8b18c9621a5ba92374dc6d07366f5af85) (2026-12-12T22:44:59Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-13T04:00:13.498170Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "artex",
    "name": "ARTEX",
    "repository": "BaaRai/ARTEX",
    "repo_node_id": "R_kgDOVBmRqg",
    "category": "ai",
    "summary": {
      "zh-CN": "基于 Docker/Go 自托管的 LLM 自主渗透测试平台，通过规划器/工作器、MITM 流量录制代理、资产图与范围审批闸门产出绑定证据的安全发现。",
      "en": "Self-hosted Docker/Go autonomous penetration-testing platform with planner/worker agents, recording MITM proxy, asset/exploration graphs, scope gates, and verified HTTP findings."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-13T04:00:13.498170Z",
        "en": "2026-12-13T04:00:13.498170Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "自托管的 LLM 驱动自主渗透测试平台，由规划器与工作器执行安全测试并产出绑定证据的发现。",
        "en": "Self-hosted, LLM-driven autonomous penetration testing platform whose planner and workers run security tests and produce evidence-backed findings."
      },
      "source_url": "https://github.com/BaaRai/ARTEX/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/BaaRai/ARTEX/commit/ad8d12f8b18c9621a5ba92374dc6d07366f5af85",
        "occurred_at": "2026-12-12T22:44:59Z",
        "reviewed_at": "2026-12-13T04:00:13.498170Z",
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
        "url": "https://github.com/BaaRai/ARTEX/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "web-ui",
        "docker-service",
        "browser-extension"
      ],
      "capabilities": [
        "autonomous-planner-worker-pentesting",
        "mitm-http-evidence-binding",
        "asset-and-coverage-graph-tracking",
        "scope-gate-and-human-approval-brakes",
        "multi-provider-llm-failover"
      ],
      "inputs": [
        "url-webpage",
        "source-code",
        "json-yaml"
      ],
      "outputs": [
        "json-yaml",
        "markdown"
      ],
      "platforms": [
        "linux",
        "docker",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "docker compose up -d",
      "constraints": [
        "requires-docker"
      ]
    }
  },
  "snapshot": {
    "full_name": "BaaRai/ARTEX",
    "repo_node_id": "R_kgDOVBmRqg",
    "stargazers_count": 39386,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-13T04:00:13.498170Z",
    "source_url": "https://api.github.com/repos/BaaRai/ARTEX"
  }
}
```

</details>
