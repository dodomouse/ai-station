# uncertainty-baselines

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/uncertainty-baselines](https://github.com/google/uncertainty-baselines)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1608 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

复现不确定性估计基线，在 CIFAR 等任务上比较模型可靠性。

### 主要功能

- 可从[上游文档](https://github.com/google/uncertainty-baselines/blob/8df4ebf33ebf98f42e0cef92abebc99a5a62b455/README.md)了解命令行。
- **输入与输出**　图像 → 表格数据

### 环境要求

示例使用 Python + TensorFlow。

### 使用限制

指标取决于数据集、采样方法和评分规则，跨配置比较前需对齐这些条件。

### 开始使用

1. 参照 [`python baselines/cifar/batchensemble.py`](https://github.com/google/uncertainty-baselines/blob/8df4ebf33ebf98f42e0cef92abebc99a5a62b455/README.md#L73) 核对所需文件和配置。
2. 用一个已知结果的样例校验评测流程，保留逐项结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/uncertainty-baselines) 在 2026-12-30T14:30:46Z 记录了 1608 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:54:39Z · commit](https://github.com/google/uncertainty-baselines/commit/8df4ebf33ebf98f42e0cef92abebc99a5a62b455)。

本次为文档复核，未安装或运行上游项目。

## English

Reproduce uncertainty baselines and compare model reliability on CIFAR tasks.

### Features

- [Upstream reference](https://github.com/google/uncertainty-baselines/blob/8df4ebf33ebf98f42e0cef92abebc99a5a62b455/README.md) · CLI
- **Inputs and outputs**　images → tables

### Requirements

The example uses Python + TensorFlow.

### Limitations

Scores depend on the dataset, sampling and scoring rules. Align those conditions before comparing runs.

### Getting started

1. Open the upstream instructions at [`python baselines/cifar/batchensemble.py`](https://github.com/google/uncertainty-baselines/blob/8df4ebf33ebf98f42e0cef92abebc99a5a62b455/README.md#L73) and check the settings for that revision.
2. Check the evaluation against a known case and retain per-case results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/uncertainty-baselines) recorded 1608 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:54:39Z](https://github.com/google/uncertainty-baselines/commit/8df4ebf33ebf98f42e0cef92abebc99a5a62b455).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "uncertainty-baselines",
    "name": "uncertainty-baselines",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/uncertainty-baselines",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODAwMjYyMDE=",
    "category": "ai",
    "summary": {
      "zh-CN": "复现不确定性估计基线，在 CIFAR 等任务上比较模型可靠性。",
      "en": "Reproduce uncertainty baselines and compare model reliability on CIFAR tasks."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "复现不确定性估计基线，在 CIFAR 等任务上比较模型可靠性。上游示例或接入说明见 python baselines/cifar/batchensemble.py。",
        "en": "Reproduce uncertainty baselines and compare model reliability on CIFAR tasks. See python baselines/cifar/batchensemble.py in the upstream reference."
      },
      "source_url": "https://github.com/google/uncertainty-baselines/blob/8df4ebf33ebf98f42e0cef92abebc99a5a62b455/README.md#L73"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/uncertainty-baselines/commit/8df4ebf33ebf98f42e0cef92abebc99a5a62b455",
        "occurred_at": "2026-12-29T19:54:39Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google/uncertainty-baselines/blob/8df4ebf33ebf98f42e0cef92abebc99a5a62b455/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/uncertainty-baselines/blob/8df4ebf33ebf98f42e0cef92abebc99a5a62b455/README.md#L73"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/uncertainty-baselines"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "reproduce-uncertainty-baselines-compare-model-reliability-cifar-tasks",
        "model-evaluation"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/uncertainty-baselines",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODAwMjYyMDE=",
    "stargazers_count": 1608,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/uncertainty-baselines"
  }
}
```

</details>
