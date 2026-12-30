# opcode

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[winfunc/opcode](https://github.com/winfunc/opcode)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 22496 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:41.786496Z |

## 中文

在桌面应用中管理 Claude Code 会话，恢复项目上下文，按系统提示和权限配置后台智能体，查看运行日志并导出按项目、模型和日期统计的用量。

从本地项目历史中找到上次讨论的任务，按时间线回到检查点。需要独立执行时，可以保存专用智能体，在后台运行并查看执行记录。

### 开始使用

先确保终端可以找到 `claude`。启动应用，从 `Projects` 选择项目和历史会话，再点 `Resume`。新建智能体时在 `CC Agents` 设置系统提示、模型和文件权限。通过 `Usage Dashboard` 导出统计。

[使用说明](https://github.com/winfunc/opcode/blob/c24004d3bbc910bd30b49d402daec254dac26ab2/README.md) · [构建清单](https://github.com/winfunc/opcode/blob/c24004d3bbc910bd30b49d402daec254dac26ab2/package.json)

### 环境与限制

需要 Claude Code CLI 和本地会话目录。源码构建要求 Rust 1.70+、Bun、Git 和系统依赖，文档列出 Windows 10/11、macOS 11+ 和 Ubuntu 20.04+。运行前核对写文件和联网权限。

### 收录依据

开发者可在同一界面中恢复智能体上下文、限定权限和核对执行记录。

[GitHub 快照来源](https://api.github.com/repos/winfunc/opcode)记录了 22,496 星，达到 1,000 星门槛。[2026-11-06 提交](https://github.com/winfunc/opcode/commit/c24004d3bbc910bd30b49d402daec254dac26ab2)合并与 Tauri 事件相关的修复请求 #488。

本次为文档复核，未安装或运行上游项目。

## English

Manage and resume Claude Code sessions in a desktop app, configure background agents with prompts and permissions, inspect run logs and export usage by project, model and date.

Find a task in local project history and return to a checkpoint on the timeline. For separate work, save a custom agent, run it in the background and inspect its execution history.

### Getting started

Ensure `claude` is on PATH. Open `Projects`, choose a project and session, then select `Resume`. In `CC Agents`, configure a prompt, model and file permissions. Export reports from `Usage Dashboard`.

[README](https://github.com/winfunc/opcode/blob/c24004d3bbc910bd30b49d402daec254dac26ab2/README.md) · [Build manifest](https://github.com/winfunc/opcode/blob/c24004d3bbc910bd30b49d402daec254dac26ab2/package.json)

### Requirements and limits

Requires the Claude Code CLI and local session data. Source builds need Rust 1.70+, Bun, Git and platform dependencies. The guide lists Windows 10/11, macOS 11+ and Ubuntu 20.04+. Review file and network permissions before launching an agent.

### Review and sources

Developers can resume an agent’s context, scope permissions and review execution records from one interface.

The [GitHub snapshot](https://api.github.com/repos/winfunc/opcode) recorded 22,496 stars, meeting the 1,000-star threshold. [Commit on 2026-11-06](https://github.com/winfunc/opcode/commit/c24004d3bbc910bd30b49d402daec254dac26ab2) — Merged pull request #488 concerning Tauri events.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:41.786496Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "opcode",
    "name": "opcode",
    "repository": "winfunc/opcode",
    "repo_node_id": "R_kgDOO-cEnA",
    "category": "development",
    "aliases": {"en": ["Claude Code session manager"], "zh-CN": ["Claude Code 会话管理器"]},
    "summary": {
      "zh-CN": "在桌面应用中管理 Claude Code 会话，恢复项目上下文，按系统提示和权限配置后台智能体，查看运行日志并导出按项目、模型和日期统计的用量。",
      "en": "Manage and resume Claude Code sessions in a desktop app, configure background agents with prompts and permissions, inspect run logs and export usage by project, model and date."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:41.786496Z",
        "en": "2026-12-30T04:00:41.786496Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "开发者可在同一界面中恢复智能体上下文、限定权限和核对执行记录。",
        "en": "Developers can resume an agent’s context, scope permissions and review execution records from one interface."
      },
      "source_url": "https://github.com/winfunc/opcode/blob/c24004d3bbc910bd30b49d402daec254dac26ab2/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-11-06T14:23:42Z",
        "url": "https://github.com/winfunc/opcode/commit/c24004d3bbc910bd30b49d402daec254dac26ab2",
        "reviewed_at": "2026-12-30T04:00:41.786496Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并与 Tauri 事件相关的修复请求 #488。",
          "en": "Merged pull request #488 concerning Tauri events."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/winfunc/opcode/blob/c24004d3bbc910bd30b49d402daec254dac26ab2/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/winfunc/opcode/blob/c24004d3bbc910bd30b49d402daec254dac26ab2/package.json"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/winfunc/opcode"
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
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "desktop-app"
      ],
      "capabilities": [
        "coding-session-management",
        "agent-configuration",
        "background-agent-execution",
        "checkpoint-restore",
        "usage-analytics",
        "mcp-server-management"
      ],
      "inputs": [
        "text",
        "natural-language-prompt",
        "json-yaml"
      ],
      "outputs": [
        "text",
        "sql-tabular-data"
      ],
      "platforms": [
        "windows",
        "macos",
        "linux"
      ],
      "callable_entrypoint": null,
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "winfunc/opcode",
    "repo_node_id": "R_kgDOO-cEnA",
    "stargazers_count": 22496,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:33.931885Z",
    "source_url": "https://api.github.com/repos/winfunc/opcode"
  }
}
```

</details>
