# samples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[xdevplatform/samples](https://github.com/xdevplatform/samples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 3215 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:11Z |

## 中文

### 主要功能

提供 X API v2 多语言示例，可按搜索条件提取近期帖子作为文本分析输入。

### 环境要求

示例环境为 Python, xdk。安装与配置参见[对应版本的项目说明](https://github.com/xdevplatform/samples/blob/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2/README.md)。

### 使用限制

在 python 目录运行示例前设置 BEARER_TOKEN，查询范围受端点权限限制。

### 开始使用

1. 打开[上游用法](https://github.com/xdevplatform/samples/blob/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2/README.md#L51)，按示例准备输入和参数。入口为 `python posts/search_recent.py`。
2. 先处理一小批记录，对照来源核对字段、条数和缺失值。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/xdevplatform/samples)于 2026-12-30T14:29:11Z 记录 3215 Star，达到 1,000 Star 的收录门槛。[2026-12-11 的提交](https://github.com/xdevplatform/samples/commit/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Run X API v2 examples in several languages to collect recent posts for text analysis.

### Requirements

The example uses Python, xdk. See the [project guide at the reviewed revision](https://github.com/xdevplatform/samples/blob/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2/README.md) for setup details.

### Limitations

Set BEARER_TOKEN before running from the python directory. Endpoint permissions determine the available results.

### Getting started

1. Follow the [upstream example](https://github.com/xdevplatform/samples/blob/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2/README.md#L51) to prepare the inputs and arguments for `python posts/search_recent.py`.
2. Process a small batch and compare fields, counts and missing values with the source.

### Review and sources

The [GitHub API](https://api.github.com/repos/xdevplatform/samples) snapshot at 2026-12-30T14:29:11Z recorded 3215 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-11](https://github.com/xdevplatform/samples/commit/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "samples",
    "name": "samples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "xdevplatform/samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODcwNjkxODA=",
    "category": "data",
    "summary": {
      "zh-CN": "提供 X API v2 多语言示例，可按搜索条件提取近期帖子作为文本分析输入。",
      "en": "Run X API v2 examples in several languages to collect recent posts for text analysis."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供 X API v2 多语言示例，可按搜索条件提取近期帖子作为文本分析输入。",
        "en": "Run X API v2 examples in several languages to collect recent posts for text analysis."
      },
      "source_url": "https://github.com/xdevplatform/samples/blob/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2/README.md#L51"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/xdevplatform/samples/commit/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2",
        "occurred_at": "2026-12-11T03:36:36Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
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
        "url": "https://github.com/xdevplatform/samples/blob/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/xdevplatform/samples/blob/8194fb4f7cb6d24905e8d9ec69010f8e1d2844a2/README.md#L51"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/xdevplatform/samples"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "recent-post-search",
        "x-api-examples"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "python posts/search_recent.py",
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "xdevplatform/samples",
    "stargazers_count": 3215,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/xdevplatform/samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODcwNjkxODA=",
    "last_success_at": "2026-12-30T14:29:11Z"
  }
}
```

</details>
