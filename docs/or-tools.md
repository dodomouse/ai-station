# or-tools

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/or-tools](https://github.com/google/or-tools)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 16962 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

把排程约束写成整数变量和关系，用 CP-SAT 求可行解。

### 主要功能

- 可从[上游文档](https://github.com/google/or-tools/blob/8a95284eb560d87599ce7c29622203681091ca7a/ortools/sat/samples/simple_sat_program.py)了解Python接口。
- **输入与输出**　源代码 → 表格数据

### 环境要求

示例使用 Python + OR-Tools。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`cp_model.CpModel()`](https://github.com/google/or-tools/blob/8a95284eb560d87599ce7c29622203681091ca7a/ortools/sat/samples/simple_sat_program.py#L28) 核对所需文件和配置。
2. 创建少量整数变量与约束，求解后逐条检查结果是否满足限制。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/or-tools) 在 2026-12-30T14:29:23Z 记录了 16962 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:21:10Z · commit](https://github.com/google/or-tools/commit/8a95284eb560d87599ce7c29622203681091ca7a)。

本次为文档复核，未安装或运行上游项目。

## English

Express scheduling constraints with integer variables and find feasible solutions with CP-SAT.

### Features

- [Upstream reference](https://github.com/google/or-tools/blob/8a95284eb560d87599ce7c29622203681091ca7a/ortools/sat/samples/simple_sat_program.py) · Python SDK
- **Inputs and outputs**　code → tables

### Requirements

The example uses Python + OR-Tools.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`cp_model.CpModel()`](https://github.com/google/or-tools/blob/8a95284eb560d87599ce7c29622203681091ca7a/ortools/sat/samples/simple_sat_program.py#L28) and check the settings for that revision.
2. Solve a few integer constraints and verify that each holds for the returned assignment.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/or-tools) recorded 16962 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:21:10Z](https://github.com/google/or-tools/commit/8a95284eb560d87599ce7c29622203681091ca7a).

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
    "id": "or-tools",
    "name": "or-tools",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/or-tools",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTEwMjA5Mg==",
    "category": "data",
    "summary": {
      "zh-CN": "把排程约束写成整数变量和关系，用 CP-SAT 求可行解。",
      "en": "Express scheduling constraints with integer variables and find feasible solutions with CP-SAT."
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
        "zh-CN": "把排程约束写成整数变量和关系，用 CP-SAT 求可行解。上游示例或接入说明见 cp_model.CpModel()。",
        "en": "Express scheduling constraints with integer variables and find feasible solutions with CP-SAT. See cp_model.CpModel() in the upstream reference."
      },
      "source_url": "https://github.com/google/or-tools/blob/8a95284eb560d87599ce7c29622203681091ca7a/ortools/sat/samples/simple_sat_program.py#L28"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/or-tools/commit/8a95284eb560d87599ce7c29622203681091ca7a",
        "occurred_at": "2026-12-30T13:21:10Z",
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
        "url": "https://github.com/google/or-tools/blob/8a95284eb560d87599ce7c29622203681091ca7a/ortools/sat/samples/simple_sat_program.py"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/or-tools/blob/8a95284eb560d87599ce7c29622203681091ca7a/ortools/sat/samples/simple_sat_program.py#L28"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/or-tools"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "express-scheduling-constraints-integer-variables-find-feasible-solutions-cp",
        "structured-data-processing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/or-tools",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTEwMjA5Mg==",
    "stargazers_count": 16962,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/or-tools"
  }
}
```

</details>
