# open-location-code

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/open-location-code](https://github.com/google/open-location-code)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 4383 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

将经纬度编码成 Plus Code，解码得到位置区域。

### 主要功能

- 可从[上游文档](https://github.com/google/open-location-code/blob/448c1cb287d259c30c453474383a31467b632ac6/python/openlocationcode/openlocationcode.py)了解Python接口。
- **输入与输出**　表格数据 → 文本

### 环境要求

示例使用 Python + Open Location Code。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`encode(latitude, longitude, codeLength=PAIR_CODE_LENGTH_)`](https://github.com/google/open-location-code/blob/448c1cb287d259c30c453474383a31467b632ac6/python/openlocationcode/openlocationcode.py#L262) 核对所需文件和配置。
2. 为一组坐标编码再解码，检查原位置是否落在返回区域内。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/open-location-code) 在 2026-12-30T14:29:23Z 记录了 4383 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-07T11:08:27Z · commit](https://github.com/google/open-location-code/commit/448c1cb287d259c30c453474383a31467b632ac6)。

本次为文档复核，未安装或运行上游项目。

## English

Encode coordinates as Plus Codes and recover the corresponding geographic area.

### Features

- [Upstream reference](https://github.com/google/open-location-code/blob/448c1cb287d259c30c453474383a31467b632ac6/python/openlocationcode/openlocationcode.py) · Python SDK
- **Inputs and outputs**　tables → text

### Requirements

The example uses Python + Open Location Code.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`encode(latitude, longitude, codeLength=PAIR_CODE_LENGTH_)`](https://github.com/google/open-location-code/blob/448c1cb287d259c30c453474383a31467b632ac6/python/openlocationcode/openlocationcode.py#L262) and check the settings for that revision.
2. Encode and decode one coordinate pair and verify that the returned area contains the original point.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/open-location-code) recorded 4383 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-07T11:08:27Z](https://github.com/google/open-location-code/commit/448c1cb287d259c30c453474383a31467b632ac6).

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
    "id": "open-location-code",
    "name": "open-location-code",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/open-location-code",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDY1MDE0Ng==",
    "category": "data",
    "summary": {
      "zh-CN": "将经纬度编码成 Plus Code，解码得到位置区域。",
      "en": "Encode coordinates as Plus Codes and recover the corresponding geographic area."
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
        "zh-CN": "将经纬度编码成 Plus Code，解码得到位置区域。上游示例或接入说明见 encode(latitude, longitude, codeLength=PAIR_CODE_LENGTH_)。",
        "en": "Encode coordinates as Plus Codes and recover the corresponding geographic area. See encode(latitude, longitude, codeLength=PAIR_CODE_LENGTH_) in the upstream reference."
      },
      "source_url": "https://github.com/google/open-location-code/blob/448c1cb287d259c30c453474383a31467b632ac6/python/openlocationcode/openlocationcode.py#L262"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/open-location-code/commit/448c1cb287d259c30c453474383a31467b632ac6",
        "occurred_at": "2026-12-07T11:08:27Z",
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
        "url": "https://github.com/google/open-location-code/blob/448c1cb287d259c30c453474383a31467b632ac6/python/openlocationcode/openlocationcode.py"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/open-location-code/blob/448c1cb287d259c30c453474383a31467b632ac6/python/openlocationcode/openlocationcode.py#L262"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/open-location-code"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "encode-coordinates-plus-codes-recover-corresponding-geographic-area",
        "structured-data-processing"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/open-location-code",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDY1MDE0Ng==",
    "stargazers_count": 4383,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/open-location-code"
  }
}
```

</details>
