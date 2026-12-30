# cutlass

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cutlass](https://github.com/NVIDIA/cutlass)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 10883 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用 CUDA 模板组织矩阵乘法与卷积内核，筛选并测量不同实现的性能。

### 环境要求

示例环境为 CMake, CUDA, CUTLASS。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cutlass/blob/c01754ffdfe8dfb16b5e26b73ffea8028f687a55/README.md)。

### 使用限制

先构建 profiler 目标，候选内核必须匹配编译的 GPU 架构和数值精度。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cutlass/blob/c01754ffdfe8dfb16b5e26b73ffea8028f687a55/README.md#L593)，按示例准备输入和参数。入口为 `./tools/profiler/cutlass_profiler`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cutlass)于 2026-12-30T14:29:20Z 记录 10883 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/cutlass/commit/c01754ffdfe8dfb16b5e26b73ffea8028f687a55)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compose matrix and convolution kernels from CUDA templates and profile alternative implementations.

### Requirements

The example uses CMake, CUDA, CUTLASS. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cutlass/blob/c01754ffdfe8dfb16b5e26b73ffea8028f687a55/README.md) for setup details.

### Limitations

Build the profiler target and match kernel filters to the compiled architecture and precision.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cutlass/blob/c01754ffdfe8dfb16b5e26b73ffea8028f687a55/README.md#L593) to prepare the inputs and arguments for `./tools/profiler/cutlass_profiler`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cutlass) snapshot at 2026-12-30T14:29:20Z recorded 10883 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/cutlass/commit/c01754ffdfe8dfb16b5e26b73ffea8028f687a55) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cutlass",
    "name": "cutlass",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cutlass",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTI1NDI1MTU=",
    "category": "ai",
    "summary": {
      "zh-CN": "用 CUDA 模板组织矩阵乘法与卷积内核，筛选并测量不同实现的性能。",
      "en": "Compose matrix and convolution kernels from CUDA templates and profile alternative implementations."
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
        "zh-CN": "用 CUDA 模板组织矩阵乘法与卷积内核，筛选并测量不同实现的性能。",
        "en": "Compose matrix and convolution kernels from CUDA templates and profile alternative implementations."
      },
      "source_url": "https://github.com/NVIDIA/cutlass/blob/c01754ffdfe8dfb16b5e26b73ffea8028f687a55/README.md#L593"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cutlass/commit/c01754ffdfe8dfb16b5e26b73ffea8028f687a55",
        "occurred_at": "2026-12-30T01:17:58Z",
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
        "url": "https://github.com/NVIDIA/cutlass/blob/c01754ffdfe8dfb16b5e26b73ffea8028f687a55/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cutlass/blob/c01754ffdfe8dfb16b5e26b73ffea8028f687a55/README.md#L593"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cutlass"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "c-cpp-sdk",
        "cli"
      ],
      "capabilities": [
        "tensor-core-gemm",
        "kernel-profiling"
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
      "callable_entrypoint": "./tools/profiler/cutlass_profiler",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cutlass",
    "stargazers_count": 10883,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cutlass",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTI1NDI1MTU=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
