# MatX

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/MatX](https://github.com/NVIDIA/MatX)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1457 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用 C++ 张量表达式组合数值计算，在不同执行后端测试批量傅里叶变换性能。

### 环境要求

示例环境为 C++20, CMake, MatX。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/MatX/blob/350d4f1edd7cc2f3a0bb4fe5478715272e064392/README.md)。

### 使用限制

先构建示例目标，CPU 和 CUDA 执行器依赖的数值库不同。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/MatX/blob/350d4f1edd7cc2f3a0bb4fe5478715272e064392/README.md#L171)，按示例准备输入和参数。入口为 `./build/examples/fft_benchmark`。
2. 固定输入规模预热测试，记录耗时与吞吐量，再逐步增大输入。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/MatX)于 2026-12-30T14:29:20Z 记录 1457 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA/MatX/commit/350d4f1edd7cc2f3a0bb4fe5478715272e064392)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compose tensor expressions in C++ and benchmark batched Fourier transforms across execution backends.

### Requirements

The example uses C++20, CMake, MatX. See the [project guide at the reviewed revision](https://github.com/NVIDIA/MatX/blob/350d4f1edd7cc2f3a0bb4fe5478715272e064392/README.md) for setup details.

### Limitations

Build the example targets first. Host and CUDA executors depend on different numerical libraries.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/MatX/blob/350d4f1edd7cc2f3a0bb4fe5478715272e064392/README.md#L171) to prepare the inputs and arguments for `./build/examples/fft_benchmark`.
2. Warm up with a fixed input size and record time and throughput before increasing the workload.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/MatX) snapshot at 2026-12-30T14:29:20Z recorded 1457 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA/MatX/commit/350d4f1edd7cc2f3a0bb4fe5478715272e064392) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "matx",
    "name": "MatX",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/MatX",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDY1NDI3ODg=",
    "category": "development",
    "summary": {
      "zh-CN": "用 C++ 张量表达式组合数值计算，在不同执行后端测试批量傅里叶变换性能。",
      "en": "Compose tensor expressions in C++ and benchmark batched Fourier transforms across execution backends."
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
        "zh-CN": "用 C++ 张量表达式组合数值计算，在不同执行后端测试批量傅里叶变换性能。",
        "en": "Compose tensor expressions in C++ and benchmark batched Fourier transforms across execution backends."
      },
      "source_url": "https://github.com/NVIDIA/MatX/blob/350d4f1edd7cc2f3a0bb4fe5478715272e064392/README.md#L171"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/MatX/commit/350d4f1edd7cc2f3a0bb4fe5478715272e064392",
        "occurred_at": "2026-12-29T20:29:24Z",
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
        "url": "https://github.com/NVIDIA/MatX/blob/350d4f1edd7cc2f3a0bb4fe5478715272e064392/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/MatX/blob/350d4f1edd7cc2f3a0bb4fe5478715272e064392/README.md#L171"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/MatX"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "tensor-expression-fusion",
        "fft-benchmarking"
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
      "callable_entrypoint": "./build/examples/fft_benchmark",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/MatX",
    "stargazers_count": 1457,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/MatX",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDY1NDI3ODg=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
