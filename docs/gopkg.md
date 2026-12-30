# gopkg

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[bytedance/gopkg](https://github.com/bytedance/gopkg)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2053 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

为 Go 工具缓存重复查询的结果，定期刷新数据并淘汰长期未用的键。

### 环境要求

示例环境为 Go, github.com/bytedance/gopkg/cache/asynccache。安装与配置参见[对应版本的项目说明](https://github.com/bytedance/gopkg/blob/ba2db058fb0d47061d94db1d464dcef869711c81/README.md)。

### 使用限制

首次拉取失败可能缓存错误，停用缓存时须调用 Close 释放资源。

### 开始使用

1. 打开[上游用法](https://github.com/bytedance/gopkg/blob/ba2db058fb0d47061d94db1d464dcef869711c81/cache/asynccache/README.md#L20)，按示例准备输入和参数。入口为 `GetOrSet`。
2. 写入一条临时记录，按相同键或条件回读，比较值与数据类型。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/bytedance/gopkg)于 2026-12-30T14:29:12Z 记录 2053 Star，达到 1,000 Star 的收录门槛。[2026-12-22 的提交](https://github.com/bytedance/gopkg/commit/ba2db058fb0d47061d94db1d464dcef869711c81)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Cache repeated lookups in Go tools, refresh values asynchronously and expire unused keys.

### Requirements

The example uses Go, github.com/bytedance/gopkg/cache/asynccache. See the [project guide at the reviewed revision](https://github.com/bytedance/gopkg/blob/ba2db058fb0d47061d94db1d464dcef869711c81/README.md) for setup details.

### Limitations

Initial fetch errors can persist until refresh succeeds. Close the cache when finished.

### Getting started

1. Follow the [upstream example](https://github.com/bytedance/gopkg/blob/ba2db058fb0d47061d94db1d464dcef869711c81/cache/asynccache/README.md#L20) to prepare the inputs and arguments for `GetOrSet`.
2. Write a temporary record and read it back with the same key or predicate. Compare both value and type.

### Review and sources

The [GitHub API](https://api.github.com/repos/bytedance/gopkg) snapshot at 2026-12-30T14:29:12Z recorded 2053 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-22](https://github.com/bytedance/gopkg/commit/ba2db058fb0d47061d94db1d464dcef869711c81) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "gopkg",
    "name": "gopkg",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "bytedance/gopkg",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTEwNjA1MjQ=",
    "category": "development",
    "summary": {
      "zh-CN": "为 Go 工具缓存重复查询的结果，定期刷新数据并淘汰长期未用的键。",
      "en": "Cache repeated lookups in Go tools, refresh values asynchronously and expire unused keys."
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
        "zh-CN": "为 Go 工具缓存重复查询的结果，定期刷新数据并淘汰长期未用的键。",
        "en": "Cache repeated lookups in Go tools, refresh values asynchronously and expire unused keys."
      },
      "source_url": "https://github.com/bytedance/gopkg/blob/ba2db058fb0d47061d94db1d464dcef869711c81/cache/asynccache/README.md#L20"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/bytedance/gopkg/commit/ba2db058fb0d47061d94db1d464dcef869711c81",
        "occurred_at": "2026-12-22T03:30:44Z",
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
        "url": "https://github.com/bytedance/gopkg/blob/ba2db058fb0d47061d94db1d464dcef869711c81/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/bytedance/gopkg/blob/ba2db058fb0d47061d94db1d464dcef869711c81/cache/asynccache/README.md#L20"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/bytedance/gopkg"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "async-caching",
        "cache-expiration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "GetOrSet",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "bytedance/gopkg",
    "stargazers_count": 2053,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/bytedance/gopkg",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTEwNjA1MjQ=",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
