# DALI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/DALI](https://github.com/NVIDIA/DALI)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 5817 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

将图像解码、裁剪和归一化串成训练数据管线，按批输出图像张量与标签。

### 环境要求

示例环境为 Python, NVIDIA DALI, PyTorch。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/DALI/blob/8a03d89abfb3b20bcbeaa960b4122071073c34fb/README.rst)。

### 使用限制

示例从 DALI_EXTRA_PATH 查找 JPEG 数据，使用自己的目录时要修改读取路径。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/DALI/blob/8a03d89abfb3b20bcbeaa960b4122071073c34fb/README.rst#L74)，按示例准备输入和参数。入口为 `DALIGenericIterator`。
2. 抽查一批样本的尺寸、数值范围及对应标签，避免训练时图像和标签错位。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/DALI)于 2026-12-30T14:29:20Z 记录 5817 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA/DALI/commit/8a03d89abfb3b20bcbeaa960b4122071073c34fb)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Decode, crop and normalize training images into batches of tensors and labels.

### Requirements

The example uses Python, NVIDIA DALI, PyTorch. See the [project guide at the reviewed revision](https://github.com/NVIDIA/DALI/blob/8a03d89abfb3b20bcbeaa960b4122071073c34fb/README.rst) for setup details.

### Limitations

The example locates JPEGs under DALI_EXTRA_PATH. Change the reader path for a custom dataset.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/DALI/blob/8a03d89abfb3b20bcbeaa960b4122071073c34fb/README.rst#L74) to prepare the inputs and arguments for `DALIGenericIterator`.
2. Inspect shapes, value ranges and label alignment on a single batch before training.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/DALI) snapshot at 2026-12-30T14:29:20Z recorded 5817 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA/DALI/commit/8a03d89abfb3b20bcbeaa960b4122071073c34fb) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "dali",
    "name": "DALI",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/DALI",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzU3NjgwMzc=",
    "category": "data",
    "summary": {
      "zh-CN": "将图像解码、裁剪和归一化串成训练数据管线，按批输出图像张量与标签。",
      "en": "Decode, crop and normalize training images into batches of tensors and labels."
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
        "zh-CN": "将图像解码、裁剪和归一化串成训练数据管线，按批输出图像张量与标签。",
        "en": "Decode, crop and normalize training images into batches of tensors and labels."
      },
      "source_url": "https://github.com/NVIDIA/DALI/blob/8a03d89abfb3b20bcbeaa960b4122071073c34fb/README.rst#L74"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/DALI/commit/8a03d89abfb3b20bcbeaa960b4122071073c34fb",
        "occurred_at": "2026-12-29T15:00:07Z",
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
        "url": "https://github.com/NVIDIA/DALI/blob/8a03d89abfb3b20bcbeaa960b4122071073c34fb/README.rst"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/DALI/blob/8a03d89abfb3b20bcbeaa960b4122071073c34fb/README.rst#L74"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/DALI"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "image-decoding",
        "training-data-pipelines"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "image",
        "sql-tabular-data"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "DALIGenericIterator",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/DALI",
    "stargazers_count": 5817,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/DALI",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzU3NjgwMzc=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
