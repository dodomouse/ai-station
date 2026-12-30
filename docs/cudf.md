# cudf

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cudf](https://github.com/NVIDIA/cudf)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 9847 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

在 GPU 上执行表格清洗与聚合，用兼容层加速现有 pandas 脚本。

### 环境要求

示例环境为 Python, cuDF, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cudf/blob/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9/README.md)。

### 使用限制

按 CUDA 版本安装匹配的软件包，实际加速范围取决于脚本使用的操作。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cudf/blob/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9/README.md#L117)，按示例准备输入和参数。入口为 `python -m cudf.pandas script.py`。
2. 核对加速前后的行数、空值和聚合结果，再比较执行时间。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cudf)于 2026-12-30T14:29:20Z 记录 9847 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/cudf/commit/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Clean and aggregate tabular data on GPUs and accelerate existing pandas scripts through a compatibility layer.

### Requirements

The example uses Python, cuDF, CUDA. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cudf/blob/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9/README.md) for setup details.

### Limitations

Select packages for the installed CUDA version. Acceleration depends on the operations in the script.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cudf/blob/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9/README.md#L117) to prepare the inputs and arguments for `python -m cudf.pandas script.py`.
2. Compare row counts, nulls and aggregates with the original run before measuring time.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cudf) snapshot at 2026-12-30T14:29:20Z recorded 9847 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/cudf/commit/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cudf",
    "name": "cudf",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cudf",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5MDUwNjkxOA==",
    "category": "data",
    "summary": {
      "zh-CN": "在 GPU 上执行表格清洗与聚合，用兼容层加速现有 pandas 脚本。",
      "en": "Clean and aggregate tabular data on GPUs and accelerate existing pandas scripts through a compatibility layer."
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
        "zh-CN": "在 GPU 上执行表格清洗与聚合，用兼容层加速现有 pandas 脚本。",
        "en": "Clean and aggregate tabular data on GPUs and accelerate existing pandas scripts through a compatibility layer."
      },
      "source_url": "https://github.com/NVIDIA/cudf/blob/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9/README.md#L117"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cudf/commit/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9",
        "occurred_at": "2026-12-30T03:02:16Z",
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
        "url": "https://github.com/NVIDIA/cudf/blob/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cudf/blob/f62aa6c6f50a5a09447ebbc43ba12ed0f64baeb9/README.md#L117"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cudf"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "gpu-dataframes",
        "pandas-acceleration"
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
      "callable_entrypoint": "python -m cudf.pandas script.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cudf",
    "stargazers_count": 9847,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cudf",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5MDUwNjkxOA==",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
