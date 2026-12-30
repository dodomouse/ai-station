# cuda-python

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cuda-python](https://github.com/NVIDIA/cuda-python)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3451 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用 Python 调度 CUDA 流，将设备缓冲区分块复制到 NumPy 数组。

### 环境要求

示例环境为 Python, cuda_core, cuda_bindings, NumPy。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cuda-python/blob/37c2ca5ec16f59e3337fc145d7a850339fe90eeb/README.md)。

### 使用限制

示例用两个锁页暂存区交替复制，重用前要保持流内顺序。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cuda-python/blob/37c2ca5ec16f59e3337fc145d7a850339fe90eeb/cuda_core/examples/host_copy.py#L23)，按示例准备输入和参数。入口为 `host_launch`。
2. 逐块对比主机数组与原始数据，检查复制顺序。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cuda-python)于 2026-12-30T14:29:20Z 记录 3451 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/cuda-python/commit/37c2ca5ec16f59e3337fc145d7a850339fe90eeb)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Schedule CUDA streams in Python to copy device buffers into a NumPy array in chunks.

### Requirements

The example uses Python, cuda_core, cuda_bindings, NumPy. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cuda-python/blob/37c2ca5ec16f59e3337fc145d7a850339fe90eeb/README.md) for setup details.

### Limitations

The example alternates between two pinned staging buffers. Preserve stream order before reusing them.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cuda-python/blob/37c2ca5ec16f59e3337fc145d7a850339fe90eeb/cuda_core/examples/host_copy.py#L23) to prepare the inputs and arguments for `host_launch`.
2. Compare the host array with the source in chunks and verify copy order.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cuda-python) snapshot at 2026-12-30T14:29:20Z recorded 3451 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/cuda-python/commit/37c2ca5ec16f59e3337fc145d7a850339fe90eeb) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cuda-python",
    "name": "cuda-python",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cuda-python",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODExNzM3NTk=",
    "category": "development",
    "summary": {
      "zh-CN": "用 Python 调度 CUDA 流，将设备缓冲区分块复制到 NumPy 数组。",
      "en": "Schedule CUDA streams in Python to copy device buffers into a NumPy array in chunks."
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
        "zh-CN": "用 Python 调度 CUDA 流，将设备缓冲区分块复制到 NumPy 数组。",
        "en": "Schedule CUDA streams in Python to copy device buffers into a NumPy array in chunks."
      },
      "source_url": "https://github.com/NVIDIA/cuda-python/blob/37c2ca5ec16f59e3337fc145d7a850339fe90eeb/cuda_core/examples/host_copy.py#L23"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cuda-python/commit/37c2ca5ec16f59e3337fc145d7a850339fe90eeb",
        "occurred_at": "2026-12-30T03:37:58Z",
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
        "url": "https://github.com/NVIDIA/cuda-python/blob/37c2ca5ec16f59e3337fc145d7a850339fe90eeb/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cuda-python/blob/37c2ca5ec16f59e3337fc145d7a850339fe90eeb/cuda_core/examples/host_copy.py#L23"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cuda-python"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "cuda-python-bindings",
        "asynchronous-memory-copy"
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
      "callable_entrypoint": "host_launch",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cuda-python",
    "stargazers_count": 3451,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cuda-python",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODExNzM3NTk=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
