# DevSkim

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/DevSkim](https://github.com/microsoft/DevSkim)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1021 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

在编辑器或构建流程检查安全编码规则，标注需要复核的代码。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/DevSkim/blob/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51/README.md)了解命令行、编辑器扩展。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 .NET + DevSkim。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`DevSkim`](https://github.com/microsoft/DevSkim/blob/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51/README.md#L1) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/DevSkim) 在 2026-12-30T14:30:54Z 记录了 1021 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-12T17:55:10Z · commit](https://github.com/microsoft/DevSkim/commit/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51)。

本次为文档复核，未安装或运行上游项目。

## English

Check secure coding rules in editors or builds and flag source locations for review.

### Features

- [Upstream reference](https://github.com/microsoft/DevSkim/blob/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51/README.md) · CLI, IDE extension
- **Inputs and outputs**　code → text

### Requirements

The example uses .NET + DevSkim.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`DevSkim`](https://github.com/microsoft/DevSkim/blob/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51/README.md#L1) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/DevSkim) recorded 1021 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-12T17:55:10Z](https://github.com/microsoft/DevSkim/commit/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51).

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
    "id": "devskim",
    "name": "DevSkim",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/DevSkim",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NDg1NzI3Mw==",
    "category": "development",
    "summary": {
      "zh-CN": "在编辑器或构建流程检查安全编码规则，标注需要复核的代码。",
      "en": "Check secure coding rules in editors or builds and flag source locations for review."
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
        "zh-CN": "在编辑器或构建流程检查安全编码规则，标注需要复核的代码。上游示例或接入说明见 DevSkim。",
        "en": "Check secure coding rules in editors or builds and flag source locations for review. See DevSkim in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/DevSkim/blob/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51/README.md#L1"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/DevSkim/commit/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51",
        "occurred_at": "2026-11-12T17:55:10Z",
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
        "url": "https://github.com/microsoft/DevSkim/blob/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/DevSkim/blob/7f8e5e24f62d9ba95f261e7f45b4b1c293a59a51/README.md#L1"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/DevSkim"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli",
        "ide-plugin"
      ],
      "capabilities": [
        "check-secure-coding-rules-editors-or-builds-flag-source-locations-review",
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
    "full_name": "microsoft/DevSkim",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NDg1NzI3Mw==",
    "stargazers_count": 1021,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/DevSkim"
  }
}
```

</details>
