# cuml

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cuml](https://github.com/NVIDIA/cuml)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 5346 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

在 GPU 上用 DBSCAN 对特征样本聚类，读取每个样本的簇标签。

### 环境要求

示例环境为 Python, cuML, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cuml/blob/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5/README.md)。

### 使用限制

示例的 eps 和 min_samples 针对合成数据，真实样本需按尺度调整。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cuml/blob/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5/README.md#L30)，按示例准备输入和参数。入口为 `dbscan.fit(X)`。
2. 调整 eps 并比较标签与噪声点数，记录所用数据和距离尺度。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cuml)于 2026-12-30T14:29:20Z 记录 5346 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA/cuml/commit/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Cluster feature vectors on GPUs with DBSCAN and retrieve a label for each sample.

### Requirements

The example uses Python, cuML, CUDA. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cuml/blob/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5/README.md) for setup details.

### Limitations

The example sets eps and min_samples for synthetic data. Tune them to the scale of real inputs.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cuml/blob/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5/README.md#L30) to prepare the inputs and arguments for `dbscan.fit(X)`.
2. Vary eps and compare cluster labels and noise counts, keeping track of the data and distance scale.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cuml) snapshot at 2026-12-30T14:29:20Z recorded 5346 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA/cuml/commit/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cuml",
    "name": "cuml",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cuml",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTI2MTY4MDI=",
    "category": "data",
    "summary": {
      "zh-CN": "在 GPU 上用 DBSCAN 对特征样本聚类，读取每个样本的簇标签。",
      "en": "Cluster feature vectors on GPUs with DBSCAN and retrieve a label for each sample."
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
        "zh-CN": "在 GPU 上用 DBSCAN 对特征样本聚类，读取每个样本的簇标签。",
        "en": "Cluster feature vectors on GPUs with DBSCAN and retrieve a label for each sample."
      },
      "source_url": "https://github.com/NVIDIA/cuml/blob/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5/README.md#L30"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cuml/commit/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5",
        "occurred_at": "2026-12-29T22:11:23Z",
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
        "url": "https://github.com/NVIDIA/cuml/blob/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cuml/blob/d3dab2dbe0b6204eff3e19f45c35213f49d1e3d5/README.md#L30"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cuml"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "gpu-clustering",
        "density-estimation"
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
      "callable_entrypoint": "dbscan.fit(X)",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cuml",
    "stargazers_count": 5346,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cuml",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTI2MTY4MDI=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
