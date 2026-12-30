# wcdb

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/wcdb](https://github.com/Tencent/wcdb)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 11680 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

将移动应用对象映射到 SQLite 表，用 WINQ 按字段条件检索本地记录。

### 环境要求

示例环境为 C++, WCDB, SQLite。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/wcdb/blob/093b98d3c13128cb2b83354e98fcb3b30e40d73f/README.md)。

### 使用限制

示例依赖 Sample 类型的字段映射和已建数据表，移植时要替换两者。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/wcdb/blob/093b98d3c13128cb2b83354e98fcb3b30e40d73f/README.md#L24)，按示例准备输入和参数。入口为 `database.getAllObjects`。
2. 写入一条临时记录，按相同键或条件回读，比较值与数据类型。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/wcdb)于 2026-12-30T14:29:14Z 记录 11680 Star，达到 1,000 Star 的收录门槛。[2026-12-26 的提交](https://github.com/Tencent/wcdb/commit/093b98d3c13128cb2b83354e98fcb3b30e40d73f)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Map mobile app objects to SQLite tables and retrieve local records using typed WINQ predicates.

### Requirements

The example uses C++, WCDB, SQLite. See the [project guide at the reviewed revision](https://github.com/Tencent/wcdb/blob/093b98d3c13128cb2b83354e98fcb3b30e40d73f/README.md) for setup details.

### Limitations

Replace both the Sample field mapping and the preexisting table used by the example.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/wcdb/blob/093b98d3c13128cb2b83354e98fcb3b30e40d73f/README.md#L24) to prepare the inputs and arguments for `database.getAllObjects`.
2. Write a temporary record and read it back with the same key or predicate. Compare both value and type.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/wcdb) snapshot at 2026-12-30T14:29:14Z recorded 11680 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-26](https://github.com/Tencent/wcdb/commit/093b98d3c13128cb2b83354e98fcb3b30e40d73f) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "wcdb",
    "name": "wcdb",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/wcdb",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5MDk2MTYzNA==",
    "category": "data",
    "summary": {
      "zh-CN": "将移动应用对象映射到 SQLite 表，用 WINQ 按字段条件检索本地记录。",
      "en": "Map mobile app objects to SQLite tables and retrieve local records using typed WINQ predicates."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将移动应用对象映射到 SQLite 表，用 WINQ 按字段条件检索本地记录。",
        "en": "Map mobile app objects to SQLite tables and retrieve local records using typed WINQ predicates."
      },
      "source_url": "https://github.com/Tencent/wcdb/blob/093b98d3c13128cb2b83354e98fcb3b30e40d73f/README.md#L24"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/wcdb/commit/093b98d3c13128cb2b83354e98fcb3b30e40d73f",
        "occurred_at": "2026-12-26T13:23:32Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent/wcdb/blob/093b98d3c13128cb2b83354e98fcb3b30e40d73f/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/wcdb/blob/093b98d3c13128cb2b83354e98fcb3b30e40d73f/README.md#L24"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/wcdb"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "sqlite-object-mapping",
        "typed-queries"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "android",
        "ios"
      ],
      "callable_entrypoint": "database.getAllObjects",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/wcdb",
    "stargazers_count": 11680,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/wcdb",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5MDk2MTYzNA==",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
