# capslock

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/capslock](https://github.com/google/capslock)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1203 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

分析 Go 依赖的调用能力，帮助审阅第三方代码的系统访问范围。

### 主要功能

- 可从[上游文档](https://github.com/google/capslock/blob/ceef72d076d06c41e6b74c54a608c7187a25ec46/README.md)了解命令行。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Go + Capslock。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`go install github.com/google/capslock/cmd/capslock@latest`](https://github.com/google/capslock/blob/ceef72d076d06c41e6b74c54a608c7187a25ec46/README.md#L36) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/capslock) 在 2026-12-30T14:30:46Z 记录了 1203 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-17T12:19:06Z · commit](https://github.com/google/capslock/commit/ceef72d076d06c41e6b74c54a608c7187a25ec46)。

本次为文档复核，未安装或运行上游项目。

## English

Inspect Go dependency capabilities and review system access by third-party code.

### Features

- [Upstream reference](https://github.com/google/capslock/blob/ceef72d076d06c41e6b74c54a608c7187a25ec46/README.md) · CLI
- **Inputs and outputs**　code → text

### Requirements

The example uses Go + Capslock.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`go install github.com/google/capslock/cmd/capslock@latest`](https://github.com/google/capslock/blob/ceef72d076d06c41e6b74c54a608c7187a25ec46/README.md#L36) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/capslock) recorded 1203 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-17T12:19:06Z](https://github.com/google/capslock/commit/ceef72d076d06c41e6b74c54a608c7187a25ec46).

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
    "id": "capslock",
    "name": "capslock",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/capslock",
    "repo_node_id": "R_kgDOJ_UeSw",
    "category": "development",
    "summary": {
      "zh-CN": "分析 Go 依赖的调用能力，帮助审阅第三方代码的系统访问范围。",
      "en": "Inspect Go dependency capabilities and review system access by third-party code."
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
        "zh-CN": "分析 Go 依赖的调用能力，帮助审阅第三方代码的系统访问范围。上游示例或接入说明见 go install github.com/google/capslock/cmd/capslock@latest。",
        "en": "Inspect Go dependency capabilities and review system access by third-party code. See go install github.com/google/capslock/cmd/capslock@latest in the upstream reference."
      },
      "source_url": "https://github.com/google/capslock/blob/ceef72d076d06c41e6b74c54a608c7187a25ec46/README.md#L36"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/capslock/commit/ceef72d076d06c41e6b74c54a608c7187a25ec46",
        "occurred_at": "2026-11-17T12:19:06Z",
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
        "url": "https://github.com/google/capslock/blob/ceef72d076d06c41e6b74c54a608c7187a25ec46/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/capslock/blob/ceef72d076d06c41e6b74c54a608c7187a25ec46/README.md#L36"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/capslock"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "inspect-go-dependency-capabilities-review-system-access-by-third-party-code",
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
      "callable_entrypoint": "go install github.com/google/capslock/cmd/capslock@latest"
    }
  },
  "snapshot": {
    "full_name": "google/capslock",
    "repo_node_id": "R_kgDOJ_UeSw",
    "stargazers_count": 1203,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/capslock"
  }
}
```

</details>
