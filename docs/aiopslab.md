# AIOpsLab

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/AIOpsLab](https://github.com/microsoft/AIOpsLab)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1064 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

在隔离集群中复现服务故障，评估智能体的诊断与恢复能力。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/AIOpsLab/blob/576c3f080c7ae2459a972afd4a2f8d5f01828430/README.md)了解Python接口。
- **输入与输出**　运行指标 → 文本

### 环境要求

示例使用 Python + Kubernetes + kubectl。

### 使用限制

只在独立实验集群运行，开始前检查 kubectl 指向的上下文。

### 开始使用

1. 参照 [`config.yml.example`](https://github.com/microsoft/AIOpsLab/blob/576c3f080c7ae2459a972afd4a2f8d5f01828430/README.md#L123) 核对所需文件和配置。
2. 用一个已知结果的样例校验评测流程，保留逐项结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/AIOpsLab) 在 2026-12-30T14:30:54Z 记录了 1064 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-20T00:01:37Z · commit](https://github.com/microsoft/AIOpsLab/commit/576c3f080c7ae2459a972afd4a2f8d5f01828430)。

本次为文档复核，未安装或运行上游项目。

## English

Reproduce service failures in isolated clusters and evaluate agent diagnosis and recovery.

### Features

- [Upstream reference](https://github.com/microsoft/AIOpsLab/blob/576c3f080c7ae2459a972afd4a2f8d5f01828430/README.md) · Python SDK
- **Inputs and outputs**　metrics → text

### Requirements

The example uses Python + Kubernetes + kubectl.

### Limitations

Use an isolated lab cluster and check the active kubectl context first.

### Getting started

1. Open the upstream instructions at [`config.yml.example`](https://github.com/microsoft/AIOpsLab/blob/576c3f080c7ae2459a972afd4a2f8d5f01828430/README.md#L123) and check the settings for that revision.
2. Check the evaluation against a known case and retain per-case results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/AIOpsLab) recorded 1064 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-20T00:01:37Z](https://github.com/microsoft/AIOpsLab/commit/576c3f080c7ae2459a972afd4a2f8d5f01828430).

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
    "id": "aiopslab",
    "name": "AIOpsLab",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/AIOpsLab",
    "repo_node_id": "R_kgDOM-mKfA",
    "category": "ai",
    "summary": {
      "zh-CN": "在隔离集群中复现服务故障，评估智能体的诊断与恢复能力。",
      "en": "Reproduce service failures in isolated clusters and evaluate agent diagnosis and recovery."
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
        "zh-CN": "在隔离集群中复现服务故障，评估智能体的诊断与恢复能力。上游示例或接入说明见 config.yml.example。",
        "en": "Reproduce service failures in isolated clusters and evaluate agent diagnosis and recovery. See config.yml.example in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/AIOpsLab/blob/576c3f080c7ae2459a972afd4a2f8d5f01828430/README.md#L123"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/AIOpsLab/commit/576c3f080c7ae2459a972afd4a2f8d5f01828430",
        "occurred_at": "2026-10-20T00:01:37Z",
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
        "url": "https://github.com/microsoft/AIOpsLab/blob/576c3f080c7ae2459a972afd4a2f8d5f01828430/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/AIOpsLab/blob/576c3f080c7ae2459a972afd4a2f8d5f01828430/README.md#L123"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/AIOpsLab"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "reproduce-service-failures-isolated-clusters-evaluate-agent-diagnosis-recov",
        "model-evaluation"
      ],
      "inputs": [
        "system-metrics"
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
    "full_name": "microsoft/AIOpsLab",
    "repo_node_id": "R_kgDOM-mKfA",
    "stargazers_count": 1064,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/AIOpsLab"
  }
}
```

</details>
