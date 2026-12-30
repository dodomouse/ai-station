# wshobson/agents

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[wshobson/agents](https://github.com/wshobson/agents)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 44267 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:41.786534Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:33.931885Z |

## 中文

面向 Claude Code、Codex CLI 和 OpenCode 等编程工具的插件集，可将 Markdown 角色、技能与命令转换为各工具可加载的文件，并用 plugin-eval 检查技能。

编程智能体可在引入 Python 测试技能前，先对技能目录做静态检查，按 Markdown 报告复核指令。

### 主要功能

适配器映射模型别名，并在目标工具支持时转换工具权限。贡献者可用 `make generate-all` 生成各版文件，再用 `make validate STRICT=1` 检查。

### 环境要求

在上游仓库根目录使用 uv。生成和校验目标还需 Make，加载技能需对应的编程工具。

### 使用限制

Codex 原生市场提供源技能，生成的 TOML 智能体需单独安装。快速评分不调用模型，无法验证技能在实际项目中的表现。

### 开始使用

运行 `uv run --project plugins/plugin-eval plugin-eval score plugins/python-development/skills/python-testing-patterns --depth quick`，查看该技能的静态评分和默认 Markdown 报告。

### 收录与来源

[2026-12-25 · Commit 6bd8827](https://github.com/wshobson/agents/commit/6bd882757248cbe78282d8625b61fec169bf3045) · 修订文档中关于 Cursor 加载插件方式的说明（#966）。

GitHub API 在 2026-12-30T04:00:33.931885Z 记录了 44267 Star，达到 1,000 Star 门槛。X 链接仅记录发现渠道。本次为文档复核，未安装或运行上游项目。

[README.md](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/README.md) · [Makefile](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/Makefile) · [plugins/plugin-eval/src/plugin_eval/cli.py](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/plugins/plugin-eval/src/plugin_eval/cli.py) · [GitHub API](https://api.github.com/repos/wshobson/agents) · [X 发现源 / Discovery 1](https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top) · [X 发现源 / Discovery 2](https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top)

## English

This plugin collection adapts Markdown agents, skills and commands for Claude Code, Codex CLI, OpenCode and other coding tools. Its plugin-eval CLI scores skill directories.

A coding agent can check a Python testing skill before adoption and review the instructions using the Markdown report.

### Features

Adapters map model aliases and translate tool permissions where supported. Contributors can generate files with `make generate-all` and check them with `make validate STRICT=1`.

### Requirements

Use uv from the upstream repository root. Generation and validation targets require Make. Loading skills requires the target coding tool.

### Limitations

The native Codex marketplace offers source skills. Generated TOML agents require separate installation. Quick scoring makes no model calls and cannot establish performance on a project.

### Getting started

Run `uv run --project plugins/plugin-eval plugin-eval score plugins/python-development/skills/python-testing-patterns --depth quick` to inspect the static score and default Markdown report for the testing skill.

### Review and sources

[2026-12-25 · Commit 6bd8827](https://github.com/wshobson/agents/commit/6bd882757248cbe78282d8625b61fec169bf3045) · Updated the remaining documentation references to how Cursor loads plugins (#966).

The GitHub API snapshot at 2026-12-30T04:00:33.931885Z recorded 44267 stars, meeting the 1,000-star threshold. X links record discovery only. This is a documentation review; the upstream software was not installed or run.

[README.md](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/README.md) · [Makefile](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/Makefile) · [plugins/plugin-eval/src/plugin_eval/cli.py](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/plugins/plugin-eval/src/plugin_eval/cli.py) · [GitHub API](https://api.github.com/repos/wshobson/agents) · [X 发现源 / Discovery 1](https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top) · [X 发现源 / Discovery 2](https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:41.786534Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "wshobson-agents",
    "name": "wshobson/agents",
    "repository": "wshobson/agents",
    "repo_node_id": "R_kgDOPSVUiA",
    "category": "development",
    "summary": {
      "zh-CN": "面向 Claude Code、Codex CLI 和 OpenCode 等编程工具的插件集，可将 Markdown 角色、技能与命令转换为各工具可加载的文件，并用 plugin-eval 检查技能。",
      "en": "This plugin collection adapts Markdown agents, skills and commands for Claude Code, Codex CLI, OpenCode and other coding tools. Its plugin-eval CLI scores skill directories."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:41.786534Z",
        "en": "2026-12-30T04:00:41.786534Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编程智能体可在引入 Python 测试技能前，先对技能目录做静态检查，按 Markdown 报告复核指令。",
        "en": "A coding agent can check a Python testing skill before adoption and review the instructions using the Markdown report."
      },
      "source_url": "https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/wshobson/agents/commit/6bd882757248cbe78282d8625b61fec169bf3045",
        "occurred_at": "2026-12-25T16:04:37Z",
        "reviewed_at": "2026-12-30T04:00:41.786534Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修订文档中关于 Cursor 加载插件方式的说明（#966）。",
          "en": "Updated the remaining documentation references to how Cursor loads plugins (#966)."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/README.md"
      },
      {
        "title": "Makefile",
        "url": "https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/Makefile"
      },
      {
        "title": "plugins/plugin-eval/src/plugin_eval/cli.py",
        "url": "https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/plugins/plugin-eval/src/plugin_eval/cli.py"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/wshobson/agents"
      },
      {
        "title": "X 发现源 / Discovery 1",
        "url": "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top"
      },
      {
        "title": "X 发现源 / Discovery 2",
        "url": "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "markdown-plugin-adaptation",
        "model-alias-mapping",
        "tool-permission-translation",
        "static-skill-scoring"
      ],
      "inputs": [
        "markdown",
        "source-code"
      ],
      "outputs": [
        "markdown",
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "uv run --project plugins/plugin-eval plugin-eval score plugins/python-development/skills/python-testing-patterns --depth quick",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "wshobson/agents",
    "repo_node_id": "R_kgDOPSVUiA",
    "stargazers_count": 44267,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:33.931885Z",
    "source_url": "https://api.github.com/repos/wshobson/agents"
  }
}
```

</details>
