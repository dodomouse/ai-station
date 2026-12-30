# SuperClaude Framework

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[SuperClaude-Org/SuperClaude_Framework](https://github.com/SuperClaude-Org/SuperClaude_Framework)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 24035 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:30.937807Z |

## 中文

给 Claude Code 安装斜杠命令，把需求文档拆成实施计划，或按质量、性能和架构检查指定源码并生成报告。

用 `/sc:workflow` 读取产品需求，按阶段列出实现步骤。已有代码时，用 `/sc:analyze` 指定路径、分析深度和输出格式，缩小审查范围。

### 开始使用

准备 Claude Code、Python 3.10+ 和 pipx，依次运行 `pipx install superclaude`、`superclaude install`、`superclaude doctor`。在 Claude Code 中试用 `/sc:analyze src/components --focus quality --depth quick`，把路径换成要审查的目录。

[使用说明](https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/README.md) · [固定版本的 docs/user-guide/commands.md](https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/docs/user-guide/commands.md) · [构建清单](https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/pyproject.toml)

### 环境与限制

本次核对的 4.3.1 使用斜杠命令。旧说明中的 TypeScript 插件系统尚未在该版提供。MCP 集成按需安装，报告需结合项目测试复核。

### 收录依据

智能体可复用同一套指令生成计划，并按统一范围审查代码改动。

[GitHub 快照来源](https://api.github.com/repos/SuperClaude-Org/SuperClaude_Framework)记录了 24,035 星，达到 1,000 星门槛。[2026-12-18 提交](https://github.com/SuperClaude-Org/SuperClaude_Framework/commit/7fa81ae2d3f2166dd3235882de6fb92f15297c65)修复项目管理智能体对负数和布尔值令牌预算的校验。

本次为文档复核，未安装或运行上游项目。

## English

Add slash commands to Claude Code to turn requirements into implementation plans and inspect source code for quality, performance or architecture issues.

Use `/sc:workflow` to turn a product brief into phased work. For existing code, narrow `/sc:analyze` to a path, depth and output format.

### Getting started

With Claude Code, Python 3.10+ and pipx, run `pipx install superclaude`, `superclaude install` and `superclaude doctor`. In Claude Code, try `/sc:analyze src/components --focus quality --depth quick` with a directory from your project.

[README](https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/README.md) · [Pinned docs/user-guide/commands.md](https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/docs/user-guide/commands.md) · [Build manifest](https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/pyproject.toml)

### Requirements and limits

The reviewed 4.3.1 release uses slash commands. The TypeScript plugin system described in older material is unavailable in that release. MCP integrations are optional. Check recommendations against project tests.

### Review and sources

An agent can reuse the same commands to plan changes and review code with a consistent scope.

The [GitHub snapshot](https://api.github.com/repos/SuperClaude-Org/SuperClaude_Framework) recorded 24,035 stars, meeting the 1,000-star threshold. [Commit on 2026-12-18](https://github.com/SuperClaude-Org/SuperClaude_Framework/commit/7fa81ae2d3f2166dd3235882de6fb92f15297c65) — The project management agent now rejects negative and boolean token budget allocations.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:30.937807Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "superclaude-framework",
    "name": "SuperClaude Framework",
    "repository": "SuperClaude-Org/SuperClaude_Framework",
    "repo_node_id": "R_kgDOO_3pzw",
    "category": "development",
    "summary": {
      "zh-CN": "给 Claude Code 安装斜杠命令，把需求文档拆成实施计划，或按质量、性能和架构检查指定源码并生成报告。",
      "en": "Add slash commands to Claude Code to turn requirements into implementation plans and inspect source code for quality, performance or architecture issues."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:30.937807Z",
        "en": "2026-12-30T04:00:30.937807Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可复用同一套指令生成计划，并按统一范围审查代码改动。",
        "en": "An agent can reuse the same commands to plan changes and review code with a consistent scope."
      },
      "source_url": "https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/docs/user-guide/commands.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-18T14:35:49Z",
        "url": "https://github.com/SuperClaude-Org/SuperClaude_Framework/commit/7fa81ae2d3f2166dd3235882de6fb92f15297c65",
        "reviewed_at": "2026-12-30T04:00:30.937807Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复项目管理智能体对负数和布尔值令牌预算的校验。",
          "en": "The project management agent now rejects negative and boolean token budget allocations."
        }
      }
    ],
    "sources": [
      {
        "title": "docs/user-guide/commands.md",
        "url": "https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/docs/user-guide/commands.md"
      },
      {
        "title": "README.md",
        "url": "https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/README.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/pyproject.toml"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/SuperClaude-Org/SuperClaude_Framework"
      }
    ],
    "discovery": {
      "kind": "x_search",
      "domains": [
        "x_opensource"
      ],
      "x_sources": [
        "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      ]
    },
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "implementation-planning",
        "code-quality-analysis",
        "workflow-orchestration",
        "mcp-configuration"
      ],
      "inputs": [
        "natural-language-prompt",
        "markdown",
        "source-code"
      ],
      "outputs": [
        "markdown",
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "superclaude install --list",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "SuperClaude-Org/SuperClaude_Framework",
    "repo_node_id": "R_kgDOO_3pzw",
    "stargazers_count": 24035,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:23.594087Z",
    "source_url": "https://api.github.com/repos/SuperClaude-Org/SuperClaude_Framework"
  }
}
```

</details>
