# weathernext

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/weathernext](https://github.com/google-deepmind/weathernext)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 7795 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

加载全球大气场数据，生成中期天气和气旋预报。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/weathernext/blob/fc3087ec614e1194878745205283b46a1ce50430/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Colab + WeatherNext 2。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`docs/weathernext2/wn2_demo.ipynb`](https://github.com/google-deepmind/weathernext/blob/fc3087ec614e1194878745205283b46a1ce50430/README.md#L97) 核对所需文件和配置。
2. 在演示笔记本选一个预报起点，对照观测检查时间轴与空间网格。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/weathernext) 在 2026-12-30T14:29:23Z 记录了 7795 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T10:18:55Z · commit](https://github.com/google-deepmind/weathernext/commit/fc3087ec614e1194878745205283b46a1ce50430)。

本次为文档复核，未安装或运行上游项目。

## English

Load atmospheric fields and generate medium-range weather and cyclone forecasts.

### Features

- [Upstream reference](https://github.com/google-deepmind/weathernext/blob/fc3087ec614e1194878745205283b46a1ce50430/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Colab + WeatherNext 2.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`docs/weathernext2/wn2_demo.ipynb`](https://github.com/google-deepmind/weathernext/blob/fc3087ec614e1194878745205283b46a1ce50430/README.md#L97) and check the settings for that revision.
2. Select a forecast origin in the notebook and verify time axes and spatial grids against observations.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/weathernext) recorded 7795 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T10:18:55Z](https://github.com/google-deepmind/weathernext/commit/fc3087ec614e1194878745205283b46a1ce50430).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "weathernext",
    "name": "weathernext",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/weathernext",
    "repo_node_id": "R_kgDOJ7gZzA",
    "category": "ai",
    "summary": {
      "zh-CN": "加载全球大气场数据，生成中期天气和气旋预报。",
      "en": "Load atmospheric fields and generate medium-range weather and cyclone forecasts."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "加载全球大气场数据，生成中期天气和气旋预报。上游示例或接入说明见 docs/weathernext2/wn2_demo.ipynb。",
        "en": "Load atmospheric fields and generate medium-range weather and cyclone forecasts. See docs/weathernext2/wn2_demo.ipynb in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/weathernext/blob/fc3087ec614e1194878745205283b46a1ce50430/README.md#L97"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/weathernext/commit/fc3087ec614e1194878745205283b46a1ce50430",
        "occurred_at": "2026-12-17T10:18:55Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google-deepmind/weathernext/blob/fc3087ec614e1194878745205283b46a1ce50430/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/weathernext/blob/fc3087ec614e1194878745205283b46a1ce50430/README.md#L97"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/weathernext"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "load-atmospheric-fields-generate-medium-range-weather-cyclone-forecasts",
        "predictive-modeling"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/weathernext",
    "repo_node_id": "R_kgDOJ7gZzA",
    "stargazers_count": 7795,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-deepmind/weathernext"
  }
}
```

</details>
