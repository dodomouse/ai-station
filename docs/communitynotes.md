# communitynotes

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[twitter/communitynotes](https://github.com/twitter/communitynotes)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1906 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:11Z |

## 中文

### 主要功能

用社区笔记、评价和贡献者记录重算笔记评分，研究不同评价如何影响排序。

### 环境要求

示例环境为 Python 3.10, scoring/requirements.txt。安装与配置参见[对应版本的项目说明](https://github.com/twitter/communitynotes/blob/2fd4b7f37488c465577aada358382dd04d79fcbd/README.md)。

### 使用限制

须另行下载同一批公开数据，放入 scoring/src 并在该目录执行。

### 开始使用

1. 打开[上游用法](https://github.com/twitter/communitynotes/blob/2fd4b7f37488c465577aada358382dd04d79fcbd/README.md#L68)，按示例准备输入和参数。入口为 `python main.py`。
2. 重算评分，按笔记标识比较排名与状态。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/twitter/communitynotes)于 2026-12-30T14:29:11Z 记录 1906 Star，达到 1,000 Star 的收录门槛。[2026-12-18 的提交](https://github.com/twitter/communitynotes/commit/2fd4b7f37488c465577aada358382dd04d79fcbd)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Recompute Community Notes scores from notes, ratings and contributor data to study ranking behavior.

### Requirements

The example uses Python 3.10, scoring/requirements.txt. See the [project guide at the reviewed revision](https://github.com/twitter/communitynotes/blob/2fd4b7f37488c465577aada358382dd04d79fcbd/README.md) for setup details.

### Limitations

Download a consistent data snapshot separately and run from scoring/src with those files in place.

### Getting started

1. Follow the [upstream example](https://github.com/twitter/communitynotes/blob/2fd4b7f37488c465577aada358382dd04d79fcbd/README.md#L68) to prepare the inputs and arguments for `python main.py`.
2. Recompute scores and compare ranks and status by note ID.

### Review and sources

The [GitHub API](https://api.github.com/repos/twitter/communitynotes) snapshot at 2026-12-30T14:29:11Z recorded 1906 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-18](https://github.com/twitter/communitynotes/commit/2fd4b7f37488c465577aada358382dd04d79fcbd) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "communitynotes",
    "name": "communitynotes",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "twitter/communitynotes",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzI4MTQzNDI=",
    "category": "data",
    "summary": {
      "zh-CN": "用社区笔记、评价和贡献者记录重算笔记评分，研究不同评价如何影响排序。",
      "en": "Recompute Community Notes scores from notes, ratings and contributor data to study ranking behavior."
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
        "zh-CN": "用社区笔记、评价和贡献者记录重算笔记评分，研究不同评价如何影响排序。",
        "en": "Recompute Community Notes scores from notes, ratings and contributor data to study ranking behavior."
      },
      "source_url": "https://github.com/twitter/communitynotes/blob/2fd4b7f37488c465577aada358382dd04d79fcbd/README.md#L68"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/twitter/communitynotes/commit/2fd4b7f37488c465577aada358382dd04d79fcbd",
        "occurred_at": "2026-12-18T22:16:36Z",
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
        "url": "https://github.com/twitter/communitynotes/blob/2fd4b7f37488c465577aada358382dd04d79fcbd/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/twitter/communitynotes/blob/2fd4b7f37488c465577aada358382dd04d79fcbd/README.md#L68"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/twitter/communitynotes"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "note-ranking",
        "rating-analysis"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "python main.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "twitter/communitynotes",
    "stargazers_count": 1906,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/twitter/communitynotes",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzI4MTQzNDI=",
    "last_success_at": "2026-12-30T14:29:11Z"
  }
}
```

</details>
