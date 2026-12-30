# Gym

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/Gym](https://github.com/NVIDIA-NeMo/Gym)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1466 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

让智能体在任务环境中执行操作，保存轨迹并用验证器给每次尝试评分。

### 环境要求

示例环境为 Python 3.13.14, uv, NeMo Gym。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/Gym/blob/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb/README.md)。

### 使用限制

使用 --no-serve 时需先启动相应环境，并为模型和验证器配置连接信息。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/Gym/blob/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb/README.md#L167)，按示例准备输入和参数。入口为 `gym eval run --no-serve`。
2. 选一个有参考答案的样本，保存逐项判定及分数，再检查汇总结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/Gym)于 2026-12-30T14:29:20Z 记录 1466 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA-NeMo/Gym/commit/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Run agents in task environments, retain trajectories and score individual attempts with verifiers.

### Requirements

The example uses Python 3.13.14, uv, NeMo Gym. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/Gym/blob/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb/README.md) for setup details.

### Limitations

Start the environment before using --no-serve and configure model and verifier connections.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/Gym/blob/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb/README.md#L167) to prepare the inputs and arguments for `gym eval run --no-serve`.
2. Start with a labeled case. Inspect its individual verdict and score before interpreting an aggregate.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/Gym) snapshot at 2026-12-30T14:29:20Z recorded 1466 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA-NeMo/Gym/commit/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:50:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gym",
    "name": "Gym",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/Gym",
    "repo_node_id": "R_kgDOPkKkWA",
    "category": "ai",
    "summary": {
      "zh-CN": "让智能体在任务环境中执行操作，保存轨迹并用验证器给每次尝试评分。",
      "en": "Run agents in task environments, retain trajectories and score individual attempts with verifiers."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:50:51Z",
        "en": "2026-12-30T14:50:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "让智能体在任务环境中执行操作，保存轨迹并用验证器给每次尝试评分。",
        "en": "Run agents in task environments, retain trajectories and score individual attempts with verifiers."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/Gym/blob/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb/README.md#L167"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/Gym/commit/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb",
        "occurred_at": "2026-12-30T10:20:18Z",
        "reviewed_at": "2026-12-30T14:50:51Z",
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
        "url": "https://github.com/NVIDIA-NeMo/Gym/blob/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/Gym/blob/6f9c92c031dfead0ceb04c0550d0b3baeb898bcb/README.md#L167"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/Gym"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "agent-task-evaluation",
        "trajectory-scoring"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "gym eval run --no-serve",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/Gym",
    "stargazers_count": 1466,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/Gym",
    "repo_node_id": "R_kgDOPkKkWA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
