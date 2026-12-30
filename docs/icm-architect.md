# ICM Architect

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[RinDig/icm-architect](https://github.com/RinDig/icm-architect)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 10146 |
| 评估时间 / Evaluated at | 2026-12-09T04:04:12.886984Z |

## 中文

ICM Architect 是一个 Agent Skill，把任意流程、想法或问题设计成 ICM 工作区（用文件夹结构承载代理架构），也能将现有文件夹、仓库或笔记库重构为 ICM 工作区。它遵循开放的 Agent Skills 格式，只要代理会读取 SKILL.md，就能在 Codex、Gemini CLI、Hermes Agent、Claude Code、Cursor、GitHub Copilot 等工具中运行。

它帮助 AI 完成任务的方式是把结构化状态写进普通文件夹和 Markdown，使单个代理在正确时机读取正确文件，替代多代理编排代码；人也能打开文件夹直接查看系统状态。

### 主要功能

- Build 模式：从你对工作的描述中抽取已有结构（阶段、检查、稳定项与每次运行项），选择形式并搭建最小工作区。
- Restructure 模式：审计现有目录，把每个文件归类为 catalog / contract / factory / product / dead，提出迁移图供批准后迁移并校验。
- 用 sequence（编号步骤）、shelf（同形文件目录）、catalog（向下指路的小文件）组合出 Pipeline、Record library、Knowledge bundle、Context map、System map 等可嵌套形式。
- 每步以 check（人、脚本或小模型）收尾，并用 walk test 验证：无记忆的代理仅凭文件完成定位、行动与状态汇报。
- 产出为纯文件夹与 Markdown，入口文件 AGENTS.md；只认其他入口名的工具需加一行指针。

### 环境要求

- 必需：一个会读取 SKILL.md 的代理客户端；目录须保持名为 `icm-architect` 并放进该代理的 skills 目录（Codex/Gemini CLI 可用 `~/.agents/skills/`，Claude Code 用 `~/.claude/skills/`）。Gemini CLI 也可用 `gemini skills install` 加仓库 Git 地址安装。
- 可选：`scripts/` 为标准库 Python 3 脚本，用于链接与输入路径检查、把工作区画成交互图、生成索引、核对引文；没有 shell 的代理可以跳过。
- 凭据：该方法本身不依赖模型密钥或数据源凭据，按所用代理客户端自行配置。

### 使用限制

- 工作区依赖代理默认读取 AGENTS.md/SKILL.md，只认其他入口名的工具需要额外指针。
- 脚本是可选层，需要 Python 3 与 shell；无 shell 的代理无法使用绘图、索引与引文校验。
- Restructure 先给出迁移图等待批准，实际迁移前需人工审阅。
- walk test 的结论取决于工作区是否自描述；信息不足时校验会失败。

### 开始使用

1. 保持文件夹名为 `icm-architect`，按代理客户端放到对应 skills 目录。
2. 让代理执行 “ICM this”“structure this for agents” 或 “build me a workspace for X”。
3. 处理已有目录时进入 Restructure 模式：审计、分类、查看迁移图、确认后迁移，最后跑 walk test。
4. 可选：把 `scripts/` 复制到工作区的 `_tools/`，用 Python 3 做链接检查或生成交互图。

### 来源

近三个月活动：[2026-10-24 · commit](https://github.com/RinDig/icm-architect/commit/8bc2f5610d3843b3ffa31a142effe6b6337fef3c)（合并 PR #15）。Star 快照 10146，评估时间 2026-12-09T04:04:12Z。本次为文档复核，未安装或运行上游项目。

- [Official README](https://github.com/RinDig/icm-architect/blob/main/README.md)
- [Agent Skills](https://agentskills.io)
- [ICM paper](https://arxiv.org/abs/2603.16021)

## English

ICM Architect is an agent skill that designs any process, idea, or problem into an ICM workspace (folder structure as agent architecture), or restructures an existing folder, repo, or vault into one. It follows the open Agent Skills format, so it works in any agent that reads SKILL.md, including Codex, Gemini CLI, Hermes Agent, Claude Code, Cursor, and GitHub Copilot.

It supports AI tasks by putting structured state into plain folders and Markdown, so one agent can orient, act, and report status from the right files at the right moment instead of relying on multi-agent orchestration code. A person can open any folder to see system state.

### Features

- Build extracts the structure already present in your description, picks a form, and scaffolds the smallest workspace.
- Restructure audits an existing folder, classifies each file as catalog / contract / factory / product / dead, and proposes a migration map for approval before migrating and validating.
- Combines three primitives: sequence (numbered steps), shelf (a folder of same-shaped files), and catalog (a small file pointing down) into nestable forms such as Pipeline, Record library, Knowledge bundle, Context map, and System map.
- Ends every step at a check (person, script, or small model) and validates with a walk test: an agent with no memory must orient, act, and report status from the files alone.
- Produces plain folders and Markdown with AGENTS.md as the entry file; tools that look for another name get a one-line pointer.

### Requirements

- Required: an agent client that reads SKILL.md, with the folder kept named `icm-architect` inside that client's skills directory (`~/.agents/skills/` for Codex/Gemini CLI, `~/.claude/skills/` for Claude Code). Gemini CLI can also install from the repo Git URL with `gemini skills install`.
- Optional: `scripts/` are standard-library Python 3 tools for link/input checks, interactive graphs, index generation, and quote verification; agents without a shell can skip them.
- Credentials: the method itself needs no model key or data-source credential; configure those in your agent client as needed.

### Limitations

- Workspaces rely on agents reading AGENTS.md/SKILL.md by default; tools that look for another entry name need a pointer.
- Scripts are an optional layer requiring Python 3 and a shell; agents without a shell cannot use graphing, indexing, or quote checks.
- Restructure presents a migration map for approval; human review is needed before migration.
- The walk test only succeeds if the workspace is self-describing enough for a memoryless agent to orient.

### Getting started

1. Keep the folder named `icm-architect` and place it in your agent client's skills directory.
2. Ask the agent to “ICM this”, “structure this for agents”, or “build me a workspace for X”.
3. For an existing folder, use Restructure: audit, classify, review the migration map, confirm, then run the walk test.
4. Optional: copy `scripts/` into the workspace `_tools/` for Python 3 link checks or interactive graphs.

### Sources

Recent activity: [2026-10-24 · commit](https://github.com/RinDig/icm-architect/commit/8bc2f5610d3843b3ffa31a142effe6b6337fef3c) (PR #15 merge). Star snapshot 10146, evaluated at 2026-12-09T04:04:12Z. Documentation review; the upstream project was not installed or run.

- [Official README](https://github.com/RinDig/icm-architect/blob/main/README.md)
- [Agent Skills](https://agentskills.io)
- [ICM paper](https://arxiv.org/abs/2603.16021)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/RinDig/icm-architect/commit/8bc2f5610d3843b3ffa31a142effe6b6337fef3c) (2026-10-24T02:19:43Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-09T04:04:12.886984Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "icm-architect",
    "name": "ICM Architect",
    "repository": "RinDig/icm-architect",
    "repo_node_id": "R_kgDOTcgS0w",
    "category": "development",
    "summary": {
      "zh-CN": "遵循 Agent Skills 标准的文件夹架构设计技能（附 Python 校验脚本），将任务或既有目录构建/重构为自描述的 Markdown ICM 工作区。",
      "en": "Agent skill (SKILL.md) and Python stdlib checks that design or restructure tasks and repos into self-describing folder-and-Markdown ICM workspaces verified by walk tests."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-09T04:04:12.886984Z",
        "en": "2026-12-09T04:04:12.886984Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把流程或问题设计成 ICM 工作区的 Agent Skill，供读取 SKILL.md 的编码代理使用。",
        "en": "An agent skill that designs processes into an ICM workspace for agents that read SKILL.md."
      },
      "source_url": "https://github.com/RinDig/icm-architect/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/RinDig/icm-architect/commit/8bc2f5610d3843b3ffa31a142effe6b6337fef3c",
        "occurred_at": "2026-10-24T02:19:43Z",
        "reviewed_at": "2026-12-09T04:04:12.886984Z",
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
        "url": "https://github.com/RinDig/icm-architect/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "filesystem-agent-workspace-design",
        "repository-audit-and-restructuring",
        "self-describing-markdown-contracts",
        "memoryless-agent-walk-testing",
        "link-index-and-graph-validation"
      ],
      "inputs": [
        "natural-language-prompt",
        "markdown",
        "source-code"
      ],
      "outputs": [
        "markdown",
        "html-css"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "gemini skills install",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "RinDig/icm-architect",
    "repo_node_id": "R_kgDOTcgS0w",
    "stargazers_count": 10146,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-09T04:04:12.886984Z",
    "source_url": "https://api.github.com/repos/RinDig/icm-architect"
  }
}
```

</details>
