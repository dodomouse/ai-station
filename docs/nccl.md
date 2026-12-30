# nccl

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/nccl](https://github.com/NVIDIA/nccl)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5333 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

提供跨 GPU 集合通信原语，用归约测试评估训练节点间的数据交换。

### 环境要求

示例环境为 CUDA, NCCL, nccl-tests。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/nccl/blob/351f33fd087e0c4d0cfb99f1c61dc13da7996c28/README.md)。

### 使用限制

性能测试程序由独立的 nccl-tests 仓库提供，需链接当前 NCCL 库。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/nccl/blob/351f33fd087e0c4d0cfb99f1c61dc13da7996c28/README.md#L81)，按示例准备输入和参数。入口为 `./build/all_reduce_perf`。
2. 从小消息开始，逐步增加数据量，比较带宽和数值错误计数。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/nccl)于 2026-12-30T14:29:20Z 记录 5333 Star，达到 1,000 Star 的收录门槛。[2026-11-24 的提交](https://github.com/NVIDIA/nccl/commit/351f33fd087e0c4d0cfb99f1c61dc13da7996c28)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Provide collective GPU communication primitives and benchmark reduction throughput for distributed training.

### Requirements

The example uses CUDA, NCCL, nccl-tests. See the [project guide at the reviewed revision](https://github.com/NVIDIA/nccl/blob/351f33fd087e0c4d0cfb99f1c61dc13da7996c28/README.md) for setup details.

### Limitations

Build the separate nccl-tests executable against the NCCL library being evaluated.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/nccl/blob/351f33fd087e0c4d0cfb99f1c61dc13da7996c28/README.md#L81) to prepare the inputs and arguments for `./build/all_reduce_perf`.
2. Increase message sizes from a small baseline and compare bandwidth and numerical error counts.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/nccl) snapshot at 2026-12-30T14:29:20Z recorded 5333 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-24](https://github.com/NVIDIA/nccl/commit/351f33fd087e0c4d0cfb99f1c61dc13da7996c28) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "nccl",
    "name": "nccl",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/nccl",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NjE1Mzg5Mg==",
    "category": "ai",
    "summary": {
      "zh-CN": "提供跨 GPU 集合通信原语，用归约测试评估训练节点间的数据交换。",
      "en": "Provide collective GPU communication primitives and benchmark reduction throughput for distributed training."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:50Z",
        "en": "2026-12-30T14:46:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供跨 GPU 集合通信原语，用归约测试评估训练节点间的数据交换。",
        "en": "Provide collective GPU communication primitives and benchmark reduction throughput for distributed training."
      },
      "source_url": "https://github.com/NVIDIA/nccl/blob/351f33fd087e0c4d0cfb99f1c61dc13da7996c28/README.md#L81"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/nccl/commit/351f33fd087e0c4d0cfb99f1c61dc13da7996c28",
        "occurred_at": "2026-11-24T00:38:49Z",
        "reviewed_at": "2026-12-30T14:46:50Z",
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
        "url": "https://github.com/NVIDIA/nccl/blob/351f33fd087e0c4d0cfb99f1c61dc13da7996c28/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/nccl/blob/351f33fd087e0c4d0cfb99f1c61dc13da7996c28/README.md#L81"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/nccl"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "c-cpp-sdk",
        "cli"
      ],
      "capabilities": [
        "collective-communication",
        "all-reduce"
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
    "full_name": "NVIDIA/nccl",
    "stargazers_count": 5333,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/nccl",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NjE1Mzg5Mg==",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
