# formal-conjectures

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1591 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

构建形式化数学猜想集合，校验 Lean 命题的类型。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/README.md)了解数据集、技术资料。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Lean + Mathlib。

### 使用限制

通过构建仅表明命题可形式化表达，不能据此判断猜想已获证明。

### 开始使用

1. 参照 [`lake build`](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/README.md#L55) 核对所需文件和配置。
2. 构建集合后打开一个命题，核对数学原文与 Lean 类型约束。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/formal-conjectures) 在 2026-12-30T14:30:46Z 记录了 1591 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T10:37:41Z · commit](https://github.com/google-deepmind/formal-conjectures/commit/384a0d0e79b08027ae992a3feda8fa75c794806a)。

本次为文档复核，未安装或运行上游项目。

## English

Build a formal conjecture corpus and check Lean statement types.

### Features

- [Upstream reference](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/README.md) · dataset, documentation
- **Inputs and outputs**　code → text

### Requirements

The example uses Lean + Mathlib.

### Limitations

A successful build checks the formal statements. It does not prove the conjectures.

### Getting started

1. Open the upstream instructions at [`lake build`](https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/README.md#L55) and check the settings for that revision.
2. Build the corpus and compare a Lean statement and its type constraints with the source conjecture.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/formal-conjectures) recorded 1591 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T10:37:41Z](https://github.com/google-deepmind/formal-conjectures/commit/384a0d0e79b08027ae992a3feda8fa75c794806a).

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
    "id": "formal-conjectures",
    "name": "formal-conjectures",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/formal-conjectures",
    "repo_node_id": "R_kgDOOogmBw",
    "category": "knowledge",
    "summary": {
      "zh-CN": "构建形式化数学猜想集合，校验 Lean 命题的类型。",
      "en": "Build a formal conjecture corpus and check Lean statement types."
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
        "zh-CN": "构建形式化数学猜想集合，校验 Lean 命题的类型。上游示例或接入说明见 lake build。",
        "en": "Build a formal conjecture corpus and check Lean statement types. See lake build in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/README.md#L55"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/formal-conjectures/commit/384a0d0e79b08027ae992a3feda8fa75c794806a",
        "occurred_at": "2026-12-30T10:37:41Z",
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
        "url": "https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/README.md#L55"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/formal-conjectures"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "dataset-corpus",
        "documentation-book"
      ],
      "capabilities": [
        "build-formal-conjecture-corpus-check-lean-statement-types",
        "guided-programming-exercises"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/formal-conjectures",
    "repo_node_id": "R_kgDOOogmBw",
    "stargazers_count": 1591,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/formal-conjectures"
  }
}
```

</details>
