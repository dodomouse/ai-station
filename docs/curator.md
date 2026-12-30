# Curator

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/Curator](https://github.com/NVIDIA-NeMo/Curator)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1979 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

将语料加载、过滤、去重与写出组合成可重复运行的模型训练数据处理流程。

### 环境要求

示例环境为 Python, nemo-curator。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/Curator/blob/dd95186f599af593737f95e9866abfb71cc15b0a/README.md)。

### 使用限制

基础文本处理可选择 CPU 依赖，大规模去重与嵌入阶段另需相应的 GPU 组件。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/Curator/blob/dd95186f599af593737f95e9866abfb71cc15b0a/README.md#L91)，按示例准备输入和参数。入口为 `python tutorials/quickstart.py`。
2. 先处理一小批记录，对照来源核对字段、条数和缺失值。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/Curator)于 2026-12-30T14:29:20Z 记录 1979 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA-NeMo/Curator/commit/dd95186f599af593737f95e9866abfb71cc15b0a)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compose repeatable pipelines to load, filter, deduplicate and export model training corpora.

### Requirements

The example uses Python, nemo-curator. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/Curator/blob/dd95186f599af593737f95e9866abfb71cc15b0a/README.md) for setup details.

### Limitations

CPU dependencies cover basic text processing. Install GPU extras for accelerated deduplication and embedding.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/Curator/blob/dd95186f599af593737f95e9866abfb71cc15b0a/README.md#L91) to prepare the inputs and arguments for `python tutorials/quickstart.py`.
2. Process a small batch and compare fields, counts and missing values with the source.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/Curator) snapshot at 2026-12-30T14:29:20Z recorded 1979 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA-NeMo/Curator/commit/dd95186f599af593737f95e9866abfb71cc15b0a) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "curator",
    "name": "Curator",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/Curator",
    "repo_node_id": "R_kgDOLgeuJw",
    "category": "data",
    "summary": {
      "zh-CN": "将语料加载、过滤、去重与写出组合成可重复运行的模型训练数据处理流程。",
      "en": "Compose repeatable pipelines to load, filter, deduplicate and export model training corpora."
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
        "zh-CN": "将语料加载、过滤、去重与写出组合成可重复运行的模型训练数据处理流程。",
        "en": "Compose repeatable pipelines to load, filter, deduplicate and export model training corpora."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/Curator/blob/dd95186f599af593737f95e9866abfb71cc15b0a/README.md#L91"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/Curator/commit/dd95186f599af593737f95e9866abfb71cc15b0a",
        "occurred_at": "2026-12-29T22:26:31Z",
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
        "url": "https://github.com/NVIDIA-NeMo/Curator/blob/dd95186f599af593737f95e9866abfb71cc15b0a/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/Curator/blob/dd95186f599af593737f95e9866abfb71cc15b0a/README.md#L91"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/Curator"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "corpus-cleaning",
        "document-deduplication"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "python tutorials/quickstart.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/Curator",
    "stargazers_count": 1979,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/Curator",
    "repo_node_id": "R_kgDOLgeuJw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
