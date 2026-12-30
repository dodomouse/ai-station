# nccl-tests

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/nccl-tests](https://github.com/NVIDIA/nccl-tests)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1728 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

测量多 GPU 集合通信带宽和延迟，检查分布式训练节点上的归约结果。

### 环境要求

示例环境为 CUDA, NCCL, Make。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/nccl-tests/blob/2aba2b06a8a90ef2d2c57daf5672c37889182b9c/README.md)。

### 使用限制

多进程 MPI 测试需单独启用 MPI 构建，并核对每个进程使用的 GPU 数。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/nccl-tests/blob/2aba2b06a8a90ef2d2c57daf5672c37889182b9c/README.md#L46)，按示例准备输入和参数。入口为 `./build/all_reduce_perf`。
2. 从小消息开始，逐步增加数据量，比较带宽和数值错误计数。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/nccl-tests)于 2026-12-30T14:29:20Z 记录 1728 Star，达到 1,000 Star 的收录门槛。[2026-12-16 的提交](https://github.com/NVIDIA/nccl-tests/commit/2aba2b06a8a90ef2d2c57daf5672c37889182b9c)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Measure collective bandwidth and latency and check reduction correctness on distributed training nodes.

### Requirements

The example uses CUDA, NCCL, Make. See the [project guide at the reviewed revision](https://github.com/NVIDIA/nccl-tests/blob/2aba2b06a8a90ef2d2c57daf5672c37889182b9c/README.md) for setup details.

### Limitations

Enable MPI at build time for MPI runs and check the number of GPUs assigned to each process.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/nccl-tests/blob/2aba2b06a8a90ef2d2c57daf5672c37889182b9c/README.md#L46) to prepare the inputs and arguments for `./build/all_reduce_perf`.
2. Increase message sizes from a small baseline and compare bandwidth and numerical error counts.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/nccl-tests) snapshot at 2026-12-30T14:29:20Z recorded 1728 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-16](https://github.com/NVIDIA/nccl-tests/commit/2aba2b06a8a90ef2d2c57daf5672c37889182b9c) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "nccl-tests",
    "name": "nccl-tests",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/nccl-tests",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5OTc0NDQ5NA==",
    "category": "ai",
    "summary": {
      "zh-CN": "测量多 GPU 集合通信带宽和延迟，检查分布式训练节点上的归约结果。",
      "en": "Measure collective bandwidth and latency and check reduction correctness on distributed training nodes."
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
        "zh-CN": "测量多 GPU 集合通信带宽和延迟，检查分布式训练节点上的归约结果。",
        "en": "Measure collective bandwidth and latency and check reduction correctness on distributed training nodes."
      },
      "source_url": "https://github.com/NVIDIA/nccl-tests/blob/2aba2b06a8a90ef2d2c57daf5672c37889182b9c/README.md#L46"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/nccl-tests/commit/2aba2b06a8a90ef2d2c57daf5672c37889182b9c",
        "occurred_at": "2026-12-16T22:11:51Z",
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
        "url": "https://github.com/NVIDIA/nccl-tests/blob/2aba2b06a8a90ef2d2c57daf5672c37889182b9c/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/nccl-tests/blob/2aba2b06a8a90ef2d2c57daf5672c37889182b9c/README.md#L46"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/nccl-tests"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "collective-benchmarking",
        "communication-validation"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "./build/all_reduce_perf",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/nccl-tests",
    "stargazers_count": 1728,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/nccl-tests",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5OTc0NDQ5NA==",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
