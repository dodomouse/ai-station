# zvec

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/zvec](https://github.com/alibaba/zvec)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 16377 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

在进程内创建向量集合，写入文档嵌入并检索相似记录。

### 环境要求

示例环境为 Python, zvec。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/zvec/blob/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0/README.md)。

### 使用限制

查询向量需匹配集合字段与维数，示例采用四维 FP32 向量。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/zvec/blob/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0/README.md#L116)，按示例准备输入和参数。入口为 `collection.query`。
2. 准备一条有已知答案的查询，核对返回记录与预期结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/zvec)于 2026-12-30T14:29:16Z 记录 16377 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/alibaba/zvec/commit/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Create an in-process vector collection, insert document embeddings and retrieve similar records.

### Requirements

The example uses Python, zvec. See the [project guide at the reviewed revision](https://github.com/alibaba/zvec/blob/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0/README.md) for setup details.

### Limitations

Match the query field and dimensions to the schema. The example uses four-dimensional FP32 vectors.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/zvec/blob/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0/README.md#L116) to prepare the inputs and arguments for `collection.query`.
2. Check the returned records against a query with a known answer.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/zvec) snapshot at 2026-12-30T14:29:16Z recorded 16377 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/alibaba/zvec/commit/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "zvec",
    "name": "zvec",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/zvec",
    "repo_node_id": "R_kgDOQjAFnQ",
    "category": "data",
    "summary": {
      "zh-CN": "在进程内创建向量集合，写入文档嵌入并检索相似记录。",
      "en": "Create an in-process vector collection, insert document embeddings and retrieve similar records."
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
        "zh-CN": "在进程内创建向量集合，写入文档嵌入并检索相似记录。",
        "en": "Create an in-process vector collection, insert document embeddings and retrieve similar records."
      },
      "source_url": "https://github.com/alibaba/zvec/blob/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0/README.md#L116"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/zvec/commit/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0",
        "occurred_at": "2026-12-30T14:04:21Z",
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
        "url": "https://github.com/alibaba/zvec/blob/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/zvec/blob/dcd9f5f745f7ff91986fb2eab12c9fc6194356d0/README.md#L116"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/zvec"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "vector-search",
        "embedded-indexing"
      ],
      "inputs": [
        "vector-embedding"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "collection.query",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/zvec",
    "stargazers_count": 16377,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/zvec",
    "repo_node_id": "R_kgDOQjAFnQ",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
