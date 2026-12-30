# EarlGrey

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/EarlGrey](https://github.com/google/EarlGrey)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5708 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

自动操作 iOS 界面，验证控件状态与交互结果。

### 主要功能

- 可从[上游文档](https://github.com/google/EarlGrey/blob/aea2d32233dc2cd2eff7906426944c8f287c0855/README.md)了解技术资料。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Xcode + iOS。

### 使用限制

当前文档指向旧版，接入 XCUITest 时应查看上游推荐的 EarlGrey 2 分支。

### 开始使用

1. 参照 [`EarlGrey.xcodeproj`](https://github.com/google/EarlGrey/blob/aea2d32233dc2cd2eff7906426944c8f287c0855/README.md#L98) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/EarlGrey) 在 2026-12-30T14:29:23Z 记录了 5708 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T17:36:04Z · PR](https://github.com/google/EarlGrey/pull/2271)。

本次为文档复核，未安装或运行上游项目。

## English

Automate iOS interactions and assert control state.

### Features

- [Upstream reference](https://github.com/google/EarlGrey/blob/aea2d32233dc2cd2eff7906426944c8f287c0855/README.md) · documentation
- **Inputs and outputs**　code → text

### Requirements

The example uses Xcode + iOS.

### Limitations

The default documentation covers a deprecated version. See the recommended EarlGrey 2 branch for XCUITest.

### Getting started

1. Open the upstream instructions at [`EarlGrey.xcodeproj`](https://github.com/google/EarlGrey/blob/aea2d32233dc2cd2eff7906426944c8f287c0855/README.md#L98) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/EarlGrey) recorded 5708 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [PR dated 2026-12-23T17:36:04Z](https://github.com/google/EarlGrey/pull/2271).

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
    "id": "earlgrey",
    "name": "EarlGrey",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/EarlGrey",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MTA5NDIxMA==",
    "category": "development",
    "summary": {
      "zh-CN": "自动操作 iOS 界面，验证控件状态与交互结果。",
      "en": "Automate iOS interactions and assert control state."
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
        "zh-CN": "自动操作 iOS 界面，验证控件状态与交互结果。上游示例或接入说明见 EarlGrey.xcodeproj。",
        "en": "Automate iOS interactions and assert control state. See EarlGrey.xcodeproj in the upstream reference."
      },
      "source_url": "https://github.com/google/EarlGrey/blob/aea2d32233dc2cd2eff7906426944c8f287c0855/README.md#L98"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/google/EarlGrey/pull/2271",
        "occurred_at": "2026-12-23T17:36:04Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 PR 的时间在复核日前三个日历月内。",
          "en": "This PR falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google/EarlGrey/blob/aea2d32233dc2cd2eff7906426944c8f287c0855/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/EarlGrey/blob/aea2d32233dc2cd2eff7906426944c8f287c0855/README.md#L98"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/EarlGrey"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "automate-ios-interactions-assert-control-state",
        "automated-testing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "ios"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/EarlGrey",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MTA5NDIxMA==",
    "stargazers_count": 5708,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/EarlGrey"
  }
}
```

</details>
