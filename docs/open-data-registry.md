# AWS Open Data Registry

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/open-data-registry](https://github.com/awslabs/open-data-registry)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1854 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

按 YAML 元数据定位开放数据集，提取访问地址与使用说明。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/open-data-registry/blob/a7dea46693bc8c9b6087289e605f7ce0e0906adb/README.md)了解数据集。
- **输入与输出**　JSON/YAML → 网页

### 环境要求

示例使用 YAML + AWS Open Data Registry。

### 使用限制

仓库提供描述与资源位置，数据体量和访问条件由各数据集决定。

### 开始使用

1. 参照 [`1000-genomes.yaml`](https://github.com/awslabs/open-data-registry/blob/a7dea46693bc8c9b6087289e605f7ce0e0906adb/README.md#L88) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/open-data-registry) 在 2026-12-30T14:29:18Z 记录了 1854 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T22:58:51Z · commit](https://github.com/awslabs/open-data-registry/commit/a7dea46693bc8c9b6087289e605f7ce0e0906adb)。

本次为文档复核，未安装或运行上游项目。

## English

Locate public datasets from YAML metadata and extract access paths and instructions.

### Features

- [Upstream reference](https://github.com/awslabs/open-data-registry/blob/a7dea46693bc8c9b6087289e605f7ce0e0906adb/README.md) · dataset
- **Inputs and outputs**　JSON/YAML → pages

### Requirements

The example uses YAML + AWS Open Data Registry.

### Limitations

The registry holds descriptions and locations. Size and access terms vary by dataset.

### Getting started

1. Open the upstream instructions at [`1000-genomes.yaml`](https://github.com/awslabs/open-data-registry/blob/a7dea46693bc8c9b6087289e605f7ce0e0906adb/README.md#L88) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/open-data-registry) recorded 1854 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T22:58:51Z](https://github.com/awslabs/open-data-registry/commit/a7dea46693bc8c9b6087289e605f7ce0e0906adb).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "open-data-registry",
    "name": "AWS Open Data Registry",
    "aliases": {
      "zh-CN": [],
      "en": [
        "open-data-registry"
      ]
    },
    "repository": "awslabs/open-data-registry",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5OTYyMzUwMA==",
    "category": "data",
    "summary": {
      "zh-CN": "按 YAML 元数据定位开放数据集，提取访问地址与使用说明。",
      "en": "Locate public datasets from YAML metadata and extract access paths and instructions."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按 YAML 元数据定位开放数据集，提取访问地址与使用说明。上游示例或接入说明见 1000-genomes.yaml。",
        "en": "Locate public datasets from YAML metadata and extract access paths and instructions. See 1000-genomes.yaml in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/open-data-registry/blob/a7dea46693bc8c9b6087289e605f7ce0e0906adb/README.md#L88"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/open-data-registry/commit/a7dea46693bc8c9b6087289e605f7ce0e0906adb",
        "occurred_at": "2026-12-29T22:58:51Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/awslabs/open-data-registry/blob/a7dea46693bc8c9b6087289e605f7ce0e0906adb/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/open-data-registry/blob/a7dea46693bc8c9b6087289e605f7ce0e0906adb/README.md#L88"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/open-data-registry"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "locate-public-datasets-yaml-metadata-extract-access-paths-instructions",
        "structured-data-processing"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "url-webpage"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "awslabs/open-data-registry",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5OTYyMzUwMA==",
    "stargazers_count": 1854,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/open-data-registry"
  }
}
```

</details>
