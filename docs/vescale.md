# veScale

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[volcengine/veScale](https://github.com/volcengine/veScale)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1059 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

用 RaggedShard 表示不均匀张量分片，通过测试检查大模型并行训练的数据布局。

### 环境要求

示例环境为 PyTorch Distributed, pip。安装与配置参见[对应版本的项目说明](https://github.com/volcengine/veScale/blob/d9a2957b94647b0cf1e840fe32ee274d4eb930fc/README.md)。

### 使用限制

从仓库根目录安装依赖后运行测试，旧版实现位于 legacy 目录。

### 开始使用

1. 打开[上游用法](https://github.com/volcengine/veScale/blob/d9a2957b94647b0cf1e840fe32ee274d4eb930fc/docs/texts/quick-start.md#L28)，按示例准备输入和参数。入口为 `./scripts/run_test.sh`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/volcengine/veScale)于 2026-12-30T14:29:12Z 记录 1059 Star，达到 1,000 Star 的收录门槛。[2026-11-11 的提交](https://github.com/volcengine/veScale/commit/d9a2957b94647b0cf1e840fe32ee274d4eb930fc)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Represent uneven tensor partitions with RaggedShard and test distributed layouts for model training.

### Requirements

The example uses PyTorch Distributed, pip. See the [project guide at the reviewed revision](https://github.com/volcengine/veScale/blob/d9a2957b94647b0cf1e840fe32ee274d4eb930fc/README.md) for setup details.

### Limitations

Install dependencies and run tests from the repository root. The previous implementation lives in legacy.

### Getting started

1. Follow the [upstream example](https://github.com/volcengine/veScale/blob/d9a2957b94647b0cf1e840fe32ee274d4eb930fc/docs/texts/quick-start.md#L28) to prepare the inputs and arguments for `./scripts/run_test.sh`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/volcengine/veScale) snapshot at 2026-12-30T14:29:12Z recorded 1059 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-11](https://github.com/volcengine/veScale/commit/d9a2957b94647b0cf1e840fe32ee274d4eb930fc) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "vescale",
    "name": "veScale",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "volcengine/veScale",
    "repo_node_id": "R_kgDOLYUaaA",
    "category": "ai",
    "summary": {
      "zh-CN": "用 RaggedShard 表示不均匀张量分片，通过测试检查大模型并行训练的数据布局。",
      "en": "Represent uneven tensor partitions with RaggedShard and test distributed layouts for model training."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 RaggedShard 表示不均匀张量分片，通过测试检查大模型并行训练的数据布局。",
        "en": "Represent uneven tensor partitions with RaggedShard and test distributed layouts for model training."
      },
      "source_url": "https://github.com/volcengine/veScale/blob/d9a2957b94647b0cf1e840fe32ee274d4eb930fc/docs/texts/quick-start.md#L28"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/volcengine/veScale/commit/d9a2957b94647b0cf1e840fe32ee274d4eb930fc",
        "occurred_at": "2026-11-11T02:44:32Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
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
        "url": "https://github.com/volcengine/veScale/blob/d9a2957b94647b0cf1e840fe32ee274d4eb930fc/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/volcengine/veScale/blob/d9a2957b94647b0cf1e840fe32ee274d4eb930fc/docs/texts/quick-start.md#L28"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/volcengine/veScale"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "distributed-tensors",
        "ragged-sharding"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "./scripts/run_test.sh",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "volcengine/veScale",
    "stargazers_count": 1059,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/volcengine/veScale",
    "repo_node_id": "R_kgDOLYUaaA",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
