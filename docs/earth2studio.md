# earth2studio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/earth2studio](https://github.com/NVIDIA/earth2studio)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1303 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

读取气象初值并逐步运行天气预测模型，将预报场写入 Zarr 并绘制气温图。

### 环境要求

示例环境为 Python, Earth2Studio, DLWP, GFS, Zarr。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/earth2studio/blob/cc0ef89931d71ed56a834cf9d16080379a53b8f4/README.md)。

### 使用限制

需获取 DLWP 模型包和所选初始时间的 GFS 数据，示例日期固定。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/earth2studio/blob/cc0ef89931d71ed56a834cf9d16080379a53b8f4/examples/01_getting_started/01_deterministic_workflow.py#L48)，按示例准备输入和参数。入口为 `run.deterministic`。
2. 核对预测时间步和变量名，检查导出的两米气温图。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/earth2studio)于 2026-12-30T14:29:20Z 记录 1303 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA/earth2studio/commit/cc0ef89931d71ed56a834cf9d16080379a53b8f4)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Run a weather model from initial conditions, store forecasts in Zarr and plot a temperature field.

### Requirements

The example uses Python, Earth2Studio, DLWP, GFS, Zarr. See the [project guide at the reviewed revision](https://github.com/NVIDIA/earth2studio/blob/cc0ef89931d71ed56a834cf9d16080379a53b8f4/README.md) for setup details.

### Limitations

Fetch the DLWP model package and GFS data for the initialization time specified in the example.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/earth2studio/blob/cc0ef89931d71ed56a834cf9d16080379a53b8f4/examples/01_getting_started/01_deterministic_workflow.py#L48) to prepare the inputs and arguments for `run.deterministic`.
2. Verify the forecast step and variable name and inspect the two-meter temperature map.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/earth2studio) snapshot at 2026-12-30T14:29:20Z recorded 1303 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA/earth2studio/commit/cc0ef89931d71ed56a834cf9d16080379a53b8f4) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:52:12Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "earth2studio",
    "name": "earth2studio",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/earth2studio",
    "repo_node_id": "R_kgDOLqYMgA",
    "category": "data",
    "summary": {
      "zh-CN": "读取气象初值并逐步运行天气预测模型，将预报场写入 Zarr 并绘制气温图。",
      "en": "Run a weather model from initial conditions, store forecasts in Zarr and plot a temperature field."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:52:12Z",
        "en": "2026-12-30T14:52:12Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "读取气象初值并逐步运行天气预测模型，将预报场写入 Zarr 并绘制气温图。",
        "en": "Run a weather model from initial conditions, store forecasts in Zarr and plot a temperature field."
      },
      "source_url": "https://github.com/NVIDIA/earth2studio/blob/cc0ef89931d71ed56a834cf9d16080379a53b8f4/examples/01_getting_started/01_deterministic_workflow.py#L48"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/earth2studio/commit/cc0ef89931d71ed56a834cf9d16080379a53b8f4",
        "occurred_at": "2026-12-29T18:32:10Z",
        "reviewed_at": "2026-12-30T14:52:12Z",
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
        "url": "https://github.com/NVIDIA/earth2studio/blob/cc0ef89931d71ed56a834cf9d16080379a53b8f4/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/earth2studio/blob/cc0ef89931d71ed56a834cf9d16080379a53b8f4/examples/01_getting_started/01_deterministic_workflow.py#L48"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/earth2studio"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "weather-inference",
        "forecast-visualization"
      ],
      "inputs": [
        "sensor-telemetry"
      ],
      "outputs": [
        "image",
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "run.deterministic",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/earth2studio",
    "stargazers_count": 1303,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/earth2studio",
    "repo_node_id": "R_kgDOLqYMgA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
