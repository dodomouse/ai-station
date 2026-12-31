# Noodle

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[poteto/noodle](https://github.com/poteto/noodle)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3185 |
| 评估时间 / Evaluated at | 2026-12-31T05:59:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:56:11Z |

## 中文

### 主要功能

把待办事项分配给编码智能体，在独立的 Git 工作树中执行任务，并通过本地面板查看队列和提交。

调度技能读取项目状态并生成任务单，执行技能根据项目规则改代码、跑检查并提交。可为不同阶段指定模型和并发数。

### 环境与限制

需要 Git 和至少一个已配置的智能体命令行工具，如 Codex 或 Claude Code。执行任务会创建分支和工作树，并可能合并改动。[Issue #21](https://github.com/poteto/noodle/issues/21) 报告 v0.1.5 的 supervised 模式可能直接合并。先在临时项目中核实当前版本的审批行为。

### 开始使用

macOS 可用 `brew install poteto/tap/noodle` 安装。按[配置指南](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/INSTALL.md)准备 `.noodle.toml`、待办适配器以及 schedule 和 execute 两项技能。先用 `noodle schema orders` 检查任务单格式。在允许创建分支的测试仓库中运行 `noodle start`，另开终端用 `noodle status` 查看状态。

[示例与用法](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/getting-started.md) · [README](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/README.md)

### 收录与来源

发现来源为[@libhhv 的帖子](https://x.com/libhhv/status/2137916304212574469)。[GitHub API](https://api.github.com/repos/poteto/noodle) 在 2026-12-31T05:56:11Z 记录了 3,185 Star，达到 1,000 Star 门槛。[2026-12-30 · Issue](https://github.com/poteto/noodle/issues/34)在近三个日历月内。Issue #34 报告了 Claude 工具进度消息在事件流中被误标为错误的现象。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Schedule coding agents from a backlog, run tasks in separate Git worktrees and review queues and commits in a local dashboard.

A scheduling skill reads project state and writes orders. Execution skills edit, test and commit changes using project instructions. Configure model routing and concurrency for the workload.

### Requirements and limitations

Requires Git and a configured agent CLI such as Codex or Claude Code. Tasks create branches and worktrees and may merge changes. [Issue #21](https://github.com/poteto/noodle/issues/21) reports automatic merges in supervised mode on v0.1.5. Test approval behavior in a disposable project with the version you plan to use.

### Getting started

On macOS, install with `brew install poteto/tap/noodle`. Follow the [setup guide](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/INSTALL.md) to prepare `.noodle.toml`, the backlog adapter and the schedule and execute skills. Inspect the order format with `noodle schema orders`. In a test repository where branch creation is allowed, run `noodle start` and check `noodle status` in another terminal.

[Usage reference](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/getting-started.md) · [README](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/README.md)

### Review and sources

Found through [@libhhv’s post](https://x.com/libhhv/status/2137916304212574469). The [GitHub API](https://api.github.com/repos/poteto/noodle) reported 3,185 stars at 2026-12-31T05:56:11Z, meeting the 1,000-star threshold. The [issue on 2026-12-30](https://github.com/poteto/noodle/issues/34) falls within the three-month review window. Issue #34 reports Claude tool progress messages appearing as errors in the event feed. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:59:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "noodle",
    "name": "Noodle",
    "repository": "poteto/noodle",
    "repo_node_id": "R_kgDORV0Jog",
    "category": "ai",
    "summary": {
      "zh-CN": "把待办事项分配给编码智能体，在独立的 Git 工作树中执行任务，并通过本地面板查看队列和提交。",
      "en": "Schedule coding agents from a backlog, run tasks in separate Git worktrees and review queues and commits in a local dashboard."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:59:36Z",
        "en": "2026-12-31T05:59:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "调度技能读取项目状态并生成任务单，执行技能根据项目规则改代码、跑检查并提交。可为不同阶段指定模型和并发数。",
        "en": "A scheduling skill reads project state and writes orders. Execution skills edit, test and commit changes using project instructions. Configure model routing and concurrency for the workload."
      },
      "source_url": "https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/getting-started.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/poteto/noodle/issues/34",
        "occurred_at": "2026-12-30T19:56:45Z",
        "reviewed_at": "2026-12-31T05:59:36Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #34 报告了 Claude 工具进度消息在事件流中被误标为错误的现象。",
          "en": "Issue #34 reports Claude tool progress messages appearing as errors in the event feed."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/README.md"
      },
      {
        "title": "docs/getting-started.md",
        "url": "https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/getting-started.md"
      },
      {
        "title": "INSTALL.md",
        "url": "https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/INSTALL.md"
      },
      {
        "title": "docs/reference/configuration.md",
        "url": "https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/reference/configuration.md"
      },
      {
        "title": "21",
        "url": "https://github.com/poteto/noodle/issues/21"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/poteto/noodle"
      },
      {
        "title": "发现来源 / Discovery",
        "url": "https://x.com/libhhv/status/2137916304212574469"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "cli",
        "web-ui",
        "agent-skill"
      ],
      "capabilities": [
        "agent-orchestration",
        "task-scheduling",
        "coding-agents",
        "git-worktrees"
      ],
      "inputs": [
        "markdown",
        "source-code"
      ],
      "outputs": [
        "git-diff",
        "json-yaml",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "noodle start",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "poteto/noodle",
    "stargazers_count": 3185,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/poteto/noodle",
    "repo_node_id": "R_kgDORV0Jog",
    "last_success_at": "2026-12-31T05:56:11Z"
  }
}
```

</details>
