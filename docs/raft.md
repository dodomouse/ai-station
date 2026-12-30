# raft

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/raft](https://github.com/NVIDIA/raft)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1061 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

在 GPU 上生成带标签的聚类样本，用矩阵视图交给距离计算组件。

### 环境要求

示例环境为 CUDA C++, RAFT, cuVS。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/raft/blob/25f76a8e6851fb7aee6c54401a758471e04c229c/README.md)。

### 使用限制

示例的距离计算还需要 cuVS，输出矩阵占用随样本数平方增长。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/raft/blob/25f76a8e6851fb7aee6c54401a758471e04c229c/README.md#L124)，按示例准备输入和参数。入口为 `raft::random::make_blobs`。
2. 先生成小规模带标签点集，核对矩阵形状并抽查点间距离。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/raft)于 2026-12-30T14:29:20Z 记录 1061 Star，达到 1,000 Star 的收录门槛。[2026-12-18 的提交](https://github.com/NVIDIA/raft/commit/25f76a8e6851fb7aee6c54401a758471e04c229c)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate labeled clusters on a GPU and pass matrix views to distance computation primitives.

### Requirements

The example uses CUDA C++, RAFT, cuVS. See the [project guide at the reviewed revision](https://github.com/NVIDIA/raft/blob/25f76a8e6851fb7aee6c54401a758471e04c229c/README.md) for setup details.

### Limitations

The distance example also uses cuVS. Its full output matrix grows quadratically with sample count.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/raft/blob/25f76a8e6851fb7aee6c54401a758471e04c229c/README.md#L124) to prepare the inputs and arguments for `raft::random::make_blobs`.
2. Generate a small labeled point set, check matrix shapes and inspect sample distances.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/raft) snapshot at 2026-12-30T14:29:20Z recorded 1061 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-18](https://github.com/NVIDIA/raft/commit/25f76a8e6851fb7aee6c54401a758471e04c229c) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "raft",
    "name": "raft",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/raft",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTE3NzkzMTk=",
    "category": "data",
    "summary": {
      "zh-CN": "在 GPU 上生成带标签的聚类样本，用矩阵视图交给距离计算组件。",
      "en": "Generate labeled clusters on a GPU and pass matrix views to distance computation primitives."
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
        "zh-CN": "在 GPU 上生成带标签的聚类样本，用矩阵视图交给距离计算组件。",
        "en": "Generate labeled clusters on a GPU and pass matrix views to distance computation primitives."
      },
      "source_url": "https://github.com/NVIDIA/raft/blob/25f76a8e6851fb7aee6c54401a758471e04c229c/README.md#L124"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/raft/commit/25f76a8e6851fb7aee6c54401a758471e04c229c",
        "occurred_at": "2026-12-18T14:00:05Z",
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
        "url": "https://github.com/NVIDIA/raft/blob/25f76a8e6851fb7aee6c54401a758471e04c229c/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/raft/blob/25f76a8e6851fb7aee6c54401a758471e04c229c/README.md#L124"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/raft"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "c-cpp-sdk",
        "python-sdk"
      ],
      "capabilities": [
        "gpu-data-mining",
        "distance-computation"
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
      "callable_entrypoint": "raft::random::make_blobs",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/raft",
    "stargazers_count": 1061,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/raft",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTE3NzkzMTk=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
