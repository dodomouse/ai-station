# anneal

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/anneal](https://github.com/google/anneal)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4926 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

核验 Rust 程序与形式化规格的一致性，生成证明范围报告。

### 主要功能

- 可从[上游文档](https://github.com/google/anneal/blob/67c96c46aa870c93d8bb0d4df4c82c163db879af/README.md)了解命令行。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Rust + Cargo + Lean 4。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`cargo anneal verify`](https://github.com/google/anneal/blob/67c96c46aa870c93d8bb0d4df4c82c163db879af/README.md#L77) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/anneal) 在 2026-12-30T14:29:23Z 记录了 4926 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T19:54:58Z · commit](https://github.com/google/anneal/commit/67c96c46aa870c93d8bb0d4df4c82c163db879af)。

本次为文档复核，未安装或运行上游项目。

## English

Verify Rust programs against formal specifications and report proof coverage.

### Features

- [Upstream reference](https://github.com/google/anneal/blob/67c96c46aa870c93d8bb0d4df4c82c163db879af/README.md) · CLI
- **Inputs and outputs**　code → text

### Requirements

The example uses Rust + Cargo + Lean 4.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`cargo anneal verify`](https://github.com/google/anneal/blob/67c96c46aa870c93d8bb0d4df4c82c163db879af/README.md#L77) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/anneal) recorded 4926 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T19:54:58Z](https://github.com/google/anneal/commit/67c96c46aa870c93d8bb0d4df4c82c163db879af).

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
    "id": "anneal",
    "name": "anneal",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/anneal",
    "repo_node_id": "R_kgDOV6fAmg",
    "category": "development",
    "summary": {
      "zh-CN": "核验 Rust 程序与形式化规格的一致性，生成证明范围报告。",
      "en": "Verify Rust programs against formal specifications and report proof coverage."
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
        "zh-CN": "核验 Rust 程序与形式化规格的一致性，生成证明范围报告。上游示例或接入说明见 cargo anneal verify。",
        "en": "Verify Rust programs against formal specifications and report proof coverage. See cargo anneal verify in the upstream reference."
      },
      "source_url": "https://github.com/google/anneal/blob/67c96c46aa870c93d8bb0d4df4c82c163db879af/README.md#L77"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/anneal/commit/67c96c46aa870c93d8bb0d4df4c82c163db879af",
        "occurred_at": "2026-12-22T19:54:58Z",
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
        "url": "https://github.com/google/anneal/blob/67c96c46aa870c93d8bb0d4df4c82c163db879af/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/anneal/blob/67c96c46aa870c93d8bb0d4df4c82c163db879af/README.md#L77"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/anneal"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "verify-rust-programs-against-formal-specifications-report-proof-coverage",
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
      "callable_entrypoint": "cargo anneal verify"
    }
  },
  "snapshot": {
    "full_name": "google/anneal",
    "repo_node_id": "R_kgDOV6fAmg",
    "stargazers_count": 4926,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/anneal"
  }
}
```

</details>
