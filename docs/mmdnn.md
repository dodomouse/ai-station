# MMdnn

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/MMdnn](https://github.com/microsoft/MMdnn)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5798 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在深度学习框架之间转换模型结构与权重，辅助迁移推理代码。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/MMdnn/blob/a5201d669effc30eb8dd7fd029002d952e458595/README.md)了解命令行。
- **输入与输出**　模型权重 → 模型权重

### 环境要求

示例使用 Python + mmdnn。

### 使用限制

算子支持取决于源框架和目标框架，转换后需比较相同输入的输出。

### 开始使用

1. 参照 [`pip install mmdnn`](https://github.com/microsoft/MMdnn/blob/a5201d669effc30eb8dd7fd029002d952e458595/README.md#L54) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/MMdnn) 在 2026-12-30T14:29:26Z 记录了 5798 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-15T08:53:51Z · commit](https://github.com/microsoft/MMdnn/commit/a5201d669effc30eb8dd7fd029002d952e458595)。

本次为文档复核，未安装或运行上游项目。

## English

Convert model graphs and weights between deep learning frameworks for inference migration.

### Features

- [Upstream reference](https://github.com/microsoft/MMdnn/blob/a5201d669effc30eb8dd7fd029002d952e458595/README.md) · CLI
- **Inputs and outputs**　weights → weights

### Requirements

The example uses Python + mmdnn.

### Limitations

Operator coverage varies by framework pair. Compare predictions on identical inputs.

### Getting started

1. Open the upstream instructions at [`pip install mmdnn`](https://github.com/microsoft/MMdnn/blob/a5201d669effc30eb8dd7fd029002d952e458595/README.md#L54) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/MMdnn) recorded 5798 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-15T08:53:51Z](https://github.com/microsoft/MMdnn/commit/a5201d669effc30eb8dd7fd029002d952e458595).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "mmdnn",
    "name": "MMdnn",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/MMdnn",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDA0NjQxMjM=",
    "category": "ai",
    "summary": {
      "zh-CN": "在深度学习框架之间转换模型结构与权重，辅助迁移推理代码。",
      "en": "Convert model graphs and weights between deep learning frameworks for inference migration."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在深度学习框架之间转换模型结构与权重，辅助迁移推理代码。上游示例或接入说明见 pip install mmdnn。",
        "en": "Convert model graphs and weights between deep learning frameworks for inference migration. See pip install mmdnn in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/MMdnn/blob/a5201d669effc30eb8dd7fd029002d952e458595/README.md#L54"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/MMdnn/commit/a5201d669effc30eb8dd7fd029002d952e458595",
        "occurred_at": "2026-12-15T08:53:51Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/MMdnn/blob/a5201d669effc30eb8dd7fd029002d952e458595/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/MMdnn/blob/a5201d669effc30eb8dd7fd029002d952e458595/README.md#L54"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/MMdnn"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "convert-model-graphs-weights-between-deep-learning-frameworks-inference-mig",
        "developer-tooling"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install mmdnn"
    }
  },
  "snapshot": {
    "full_name": "microsoft/MMdnn",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDA0NjQxMjM=",
    "stargazers_count": 5798,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/MMdnn"
  }
}
```

</details>
