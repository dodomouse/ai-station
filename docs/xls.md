# xls

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/xls](https://github.com/google/xls)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2027 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

解释硬件描述并执行高层次综合，把计算逻辑转换成硬件实现。

### 主要功能

- 可从[上游文档](https://github.com/google/xls/blob/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82/README.md)了解命令行。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 XLS + DSLX。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`./interpreter_main --version`](https://github.com/google/xls/blob/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82/README.md#L93) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/xls) 在 2026-12-30T14:30:46Z 记录了 2027 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T02:22:13Z · commit](https://github.com/google/xls/commit/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82)。

本次为文档复核，未安装或运行上游项目。

## English

Interpret hardware descriptions and synthesize computational logic into hardware designs.

### Features

- [Upstream reference](https://github.com/google/xls/blob/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82/README.md) · CLI
- **Inputs and outputs**　code → code

### Requirements

The example uses XLS + DSLX.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`./interpreter_main --version`](https://github.com/google/xls/blob/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82/README.md#L93) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/xls) recorded 2027 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T02:22:13Z](https://github.com/google/xls/commit/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82).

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
    "id": "xls",
    "name": "xls",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/xls",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjIxNjM5OTM=",
    "category": "development",
    "summary": {
      "zh-CN": "解释硬件描述并执行高层次综合，把计算逻辑转换成硬件实现。",
      "en": "Interpret hardware descriptions and synthesize computational logic into hardware designs."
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
        "zh-CN": "解释硬件描述并执行高层次综合，把计算逻辑转换成硬件实现。上游示例或接入说明见 ./interpreter_main --version。",
        "en": "Interpret hardware descriptions and synthesize computational logic into hardware designs. See ./interpreter_main --version in the upstream reference."
      },
      "source_url": "https://github.com/google/xls/blob/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82/README.md#L93"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/xls/commit/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82",
        "occurred_at": "2026-12-30T02:22:13Z",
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
        "url": "https://github.com/google/xls/blob/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/xls/blob/fddbb11c8b1b939bf8ce2e46e7f2e46920f3eb82/README.md#L93"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/xls"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "interpret-hardware-descriptions-synthesize-computational-logic-hardware-des",
        "developer-tooling"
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
    "full_name": "google/xls",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjIxNjM5OTM=",
    "stargazers_count": 2027,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/xls"
  }
}
```

</details>
