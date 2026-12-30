# earthengine-api

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/earthengine-api](https://github.com/google/earthengine-api)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 3524 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在云端筛选遥感影像，按区域计算地理统计结果。

### 主要功能

- 可从[上游文档](https://github.com/google/earthengine-api/blob/97c443ace6c736c2c91d872de45331fb39752d3b/README.md)了解Python接口、JS/TS接口。
- **输入与输出**　源代码 → 图像 / 表格数据

### 环境要求

示例使用 Python + Earth Engine API。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`python_install`](https://github.com/google/earthengine-api/blob/97c443ace6c736c2c91d872de45331fb39752d3b/README.md#L8) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/earthengine-api) 在 2026-12-30T14:30:46Z 记录了 3524 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-24T05:34:24Z · commit](https://github.com/google/earthengine-api/commit/97c443ace6c736c2c91d872de45331fb39752d3b)。

本次为文档复核，未安装或运行上游项目。

## English

Filter remote sensing imagery and compute regional statistics in Earth Engine.

### Features

- [Upstream reference](https://github.com/google/earthengine-api/blob/97c443ace6c736c2c91d872de45331fb39752d3b/README.md) · Python SDK, JS/TS SDK
- **Inputs and outputs**　code → images / tables

### Requirements

The example uses Python + Earth Engine API.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`python_install`](https://github.com/google/earthengine-api/blob/97c443ace6c736c2c91d872de45331fb39752d3b/README.md#L8) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/earthengine-api) recorded 3524 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-24T05:34:24Z](https://github.com/google/earthengine-api/commit/97c443ace6c736c2c91d872de45331fb39752d3b).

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
    "id": "earthengine-api",
    "name": "earthengine-api",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/earthengine-api",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNDM1OTY5Nw==",
    "category": "data",
    "summary": {
      "zh-CN": "在云端筛选遥感影像，按区域计算地理统计结果。",
      "en": "Filter remote sensing imagery and compute regional statistics in Earth Engine."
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
        "zh-CN": "在云端筛选遥感影像，按区域计算地理统计结果。上游示例或接入说明见 python_install。",
        "en": "Filter remote sensing imagery and compute regional statistics in Earth Engine. See python_install in the upstream reference."
      },
      "source_url": "https://github.com/google/earthengine-api/blob/97c443ace6c736c2c91d872de45331fb39752d3b/README.md#L8"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/earthengine-api/commit/97c443ace6c736c2c91d872de45331fb39752d3b",
        "occurred_at": "2026-12-24T05:34:24Z",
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
        "url": "https://github.com/google/earthengine-api/blob/97c443ace6c736c2c91d872de45331fb39752d3b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/earthengine-api/blob/97c443ace6c736c2c91d872de45331fb39752d3b/README.md#L8"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/earthengine-api"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk",
        "js-ts-sdk"
      ],
      "capabilities": [
        "filter-remote-sensing-imagery-compute-regional-statistics-earth-engine",
        "structured-data-processing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "image",
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [
        "online-service-dependent"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/earthengine-api",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNDM1OTY5Nw==",
    "stargazers_count": 3524,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/earthengine-api"
  }
}
```

</details>
