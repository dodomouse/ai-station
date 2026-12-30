# clasp

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/clasp](https://github.com/google/clasp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5957 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在本地编辑 Apps Script 项目，通过命令行同步云端脚本。

### 主要功能

- 可从[上游文档](https://github.com/google/clasp/blob/663c13a959a8af7f0d0663a8bf1484ede331553f/README.md)了解命令行。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Node.js + Google Apps Script。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`npm install -g @google/clasp`](https://github.com/google/clasp/blob/663c13a959a8af7f0d0663a8bf1484ede331553f/README.md#L67) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/clasp) 在 2026-12-30T14:29:23Z 记录了 5957 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T21:29:17Z · commit](https://github.com/google/clasp/commit/663c13a959a8af7f0d0663a8bf1484ede331553f)。

本次为文档复核，未安装或运行上游项目。

## English

Edit Apps Script projects locally and synchronize scripts through the CLI.

### Features

- [Upstream reference](https://github.com/google/clasp/blob/663c13a959a8af7f0d0663a8bf1484ede331553f/README.md) · CLI
- **Inputs and outputs**　code → code

### Requirements

The example uses Node.js + Google Apps Script.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`npm install -g @google/clasp`](https://github.com/google/clasp/blob/663c13a959a8af7f0d0663a8bf1484ede331553f/README.md#L67) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/clasp) recorded 5957 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T21:29:17Z](https://github.com/google/clasp/commit/663c13a959a8af7f0d0663a8bf1484ede331553f).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "clasp",
    "name": "clasp",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/clasp",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTMxMTE0MDM=",
    "category": "development",
    "summary": {
      "zh-CN": "在本地编辑 Apps Script 项目，通过命令行同步云端脚本。",
      "en": "Edit Apps Script projects locally and synchronize scripts through the CLI."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在本地编辑 Apps Script 项目，通过命令行同步云端脚本。上游示例或接入说明见 npm install -g @google/clasp。",
        "en": "Edit Apps Script projects locally and synchronize scripts through the CLI. See npm install -g @google/clasp in the upstream reference."
      },
      "source_url": "https://github.com/google/clasp/blob/663c13a959a8af7f0d0663a8bf1484ede331553f/README.md#L67"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/clasp/commit/663c13a959a8af7f0d0663a8bf1484ede331553f",
        "occurred_at": "2026-12-17T21:29:17Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/clasp/blob/663c13a959a8af7f0d0663a8bf1484ede331553f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/clasp/blob/663c13a959a8af7f0d0663a8bf1484ede331553f/README.md#L67"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/clasp"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "edit-apps-script-projects-locally-synchronize-scripts-through-cli",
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
      "callable_entrypoint": "npm install -g @google/clasp"
    }
  },
  "snapshot": {
    "full_name": "google/clasp",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTMxMTE0MDM=",
    "stargazers_count": 5957,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/clasp"
  }
}
```

</details>
