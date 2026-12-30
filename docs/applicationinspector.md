# ApplicationInspector

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/ApplicationInspector](https://github.com/microsoft/ApplicationInspector)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4402 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

扫描源码中的功能特征，生成代码行为与技术栈清单。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/ApplicationInspector/blob/e72a3df83b63ad7b31177d24ff321c0a9c636d94/README.md)了解命令行。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Application Inspector CLI。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`appinspector analyze -s path/to/src`](https://github.com/microsoft/ApplicationInspector/blob/e72a3df83b63ad7b31177d24ff321c0a9c636d94/README.md#L57) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/ApplicationInspector) 在 2026-12-30T14:29:26Z 记录了 4402 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-13T19:00:54Z · commit](https://github.com/microsoft/ApplicationInspector/commit/e72a3df83b63ad7b31177d24ff321c0a9c636d94)。

本次为文档复核，未安装或运行上游项目。

## English

Scan source features and inventory application behaviors and technologies.

### Features

- [Upstream reference](https://github.com/microsoft/ApplicationInspector/blob/e72a3df83b63ad7b31177d24ff321c0a9c636d94/README.md) · CLI
- **Inputs and outputs**　code → text

### Requirements

The example uses Application Inspector CLI.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`appinspector analyze -s path/to/src`](https://github.com/microsoft/ApplicationInspector/blob/e72a3df83b63ad7b31177d24ff321c0a9c636d94/README.md#L57) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/ApplicationInspector) recorded 4402 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-13T19:00:54Z](https://github.com/microsoft/ApplicationInspector/commit/e72a3df83b63ad7b31177d24ff321c0a9c636d94).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "applicationinspector",
    "name": "ApplicationInspector",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/ApplicationInspector",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTM0ODA1MTQ=",
    "category": "development",
    "summary": {
      "zh-CN": "扫描源码中的功能特征，生成代码行为与技术栈清单。",
      "en": "Scan source features and inventory application behaviors and technologies."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "扫描源码中的功能特征，生成代码行为与技术栈清单。上游示例或接入说明见 appinspector analyze -s path/to/src。",
        "en": "Scan source features and inventory application behaviors and technologies. See appinspector analyze -s path/to/src in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/ApplicationInspector/blob/e72a3df83b63ad7b31177d24ff321c0a9c636d94/README.md#L57"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/ApplicationInspector/commit/e72a3df83b63ad7b31177d24ff321c0a9c636d94",
        "occurred_at": "2026-11-13T19:00:54Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/ApplicationInspector/blob/e72a3df83b63ad7b31177d24ff321c0a9c636d94/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/ApplicationInspector/blob/e72a3df83b63ad7b31177d24ff321c0a9c636d94/README.md#L57"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/ApplicationInspector"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "scan-source-features-inventory-application-behaviors-technologies",
        "automated-testing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/ApplicationInspector",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTM0ODA1MTQ=",
    "stargazers_count": 4402,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/ApplicationInspector"
  }
}
```

</details>
