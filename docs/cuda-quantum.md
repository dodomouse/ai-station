# cuda-quantum

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cuda-quantum](https://github.com/NVIDIA/cuda-quantum)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1241 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用 Python 构建小型量子电路，模拟执行并汇总多次测量的位串频数。

### 环境要求

示例环境为 Python, CUDA-Q。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cuda-quantum/blob/9ab96d6adad2138adf22d63a84d6deee5d4f5997/README.md)。

### 使用限制

示例采样 1000 次，统计结果有随机波动，后端能力取决于所选模拟器。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cuda-quantum/blob/9ab96d6adad2138adf22d63a84d6deee5d4f5997/docs/sphinx/examples/python/executing_kernels.py#L28)，按示例准备输入和参数。入口为 `cudaq.sample`。
2. 对一个小电路重复采样，核对测量位串与出现次数。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cuda-quantum)于 2026-12-30T14:29:20Z 记录 1241 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/cuda-quantum/commit/9ab96d6adad2138adf22d63a84d6deee5d4f5997)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Build small quantum circuits in Python and collect bit-string counts across repeated simulation shots.

### Requirements

The example uses Python, CUDA-Q. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cuda-quantum/blob/9ab96d6adad2138adf22d63a84d6deee5d4f5997/README.md) for setup details.

### Limitations

The example takes 1000 shots. Counts fluctuate and backend capabilities depend on the simulator.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cuda-quantum/blob/9ab96d6adad2138adf22d63a84d6deee5d4f5997/docs/sphinx/examples/python/executing_kernels.py#L28) to prepare the inputs and arguments for `cudaq.sample`.
2. Sample a small circuit and inspect the measured bit strings and counts.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cuda-quantum) snapshot at 2026-12-30T14:29:20Z recorded 1241 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/cuda-quantum/commit/9ab96d6adad2138adf22d63a84d6deee5d4f5997) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:52:12Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "cuda-quantum",
    "name": "cuda-quantum",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cuda-quantum",
    "repo_node_id": "R_kgDOJJlNZQ",
    "category": "development",
    "summary": {
      "zh-CN": "用 Python 构建小型量子电路，模拟执行并汇总多次测量的位串频数。",
      "en": "Build small quantum circuits in Python and collect bit-string counts across repeated simulation shots."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:52:12Z",
        "en": "2026-12-30T14:52:12Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 Python 构建小型量子电路，模拟执行并汇总多次测量的位串频数。",
        "en": "Build small quantum circuits in Python and collect bit-string counts across repeated simulation shots."
      },
      "source_url": "https://github.com/NVIDIA/cuda-quantum/blob/9ab96d6adad2138adf22d63a84d6deee5d4f5997/docs/sphinx/examples/python/executing_kernels.py#L28"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cuda-quantum/commit/9ab96d6adad2138adf22d63a84d6deee5d4f5997",
        "occurred_at": "2026-12-30T10:19:23Z",
        "reviewed_at": "2026-12-30T14:52:12Z",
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
        "url": "https://github.com/NVIDIA/cuda-quantum/blob/9ab96d6adad2138adf22d63a84d6deee5d4f5997/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cuda-quantum/blob/9ab96d6adad2138adf22d63a84d6deee5d4f5997/docs/sphinx/examples/python/executing_kernels.py#L28"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cuda-quantum"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "quantum-circuit-simulation",
        "kernel-sampling"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "cudaq.sample",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cuda-quantum",
    "stargazers_count": 1241,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cuda-quantum",
    "repo_node_id": "R_kgDOJJlNZQ",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
