# GlobalMLBuildingFootprints

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/GlobalMLBuildingFootprints](https://github.com/microsoft/GlobalMLBuildingFootprints)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2056 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

按区域读取卫星影像提取的建筑轮廓，分析覆盖范围与高度估计。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/GlobalMLBuildingFootprints/blob/82577ce04b0e30668a4eecef124c38ba08b86c13/README.md)了解数据集。
- **输入与输出**　网页 → JSON/YAML

### 环境要求

示例使用 GIS + GeoJSON。

### 使用限制

部分记录缺少高度或置信度，不同地区的影像时间也可能不同。

### 开始使用

1. 参照 [`GeoJSON`](https://github.com/microsoft/GlobalMLBuildingFootprints/blob/82577ce04b0e30668a4eecef124c38ba08b86c13/README.md#L46) 核对所需文件和配置。
2. 先加载单个区域的 GeoJSON，检查坐标范围和缺少高度的记录。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/GlobalMLBuildingFootprints) 在 2026-12-30T14:30:51Z 记录了 2056 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-18T15:55:02Z · commit](https://github.com/microsoft/GlobalMLBuildingFootprints/commit/82577ce04b0e30668a4eecef124c38ba08b86c13)。

本次为文档复核，未安装或运行上游项目。

## English

Load regional building footprints derived from satellite images and inspect height estimates.

### Features

- [Upstream reference](https://github.com/microsoft/GlobalMLBuildingFootprints/blob/82577ce04b0e30668a4eecef124c38ba08b86c13/README.md) · dataset
- **Inputs and outputs**　pages → JSON/YAML

### Requirements

The example uses GIS + GeoJSON.

### Limitations

Height and confidence may be missing. Imagery dates vary by region.

### Getting started

1. Open the upstream instructions at [`GeoJSON`](https://github.com/microsoft/GlobalMLBuildingFootprints/blob/82577ce04b0e30668a4eecef124c38ba08b86c13/README.md#L46) and check the settings for that revision.
2. Load GeoJSON for one region and check coordinate bounds and missing heights.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/GlobalMLBuildingFootprints) recorded 2056 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-18T15:55:02Z](https://github.com/microsoft/GlobalMLBuildingFootprints/commit/82577ce04b0e30668a4eecef124c38ba08b86c13).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "globalmlbuildingfootprints",
    "name": "GlobalMLBuildingFootprints",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/GlobalMLBuildingFootprints",
    "repo_node_id": "R_kgDOHOIsvg",
    "category": "data",
    "summary": {
      "zh-CN": "按区域读取卫星影像提取的建筑轮廓，分析覆盖范围与高度估计。",
      "en": "Load regional building footprints derived from satellite images and inspect height estimates."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按区域读取卫星影像提取的建筑轮廓，分析覆盖范围与高度估计。上游示例或接入说明见 GeoJSON。",
        "en": "Load regional building footprints derived from satellite images and inspect height estimates. See GeoJSON in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/GlobalMLBuildingFootprints/blob/82577ce04b0e30668a4eecef124c38ba08b86c13/README.md#L46"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/GlobalMLBuildingFootprints/commit/82577ce04b0e30668a4eecef124c38ba08b86c13",
        "occurred_at": "2026-11-18T15:55:02Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/GlobalMLBuildingFootprints/blob/82577ce04b0e30668a4eecef124c38ba08b86c13/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/GlobalMLBuildingFootprints/blob/82577ce04b0e30668a4eecef124c38ba08b86c13/README.md#L46"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/GlobalMLBuildingFootprints"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "load-regional-building-footprints-derived-satellite-images-inspect-height-e",
        "structured-data-processing"
      ],
      "inputs": [
        "url-webpage"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/GlobalMLBuildingFootprints",
    "repo_node_id": "R_kgDOHOIsvg",
    "stargazers_count": 2056,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/GlobalMLBuildingFootprints"
  }
}
```

</details>
