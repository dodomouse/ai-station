# truth

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/truth](https://github.com/google/truth)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2792 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

为 Java 字符串编写链式断言，生成具体的失败信息。

### 主要功能

- 可从[上游文档](https://github.com/google/truth/blob/c54b7e6d635923dd825ae6471723e041eddaa615/core/src/test/java/com/google/common/truth/StringSubjectTest.java)了解技术资料。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Java + Truth。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`Truth.assertThat`](https://github.com/google/truth/blob/c54b7e6d635923dd825ae6471723e041eddaa615/core/src/test/java/com/google/common/truth/StringSubjectTest.java#L24) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/truth) 在 2026-12-30T14:30:46Z 记录了 2792 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T17:25:28Z · commit](https://github.com/google/truth/commit/c54b7e6d635923dd825ae6471723e041eddaa615)。

本次为文档复核，未安装或运行上游项目。

## English

Write fluent Java assertions and report string comparison failures.

### Features

- [Upstream reference](https://github.com/google/truth/blob/c54b7e6d635923dd825ae6471723e041eddaa615/core/src/test/java/com/google/common/truth/StringSubjectTest.java) · documentation
- **Inputs and outputs**　code → text

### Requirements

The example uses Java + Truth.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`Truth.assertThat`](https://github.com/google/truth/blob/c54b7e6d635923dd825ae6471723e041eddaa615/core/src/test/java/com/google/common/truth/StringSubjectTest.java#L24) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/truth) recorded 2792 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T17:25:28Z](https://github.com/google/truth/commit/c54b7e6d635923dd825ae6471723e041eddaa615).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "truth",
    "name": "truth",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/truth",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTM2Nzcx",
    "category": "development",
    "summary": {
      "zh-CN": "为 Java 字符串编写链式断言，生成具体的失败信息。",
      "en": "Write fluent Java assertions and report string comparison failures."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 Java 字符串编写链式断言，生成具体的失败信息。上游示例或接入说明见 Truth.assertThat。",
        "en": "Write fluent Java assertions and report string comparison failures. See Truth.assertThat in the upstream reference."
      },
      "source_url": "https://github.com/google/truth/blob/c54b7e6d635923dd825ae6471723e041eddaa615/core/src/test/java/com/google/common/truth/StringSubjectTest.java#L24"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/truth/commit/c54b7e6d635923dd825ae6471723e041eddaa615",
        "occurred_at": "2026-12-29T17:25:28Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/truth/blob/c54b7e6d635923dd825ae6471723e041eddaa615/core/src/test/java/com/google/common/truth/StringSubjectTest.java"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/truth/blob/c54b7e6d635923dd825ae6471723e041eddaa615/core/src/test/java/com/google/common/truth/StringSubjectTest.java#L24"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/truth"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "write-fluent-java-assertions-report-string-comparison-failures",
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
    "full_name": "google/truth",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTM2Nzcx",
    "stargazers_count": 2792,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/truth"
  }
}
```

</details>
