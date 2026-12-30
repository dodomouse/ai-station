# deepvariant

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/deepvariant](https://github.com/google/deepvariant)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3865 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

对已有测序比对数据进行变异判定，输出带置信信息的变异记录。

### 主要功能

- 可从[上游文档](https://github.com/google/deepvariant/blob/45f2627504c59785ea2b88d0256a2ec347bce7b4/README.md)了解Docker服务。
- **输入与输出**　二进制文件 → 表格数据

### 环境要求

示例使用 Docker + DeepVariant。

### 使用限制

需使用与输入数据匹配的模型，研究输出不能单独作为诊断依据。

### 开始使用

1. 参照 [`call_variants`](https://github.com/google/deepvariant/blob/45f2627504c59785ea2b88d0256a2ec347bce7b4/README.md#L120) 核对所需文件和配置。
2. 从一个样例批次开始，检查结果的形状、单位和取值范围。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/deepvariant) 在 2026-12-30T14:29:23Z 记录了 3865 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T11:26:15Z · issue](https://github.com/google/deepvariant/issues/1113)。

本次为文档复核，未安装或运行上游项目。

## English

Classify variants from aligned sequencing data and produce scored variant records.

### Features

- [Upstream reference](https://github.com/google/deepvariant/blob/45f2627504c59785ea2b88d0256a2ec347bce7b4/README.md) · Docker service
- **Inputs and outputs**　binaries → tables

### Requirements

The example uses Docker + DeepVariant.

### Limitations

Match the model to the input data. Predictions alone do not establish a diagnosis.

### Getting started

1. Open the upstream instructions at [`call_variants`](https://github.com/google/deepvariant/blob/45f2627504c59785ea2b88d0256a2ec347bce7b4/README.md#L120) and check the settings for that revision.
2. Inspect the shape, units and range of results from a sample batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/deepvariant) recorded 3865 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-18T11:26:15Z](https://github.com/google/deepvariant/issues/1113).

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
    "id": "deepvariant",
    "name": "deepvariant",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/deepvariant",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTE3NTEyOTM=",
    "category": "ai",
    "summary": {
      "zh-CN": "对已有测序比对数据进行变异判定，输出带置信信息的变异记录。",
      "en": "Classify variants from aligned sequencing data and produce scored variant records."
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
        "zh-CN": "对已有测序比对数据进行变异判定，输出带置信信息的变异记录。上游示例或接入说明见 call_variants。",
        "en": "Classify variants from aligned sequencing data and produce scored variant records. See call_variants in the upstream reference."
      },
      "source_url": "https://github.com/google/deepvariant/blob/45f2627504c59785ea2b88d0256a2ec347bce7b4/README.md#L120"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/google/deepvariant/issues/1113",
        "occurred_at": "2026-12-18T11:26:15Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google/deepvariant/blob/45f2627504c59785ea2b88d0256a2ec347bce7b4/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/deepvariant/blob/45f2627504c59785ea2b88d0256a2ec347bce7b4/README.md#L120"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/deepvariant"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "docker-service"
      ],
      "capabilities": [
        "classify-variants-aligned-sequencing-data-produce-scored-variant-records",
        "predictive-modeling"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "docker"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/deepvariant",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTE3NTEyOTM=",
    "stargazers_count": 3865,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/deepvariant"
  }
}
```

</details>
