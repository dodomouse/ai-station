# ms-agent

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[modelscope/ms-agent](https://github.com/modelscope/ms-agent)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4453 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

把智能体任务嵌入 Python 脚本，也能在终端和网页工作区查看执行过程。

### 环境要求

示例环境为 Python 3.10+, ms-agent。安装与配置参见[对应版本的项目说明](https://github.com/modelscope/ms-agent/blob/72f87e1bad39fd77b756833319cc3b252e9cd8ae/README.md)。

### 使用限制

WebUI 另需 Python 3.12 以上、Node.js 22.22.0 以上和 pnpm 10.17.1。

### 开始使用

1. 打开[上游用法](https://github.com/modelscope/ms-agent/blob/72f87e1bad39fd77b756833319cc3b252e9cd8ae/README.md#L326)，按示例准备输入和参数。入口为 `await agent.run`。
2. 先给智能体一个只读任务，对照工具调用记录检查最终回答。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/modelscope/ms-agent)于 2026-12-30T14:29:16Z 记录 4453 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/modelscope/ms-agent/commit/72f87e1bad39fd77b756833319cc3b252e9cd8ae)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Embed agent tasks in Python scripts and monitor execution from a terminal or browser workspace.

### Requirements

The example uses Python 3.10+, ms-agent. See the [project guide at the reviewed revision](https://github.com/modelscope/ms-agent/blob/72f87e1bad39fd77b756833319cc3b252e9cd8ae/README.md) for setup details.

### Limitations

The WebUI additionally needs Python 3.12+, Node.js 22.22.0+ and pnpm 10.17.1.

### Getting started

1. Follow the [upstream example](https://github.com/modelscope/ms-agent/blob/72f87e1bad39fd77b756833319cc3b252e9cd8ae/README.md#L326) to prepare the inputs and arguments for `await agent.run`.
2. Start with a read-only task and trace the final answer back to the tool calls.

### Review and sources

The [GitHub API](https://api.github.com/repos/modelscope/ms-agent) snapshot at 2026-12-30T14:29:16Z recorded 4453 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/modelscope/ms-agent/commit/72f87e1bad39fd77b756833319cc3b252e9cd8ae) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ms-agent",
    "name": "ms-agent",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "modelscope/ms-agent",
    "repo_node_id": "R_kgDOKC7Frw",
    "category": "ai",
    "summary": {
      "zh-CN": "把智能体任务嵌入 Python 脚本，也能在终端和网页工作区查看执行过程。",
      "en": "Embed agent tasks in Python scripts and monitor execution from a terminal or browser workspace."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把智能体任务嵌入 Python 脚本，也能在终端和网页工作区查看执行过程。",
        "en": "Embed agent tasks in Python scripts and monitor execution from a terminal or browser workspace."
      },
      "source_url": "https://github.com/modelscope/ms-agent/blob/72f87e1bad39fd77b756833319cc3b252e9cd8ae/README.md#L326"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/modelscope/ms-agent/commit/72f87e1bad39fd77b756833319cc3b252e9cd8ae",
        "occurred_at": "2026-12-29T21:15:34Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/modelscope/ms-agent/blob/72f87e1bad39fd77b756833319cc3b252e9cd8ae/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/modelscope/ms-agent/blob/72f87e1bad39fd77b756833319cc3b252e9cd8ae/README.md#L326"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/modelscope/ms-agent"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "python-sdk",
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "agent-execution",
        "web-workspace"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "await agent.run",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "modelscope/ms-agent",
    "stargazers_count": 4453,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/modelscope/ms-agent",
    "repo_node_id": "R_kgDOKC7Frw",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
