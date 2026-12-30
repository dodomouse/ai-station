# pict

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/pict](https://github.com/microsoft/pict)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1491 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

从参数取值和约束生成组合测试表，减少重复用例。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/pict/blob/77dfe5117b8191330f842a21ce8512ed53dde948/README.md)了解命令行。
- **输入与输出**　文本 → 表格数据

### 环境要求

示例使用 PICT CLI。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`./pict test/+real/real100.txt`](https://github.com/microsoft/pict/blob/77dfe5117b8191330f842a21ce8512ed53dde948/README.md#L44) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/pict) 在 2026-12-30T14:30:54Z 记录了 1491 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T21:41:17Z · commit](https://github.com/microsoft/pict/commit/77dfe5117b8191330f842a21ce8512ed53dde948)。

本次为文档复核，未安装或运行上游项目。

## English

Generate pairwise test matrices from parameter constraints and reduce redundant cases.

### Features

- [Upstream reference](https://github.com/microsoft/pict/blob/77dfe5117b8191330f842a21ce8512ed53dde948/README.md) · CLI
- **Inputs and outputs**　text → tables

### Requirements

The example uses PICT CLI.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`./pict test/+real/real100.txt`](https://github.com/microsoft/pict/blob/77dfe5117b8191330f842a21ce8512ed53dde948/README.md#L44) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/pict) recorded 1491 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T21:41:17Z](https://github.com/microsoft/pict/commit/77dfe5117b8191330f842a21ce8512ed53dde948).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pict",
    "name": "pict",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/pict",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NDM5MzIzMg==",
    "category": "development",
    "summary": {
      "zh-CN": "从参数取值和约束生成组合测试表，减少重复用例。",
      "en": "Generate pairwise test matrices from parameter constraints and reduce redundant cases."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从参数取值和约束生成组合测试表，减少重复用例。上游示例或接入说明见 ./pict test/+real/real100.txt。",
        "en": "Generate pairwise test matrices from parameter constraints and reduce redundant cases. See ./pict test/+real/real100.txt in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/pict/blob/77dfe5117b8191330f842a21ce8512ed53dde948/README.md#L44"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/pict/commit/77dfe5117b8191330f842a21ce8512ed53dde948",
        "occurred_at": "2026-12-17T21:41:17Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/pict/blob/77dfe5117b8191330f842a21ce8512ed53dde948/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/pict/blob/77dfe5117b8191330f842a21ce8512ed53dde948/README.md#L44"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/pict"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "generate-pairwise-test-matrices-parameter-constraints-reduce-redundant-case",
        "automated-testing"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "./pict test/+real/real100.txt"
    }
  },
  "snapshot": {
    "full_name": "microsoft/pict",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NDM5MzIzMg==",
    "stargazers_count": 1491,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/pict"
  }
}
```

</details>
