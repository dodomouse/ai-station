# CUDALibrarySamples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/CUDALibrarySamples](https://github.com/NVIDIA/CUDALibrarySamples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 2585 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用小矩阵示例学习 cuBLAS 通用矩阵乘法，核对输入布局与输出值。

### 环境要求

示例环境为 CMake 3.18+, CUDA Toolkit, cuBLAS。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/CUDALibrarySamples/blob/433c90f83607d435f6e103d5117c961314a5418d/README.md)。

### 使用限制

需先编译 cuBLAS/Level-3/gemm，多个 CUDA 版本并存时要选对 nvcc。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/CUDALibrarySamples/blob/433c90f83607d435f6e103d5117c961314a5418d/cuBLAS/Level-3/gemm/README.md#L59)，按示例准备输入和参数。入口为 `./cublas_gemm_example`。
2. 完成一个独立示例，对照文档核对中间结果并记录环境差异。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/CUDALibrarySamples)于 2026-12-30T14:29:20Z 记录 2585 Star，达到 1,000 Star 的收录门槛。[2026-12-25 的提交](https://github.com/NVIDIA/CUDALibrarySamples/commit/433c90f83607d435f6e103d5117c961314a5418d)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Learn cuBLAS matrix multiplication with small matrices and verify input layouts and output values.

### Requirements

The example uses CMake 3.18+, CUDA Toolkit, cuBLAS. See the [project guide at the reviewed revision](https://github.com/NVIDIA/CUDALibrarySamples/blob/433c90f83607d435f6e103d5117c961314a5418d/README.md) for setup details.

### Limitations

Build cuBLAS/Level-3/gemm first and select the intended nvcc when several toolkits coexist.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/CUDALibrarySamples/blob/433c90f83607d435f6e103d5117c961314a5418d/cuBLAS/Level-3/gemm/README.md#L59) to prepare the inputs and arguments for `./cublas_gemm_example`.
2. Complete one standalone example and compare intermediate results with the guide, recording any environment differences.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/CUDALibrarySamples) snapshot at 2026-12-30T14:29:20Z recorded 2585 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-25](https://github.com/NVIDIA/CUDALibrarySamples/commit/433c90f83607d435f6e103d5117c961314a5418d) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "cudalibrarysamples",
    "name": "CUDALibrarySamples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/CUDALibrarySamples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODU4MzQ2NzY=",
    "category": "knowledge",
    "summary": {
      "zh-CN": "用小矩阵示例学习 cuBLAS 通用矩阵乘法，核对输入布局与输出值。",
      "en": "Learn cuBLAS matrix multiplication with small matrices and verify input layouts and output values."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用小矩阵示例学习 cuBLAS 通用矩阵乘法，核对输入布局与输出值。",
        "en": "Learn cuBLAS matrix multiplication with small matrices and verify input layouts and output values."
      },
      "source_url": "https://github.com/NVIDIA/CUDALibrarySamples/blob/433c90f83607d435f6e103d5117c961314a5418d/cuBLAS/Level-3/gemm/README.md#L59"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/CUDALibrarySamples/commit/433c90f83607d435f6e103d5117c961314a5418d",
        "occurred_at": "2026-12-25T00:23:17Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVIDIA/CUDALibrarySamples/blob/433c90f83607d435f6e103d5117c961314a5418d/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/CUDALibrarySamples/blob/433c90f83607d435f6e103d5117c961314a5418d/cuBLAS/Level-3/gemm/README.md#L59"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/CUDALibrarySamples"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "cublas-examples",
        "matrix-multiplication"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "./cublas_gemm_example",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/CUDALibrarySamples",
    "stargazers_count": 2585,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/CUDALibrarySamples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODU4MzQ2NzY=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
