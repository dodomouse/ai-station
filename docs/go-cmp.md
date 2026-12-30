# go-cmp

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/go-cmp](https://github.com/google/go-cmp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4681 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

比较 Go 结构体和嵌套值，输出便于测试定位的差异。

### 主要功能

- 可从[上游文档](https://github.com/google/go-cmp/blob/d48f6b5daa4acf1fa41cd641c703d4986c5870f8/README.md)了解Go接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Go。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`go get -u github.com/google/go-cmp/cmp`](https://github.com/google/go-cmp/blob/d48f6b5daa4acf1fa41cd641c703d4986c5870f8/README.md#L37) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/go-cmp) 在 2026-12-30T14:29:23Z 记录了 4681 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-13T20:44:49Z · commit](https://github.com/google/go-cmp/commit/d48f6b5daa4acf1fa41cd641c703d4986c5870f8)。

本次为文档复核，未安装或运行上游项目。

## English

Compare nested Go values and report structural differences in tests.

### Features

- [Upstream reference](https://github.com/google/go-cmp/blob/d48f6b5daa4acf1fa41cd641c703d4986c5870f8/README.md) · Go SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses Go.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`go get -u github.com/google/go-cmp/cmp`](https://github.com/google/go-cmp/blob/d48f6b5daa4acf1fa41cd641c703d4986c5870f8/README.md#L37) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/go-cmp) recorded 4681 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-13T20:44:49Z](https://github.com/google/go-cmp/commit/d48f6b5daa4acf1fa41cd641c703d4986c5870f8).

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
    "id": "go-cmp",
    "name": "go-cmp",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/go-cmp",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NjU3MDQyMQ==",
    "category": "development",
    "summary": {
      "zh-CN": "比较 Go 结构体和嵌套值，输出便于测试定位的差异。",
      "en": "Compare nested Go values and report structural differences in tests."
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
        "zh-CN": "比较 Go 结构体和嵌套值，输出便于测试定位的差异。上游示例或接入说明见 go get -u github.com/google/go-cmp/cmp。",
        "en": "Compare nested Go values and report structural differences in tests. See go get -u github.com/google/go-cmp/cmp in the upstream reference."
      },
      "source_url": "https://github.com/google/go-cmp/blob/d48f6b5daa4acf1fa41cd641c703d4986c5870f8/README.md#L37"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/go-cmp/commit/d48f6b5daa4acf1fa41cd641c703d4986c5870f8",
        "occurred_at": "2026-11-13T20:44:49Z",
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
        "url": "https://github.com/google/go-cmp/blob/d48f6b5daa4acf1fa41cd641c703d4986c5870f8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/go-cmp/blob/d48f6b5daa4acf1fa41cd641c703d4986c5870f8/README.md#L37"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/go-cmp"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "compare-nested-go-values-report-structural-differences-tests",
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
      "callable_entrypoint": "go get -u github.com/google/go-cmp/cmp"
    }
  },
  "snapshot": {
    "full_name": "google/go-cmp",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NjU3MDQyMQ==",
    "stargazers_count": 4681,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/go-cmp"
  }
}
```

</details>
