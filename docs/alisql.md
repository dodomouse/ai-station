# AliSQL

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/AliSQL](https://github.com/alibaba/AliSQL)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 5996 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

给关系表中的嵌入列建立 HNSW 索引，按余弦或欧氏距离做近邻查询。

### 环境要求

示例环境为 AliSQL, MySQL 8.0.44。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/AliSQL/blob/3e8349f39fd1690633478406768ed2385c2ba2db/README.md)。

### 使用限制

向量功能默认关闭，建索引需使用 READ COMMITTED 隔离级别。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/AliSQL/blob/3e8349f39fd1690633478406768ed2385c2ba2db/README.md#L153)，按示例准备输入和参数。入口为 `CREATE VECTOR INDEX`。
2. 准备一条有已知答案的查询，核对返回记录与预期结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/AliSQL)于 2026-12-30T14:29:16Z 记录 5996 Star，达到 1,000 Star 的收录门槛。[2026-10-16 的提交](https://github.com/alibaba/AliSQL/commit/3e8349f39fd1690633478406768ed2385c2ba2db)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Index embedding columns with HNSW and retrieve neighbors by cosine or Euclidean distance in SQL.

### Requirements

The example uses AliSQL, MySQL 8.0.44. See the [project guide at the reviewed revision](https://github.com/alibaba/AliSQL/blob/3e8349f39fd1690633478406768ed2385c2ba2db/README.md) for setup details.

### Limitations

Enable vector features explicitly and use READ COMMITTED isolation for vector indexes.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/AliSQL/blob/3e8349f39fd1690633478406768ed2385c2ba2db/README.md#L153) to prepare the inputs and arguments for `CREATE VECTOR INDEX`.
2. Check the returned records against a query with a known answer.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/AliSQL) snapshot at 2026-12-30T14:29:16Z recorded 5996 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-16](https://github.com/alibaba/AliSQL/commit/3e8349f39fd1690633478406768ed2385c2ba2db) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "alisql",
    "name": "AliSQL",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/AliSQL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NDI4OTU0NQ==",
    "category": "data",
    "summary": {
      "zh-CN": "给关系表中的嵌入列建立 HNSW 索引，按余弦或欧氏距离做近邻查询。",
      "en": "Index embedding columns with HNSW and retrieve neighbors by cosine or Euclidean distance in SQL."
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
        "zh-CN": "给关系表中的嵌入列建立 HNSW 索引，按余弦或欧氏距离做近邻查询。",
        "en": "Index embedding columns with HNSW and retrieve neighbors by cosine or Euclidean distance in SQL."
      },
      "source_url": "https://github.com/alibaba/AliSQL/blob/3e8349f39fd1690633478406768ed2385c2ba2db/README.md#L153"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/AliSQL/commit/3e8349f39fd1690633478406768ed2385c2ba2db",
        "occurred_at": "2026-10-16T07:52:09Z",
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
        "url": "https://github.com/alibaba/AliSQL/blob/3e8349f39fd1690633478406768ed2385c2ba2db/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/AliSQL/blob/3e8349f39fd1690633478406768ed2385c2ba2db/README.md#L153"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/AliSQL"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "vector-indexing",
        "nearest-neighbor-search"
      ],
      "inputs": [
        "vector-embedding",
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "CREATE VECTOR INDEX",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/AliSQL",
    "stargazers_count": 5996,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/AliSQL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NDI4OTU0NQ==",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
