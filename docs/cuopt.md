# cuopt

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cuopt](https://github.com/NVIDIA/cuopt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1227 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

定义变量、约束和目标函数，求解线性或混合整数优化问题并读取结果。

### 环境要求

示例环境为 Python, cuOpt, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cuopt/blob/57cec9cc799f216e53d11ab6b70e878d8dc7239c/README.md)。

### 使用限制

选择匹配 CUDA 的软件包，求解后需先检查状态再使用变量值。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cuopt/blob/57cec9cc799f216e53d11ab6b70e878d8dc7239c/python/cuopt/cuopt/linear_programming/problem.py#L2675)，按示例准备输入和参数。入口为 `Problem.solve`。
2. 用可手算的约束问题核对求解状态、目标值和各变量的可行性。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cuopt)于 2026-12-30T14:29:20Z 记录 1227 Star，达到 1,000 Star 的收录门槛。[2026-12-22 的提交](https://github.com/NVIDIA/cuopt/commit/57cec9cc799f216e53d11ab6b70e878d8dc7239c)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Model variables, constraints and objectives and retrieve solutions to linear or mixed-integer programs.

### Requirements

The example uses Python, cuOpt, CUDA. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cuopt/blob/57cec9cc799f216e53d11ab6b70e878d8dc7239c/README.md) for setup details.

### Limitations

Choose the package for your CUDA version and inspect solver status before consuming variable values.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cuopt/blob/57cec9cc799f216e53d11ab6b70e878d8dc7239c/python/cuopt/cuopt/linear_programming/problem.py#L2675) to prepare the inputs and arguments for `Problem.solve`.
2. Solve a small hand-checkable problem and inspect solver status, objective and variable feasibility.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cuopt) snapshot at 2026-12-30T14:29:20Z recorded 1227 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-22](https://github.com/NVIDIA/cuopt/commit/57cec9cc799f216e53d11ab6b70e878d8dc7239c) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cuopt",
    "name": "cuopt",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cuopt",
    "repo_node_id": "R_kgDOOWSvXA",
    "category": "data",
    "summary": {
      "zh-CN": "定义变量、约束和目标函数，求解线性或混合整数优化问题并读取结果。",
      "en": "Model variables, constraints and objectives and retrieve solutions to linear or mixed-integer programs."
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
        "zh-CN": "定义变量、约束和目标函数，求解线性或混合整数优化问题并读取结果。",
        "en": "Model variables, constraints and objectives and retrieve solutions to linear or mixed-integer programs."
      },
      "source_url": "https://github.com/NVIDIA/cuopt/blob/57cec9cc799f216e53d11ab6b70e878d8dc7239c/python/cuopt/cuopt/linear_programming/problem.py#L2675"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cuopt/commit/57cec9cc799f216e53d11ab6b70e878d8dc7239c",
        "occurred_at": "2026-12-22T19:25:57Z",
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
        "url": "https://github.com/NVIDIA/cuopt/blob/57cec9cc799f216e53d11ab6b70e878d8dc7239c/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cuopt/blob/57cec9cc799f216e53d11ab6b70e878d8dc7239c/python/cuopt/cuopt/linear_programming/problem.py#L2675"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cuopt"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "linear-programming",
        "mixed-integer-optimization"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "Problem.solve",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cuopt",
    "stargazers_count": 1227,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cuopt",
    "repo_node_id": "R_kgDOOWSvXA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
