# dgx-spark-playbooks

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/dgx-spark-playbooks](https://github.com/NVIDIA/dgx-spark-playbooks)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1569 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

按 DGX Spark 操作指南运行数据分析笔记本，对比 pandas 和 GPU 加速的处理流程。

### 环境要求

示例环境为 DGX Spark, Conda, Jupyter, CUDA-X。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3cef48dad40df22556dec43e08798bcd731e/README.md)。

### 使用限制

示例针对 Spark 硬件，需先按步骤创建并激活 rapids-test 环境。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3cef48dad40df22556dec43e08798bcd731e/nvidia/cuda-x-data-science/README.md#L70)，按示例准备输入和参数。入口为 `jupyter notebook cudf_pandas_demo.ipynb`。
2. 完成一个独立示例，对照文档核对中间结果并记录环境差异。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/dgx-spark-playbooks)于 2026-12-30T14:29:20Z 记录 1569 Star，达到 1,000 Star 的收录门槛。[2026-12-18 的提交](https://github.com/NVIDIA/dgx-spark-playbooks/commit/c2de3cef48dad40df22556dec43e08798bcd731e)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Follow DGX Spark playbooks to compare pandas workflows with GPU-accelerated analytics in notebooks.

### Requirements

The example uses DGX Spark, Conda, Jupyter, CUDA-X. See the [project guide at the reviewed revision](https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3cef48dad40df22556dec43e08798bcd731e/README.md) for setup details.

### Limitations

The example targets DGX Spark hardware. Create and activate the rapids-test environment first.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3cef48dad40df22556dec43e08798bcd731e/nvidia/cuda-x-data-science/README.md#L70) to prepare the inputs and arguments for `jupyter notebook cudf_pandas_demo.ipynb`.
2. Complete one standalone example and compare intermediate results with the guide, recording any environment differences.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/dgx-spark-playbooks) snapshot at 2026-12-30T14:29:20Z recorded 1569 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-18](https://github.com/NVIDIA/dgx-spark-playbooks/commit/c2de3cef48dad40df22556dec43e08798bcd731e) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "dgx-spark-playbooks",
    "name": "dgx-spark-playbooks",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/dgx-spark-playbooks",
    "repo_node_id": "R_kgDOP7yU-g",
    "category": "knowledge",
    "summary": {
      "zh-CN": "按 DGX Spark 操作指南运行数据分析笔记本，对比 pandas 和 GPU 加速的处理流程。",
      "en": "Follow DGX Spark playbooks to compare pandas workflows with GPU-accelerated analytics in notebooks."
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
        "zh-CN": "按 DGX Spark 操作指南运行数据分析笔记本，对比 pandas 和 GPU 加速的处理流程。",
        "en": "Follow DGX Spark playbooks to compare pandas workflows with GPU-accelerated analytics in notebooks."
      },
      "source_url": "https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3cef48dad40df22556dec43e08798bcd731e/nvidia/cuda-x-data-science/README.md#L70"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/dgx-spark-playbooks/commit/c2de3cef48dad40df22556dec43e08798bcd731e",
        "occurred_at": "2026-12-18T00:30:18Z",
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
        "url": "https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3cef48dad40df22556dec43e08798bcd731e/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3cef48dad40df22556dec43e08798bcd731e/nvidia/cuda-x-data-science/README.md#L70"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/dgx-spark-playbooks"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "documentation-book",
        "python-sdk"
      ],
      "capabilities": [
        "gpu-data-science",
        "dgx-spark-tutorials"
      ],
      "inputs": [
        "source-code",
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "jupyter notebook cudf_pandas_demo.ipynb",
      "constraints": [
        "requires-hardware-device"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/dgx-spark-playbooks",
    "stargazers_count": 1569,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/dgx-spark-playbooks",
    "repo_node_id": "R_kgDOP7yU-g",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
