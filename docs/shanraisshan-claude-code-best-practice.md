# Claude Code Best Practice

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 73675 |
| 评估时间 / Evaluated at | 2026-12-19T04:00:08.175984Z |

## 中文

Claude Code Best Practice 汇集 Claude Code 的最佳实践与可直接使用的 agents、commands、skills、hooks 和 MCP 配置，目标是从「氛围编码」走向「智能体工程」，让编码智能体按可复用的工程流程工作。

它帮助编码智能体完成软件工程任务：在写代码前澄清需求，拆分计划，按 TDD 与代码审查等流程执行。

### 主要功能

- 以表格整理 Claude Code 的 Subagents、Commands、Skills、Workflows、Hooks、MCP Servers、Plugins、Settings、Status Line、Memory、Checkpointing、Sessions、Context Window、CLI 启动参数等概念及对应路径（如 `.claude/agents/<name>.md`、`.claude/skills/<name>/SKILL.md`）。
- 给出 Command → Agent → Skill 的编排工作流与 `/weather-orchestrator` 等可运行示例。
- 收录开发工作流（Research → Plan → Execute → Review → Ship），以及子智能体、并行任务、代码审查、定时与计划任务等模式。
- 列出 Hot 功能（Ultrareview、Eval Builder、Devcontainers、Auto Mode、Agent Teams、Scheduled Tasks 等），其中多项标注为 beta。

### 环境要求

- 使用这些实践需要相应的编码智能体与命令行工具；README 示例以 `claude` 命令和 Claude Code 为主。
- 配置落在仓库 `.claude/` 目录与 `CLAUDE.md`、`AGENTS.md`、`.mcp.json` 等文件中；具体权限、模型与沙箱按所用智能体配置。
- 仓库提供 devcontainer 支持，但 README 未把容器列为使用全部内容的前提。

### 使用限制

- README 中多项功能标记为 beta，能力可能变化；文档以实践与示例为主，不等于上游软件运行验证。
- 部分条目链接到外部官方指南或第三方仓库，需按各自来源核对。
- 本次为文档复核，未安装或运行 Claude Code 及相关插件。

### 开始使用

1. 按仓库 README 的 How to Use 与 Concepts 表格，选择需要的 agent/command/skill 概念及对应路径。
2. 按[官方 Claude Code 文档](https://code.claude.com/docs)在项目中配置 `.claude/` 目录与相关设置。
3. 运行 README 示例（如 `claude` 后执行 `/weather-orchestrator`）体验 Command → Agent → Skill 编排。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-19T04:00:08.175984Z 的快照，总 Star 达到 ≥1000 条件。

近期活动：[2026-12-19 · commit](https://github.com/shanraisshan/claude-code-best-practice/commit/a76b0b820f85908d2ca0010340c0fb04f947aef4)，新增 skill collections 变更日志条目，位于复核窗口内。

本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

- [Official README](https://github.com/shanraisshan/claude-code-best-practice/blob/main/README.md)

## English

Claude Code Best Practice is a collection of Claude Code best practices and ready-to-use agents, commands, skills, hooks, and MCP configurations, aiming to move from vibe coding to agentic engineering with reusable engineering workflows.

It helps coding agents complete software engineering tasks: clarify intent before coding, break work into plans, and follow workflows such as TDD and code review.

### Features

- Organizes Claude Code concepts and file paths in a table: Subagents, Commands, Skills, Workflows, Hooks, MCP Servers, Plugins, Settings, Status Line, Memory, Checkpointing, Sessions, Context Window, and CLI startup flags (e.g. `.claude/agents/<name>.md`, `.claude/skills/<name>/SKILL.md`).
- Provides a Command → Agent → Skill orchestration workflow with runnable examples such as `/weather-orchestrator`.
- Covers development workflows (Research → Plan → Execute → Review → Ship) and patterns for subagents, parallel tasks, code review, and scheduled tasks.
- Lists Hot features (Ultrareview, Eval Builder, Devcontainers, Auto Mode, Agent Teams, Scheduled Tasks, and more), several marked beta.

### Requirements

- Using these practices requires the corresponding coding agent and CLI; the README examples center on the `claude` command and Claude Code.
- Configuration lives in `.claude/` plus `CLAUDE.md`, `AGENTS.md`, `.mcp.json`, and similar files. Permissions, models, and sandboxing depend on the agent in use.
- The repository offers devcontainer support, but the README does not make containers a prerequisite for all content.

### Limitations

- Several features are marked beta in the README and may change; the material is practices and examples, not runtime validation of upstream software.
- Some entries link to external official guides or third-party repositories and must be checked against those sources.
- This is a documentation review; Claude Code and the plugins were not installed or run.

### Getting started

1. Follow the README How to Use and Concepts table to pick the needed agent/command/skill concepts and paths.
2. Configure `.claude/` and related settings per the [official Claude Code docs](https://code.claude.com/docs).
3. Run a README example such as `claude` followed by `/weather-orchestrator` to try the Command → Agent → Skill orchestration.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-19T04:00:08.175984Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-19 · commit](https://github.com/shanraisshan/claude-code-best-practice/commit/a76b0b820f85908d2ca0010340c0fb04f947aef4), adding a skill collections changelog entry, within the review window.

This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

- [Official README](https://github.com/shanraisshan/claude-code-best-practice/blob/main/README.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/shanraisshan/claude-code-best-practice/commit/a76b0b820f85908d2ca0010340c0fb04f947aef4) (2026-12-19T03:03:02Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-19T04:00:08.175984Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "shanraisshan-claude-code-best-practice",
    "name": "Claude Code Best Practice",
    "repository": "shanraisshan/claude-code-best-practice",
    "repo_node_id": "R_kgDOQM0_hQ",
    "category": "development",
    "summary": {
      "zh-CN": "汇集 Claude Code 最佳实践与可直接复用的子智能体、斜杠命令、技能、钩子及 MCP 工程工作流配置。",
      "en": "A collection of Claude Code best practices and ready-to-use agents, commands, skills, hooks, and MCP configurations for coding agents."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-19T04:00:08.175984Z",
        "en": "2026-12-19T04:00:08.175984Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "汇集 Claude Code 最佳实践与可直接使用的 agents、commands、skills、hooks 和 MCP 配置，帮助编码智能体按工程流程完成任务。",
        "en": "A collection of Claude Code best practices and ready-to-use agents, commands, skills, hooks, and MCP configurations for coding agents."
      },
      "source_url": "https://github.com/shanraisshan/claude-code-best-practice/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/shanraisshan/claude-code-best-practice/commit/a76b0b820f85908d2ca0010340c0fb04f947aef4",
        "occurred_at": "2026-12-19T03:03:02Z",
        "reviewed_at": "2026-12-19T04:00:08.175984Z",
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
        "url": "https://github.com/shanraisshan/claude-code-best-practice/blob/main/README.md"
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
        "documentation-book"
      ],
      "capabilities": [
        "claude-code-workflow-templates",
        "subagent-command-skill-orchestration",
        "hook-and-mcp-configuration",
        "tdd-code-review-playbooks"
      ],
      "inputs": [
        "markdown",
        "json-yaml",
        "natural-language-prompt"
      ],
      "outputs": [
        "markdown",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "/weather-orchestrator",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "shanraisshan/claude-code-best-practice",
    "repo_node_id": "R_kgDOQM0_hQ",
    "stargazers_count": 73675,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-19T04:00:08.175984Z",
    "source_url": "https://api.github.com/repos/shanraisshan/claude-code-best-practice"
  }
}
```

</details>
