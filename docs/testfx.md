# testfx

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/testfx](https://github.com/microsoft/testfx)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1067 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

在 .NET 工程编写单元测试，通过适配器发现和执行用例。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/testfx/blob/26846f76ca0a707986b0855c496c20a7cd9ac3e2/README.md)了解技术资料。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 .NET + MSTest。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`MSTest.TestFramework`](https://github.com/microsoft/testfx/blob/26846f76ca0a707986b0855c496c20a7cd9ac3e2/README.md#L37) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/testfx) 在 2026-12-30T14:30:54Z 记录了 1067 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T12:22:44Z · commit](https://github.com/microsoft/testfx/commit/26846f76ca0a707986b0855c496c20a7cd9ac3e2)。

本次为文档复核，未安装或运行上游项目。

## English

Define .NET unit tests and discover and run cases through an adapter.

### Features

- [Upstream reference](https://github.com/microsoft/testfx/blob/26846f76ca0a707986b0855c496c20a7cd9ac3e2/README.md) · documentation
- **Inputs and outputs**　code → text

### Requirements

The example uses .NET + MSTest.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`MSTest.TestFramework`](https://github.com/microsoft/testfx/blob/26846f76ca0a707986b0855c496c20a7cd9ac3e2/README.md#L37) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/testfx) recorded 1067 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T12:22:44Z](https://github.com/microsoft/testfx/commit/26846f76ca0a707986b0855c496c20a7cd9ac3e2).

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
    "id": "testfx",
    "name": "testfx",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/testfx",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NTA4MDcyNQ==",
    "category": "development",
    "summary": {
      "zh-CN": "在 .NET 工程编写单元测试，通过适配器发现和执行用例。",
      "en": "Define .NET unit tests and discover and run cases through an adapter."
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
        "zh-CN": "在 .NET 工程编写单元测试，通过适配器发现和执行用例。上游示例或接入说明见 MSTest.TestFramework。",
        "en": "Define .NET unit tests and discover and run cases through an adapter. See MSTest.TestFramework in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/testfx/blob/26846f76ca0a707986b0855c496c20a7cd9ac3e2/README.md#L37"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/testfx/commit/26846f76ca0a707986b0855c496c20a7cd9ac3e2",
        "occurred_at": "2026-12-30T12:22:44Z",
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
        "url": "https://github.com/microsoft/testfx/blob/26846f76ca0a707986b0855c496c20a7cd9ac3e2/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/testfx/blob/26846f76ca0a707986b0855c496c20a7cd9ac3e2/README.md#L37"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/testfx"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "define-net-unit-tests-discover-run-cases-through-adapter",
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
    "full_name": "microsoft/testfx",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NTA4MDcyNQ==",
    "stargazers_count": 1067,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/testfx"
  }
}
```

</details>
