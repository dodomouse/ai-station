# DataDesigner

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/DataDesigner](https://github.com/NVIDIA-NeMo/DataDesigner)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2491 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

定义合成数据的列、采样方式与模型生成规则，预览记录并检查结构。

### 环境要求

示例环境为 Python, data-designer。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/DataDesigner/blob/49ec4763673b4aadd5766b60d43f7dc4184cdf2f/README.md)。

### 使用限制

模型生成列需要有效的模型配置，远程供应商还要求访问凭证。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/DataDesigner/blob/49ec4763673b4aadd5766b60d43f7dc4184cdf2f/README.md#L106)，按示例准备输入和参数。入口为 `data_designer.preview`。
2. 检查预览表的列类型、取值范围与缺失值，再增加生成行数。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/DataDesigner)于 2026-12-30T14:29:20Z 记录 2491 Star，达到 1,000 Star 的收录门槛。[2026-12-18 的提交](https://github.com/NVIDIA-NeMo/DataDesigner/commit/49ec4763673b4aadd5766b60d43f7dc4184cdf2f)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Define columns, samplers and model generation rules for synthetic datasets and preview sample records.

### Requirements

The example uses Python, data-designer. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/DataDesigner/blob/49ec4763673b4aadd5766b60d43f7dc4184cdf2f/README.md) for setup details.

### Limitations

Model-generated columns require a configured model and credentials for hosted providers.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/DataDesigner/blob/49ec4763673b4aadd5766b60d43f7dc4184cdf2f/README.md#L106) to prepare the inputs and arguments for `data_designer.preview`.
2. Check preview column types, ranges and missing values before increasing the row count.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/DataDesigner) snapshot at 2026-12-30T14:29:20Z recorded 2491 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-18](https://github.com/NVIDIA-NeMo/DataDesigner/commit/49ec4763673b4aadd5766b60d43f7dc4184cdf2f) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "datadesigner",
    "name": "DataDesigner",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/DataDesigner",
    "repo_node_id": "R_kgDOQDvTfw",
    "category": "data",
    "summary": {
      "zh-CN": "定义合成数据的列、采样方式与模型生成规则，预览记录并检查结构。",
      "en": "Define columns, samplers and model generation rules for synthetic datasets and preview sample records."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "定义合成数据的列、采样方式与模型生成规则，预览记录并检查结构。",
        "en": "Define columns, samplers and model generation rules for synthetic datasets and preview sample records."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/DataDesigner/blob/49ec4763673b4aadd5766b60d43f7dc4184cdf2f/README.md#L106"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/DataDesigner/commit/49ec4763673b4aadd5766b60d43f7dc4184cdf2f",
        "occurred_at": "2026-12-18T17:23:15Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVIDIA-NeMo/DataDesigner/blob/49ec4763673b4aadd5766b60d43f7dc4184cdf2f/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/DataDesigner/blob/49ec4763673b4aadd5766b60d43f7dc4184cdf2f/README.md#L106"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/DataDesigner"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "synthetic-data-generation",
        "schema-preview"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "data_designer.preview",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/DataDesigner",
    "stargazers_count": 2491,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/DataDesigner",
    "repo_node_id": "R_kgDOQDvTfw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
