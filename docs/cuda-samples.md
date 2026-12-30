# cuda-samples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cuda-samples](https://github.com/NVIDIA/cuda-samples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 9885 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

构建和批量测试 CUDA 教学程序，学习内核执行、内存访问和并行计算。

### 环境要求

示例环境为 CMake, CUDA Toolkit, Python 3。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cuda-samples/blob/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878/README.md)。

### 使用限制

先用 CMake 构建样例并提供产物目录，部分样例依赖特定 SM 版本。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cuda-samples/blob/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878/README.md#L491)，按示例准备输入和参数。入口为 `python3 run_tests.py`。
2. 完成一个独立示例，对照文档核对中间结果并记录环境差异。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cuda-samples)于 2026-12-30T14:29:20Z 记录 9885 Star，达到 1,000 Star 的收录门槛。[2026-11-04 的提交](https://github.com/NVIDIA/cuda-samples/commit/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Build and test CUDA teaching examples to study kernel execution, memory access and parallel computation.

### Requirements

The example uses CMake, CUDA Toolkit, Python 3. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cuda-samples/blob/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878/README.md) for setup details.

### Limitations

Build with CMake and pass the output directory to the test runner. Some examples require specific SM versions.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cuda-samples/blob/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878/README.md#L491) to prepare the inputs and arguments for `python3 run_tests.py`.
2. Complete one standalone example and compare intermediate results with the guide, recording any environment differences.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cuda-samples) snapshot at 2026-12-30T14:29:20Z recorded 9885 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-04](https://github.com/NVIDIA/cuda-samples/commit/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cuda-samples",
    "name": "cuda-samples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cuda-samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjcwMjM0NDE=",
    "category": "knowledge",
    "summary": {
      "zh-CN": "构建和批量测试 CUDA 教学程序，学习内核执行、内存访问和并行计算。",
      "en": "Build and test CUDA teaching examples to study kernel execution, memory access and parallel computation."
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
        "zh-CN": "构建和批量测试 CUDA 教学程序，学习内核执行、内存访问和并行计算。",
        "en": "Build and test CUDA teaching examples to study kernel execution, memory access and parallel computation."
      },
      "source_url": "https://github.com/NVIDIA/cuda-samples/blob/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878/README.md#L491"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cuda-samples/commit/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878",
        "occurred_at": "2026-11-04T20:48:54Z",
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
        "url": "https://github.com/NVIDIA/cuda-samples/blob/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cuda-samples/blob/0ec046d5e99d7214cc8e9fbac2cc1e66f3019878/README.md#L491"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cuda-samples"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "c-cpp-sdk",
        "cli"
      ],
      "capabilities": [
        "cuda-programming",
        "gpu-sample-testing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "linux",
        "windows"
      ],
      "callable_entrypoint": "python3 run_tests.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cuda-samples",
    "stargazers_count": 9885,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cuda-samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjcwMjM0NDE=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
