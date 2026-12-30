# agent-lightning

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/agent-lightning](https://github.com/microsoft/agent-lightning)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 19387 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

收集智能体执行轨迹，用训练后端优化策略或提示。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/agent-lightning/blob/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739/README.md)了解Python接口、命令行。
- **输入与输出**　文本 → 模型权重

### 环境要求

示例使用 Python + uv。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`uv sync`](https://github.com/microsoft/agent-lightning/blob/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739/README.md#L35) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/agent-lightning) 在 2026-12-30T14:29:26Z 记录了 19387 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T09:04:51Z · commit](https://github.com/microsoft/agent-lightning/commit/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739)。

本次为文档复核，未安装或运行上游项目。

## English

Collect agent traces and optimize policies or prompts using training backends.

### Features

- [Upstream reference](https://github.com/microsoft/agent-lightning/blob/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739/README.md) · Python SDK, CLI
- **Inputs and outputs**　text → weights

### Requirements

The example uses Python + uv.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`uv sync`](https://github.com/microsoft/agent-lightning/blob/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739/README.md#L35) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/agent-lightning) recorded 19387 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T09:04:51Z](https://github.com/microsoft/agent-lightning/commit/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "agent-lightning",
    "name": "agent-lightning",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/agent-lightning",
    "repo_node_id": "R_kgDOO9oTuQ",
    "category": "ai",
    "summary": {
      "zh-CN": "收集智能体执行轨迹，用训练后端优化策略或提示。",
      "en": "Collect agent traces and optimize policies or prompts using training backends."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "收集智能体执行轨迹，用训练后端优化策略或提示。上游示例或接入说明见 uv sync。",
        "en": "Collect agent traces and optimize policies or prompts using training backends. See uv sync in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/agent-lightning/blob/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739/README.md#L35"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/agent-lightning/commit/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739",
        "occurred_at": "2026-12-18T09:04:51Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/agent-lightning/blob/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/agent-lightning/blob/3c7741de4d2e5cc67878c28ac2b1f9729bd2b739/README.md#L35"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/agent-lightning"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "collect-agent-traces-optimize-policies-or-prompts-using-training-backends",
        "model-training"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "uv sync"
    }
  },
  "snapshot": {
    "full_name": "microsoft/agent-lightning",
    "repo_node_id": "R_kgDOO9oTuQ",
    "stargazers_count": 19387,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/agent-lightning"
  }
}
```

</details>
