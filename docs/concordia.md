# concordia

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/concordia](https://github.com/google-deepmind/concordia)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2040 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

设置模拟社会环境，记录生成式智能体之间的多轮互动。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/concordia/blob/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d/README.md)了解Python接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Python + Concordia + LLM。

### 使用限制

模型和工具需要分别配置权限。先限制可调用的工具，再检查执行记录。

### 开始使用

1. 参照 [`pip install gdm-concordia`](https://github.com/google-deepmind/concordia/blob/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d/README.md#L79) 核对所需文件和配置。
2. 先让智能体完成一个可人工核对的小任务，逐步检查工具返回值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/concordia) 在 2026-12-30T14:30:46Z 记录了 2040 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T20:16:46Z · commit](https://github.com/google-deepmind/concordia/commit/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d)。

本次为文档复核，未安装或运行上游项目。

## English

Configure social simulations and record interactions between generative agents.

### Features

- [Upstream reference](https://github.com/google-deepmind/concordia/blob/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d/README.md) · Python SDK
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Python + Concordia + LLM.

### Limitations

Models and tools require separate permissions. Limit the tool set and inspect the execution trace.

### Getting started

1. Open the upstream instructions at [`pip install gdm-concordia`](https://github.com/google-deepmind/concordia/blob/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d/README.md#L79) and check the settings for that revision.
2. Start with a task you can verify by hand and inspect each tool result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/concordia) recorded 2040 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T20:16:46Z](https://github.com/google-deepmind/concordia/commit/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "concordia",
    "name": "concordia",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/concordia",
    "repo_node_id": "R_kgDOKwNmEw",
    "category": "ai",
    "summary": {
      "zh-CN": "设置模拟社会环境，记录生成式智能体之间的多轮互动。",
      "en": "Configure social simulations and record interactions between generative agents."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "设置模拟社会环境，记录生成式智能体之间的多轮互动。上游示例或接入说明见 pip install gdm-concordia。",
        "en": "Configure social simulations and record interactions between generative agents. See pip install gdm-concordia in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/concordia/blob/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d/README.md#L79"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/concordia/commit/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d",
        "occurred_at": "2026-12-29T20:16:46Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google-deepmind/concordia/blob/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/concordia/blob/4e1d1429e39f1a7656e7b7ad1116ecd0569f167d/README.md#L79"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/concordia"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "configure-social-simulations-record-interactions-between-generative-agents",
        "agent-workflow-execution"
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
      "constraints": [],
      "callable_entrypoint": "pip install gdm-concordia"
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/concordia",
    "repo_node_id": "R_kgDOKwNmEw",
    "stargazers_count": 2040,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/concordia"
  }
}
```

</details>
