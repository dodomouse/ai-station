# Sellbird

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ethanplusai/sellbird](https://github.com/ethanplusai/sellbird)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 9913 |
| 评估时间 / Evaluated at | 2026-12-10T04:00:20.777442Z |

## 中文

Sellbird（原 Harvey）是运行在用户本机、并嵌入 Claude Code / Claude desktop / Codex 的开源外拓平台。它寻找可能需要你产品的公司、定位决策人、核验邮箱、撰写个性化冷邮件、发送并处理回复；默认所有外发内容都需人工批准。

它帮助 AI 完成客户发现、信号研究、邮箱验证、邮件撰写与发送、回复分类等一组具体销售任务，可在智能体会话中以卡片形式汇报进度。

### 主要功能

- 发现公司与购买信号：默认从 OpenStreetMap 免费查找企业，也可选付费数据源；读取公司官网判断 buying signal（如无在线预约、正在投放广告、招聘某岗位），此步不调用模型、无费用。
- 找人与核验：从公司自有页面找出负责人或经理（每家公司最多两人）；学习邮箱格式并验证地址，标记为 verified、risky、guess 或 invalid，只向可送达地址发送。
- 撰写与发送：按研究结果生成简短邮件序列，从 Gmail、Microsoft 365 或 SMTP 邮箱在每日限额与办公时间内发送。
- 回复处理：阅读每封回复、起草应答、搁置自动回复、立即尊重退订，把不宜自行回复的邮件交回用户。
- 智能体内集成：`sellbird connect` 一次接入 Claude Code、Claude desktop 与 Codex；智能体获得受限密钥、记录每次调用并可被一键切断；审批、发送、购买与恢复始终由用户在应用中点击完成。
- 仪表盘与导出：Today、Outbound、Inbound、People、Calendar、Numbers 等页面展示进度；`sellbird export` 可导出 CSV 供序列工具使用。

### 环境要求

- 必需：Python 3.11 或更新版本（macOS 自带 3.9 时需先 `brew install python@3.13`）；Claude Pro/Max 且 CLI 已 `claude login`，或 ChatGPT 计划与 Codex CLI（模型和发送不再单独按 token 计费）。
- 发送所需：一个发信邮箱，推荐独立发送域名上的 Google Workspace，Microsoft 365 与 SMTP 亦可用；README 建议先做邮箱预热。
- 按数据源配置的凭据：地址核验需邮件验证服务（README 推荐 Reoon 免费额度 600 次/月，发往 Microsoft 365/Google Workspace 域名时另推荐 ZeroBounce）；企业查找默认免费，数据不足时才按需选付费源（如 DataForSEO 约 $0.37/千条、$1 试用，Hunter 每月 25 次免费）。`sellbird recommended` 会列出每类推荐服务。
- 可选：Linux 上可用 Docker 运行；TrulyInbox 等预热/核验服务为推荐而非必需。

### 使用限制

- 使用 Claude Pro/Max 或 ChatGPT+Codex 订阅额度，不提供模型 API 密钥计费；README 说明 Sellbird 会自我限流以留出人工工作空间。
- 浏览器中的 ChatGPT 与 claude.ai 无法访问本机，需改用 Codex 接入。
- 未验证的邮箱地址只是猜测且绝不会发送；默认所有外发邮件在 Outbox 等待批准，开启 autopilot 后仍会拦截含未填占位符、禁用词、过长、额外链接或不可送达地址的邮件，以及链接非自有域名或引用 Sellbird 自身指令的邮件。
- 配置与数据存放于 SELLBIRD_HOME、检出目录或用户数据目录（macOS `~/Library/Application Support/sellbird`、Windows `%APPDATA%\sellbird`、Linux `~/.local/share/sellbird`）。
- 许可为 AGPL-3.0（0.3.x 及更早的 Harvey 版本为 MIT）。

### 开始使用

1. 克隆仓库并运行 `claude`，对 Claude Code 说 “set up Sellbird for me”，由仓库的 `CLAUDE.md` 引导检查环境、安装缺失项并提出所需配置。
2. 或手动操作：用 Python 3.13 建虚拟环境并 `pip install -e .`，复制 `.env.example` 为 `.env` 填入凭据，运行 `sellbird train https://your-company.com` 让系统从官网学习产品。
3. 执行 `sellbird signals --confirm free` 确认目标信号，`sellbird discover` 免费查找企业，然后 `sellbird dashboard` 打开面板、`sellbird run` 启动循环。
4. 运行 `sellbird connect` 把 Sellbird 接入 Claude Code、Claude desktop 与 Codex，之后可在会话中询问 “What needs me?” 查看卡片。

### 收录与来源

AI 任务用途、功能、环境与限制依据官方 README 核对。Star 为 2026-12-10T04:00:20Z 的 GitHub API 快照（9913），达到总量 ≥1,000 条件；近 1 个日历月 Star 净增缺少基线，未作为依据。

近期活动：[2026-12-04 · commit](https://github.com/ethanplusai/sellbird/commit/6b118c61ce5a855268708a26264b0288fe2ee258)。

本次为文档复核，未安装或运行上游项目；上述提交只证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/ethanplusai/sellbird/blob/main/README.md)
- [How Sellbird works](https://github.com/ethanplusai/sellbird/blob/main/docs/how-it-works.md)

## English

Sellbird (formerly Harvey) is an open-source outreach platform that runs on your own machine and inside Claude Code, Claude desktop, and Codex. It finds companies that need what you sell, identifies the decision maker, verifies the email address, writes a personal cold email, sends it, and handles replies; by default nothing goes out until you approve it.

It helps AI complete a concrete set of sales tasks—discovery, signal research, email verification, drafting, sending, and reply triage—and reports progress as cards inside an agent chat.

### Features

- Discovery and buying signals: find businesses free on OpenStreetMap or via a paid source, then read each company's own website for confirmed signals such as no online booking, running ads, or a relevant job opening; this step makes no model calls and costs nothing.
- People and verification: find the owner or manager named on the company's own pages (at most two per company), learn the email pattern, and verify one address, marking it verified, risky, guess, or invalid; only deliverable addresses are sent to.
- Writing and sending: generate a short sequence per person from what was found, then send from Gmail, Microsoft 365, or SMTP within daily limits and office hours.
- Reply handling: read every reply, draft an answer, set auto-replies aside, honor opt-outs immediately, and hand back anything it should not answer alone.
- In-agent integration: `sellbird connect` wires up Claude Code, Claude desktop, and Codex once; the agent gets a limited key, logs every call, and can be cut off with a switch, while approving, sending, buying, and resuming always require user clicks in the app.
- Dashboard and export: Today, Outbound, Inbound, People, Calendar, and Numbers screens show status; `sellbird export` writes a sequencer-ready CSV.

### Requirements

- Required: Python 3.11 or newer (on macOS, which ships 3.9, run `brew install python@3.13` first); Claude Pro or Max with the CLI signed in via `claude login`, or a ChatGPT plan with the Codex CLI. Model use runs on those subscriptions rather than per-token API billing.
- For sending: a mailbox, ideally Google Workspace on a separate sending domain; Microsoft 365 and SMTP also work. The README recommends warming up the mailbox first.
- Credentials by data source: address checking needs an email verifier (the README suggests Reoon's free tier of 600 checks/month and also ZeroBounce for Microsoft 365 or Google Workspace domains). Business discovery is free by default; paid sources are optional (for example DataForSEO at about $0.37 per 1,000 with $1 to try, and Hunter with 25 free searches/month). `sellbird recommended` lists one recommended service per job.
- Optional: on Linux it can run with Docker; warmup and verification services such as TrulyInbox are recommendations, not hard requirements.

### Limitations

- It uses an existing Claude Pro/Max or ChatGPT+Codex subscription instead of model API keys; the README says Sellbird throttles itself to leave room for manual work.
- Browser-based ChatGPT and claude.ai cannot reach a local machine, so use Codex for those plans.
- Unverified addresses are guesses and are never sent. By default every outgoing email waits in the Outbox for approval; even with autopilot on, the pre-send check rejects unfilled merge tags, banned phrases, overlong emails, extra links, and undeliverable addresses, and holds back emails linking to domains you do not own or quoting Sellbird's own instructions.
- Configuration and data live in `SELLBIRD_HOME`, the checkout folder, or the user data folder (macOS `~/Library/Application Support/sellbird`, Windows `%APPDATA%\sellbird`, Linux `~/.local/share/sellbird`).
- The license is AGPL-3.0; Harvey releases up to 0.3.x were MIT.

### Getting started

1. Clone the repo and run `claude`, then say “set up Sellbird for me”; the repo's `CLAUDE.md` guides the environment check, installs what is missing, and asks for the needed configuration.
2. Or do it manually: create a virtual environment with Python 3.13 and `pip install -e .`, copy `.env.example` to `.env` and fill in credentials, then run `sellbird train https://your-company.com` to learn your product from your website.
3. Run `sellbird signals --confirm free` to confirm what makes a good prospect, `sellbird discover` to find businesses for free, then `sellbird dashboard` to open the panel and `sellbird run` to start the loop.
4. Run `sellbird connect` to add Sellbird to Claude Code, Claude desktop, and Codex, then ask “What needs me?” in the agent chat to see the card.

### Review and sources

The documented AI task use, features, requirements, and limitations were reviewed. The Star figure is a GitHub API snapshot at 2026-12-10T04:00:20Z (9913), meeting the total-Star threshold of 1,000; the one-calendar-month net-Star baseline is unavailable and was not used.

Recent activity: [2026-12-04 · commit](https://github.com/ethanplusai/sellbird/commit/6b118c61ce5a855268708a26264b0288fe2ee258).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/ethanplusai/sellbird/blob/main/README.md)
- [How Sellbird works](https://github.com/ethanplusai/sellbird/blob/main/docs/how-it-works.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/ethanplusai/sellbird/commit/6b118c61ce5a855268708a26264b0288fe2ee258) (2026-12-04T16:04:35Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-10T04:00:20.777442Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sellbird",
    "name": "Sellbird",
    "repository": "ethanplusai/sellbird",
    "repo_node_id": "R_kgDORkwLaw",
    "category": "ai",
    "summary": {
      "zh-CN": "运行在 Claude/Codex 智能体内的开源外拓平台，完成客户发现、邮箱核验、邮件撰写发送与回复处理。",
      "en": "An open-source outreach platform inside Claude/Codex agents that finds leads, verifies emails, writes and sends cold email, and handles replies."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-10T04:00:20.777442Z",
        "en": "2026-12-10T04:00:20.777442Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "运行在 Claude/Codex 智能体内的开源外拓平台，完成客户发现、邮箱核验、邮件撰写发送与回复处理。",
        "en": "An open-source outreach platform inside Claude/Codex agents that finds leads, verifies emails, writes and sends cold email, and handles replies."
      },
      "source_url": "https://github.com/ethanplusai/sellbird/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ethanplusai/sellbird/commit/6b118c61ce5a855268708a26264b0288fe2ee258",
        "occurred_at": "2026-12-04T16:04:35Z",
        "reviewed_at": "2026-12-10T04:00:20.777442Z",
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
        "url": "https://github.com/ethanplusai/sellbird/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "cli",
        "web-ui",
        "agent-skill"
      ],
      "capabilities": [
        "lead-and-signal-discovery",
        "email-deliverability-verification",
        "personalized-cold-email-sequences",
        "inbound-reply-triage",
        "claude-codex-agent-integration"
      ],
      "inputs": [
        "url-webpage",
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "text",
        "sql-tabular-data"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows",
        "docker"
      ],
      "callable_entrypoint": "sellbird connect",
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "ethanplusai/sellbird",
    "repo_node_id": "R_kgDORkwLaw",
    "stargazers_count": 9913,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-10T04:00:20.777442Z",
    "source_url": "https://api.github.com/repos/ethanplusai/sellbird"
  }
}
```

</details>
