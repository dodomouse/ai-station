# labs-molt

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/labs-molt](https://github.com/NVIDIA-NeMo/labs-molt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1453 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用智能体生成训练轨迹，将奖励反馈和分布式策略更新结合起来。

### 环境要求

示例环境为 Python, Ray, vLLM, NeMo AutoModel。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/labs-molt/blob/eebdb68fa43356a1e5e06cd3ef081af4cf941990/README.md)。

### 使用限制

数学示例需指定模型、智能体脚本和含 input 与 answer 字段的 JSONL 数据。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/labs-molt/blob/eebdb68fa43356a1e5e06cd3ef081af4cf941990/README.md#L164)，按示例准备输入和参数。入口为 `python3 -m molt.cli.train_rl_ray`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/labs-molt)于 2026-12-30T14:29:20Z 记录 1453 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA-NeMo/labs-molt/commit/eebdb68fa43356a1e5e06cd3ef081af4cf941990)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Collect agent rollouts and combine reward feedback with distributed policy updates.

### Requirements

The example uses Python, Ray, vLLM, NeMo AutoModel. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/labs-molt/blob/eebdb68fa43356a1e5e06cd3ef081af4cf941990/README.md) for setup details.

### Limitations

The math recipe requires a model, an agent script and JSONL records with input and answer fields.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/labs-molt/blob/eebdb68fa43356a1e5e06cd3ef081af4cf941990/README.md#L164) to prepare the inputs and arguments for `python3 -m molt.cli.train_rl_ray`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/labs-molt) snapshot at 2026-12-30T14:29:20Z recorded 1453 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA-NeMo/labs-molt/commit/eebdb68fa43356a1e5e06cd3ef081af4cf941990) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:52:12Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "labs-molt",
    "name": "labs-molt",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/labs-molt",
    "repo_node_id": "R_kgDOTCY05g",
    "category": "ai",
    "summary": {
      "zh-CN": "用智能体生成训练轨迹，将奖励反馈和分布式策略更新结合起来。",
      "en": "Collect agent rollouts and combine reward feedback with distributed policy updates."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:52:12Z",
        "en": "2026-12-30T14:52:12Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用智能体生成训练轨迹，将奖励反馈和分布式策略更新结合起来。",
        "en": "Collect agent rollouts and combine reward feedback with distributed policy updates."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/labs-molt/blob/eebdb68fa43356a1e5e06cd3ef081af4cf941990/README.md#L164"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/labs-molt/commit/eebdb68fa43356a1e5e06cd3ef081af4cf941990",
        "occurred_at": "2026-12-30T13:18:36Z",
        "reviewed_at": "2026-12-30T14:52:12Z",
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
        "url": "https://github.com/NVIDIA-NeMo/labs-molt/blob/eebdb68fa43356a1e5e06cd3ef081af4cf941990/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/labs-molt/blob/eebdb68fa43356a1e5e06cd3ef081af4cf941990/README.md#L164"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/labs-molt"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "agentic-reinforcement-learning",
        "distributed-rollouts"
      ],
      "inputs": [
        "json-yaml",
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python3 -m molt.cli.train_rl_ray",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/labs-molt",
    "stargazers_count": 1453,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/labs-molt",
    "repo_node_id": "R_kgDOTCY05g",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
