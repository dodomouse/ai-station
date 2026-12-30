# hpc-ops

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/hpc-ops](https://github.com/Tencent/hpc-ops)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1212 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

为混合专家推理执行分组 FP8 矩阵乘法，并按组应用缩放因子。

### 环境要求

示例环境为 Python 3.8+, PyTorch, NVIDIA SM90。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/hpc-ops/blob/8c9e523be52e7ed59fb83b4d1f35f82d80408149/README.md)。

### 使用限制

安装包需覆盖目标 GPU 架构，调用前须准备每组词元数及累积偏移。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/hpc-ops/blob/8c9e523be52e7ed59fb83b4d1f35f82d80408149/README.md#L228)，按示例准备输入和参数。入口为 `hpc.group_gemm_pertensor_fp8`。
2. 固定各组缩放系数，对照高精度矩阵乘法检查数值偏差。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/hpc-ops)于 2026-12-30T14:29:14Z 记录 1212 Star，达到 1,000 Star 的收录门槛。[2026-12-22 的提交](https://github.com/Tencent/hpc-ops/commit/8c9e523be52e7ed59fb83b4d1f35f82d80408149)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Run grouped FP8 matrix multiplication with per-group scaling for mixture-of-experts inference.

### Requirements

The example uses Python 3.8+, PyTorch, NVIDIA SM90. See the [project guide at the reviewed revision](https://github.com/Tencent/hpc-ops/blob/8c9e523be52e7ed59fb83b4d1f35f82d80408149/README.md) for setup details.

### Limitations

Choose a wheel built for the GPU architecture and provide group token counts and cumulative offsets.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/hpc-ops/blob/8c9e523be52e7ed59fb83b4d1f35f82d80408149/README.md#L228) to prepare the inputs and arguments for `hpc.group_gemm_pertensor_fp8`.
2. Fix the group scales and compare with higher-precision matrix products.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/hpc-ops) snapshot at 2026-12-30T14:29:14Z recorded 1212 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-22](https://github.com/Tencent/hpc-ops/commit/8c9e523be52e7ed59fb83b4d1f35f82d80408149) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "hpc-ops",
    "name": "hpc-ops",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/hpc-ops",
    "repo_node_id": "R_kgDOQ9SpEA",
    "category": "ai",
    "summary": {
      "zh-CN": "为混合专家推理执行分组 FP8 矩阵乘法，并按组应用缩放因子。",
      "en": "Run grouped FP8 matrix multiplication with per-group scaling for mixture-of-experts inference."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为混合专家推理执行分组 FP8 矩阵乘法，并按组应用缩放因子。",
        "en": "Run grouped FP8 matrix multiplication with per-group scaling for mixture-of-experts inference."
      },
      "source_url": "https://github.com/Tencent/hpc-ops/blob/8c9e523be52e7ed59fb83b4d1f35f82d80408149/README.md#L228"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/hpc-ops/commit/8c9e523be52e7ed59fb83b4d1f35f82d80408149",
        "occurred_at": "2026-12-22T05:17:01Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent/hpc-ops/blob/8c9e523be52e7ed59fb83b4d1f35f82d80408149/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/hpc-ops/blob/8c9e523be52e7ed59fb83b4d1f35f82d80408149/README.md#L228"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/hpc-ops"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "fp8-grouped-gemm",
        "moe-inference"
      ],
      "inputs": [
        "model-weights",
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "hpc.group_gemm_pertensor_fp8",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent/hpc-ops",
    "stargazers_count": 1212,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/hpc-ops",
    "repo_node_id": "R_kgDOQ9SpEA",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
