# formal-papers

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1735 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

复用研究论文的形式化定义，检查机器验证结果和公理依赖。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/README.md)了解数据集、技术资料。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Lean 4 + PaperLib。

### 使用限制

部分结果依赖尚未证明的公理，需检查 status.axioms。

### 开始使用

1. 参照 [`formalization.yaml`](https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/README.md#L7) 核对所需文件和配置。
2. 检查一篇论文的 formalization.yaml，追踪其依赖的公理与引理。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/formal-papers) 在 2026-12-30T14:30:46Z 记录了 1735 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T21:24:16Z · commit](https://github.com/google-deepmind/formal-papers/commit/829bf655c57354b315b04986a4be2a6d4e7388a4)。

本次为文档复核，未安装或运行上游项目。

## English

Reuse formalized research and inspect machine-checked results and axiom dependencies.

### Features

- [Upstream reference](https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/README.md) · dataset, documentation
- **Inputs and outputs**　code → text

### Requirements

The example uses Lean 4 + PaperLib.

### Limitations

Some results depend on unproved axioms. Inspect status.axioms.

### Getting started

1. Open the upstream instructions at [`formalization.yaml`](https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/README.md#L7) and check the settings for that revision.
2. Inspect formalization.yaml for one paper and trace its axiom and lemma dependencies.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/formal-papers) recorded 1735 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T21:24:16Z](https://github.com/google-deepmind/formal-papers/commit/829bf655c57354b315b04986a4be2a6d4e7388a4).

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
    "id": "formal-papers",
    "name": "formal-papers",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/formal-papers",
    "repo_node_id": "R_kgDOWHDm8w",
    "category": "knowledge",
    "summary": {
      "zh-CN": "复用研究论文的形式化定义，检查机器验证结果和公理依赖。",
      "en": "Reuse formalized research and inspect machine-checked results and axiom dependencies."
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
        "zh-CN": "复用研究论文的形式化定义，检查机器验证结果和公理依赖。上游示例或接入说明见 formalization.yaml。",
        "en": "Reuse formalized research and inspect machine-checked results and axiom dependencies. See formalization.yaml in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/README.md#L7"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/formal-papers/commit/829bf655c57354b315b04986a4be2a6d4e7388a4",
        "occurred_at": "2026-12-28T21:24:16Z",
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
        "url": "https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/README.md#L7"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/formal-papers"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "dataset-corpus",
        "documentation-book"
      ],
      "capabilities": [
        "reuse-formalized-research-inspect-machine-checked-results-axiom-dependencie",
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
    "full_name": "google-deepmind/formal-papers",
    "repo_node_id": "R_kgDOWHDm8w",
    "stargazers_count": 1735,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/formal-papers"
  }
}
```

</details>
