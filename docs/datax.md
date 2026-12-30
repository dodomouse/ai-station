# DataX

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/DataX](https://github.com/alibaba/DataX)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 17432 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

按作业配置在异构数据源间批量搬运记录，为训练与分析准备数据表。

### 环境要求

示例环境为 JDK 8–21, DataX。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/DataX/blob/f0b16104681c9a6434108d07db72605d5775b3b9/README.md)。

### 使用限制

精简版首次运行需要联网下载插件依赖，Windows 使用 bin/datax.bat。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/DataX/blob/f0b16104681c9a6434108d07db72605d5775b3b9/README.md#L30)，按示例准备输入和参数。入口为 `bin/datax.sh`。
2. 先处理一小批记录，对照来源核对字段、条数和缺失值。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/DataX)于 2026-12-30T14:29:16Z 记录 17432 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/alibaba/DataX/commit/f0b16104681c9a6434108d07db72605d5775b3b9)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Transfer batches between heterogeneous sources to prepare training and analytics tables.

### Requirements

The example uses JDK 8–21, DataX. See the [project guide at the reviewed revision](https://github.com/alibaba/DataX/blob/f0b16104681c9a6434108d07db72605d5775b3b9/README.md) for setup details.

### Limitations

The lite package fetches plugin dependencies on first use. On Windows use bin/datax.bat.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/DataX/blob/f0b16104681c9a6434108d07db72605d5775b3b9/README.md#L30) to prepare the inputs and arguments for `bin/datax.sh`.
2. Process a small batch and compare fields, counts and missing values with the source.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/DataX) snapshot at 2026-12-30T14:29:16Z recorded 17432 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/alibaba/DataX/commit/f0b16104681c9a6434108d07db72605d5775b3b9) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "datax",
    "name": "DataX",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/DataX",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTc5NjU5NzI=",
    "category": "data",
    "summary": {
      "zh-CN": "按作业配置在异构数据源间批量搬运记录，为训练与分析准备数据表。",
      "en": "Transfer batches between heterogeneous sources to prepare training and analytics tables."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按作业配置在异构数据源间批量搬运记录，为训练与分析准备数据表。",
        "en": "Transfer batches between heterogeneous sources to prepare training and analytics tables."
      },
      "source_url": "https://github.com/alibaba/DataX/blob/f0b16104681c9a6434108d07db72605d5775b3b9/README.md#L30"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/DataX/commit/f0b16104681c9a6434108d07db72605d5775b3b9",
        "occurred_at": "2026-12-30T01:52:34Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/alibaba/DataX/blob/f0b16104681c9a6434108d07db72605d5775b3b9/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/DataX/blob/f0b16104681c9a6434108d07db72605d5775b3b9/README.md#L30"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/DataX"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "batch-data-transfer",
        "data-source-connectors"
      ],
      "inputs": [
        "json-yaml",
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "bin/datax.sh",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/DataX",
    "stargazers_count": 17432,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/DataX",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTc5NjU5NzI=",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
