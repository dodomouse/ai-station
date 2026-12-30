# coyote

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/coyote](https://github.com/microsoft/coyote)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1623 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

系统探索并发 C# 测试的调度顺序，生成故障报告。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/coyote/blob/2772c205cf1dc2e7e66b31157ac9ce58834e61db/README.md)了解命令行。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 .NET + Coyote。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`coyote test path/to/Tests.dll --iterations 1000 --json-report --strict`](https://github.com/microsoft/coyote/blob/2772c205cf1dc2e7e66b31157ac9ce58834e61db/README.md#L81) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/coyote) 在 2026-12-30T14:30:51Z 记录了 1623 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-24T16:30:34Z · commit](https://github.com/microsoft/coyote/commit/2772c205cf1dc2e7e66b31157ac9ce58834e61db)。

本次为文档复核，未安装或运行上游项目。

## English

Explore concurrent C# schedules systematically and report failing tests.

### Features

- [Upstream reference](https://github.com/microsoft/coyote/blob/2772c205cf1dc2e7e66b31157ac9ce58834e61db/README.md) · CLI
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses .NET + Coyote.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`coyote test path/to/Tests.dll --iterations 1000 --json-report --strict`](https://github.com/microsoft/coyote/blob/2772c205cf1dc2e7e66b31157ac9ce58834e61db/README.md#L81) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/coyote) recorded 1623 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-24T16:30:34Z](https://github.com/microsoft/coyote/commit/2772c205cf1dc2e7e66b31157ac9ce58834e61db).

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
    "id": "coyote",
    "name": "coyote",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/coyote",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDI0NDk3Nzk=",
    "category": "development",
    "summary": {
      "zh-CN": "系统探索并发 C# 测试的调度顺序，生成故障报告。",
      "en": "Explore concurrent C# schedules systematically and report failing tests."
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
        "zh-CN": "系统探索并发 C# 测试的调度顺序，生成故障报告。上游示例或接入说明见 coyote test path/to/Tests.dll --iterations 1000 --json-report --strict。",
        "en": "Explore concurrent C# schedules systematically and report failing tests. See coyote test path/to/Tests.dll --iterations 1000 --json-report --strict in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/coyote/blob/2772c205cf1dc2e7e66b31157ac9ce58834e61db/README.md#L81"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/coyote/commit/2772c205cf1dc2e7e66b31157ac9ce58834e61db",
        "occurred_at": "2026-12-24T16:30:34Z",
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
        "url": "https://github.com/microsoft/coyote/blob/2772c205cf1dc2e7e66b31157ac9ce58834e61db/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/coyote/blob/2772c205cf1dc2e7e66b31157ac9ce58834e61db/README.md#L81"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/coyote"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "explore-concurrent-c-schedules-systematically-report-failing-tests",
        "automated-testing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "coyote test path/to/Tests.dll --iterations 1000 --json-report --strict"
    }
  },
  "snapshot": {
    "full_name": "microsoft/coyote",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDI0NDk3Nzk=",
    "stargazers_count": 1623,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/coyote"
  }
}
```

</details>
