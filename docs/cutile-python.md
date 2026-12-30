# cutile-python

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cutile-python](https://github.com/NVIDIA/cutile-python)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2188 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用 Python 定义分块 GPU 内核，在 CUDA 流上执行向量运算。

### 环境要求

示例环境为 Python, CUDA Toolkit 13.1+, CuPy。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cutile-python/blob/d21be9d149dbf3d4e48bebc286f80cfd21fb2145/README.md)。

### 使用限制

示例通过 CuPy 提供输入数组与执行流，网格大小需覆盖所有数据块。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cutile-python/blob/d21be9d149dbf3d4e48bebc286f80cfd21fb2145/README.md#L42)，按示例准备输入和参数。入口为 `ct.launch`。
2. 比较 GPU 计算的向量和与 NumPy 参考值，尤其检查尾部元素。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cutile-python)于 2026-12-30T14:29:20Z 记录 2188 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA/cutile-python/commit/d21be9d149dbf3d4e48bebc286f80cfd21fb2145)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Define tiled GPU kernels in Python and execute vector operations on a CUDA stream.

### Requirements

The example uses Python, CUDA Toolkit 13.1+, CuPy. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cutile-python/blob/d21be9d149dbf3d4e48bebc286f80cfd21fb2145/README.md) for setup details.

### Limitations

The example uses CuPy arrays and a CuPy stream. Size the grid for all tiles.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cutile-python/blob/d21be9d149dbf3d4e48bebc286f80cfd21fb2145/README.md#L42) to prepare the inputs and arguments for `ct.launch`.
2. Compare the vector sum with a NumPy reference, including the final elements.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cutile-python) snapshot at 2026-12-30T14:29:20Z recorded 2188 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA/cutile-python/commit/d21be9d149dbf3d4e48bebc286f80cfd21fb2145) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cutile-python",
    "name": "cutile-python",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cutile-python",
    "repo_node_id": "R_kgDOO7UEFw",
    "category": "development",
    "summary": {
      "zh-CN": "用 Python 定义分块 GPU 内核，在 CUDA 流上执行向量运算。",
      "en": "Define tiled GPU kernels in Python and execute vector operations on a CUDA stream."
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
        "zh-CN": "用 Python 定义分块 GPU 内核，在 CUDA 流上执行向量运算。",
        "en": "Define tiled GPU kernels in Python and execute vector operations on a CUDA stream."
      },
      "source_url": "https://github.com/NVIDIA/cutile-python/blob/d21be9d149dbf3d4e48bebc286f80cfd21fb2145/README.md#L42"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cutile-python/commit/d21be9d149dbf3d4e48bebc286f80cfd21fb2145",
        "occurred_at": "2026-12-29T08:38:38Z",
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
        "url": "https://github.com/NVIDIA/cutile-python/blob/d21be9d149dbf3d4e48bebc286f80cfd21fb2145/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cutile-python/blob/d21be9d149dbf3d4e48bebc286f80cfd21fb2145/README.md#L42"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cutile-python"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "tiled-gpu-programming",
        "vector-arithmetic"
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
      "callable_entrypoint": "ct.launch",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cutile-python",
    "stargazers_count": 2188,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cutile-python",
    "repo_node_id": "R_kgDOO7UEFw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
