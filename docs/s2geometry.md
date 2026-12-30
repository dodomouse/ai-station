# s2geometry

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/s2geometry](https://github.com/google/s2geometry)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2762 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在球面上建立空间索引，执行地理区域与位置查询。

### 主要功能

- 可从[上游文档](https://github.com/google/s2geometry/blob/eeec3e415ab76ad5d356991c61b3a80edaeadef8/README.md)了解C/C++接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 C++ + CMake ≥ 3.22。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`CMake`](https://github.com/google/s2geometry/blob/eeec3e415ab76ad5d356991c61b3a80edaeadef8/README.md#L53) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/s2geometry) 在 2026-12-30T14:30:46Z 记录了 2762 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-10T16:03:56Z · commit](https://github.com/google/s2geometry/commit/eeec3e415ab76ad5d356991c61b3a80edaeadef8)。

本次为文档复核，未安装或运行上游项目。

## English

Index spherical geometry and query geographic regions and locations.

### Features

- [Upstream reference](https://github.com/google/s2geometry/blob/eeec3e415ab76ad5d356991c61b3a80edaeadef8/README.md) · C/C++ SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses C++ + CMake ≥ 3.22.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`CMake`](https://github.com/google/s2geometry/blob/eeec3e415ab76ad5d356991c61b3a80edaeadef8/README.md#L53) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/s2geometry) recorded 2762 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-10T16:03:56Z](https://github.com/google/s2geometry/commit/eeec3e415ab76ad5d356991c61b3a80edaeadef8).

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
    "id": "s2geometry",
    "name": "s2geometry",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/s2geometry",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NjI5MTMzMA==",
    "category": "data",
    "summary": {
      "zh-CN": "在球面上建立空间索引，执行地理区域与位置查询。",
      "en": "Index spherical geometry and query geographic regions and locations."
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
        "zh-CN": "在球面上建立空间索引，执行地理区域与位置查询。上游示例或接入说明见 CMake。",
        "en": "Index spherical geometry and query geographic regions and locations. See CMake in the upstream reference."
      },
      "source_url": "https://github.com/google/s2geometry/blob/eeec3e415ab76ad5d356991c61b3a80edaeadef8/README.md#L53"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/s2geometry/commit/eeec3e415ab76ad5d356991c61b3a80edaeadef8",
        "occurred_at": "2026-12-10T16:03:56Z",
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
        "url": "https://github.com/google/s2geometry/blob/eeec3e415ab76ad5d356991c61b3a80edaeadef8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/s2geometry/blob/eeec3e415ab76ad5d356991c61b3a80edaeadef8/README.md#L53"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/s2geometry"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "index-spherical-geometry-query-geographic-regions-locations",
        "structured-data-processing"
      ],
      "inputs": [
        "sql-tabular-data"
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
    "full_name": "google/s2geometry",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NjI5MTMzMA==",
    "stargazers_count": 2762,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/s2geometry"
  }
}
```

</details>
