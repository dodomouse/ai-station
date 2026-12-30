# TextWorld

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/TextWorld](https://github.com/microsoft/TextWorld)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1480 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

生成文字冒险环境，使用文本命令训练并评估决策智能体。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/TextWorld/blob/2e28905245d3ece9a891b5a23b893ed1634b5b33/README.md)了解Python接口。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Python + TextWorld。

### 使用限制

环境版本、随机种子和仿真步长会影响轨迹，仿真结果不能直接证明实机表现。

### 开始使用

1. 参照 [`pip install textworld`](https://github.com/microsoft/TextWorld/blob/2e28905245d3ece9a891b5a23b893ed1634b5b33/README.md#L32) 核对所需文件和配置。
2. 固定初始条件，记录一次短回合的状态变化。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/TextWorld) 在 2026-12-30T14:30:54Z 记录了 1480 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-02T14:28:51Z · commit](https://github.com/microsoft/TextWorld/commit/2e28905245d3ece9a891b5a23b893ed1634b5b33)。

本次为文档复核，未安装或运行上游项目。

## English

Generate text adventures and evaluate agents through text commands.

### Features

- [Upstream reference](https://github.com/microsoft/TextWorld/blob/2e28905245d3ece9a891b5a23b893ed1634b5b33/README.md) · Python SDK
- **Inputs and outputs**　text → text

### Requirements

The example uses Python + TextWorld.

### Limitations

Environment version, seed and step size affect trajectories. Simulated results do not establish real-world performance.

### Getting started

1. Open the upstream instructions at [`pip install textworld`](https://github.com/microsoft/TextWorld/blob/2e28905245d3ece9a891b5a23b893ed1634b5b33/README.md#L32) and check the settings for that revision.
2. Fix the initial conditions and record state changes over a short episode.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/TextWorld) recorded 1480 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-02T14:28:51Z](https://github.com/microsoft/TextWorld/commit/2e28905245d3ece9a891b5a23b893ed1634b5b33).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "textworld",
    "name": "TextWorld",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/TextWorld",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzg3NzQ2NzY=",
    "category": "ai",
    "summary": {
      "zh-CN": "生成文字冒险环境，使用文本命令训练并评估决策智能体。",
      "en": "Generate text adventures and evaluate agents through text commands."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "生成文字冒险环境，使用文本命令训练并评估决策智能体。上游示例或接入说明见 pip install textworld。",
        "en": "Generate text adventures and evaluate agents through text commands. See pip install textworld in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/TextWorld/blob/2e28905245d3ece9a891b5a23b893ed1634b5b33/README.md#L32"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/TextWorld/commit/2e28905245d3ece9a891b5a23b893ed1634b5b33",
        "occurred_at": "2026-12-02T14:28:51Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/TextWorld/blob/2e28905245d3ece9a891b5a23b893ed1634b5b33/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/TextWorld/blob/2e28905245d3ece9a891b5a23b893ed1634b5b33/README.md#L32"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/TextWorld"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "generate-text-adventures-evaluate-agents-through-text-commands",
        "simulation-rollouts"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install textworld"
    }
  },
  "snapshot": {
    "full_name": "microsoft/TextWorld",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzg3NzQ2NzY=",
    "stargazers_count": 1480,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/TextWorld"
  }
}
```

</details>
