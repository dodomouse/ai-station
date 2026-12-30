# SoL-Pi

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/SoL-Pi](https://github.com/NVlabs/SoL-Pi)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3776 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

为编程助手切换模型，另可安装多智能体协作模块来分配研究任务。

### 环境要求

示例环境为 Node.js 22.19+, Codex CLI。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/SoL-Pi/blob/9f549646f846df9a8c51980eaf0a399c31bc58d2/README.md)。

### 使用限制

codex 安装参数仅选择该客户端的切换模块，其他客户端和 swarm 需分别安装。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/SoL-Pi/blob/9f549646f846df9a8c51980eaf0a399c31bc58d2/README.md#L36)，按示例准备输入和参数。入口为 `./install.sh codex`。
2. 在临时工程中试做一项小改动，审阅差异并运行相关测试。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/SoL-Pi)于 2026-12-30T14:29:20Z 记录 3776 Star，达到 1,000 Star 的收录门槛。[2026-12-25 的提交](https://github.com/NVlabs/SoL-Pi/commit/9f549646f846df9a8c51980eaf0a399c31bc58d2)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Switch models in coding assistants and add a separate agent swarm module for research tasks.

### Requirements

The example uses Node.js 22.19+, Codex CLI. See the [project guide at the reviewed revision](https://github.com/NVlabs/SoL-Pi/blob/9f549646f846df9a8c51980eaf0a399c31bc58d2/README.md) for setup details.

### Limitations

The codex target selects its model switcher. Other clients and swarm support have distinct installation targets.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/SoL-Pi/blob/9f549646f846df9a8c51980eaf0a399c31bc58d2/README.md#L36) to prepare the inputs and arguments for `./install.sh codex`.
2. Try one small change in a scratch project, review the diff and run the relevant tests.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/SoL-Pi) snapshot at 2026-12-30T14:29:20Z recorded 3776 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-25](https://github.com/NVlabs/SoL-Pi/commit/9f549646f846df9a8c51980eaf0a399c31bc58d2) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sol-pi",
    "name": "SoL-Pi",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/SoL-Pi",
    "repo_node_id": "R_kgDOUMHwcA",
    "category": "ai",
    "summary": {
      "zh-CN": "为编程助手切换模型，另可安装多智能体协作模块来分配研究任务。",
      "en": "Switch models in coding assistants and add a separate agent swarm module for research tasks."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为编程助手切换模型，另可安装多智能体协作模块来分配研究任务。",
        "en": "Switch models in coding assistants and add a separate agent swarm module for research tasks."
      },
      "source_url": "https://github.com/NVlabs/SoL-Pi/blob/9f549646f846df9a8c51980eaf0a399c31bc58d2/README.md#L36"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/SoL-Pi/commit/9f549646f846df9a8c51980eaf0a399c31bc58d2",
        "occurred_at": "2026-12-25T11:37:55Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVlabs/SoL-Pi/blob/9f549646f846df9a8c51980eaf0a399c31bc58d2/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/SoL-Pi/blob/9f549646f846df9a8c51980eaf0a399c31bc58d2/README.md#L36"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/SoL-Pi"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "coding-agent-coordination",
        "model-switching"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "git-diff"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "./install.sh codex",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/SoL-Pi",
    "stargazers_count": 3776,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/SoL-Pi",
    "repo_node_id": "R_kgDOUMHwcA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
