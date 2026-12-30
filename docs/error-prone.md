# error-prone

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/error-prone](https://github.com/google/error-prone)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 7299 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在 Java 编译阶段匹配易错代码模式，报告可定位的错误。

### 主要功能

- 可从[上游文档](https://github.com/google/error-prone/blob/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17/README.md)了解技术资料。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Java + javac。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`Getting Started`](https://github.com/google/error-prone/blob/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17/README.md#L28) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/error-prone) 在 2026-12-30T14:29:23Z 记录了 7299 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T22:26:11Z · commit](https://github.com/google/error-prone/commit/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17)。

本次为文档复核，未安装或运行上游项目。

## English

Detect common Java mistakes during compilation and report source diagnostics.

### Features

- [Upstream reference](https://github.com/google/error-prone/blob/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17/README.md) · documentation
- **Inputs and outputs**　code → text

### Requirements

The example uses Java + javac.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`Getting Started`](https://github.com/google/error-prone/blob/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17/README.md#L28) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/error-prone) recorded 7299 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T22:26:11Z](https://github.com/google/error-prone/commit/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17).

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
    "id": "error-prone",
    "name": "error-prone",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/error-prone",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzIwNjI5MA==",
    "category": "development",
    "summary": {
      "zh-CN": "在 Java 编译阶段匹配易错代码模式，报告可定位的错误。",
      "en": "Detect common Java mistakes during compilation and report source diagnostics."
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
        "zh-CN": "在 Java 编译阶段匹配易错代码模式，报告可定位的错误。上游示例或接入说明见 Getting Started。",
        "en": "Detect common Java mistakes during compilation and report source diagnostics. See Getting Started in the upstream reference."
      },
      "source_url": "https://github.com/google/error-prone/blob/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17/README.md#L28"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/error-prone/commit/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17",
        "occurred_at": "2026-12-29T22:26:11Z",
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
        "url": "https://github.com/google/error-prone/blob/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/error-prone/blob/8033cb820eae4af2b5cd4ef5a07f1c0525d07b17/README.md#L28"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/error-prone"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "detect-common-java-mistakes-during-compilation-report-source-diagnostics",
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
    "full_name": "google/error-prone",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzIwNjI5MA==",
    "stargazers_count": 7299,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/error-prone"
  }
}
```

</details>
