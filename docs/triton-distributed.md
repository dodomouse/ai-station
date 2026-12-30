# Triton-distributed

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ByteDance-Seed/Triton-distributed](https://github.com/ByteDance-Seed/Triton-distributed)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1612 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

编写分布式 GPU 计算与通信内核，用 LittleKernel 基准比较矩阵乘法优化效果。

### 环境要求

示例环境为 Python, LittleKernel, NVIDIA SM90。安装与配置参见[对应版本的项目说明](https://github.com/ByteDance-Seed/Triton-distributed/blob/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b/README.md)。

### 使用限制

此脚本针对 SM90，SM100 和 GFX950 应使用各自的基准。

### 开始使用

1. 打开[上游用法](https://github.com/ByteDance-Seed/Triton-distributed/blob/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b/README.md#L72)，按示例准备输入和参数。入口为 `python3 benchmarks/nv/sm90/gemm/sm90_deepgemm_full_optimizations.py`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/ByteDance-Seed/Triton-distributed)于 2026-12-30T14:29:12Z 记录 1612 Star，达到 1,000 Star 的收录门槛。[2026-11-23 的提交](https://github.com/ByteDance-Seed/Triton-distributed/commit/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Develop distributed GPU kernels and benchmark matrix multiplication optimizations with LittleKernel.

### Requirements

The example uses Python, LittleKernel, NVIDIA SM90. See the [project guide at the reviewed revision](https://github.com/ByteDance-Seed/Triton-distributed/blob/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b/README.md) for setup details.

### Limitations

This script targets SM90. Use separate benchmarks for SM100 and GFX950.

### Getting started

1. Follow the [upstream example](https://github.com/ByteDance-Seed/Triton-distributed/blob/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b/README.md#L72) to prepare the inputs and arguments for `python3 benchmarks/nv/sm90/gemm/sm90_deepgemm_full_optimizations.py`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/ByteDance-Seed/Triton-distributed) snapshot at 2026-12-30T14:29:12Z recorded 1612 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-23](https://github.com/ByteDance-Seed/Triton-distributed/commit/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "triton-distributed",
    "name": "Triton-distributed",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "ByteDance-Seed/Triton-distributed",
    "repo_node_id": "R_kgDOOSm4UA",
    "category": "ai",
    "summary": {
      "zh-CN": "编写分布式 GPU 计算与通信内核，用 LittleKernel 基准比较矩阵乘法优化效果。",
      "en": "Develop distributed GPU kernels and benchmark matrix multiplication optimizations with LittleKernel."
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
        "zh-CN": "编写分布式 GPU 计算与通信内核，用 LittleKernel 基准比较矩阵乘法优化效果。",
        "en": "Develop distributed GPU kernels and benchmark matrix multiplication optimizations with LittleKernel."
      },
      "source_url": "https://github.com/ByteDance-Seed/Triton-distributed/blob/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b/README.md#L72"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ByteDance-Seed/Triton-distributed/commit/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b",
        "occurred_at": "2026-11-23T11:43:02Z",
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
        "url": "https://github.com/ByteDance-Seed/Triton-distributed/blob/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/ByteDance-Seed/Triton-distributed/blob/5faca681ba50fd6ac5fc7e99db6b885cdd0add2b/README.md#L72"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/ByteDance-Seed/Triton-distributed"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "gpu-kernel-benchmarking",
        "distributed-gemm"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python3 benchmarks/nv/sm90/gemm/sm90_deepgemm_full_optimizations.py",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "ByteDance-Seed/Triton-distributed",
    "stargazers_count": 1612,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/ByteDance-Seed/Triton-distributed",
    "repo_node_id": "R_kgDOOSm4UA",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
