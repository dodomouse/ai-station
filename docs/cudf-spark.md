# cudf-spark

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cudf-spark](https://github.com/NVIDIA/cudf-spark)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1026 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

将受支持的 Spark SQL 操作交给 GPU，批量处理模型训练前的结构化数据。

### 环境要求

示例环境为 Apache Spark, NVIDIA cuDF, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cudf-spark/blob/2fd29f44e209f5629960d990eb8cd593981422a9/README.md)。

### 使用限制

需按 Spark 版本选择插件，未覆盖的操作可能仍在 CPU 上执行。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cudf-spark/blob/2fd29f44e209f5629960d990eb8cd593981422a9/docs/configs.md#L20)，按示例准备输入和参数。入口为 `--conf spark.plugins=com.nvidia.spark.SQLPlugin`。
2. 对同一数据集运行聚合，比较 CPU 与 GPU 的行数、空值和结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cudf-spark)于 2026-12-30T14:29:20Z 记录 1026 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/cudf-spark/commit/2fd29f44e209f5629960d990eb8cd593981422a9)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Offload supported Spark SQL operations to GPUs for tabular training data preparation.

### Requirements

The example uses Apache Spark, NVIDIA cuDF, CUDA. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cudf-spark/blob/2fd29f44e209f5629960d990eb8cd593981422a9/README.md) for setup details.

### Limitations

Match the plugin to the Spark version. Unsupported operations may still execute on the CPU.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cudf-spark/blob/2fd29f44e209f5629960d990eb8cd593981422a9/docs/configs.md#L20) to prepare the inputs and arguments for `--conf spark.plugins=com.nvidia.spark.SQLPlugin`.
2. Compare row counts, nulls and aggregates on the same data with and without GPU acceleration.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cudf-spark) snapshot at 2026-12-30T14:29:20Z recorded 1026 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/cudf-spark/commit/2fd29f44e209f5629960d990eb8cd593981422a9) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cudf-spark",
    "name": "cudf-spark",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cudf-spark",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjQwNDM1MDE=",
    "category": "data",
    "summary": {
      "zh-CN": "将受支持的 Spark SQL 操作交给 GPU，批量处理模型训练前的结构化数据。",
      "en": "Offload supported Spark SQL operations to GPUs for tabular training data preparation."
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
        "zh-CN": "将受支持的 Spark SQL 操作交给 GPU，批量处理模型训练前的结构化数据。",
        "en": "Offload supported Spark SQL operations to GPUs for tabular training data preparation."
      },
      "source_url": "https://github.com/NVIDIA/cudf-spark/blob/2fd29f44e209f5629960d990eb8cd593981422a9/docs/configs.md#L20"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cudf-spark/commit/2fd29f44e209f5629960d990eb8cd593981422a9",
        "occurred_at": "2026-12-30T09:12:42Z",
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
        "url": "https://github.com/NVIDIA/cudf-spark/blob/2fd29f44e209f5629960d990eb8cd593981422a9/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cudf-spark/blob/2fd29f44e209f5629960d990eb8cd593981422a9/docs/configs.md#L20"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cudf-spark"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "spark-sql-acceleration",
        "gpu-data-processing"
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
      "callable_entrypoint": "--conf spark.plugins=com.nvidia.spark.SQLPlugin",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cudf-spark",
    "stargazers_count": 1026,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cudf-spark",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjQwNDM1MDE=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
