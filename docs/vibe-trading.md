# Vibe-Trading

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 42541 |
| 评估时间 / Evaluated at | 2026-12-23T04:00:19.216332Z |

## 中文

Vibe-Trading 是个人交易智能体，以一条命令为代理赋予交易研究能力，提供对话式投研、回测与报告、模拟盘和组合管理等工作流，并配有技术报告。

它让 AI 代理在金融数据与策略研究中执行具体任务：查询日线价格与图表、运行并解读回测、比较策略与滑点成本、管理项目记忆与投资论点，以及在 Desk 中编排多智能体研究。

### 主要功能

- 对话式研究：聊天中显示经验证的日线价格序列图表（含来源、日期与首尾收盘价），支持 Ctrl+K/⌘K 搜索历史消息与跳转到问题，报告区分输入范围、评估窗口与实际权益曲线日期，可导出 Markdown 或 PDF。
- 回测与因子研究：Alpha Zoo V2 与 Backtest V2、模拟成交、费用与滑点测试、因子成本分析，以及 `alpha bench --costs` 等命令。
- 模拟盘与影子账户：将交易日志转为策略并回放、回测，开始模拟账户或对照自己交易的影子账户，自动结算日常更新时可不消耗模型 token；实盘提案需显式确认，并设有全局交易暂停等保护。
- 研究项目与记忆：项目存放在 `~/.vibe-trading/projects/`，跨会话记忆为 `~/.vibe-trading/memory/` 下的纯文件（`USER.md`、笔记与 `theses/` 投资论点）。
- 多智能体与集成：Desk 多角色研究与 `/desk run`、后台任务收件箱、定时研究、交互 CLI、REST API 与 MCP 工具，以及可选的 Telegram、Discord 或邮件通知。

### 环境要求

- 基础必需：Python 3.11+ 且低于 3.15（README 徽章与 2026-12-10 更新说明），通过 `pip install vibe-trading-ai` 安装；后端为 FastAPI，前端为 React 19。
- 按所选模型配置：需要配置所用模型提供方与凭据；模型选择器会检查所选模型的配置，CLI 会区分认证错误、限流与额度耗尽。无需同时配置所有模型或提供方密钥。
- 按所选数据源与券商配置：数据连接与券商连接器按需设置，可用 `vibe-trading connector list --evidence` 查看数据请求结果而不授予下单权限；通知（Telegram、Discord、邮件）、API/MCP 服务与实盘连接均为按需要开启的层级。

### 使用限制

- 自动运行与摘要可能产生模型费用；定时与后台任务会在服务器运行时继续工作。
- 模拟盘与影子账户不向券商发送订单；实盘提案需确认，若出现全局交易暂停，确认操作会保留该暂停。
- 报告区分输入范围、评估窗口与实际权益曲线日期，用于核对绩效计量起点；历史数据来自多个数据源，不同市场与连接器支持范围不同。
- 本次为文档复核，未安装或运行上游项目；项目内容不构成投资建议声明。

### 开始使用

1. 在 Python 3.11+（<3.15）环境中执行 `pip install vibe-trading-ai`，并按 [Quick Start](https://github.com/HKUDS/Vibe-Trading/blob/main/README.md) 选择模型，再按需配置数据源、券商与通知。
2. 从 Web 聊天或[交互式 CLI 与 API 指南](https://github.com/HKUDS/Vibe-Trading/blob/main/guides/cli-and-api.md)提出研究问题、运行回测并导出报告；可用 `vibe-trading connector list --evidence` 检查连接器证据。
3. 需要时启动[常驻服务器](https://github.com/HKUDS/Vibe-Trading/blob/main/guides/cli-and-api.md)以启用后台任务与通知，或在 [Research Lab](https://github.com/HKUDS/Vibe-Trading/blob/main/guides/research-lab.md) 中按样本内/样本外流程检验策略后再开模拟账户。

### 收录与来源

Star 快照 42541（2026-12-23T04:00:19.216332Z），满足总量 ≥1,000 条件；近期活动：[2026-12-23 · commit](https://github.com/HKUDS/Vibe-Trading/commit/1164e30fa30e6cf906d87314fb8aad6e0dfcf464)（扩充 12 月 23 日新闻中的聊天导航、图表范围与模拟账户细节）。许可不作为准入条件。

- [Official README](https://github.com/HKUDS/Vibe-Trading/blob/main/README.md)
- [Technical report](https://arxiv.org/abs/2611.24845)
- [CLI and API guide](https://github.com/HKUDS/Vibe-Trading/blob/main/guides/cli-and-api.md)

## English

Vibe-Trading is a personal trading agent that gives an agent comprehensive trading capabilities with one command, offering chat-driven research, backtests and reports, paper trading, and portfolio management, alongside a technical report.

It lets AI agents perform concrete financial data and strategy tasks: look up daily prices and charts, run and interpret backtests, compare strategies and slippage costs, manage project memory and theses, and orchestrate multi-agent Desk research.

### Features

- Conversational research: charts for complete, verified daily price series with source, dates, and first and last closes; Ctrl+K/⌘K message search; reports distinguishing input range, evaluation window, and actual equity curve dates, with Markdown preview or PDF export.
- Backtesting and factor research: Alpha Zoo V2 and Backtest V2, simulated fills, fees and slippage tests, factor cost checks, and commands such as `alpha bench --costs`.
- Paper and shadow accounts: turn a trade journal into a strategy, replay past trades, backtest it, then paper trade or shadow-compare against your own journal; routine daily settlement uses zero model tokens when enabled. Live proposals require confirmation and safeguards including global trading halts.
- Research projects and memory: projects under `~/.vibe-trading/projects/` and plain-file cross-session memory under `~/.vibe-trading/memory/` (`USER.md`, notes, and `theses/`).
- Multi-agent and integrations: Desk research workflows with `/desk run`, background task inbox, scheduled research, interactive CLI, REST API and MCP tools, and optional Telegram, Discord, or email notifications.

### Requirements

- Base requirement: Python 3.11+ and below 3.15 (README badge and 2026-12-10 notes), installed with `pip install vibe-trading-ai`; the backend uses FastAPI and the frontend React 19.
- Model setup: configure the provider and credentials for the model you choose; the picker checks the selected model's configuration and the CLI distinguishes authentication errors, rate limits, and exhausted credit. You do not need every provider key.
- Data sources and brokers are configured as needed; `vibe-trading connector list --evidence` shows which broker data requests succeeded without granting order permissions. Notifications, API/MCP serving, and live-trading connectors are optional layers enabled only when needed.

### Limitations

- Automatic runs and summaries may incur model fees; background and scheduled work continues while the server runs.
- Paper and shadow accounts send no orders to a broker; live proposals require confirmation, and a global trading halt in effect while confirming remains in place.
- Reports distinguish input range, evaluation window, and actual equity curve dates so performance measurement start can be checked; coverage varies by market, data source, and connector.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install with `pip install vibe-trading-ai` in Python 3.11+ (<3.15), then follow [Quick Start](https://github.com/HKUDS/Vibe-Trading/blob/main/README.md) to choose a model and configure data sources, brokers, and notifications only as needed.
2. Ask research questions or run backtests from Web chat or the [interactive CLI and API guide](https://github.com/HKUDS/Vibe-Trading/blob/main/guides/cli-and-api.md), export reports, and inspect connector evidence with `vibe-trading connector list --evidence`.
3. Optionally run an [always-on server](https://github.com/HKUDS/Vibe-Trading/blob/main/guides/cli-and-api.md) for background tasks and notifications, and validate strategies in [Research Lab](https://github.com/HKUDS/Vibe-Trading/blob/main/guides/research-lab.md) before starting a Paper account.

### Review and sources

Star snapshot 42541 at 2026-12-23T04:00:19.216332Z, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-23 · commit](https://github.com/HKUDS/Vibe-Trading/commit/1164e30fa30e6cf906d87314fb8aad6e0dfcf464), expanding December 23 news with chat navigation, chart coverage, and paper account details. Licensing is not an admission criterion.

- [Official README](https://github.com/HKUDS/Vibe-Trading/blob/main/README.md)
- [Technical report](https://arxiv.org/abs/2611.24845)
- [CLI and API guide](https://github.com/HKUDS/Vibe-Trading/blob/main/guides/cli-and-api.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/HKUDS/Vibe-Trading/commit/1164e30fa30e6cf906d87314fb8aad6e0dfcf464) (2026-12-23T03:35:36Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T04:00:19.216332Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "vibe-trading",
    "name": "Vibe-Trading",
    "repository": "HKUDS/Vibe-Trading",
    "repo_node_id": "R_kgDOR2y1_A",
    "category": "data",
    "summary": {
      "zh-CN": "提供网页对话、CLI、REST API 与 MCP 的个人交易智能体，驱动行情图表、因子与滑点回测、模拟盘/影子账户及多智能体投研。",
      "en": "Personal trading agent with web chat, CLI, REST API, and MCP tools for price charting, factor/cost backtesting, paper/shadow accounts, and multi-agent Desk research."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T04:00:19.216332Z",
        "en": "2026-12-23T04:00:19.216332Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "个人交易智能体，以对话与 CLI 驱动投研、因子与回测、模拟盘/影子账户、组合管理及多智能体研究工作流。",
        "en": "A personal trading agent that drives research, factor and backtest workflows, paper and shadow accounts, portfolio management, and multi-agent Desk research via chat and CLI."
      },
      "source_url": "https://github.com/HKUDS/Vibe-Trading/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/HKUDS/Vibe-Trading/commit/1164e30fa30e6cf906d87314fb8aad6e0dfcf464",
        "occurred_at": "2026-12-23T03:35:36Z",
        "reviewed_at": "2026-12-23T04:00:19.216332Z",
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
        "url": "https://github.com/HKUDS/Vibe-Trading/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "finance-quant-research",
      "interfaces": [
        "cli",
        "web-ui",
        "http-api",
        "mcp-server"
      ],
      "capabilities": [
        "conversational-quant-backtesting",
        "factor-slippage-cost-analysis",
        "paper-and-shadow-portfolio-tracking",
        "multi-agent-desk-research",
        "persistent-investment-thesis-memory"
      ],
      "inputs": [
        "sql-tabular-data",
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "markdown",
        "pdf-document",
        "sql-tabular-data",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "vibe-trading connector list --evidence",
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "HKUDS/Vibe-Trading",
    "repo_node_id": "R_kgDOR2y1_A",
    "stargazers_count": 42541,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T04:00:19.216332Z",
    "source_url": "https://api.github.com/repos/HKUDS/Vibe-Trading"
  }
}
```

</details>
