# kda

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/kda](https://github.com/NVlabs/kda)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1991 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

让编程智能体优化 GPU 内核，独立评测程序检查数值结果并对比基线速度。

### 环境要求

示例环境为 Python, uv, KDA, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/kda/blob/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce/README.md)。

### 使用限制

内置任务针对 B200、GB200、B300 与 GB300，需为工作流配置智能体角色。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/kda/blob/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce/workflows/README.md#L28)，按示例准备输入和参数。入口为 `uv run python launcher/stage_cells.py`。
2. 先核对数值结果，再对照基线测量内核速度。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/kda)于 2026-12-30T14:29:20Z 记录 1991 Star，达到 1,000 Star 的收录门槛。[2026-12-24 的提交](https://github.com/NVlabs/kda/commit/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Have coding agents optimize GPU kernels and use an independent judge to verify correctness and speedup.

### Requirements

The example uses Python, uv, KDA, CUDA. See the [project guide at the reviewed revision](https://github.com/NVlabs/kda/blob/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce/README.md) for setup details.

### Limitations

Built-in tasks target B200, GB200, B300 and GB300 hardware. Assign the required agent roles for the workflow.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/kda/blob/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce/workflows/README.md#L28) to prepare the inputs and arguments for `uv run python launcher/stage_cells.py`.
2. Verify numerical results before benchmarking against the baseline.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/kda) snapshot at 2026-12-30T14:29:20Z recorded 1991 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-24](https://github.com/NVlabs/kda/commit/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "kda",
    "name": "kda",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/kda",
    "repo_node_id": "R_kgDOSa-qCQ",
    "category": "ai",
    "summary": {
      "zh-CN": "让编程智能体优化 GPU 内核，独立评测程序检查数值结果并对比基线速度。",
      "en": "Have coding agents optimize GPU kernels and use an independent judge to verify correctness and speedup."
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
        "zh-CN": "让编程智能体优化 GPU 内核，独立评测程序检查数值结果并对比基线速度。",
        "en": "Have coding agents optimize GPU kernels and use an independent judge to verify correctness and speedup."
      },
      "source_url": "https://github.com/NVlabs/kda/blob/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce/workflows/README.md#L28"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/kda/commit/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce",
        "occurred_at": "2026-12-24T03:09:25Z",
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
        "url": "https://github.com/NVlabs/kda/blob/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/kda/blob/0fdb470214e5ffe2e299f7b915c5a637dbbbd1ce/workflows/README.md#L28"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/kda"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "gpu-kernel-optimization",
        "automated-benchmarking"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code",
        "system-metrics"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "uv run python launcher/stage_cells.py",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVlabs/kda",
    "stargazers_count": 1991,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/kda",
    "repo_node_id": "R_kgDOSa-qCQ",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
