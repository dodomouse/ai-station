# nsjail

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/nsjail](https://github.com/google/nsjail)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 4261 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在隔离的 Linux 进程中运行任务，约束其资源和文件访问。

### 主要功能

- 可从[上游文档](https://github.com/google/nsjail/blob/d86985bdfbf28669d56418ca09d99d994df70885/README.md)了解命令行。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Linux + nsjail。

### 使用限制

操作受目标环境和账户权限限制，变更配置前先在隔离环境核对影响范围。

### 开始使用

1. 参照 [`chroot()`](https://github.com/google/nsjail/blob/d86985bdfbf28669d56418ca09d99d994df70885/README.md#L9) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/nsjail) 在 2026-12-30T14:29:23Z 记录了 4261 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-09T11:47:46Z · commit](https://github.com/google/nsjail/commit/d86985bdfbf28669d56418ca09d99d994df70885)。

本次为文档复核，未安装或运行上游项目。

## English

Run isolated Linux processes and limit resource and filesystem access.

### Features

- [Upstream reference](https://github.com/google/nsjail/blob/d86985bdfbf28669d56418ca09d99d994df70885/README.md) · CLI
- **Inputs and outputs**　code → text

### Requirements

The example uses Linux + nsjail.

### Limitations

The target environment and account permissions limit operations. Check the scope in isolation before making changes.

### Getting started

1. Open the upstream instructions at [`chroot()`](https://github.com/google/nsjail/blob/d86985bdfbf28669d56418ca09d99d994df70885/README.md#L9) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/nsjail) recorded 4261 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-09T11:47:46Z](https://github.com/google/nsjail/commit/d86985bdfbf28669d56418ca09d99d994df70885).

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
    "id": "nsjail",
    "name": "nsjail",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/nsjail",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTYzODUwNQ==",
    "category": "operations",
    "summary": {
      "zh-CN": "在隔离的 Linux 进程中运行任务，约束其资源和文件访问。",
      "en": "Run isolated Linux processes and limit resource and filesystem access."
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
        "zh-CN": "在隔离的 Linux 进程中运行任务，约束其资源和文件访问。上游示例或接入说明见 chroot()。",
        "en": "Run isolated Linux processes and limit resource and filesystem access. See chroot() in the upstream reference."
      },
      "source_url": "https://github.com/google/nsjail/blob/d86985bdfbf28669d56418ca09d99d994df70885/README.md#L9"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/nsjail/commit/d86985bdfbf28669d56418ca09d99d994df70885",
        "occurred_at": "2026-12-09T11:47:46Z",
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
        "url": "https://github.com/google/nsjail/blob/d86985bdfbf28669d56418ca09d99d994df70885/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/nsjail/blob/d86985bdfbf28669d56418ca09d99d994df70885/README.md#L9"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/nsjail"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "run-isolated-linux-processes-limit-resource-filesystem-access",
        "environment-automation"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [
        "linux-only"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/nsjail",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTYzODUwNQ==",
    "stargazers_count": 4261,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/nsjail"
  }
}
```

</details>
