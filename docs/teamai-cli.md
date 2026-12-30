# teamai-cli

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/teamai-cli](https://github.com/Tencent/teamai-cli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6117 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

从团队 Git 仓库同步智能体技能、规则和审阅配置，统一开发会话的工具设置。

### 环境要求

示例环境为 Node.js, npm, Git。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/teamai-cli/blob/f589d61c1d072e3d809ee1edfc6cb0485a270efa/README.md)。

### 使用限制

默认只初始化当前工作区，用户级配置需指定 --scope user 并具备仓库访问权限。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/teamai-cli/blob/f589d61c1d072e3d809ee1edfc6cb0485a270efa/README.md#L81)，按示例准备输入和参数。入口为 `teamai init`。
2. 先用测试工作区初始化，核对下载的技能、规则及生效范围。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/teamai-cli)于 2026-12-30T14:29:14Z 记录 6117 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/Tencent/teamai-cli/commit/f589d61c1d072e3d809ee1edfc6cb0485a270efa)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Synchronize agent skills, rules and review settings from a shared Git repository into development sessions.

### Requirements

The example uses Node.js, npm, Git. See the [project guide at the reviewed revision](https://github.com/Tencent/teamai-cli/blob/f589d61c1d072e3d809ee1edfc6cb0485a270efa/README.md) for setup details.

### Limitations

Initialization defaults to the workspace. User-wide settings need --scope user and repository access.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/teamai-cli/blob/f589d61c1d072e3d809ee1edfc6cb0485a270efa/README.md#L81) to prepare the inputs and arguments for `teamai init`.
2. Initialize a test workspace and inspect which skills and rules were installed and where they apply.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/teamai-cli) snapshot at 2026-12-30T14:29:14Z recorded 6117 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/Tencent/teamai-cli/commit/f589d61c1d072e3d809ee1edfc6cb0485a270efa) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "teamai-cli",
    "name": "teamai-cli",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/teamai-cli",
    "repo_node_id": "R_kgDOSNvMSw",
    "category": "ai",
    "summary": {
      "zh-CN": "从团队 Git 仓库同步智能体技能、规则和审阅配置，统一开发会话的工具设置。",
      "en": "Synchronize agent skills, rules and review settings from a shared Git repository into development sessions."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从团队 Git 仓库同步智能体技能、规则和审阅配置，统一开发会话的工具设置。",
        "en": "Synchronize agent skills, rules and review settings from a shared Git repository into development sessions."
      },
      "source_url": "https://github.com/Tencent/teamai-cli/blob/f589d61c1d072e3d809ee1edfc6cb0485a270efa/README.md#L81"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/teamai-cli/commit/f589d61c1d072e3d809ee1edfc6cb0485a270efa",
        "occurred_at": "2026-12-30T01:20:46Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/Tencent/teamai-cli/blob/f589d61c1d072e3d809ee1edfc6cb0485a270efa/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/teamai-cli/blob/f589d61c1d072e3d809ee1edfc6cb0485a270efa/README.md#L81"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/teamai-cli"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "team-skill-distribution",
        "agent-rule-sync"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "teamai init",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/teamai-cli",
    "stargazers_count": 6117,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/teamai-cli",
    "repo_node_id": "R_kgDOSNvMSw",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
