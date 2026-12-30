# rrsi

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/rrsi](https://github.com/google-research/rrsi)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1928 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

搜索智能体框架的候选改动，按任务表现筛选提示和工具配置。

### 主要功能

- 可从[上游文档](https://github.com/google-research/rrsi/blob/59cfe486ba9048bc3016544b2f6213fef18bdd49/README.md)了解命令行。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Python ≥ 3.10 + LLM。

### 使用限制

指标取决于数据集、采样方法和评分规则，跨配置比较前需对齐这些条件。

### 开始使用

1. 参照 [`pip install -e ".[dev]"`](https://github.com/google-research/rrsi/blob/59cfe486ba9048bc3016544b2f6213fef18bdd49/README.md#L65) 核对所需文件和配置。
2. 用一个已知结果的样例校验评测流程，保留逐项结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-research/rrsi) 在 2026-12-30T14:30:46Z 记录了 1928 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T17:35:37Z · commit](https://github.com/google-research/rrsi/commit/59cfe486ba9048bc3016544b2f6213fef18bdd49)。

本次为文档复核，未安装或运行上游项目。

## English

Search changes to agent harnesses and evaluate prompt and tool configurations.

### Features

- [Upstream reference](https://github.com/google-research/rrsi/blob/59cfe486ba9048bc3016544b2f6213fef18bdd49/README.md) · CLI
- **Inputs and outputs**　code → code

### Requirements

The example uses Python ≥ 3.10 + LLM.

### Limitations

Scores depend on the dataset, sampling and scoring rules. Align those conditions before comparing runs.

### Getting started

1. Open the upstream instructions at [`pip install -e ".[dev]"`](https://github.com/google-research/rrsi/blob/59cfe486ba9048bc3016544b2f6213fef18bdd49/README.md#L65) and check the settings for that revision.
2. Check the evaluation against a known case and retain per-case results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-research/rrsi) recorded 1928 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T17:35:37Z](https://github.com/google-research/rrsi/commit/59cfe486ba9048bc3016544b2f6213fef18bdd49).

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
    "id": "rrsi",
    "name": "rrsi",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-research/rrsi",
    "repo_node_id": "R_kgDOUc8lnQ",
    "category": "ai",
    "summary": {
      "zh-CN": "搜索智能体框架的候选改动，按任务表现筛选提示和工具配置。",
      "en": "Search changes to agent harnesses and evaluate prompt and tool configurations."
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
        "zh-CN": "搜索智能体框架的候选改动，按任务表现筛选提示和工具配置。上游示例或接入说明见 pip install -e \".[dev]\"。",
        "en": "Search changes to agent harnesses and evaluate prompt and tool configurations. See pip install -e \".[dev]\" in the upstream reference."
      },
      "source_url": "https://github.com/google-research/rrsi/blob/59cfe486ba9048bc3016544b2f6213fef18bdd49/README.md#L65"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-research/rrsi/commit/59cfe486ba9048bc3016544b2f6213fef18bdd49",
        "occurred_at": "2026-12-17T17:35:37Z",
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
        "url": "https://github.com/google-research/rrsi/blob/59cfe486ba9048bc3016544b2f6213fef18bdd49/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-research/rrsi/blob/59cfe486ba9048bc3016544b2f6213fef18bdd49/README.md#L65"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-research/rrsi"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "search-changes-agent-harnesses-evaluate-prompt-tool-configurations",
        "model-evaluation"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-research/rrsi",
    "repo_node_id": "R_kgDOUc8lnQ",
    "stargazers_count": 1928,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-research/rrsi"
  }
}
```

</details>
