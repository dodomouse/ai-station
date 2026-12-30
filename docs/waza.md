# waza

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/waza](https://github.com/microsoft/waza)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1571 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

用 YAML 定义智能体评测集，比较技能在测试任务上的表现。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/waza/blob/dfcfc05011feb92f0f8c3002661af4dfb664d5d6/README.md)了解命令行。
- **输入与输出**　JSON/YAML → 表格数据

### 环境要求

示例使用 Azure Developer CLI + Waza。

### 使用限制

指标取决于数据集、采样方法和评分规则，跨配置比较前需对齐这些条件。

### 开始使用

1. 参照 [`azd waza run examples/code-explainer/eval.yaml -v`](https://github.com/microsoft/waza/blob/dfcfc05011feb92f0f8c3002661af4dfb664d5d6/README.md#L238) 核对所需文件和配置。
2. 用一个已知结果的样例校验评测流程，保留逐项结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/waza) 在 2026-12-30T14:30:51Z 记录了 1571 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:48:00Z · commit](https://github.com/microsoft/waza/commit/dfcfc05011feb92f0f8c3002661af4dfb664d5d6)。

本次为文档复核，未安装或运行上游项目。

## English

Define agent evaluations in YAML and compare skill performance across tasks.

### Features

- [Upstream reference](https://github.com/microsoft/waza/blob/dfcfc05011feb92f0f8c3002661af4dfb664d5d6/README.md) · CLI
- **Inputs and outputs**　JSON/YAML → tables

### Requirements

The example uses Azure Developer CLI + Waza.

### Limitations

Scores depend on the dataset, sampling and scoring rules. Align those conditions before comparing runs.

### Getting started

1. Open the upstream instructions at [`azd waza run examples/code-explainer/eval.yaml -v`](https://github.com/microsoft/waza/blob/dfcfc05011feb92f0f8c3002661af4dfb664d5d6/README.md#L238) and check the settings for that revision.
2. Check the evaluation against a known case and retain per-case results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/waza) recorded 1571 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:48:00Z](https://github.com/microsoft/waza/commit/dfcfc05011feb92f0f8c3002661af4dfb664d5d6).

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
    "id": "waza",
    "name": "waza",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/waza",
    "repo_node_id": "R_kgDORasyGQ",
    "category": "ai",
    "summary": {
      "zh-CN": "用 YAML 定义智能体评测集，比较技能在测试任务上的表现。",
      "en": "Define agent evaluations in YAML and compare skill performance across tasks."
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
        "zh-CN": "用 YAML 定义智能体评测集，比较技能在测试任务上的表现。上游示例或接入说明见 azd waza run examples/code-explainer/eval.yaml -v。",
        "en": "Define agent evaluations in YAML and compare skill performance across tasks. See azd waza run examples/code-explainer/eval.yaml -v in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/waza/blob/dfcfc05011feb92f0f8c3002661af4dfb664d5d6/README.md#L238"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/waza/commit/dfcfc05011feb92f0f8c3002661af4dfb664d5d6",
        "occurred_at": "2026-12-30T13:48:00Z",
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
        "url": "https://github.com/microsoft/waza/blob/dfcfc05011feb92f0f8c3002661af4dfb664d5d6/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/waza/blob/dfcfc05011feb92f0f8c3002661af4dfb664d5d6/README.md#L238"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/waza"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "define-agent-evaluations-yaml-compare-skill-performance-across-tasks",
        "model-evaluation"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "azd waza run examples/code-explainer/eval.yaml -v"
    }
  },
  "snapshot": {
    "full_name": "microsoft/waza",
    "repo_node_id": "R_kgDORasyGQ",
    "stargazers_count": 1571,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/waza"
  }
}
```

</details>
