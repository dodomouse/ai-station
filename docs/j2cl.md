# j2cl

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/j2cl](https://github.com/google/j2cl)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1388 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

将 Java 源码转换为 JavaScript，复用浏览器和服务端逻辑。

### 主要功能

- 可从[上游文档](https://github.com/google/j2cl/blob/040e7411e3e4704640ada83ce54cce3648f95e45/README.md)了解命令行。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Java + J2CL。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`docs/getting-started.md`](https://github.com/google/j2cl/blob/040e7411e3e4704640ada83ce54cce3648f95e45/README.md#L35) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/j2cl) 在 2026-12-30T14:30:46Z 记录了 1388 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:30:13Z · commit](https://github.com/google/j2cl/commit/040e7411e3e4704640ada83ce54cce3648f95e45)。

本次为文档复核，未安装或运行上游项目。

## English

Transpile Java to JavaScript and share logic across browser and server.

### Features

- [Upstream reference](https://github.com/google/j2cl/blob/040e7411e3e4704640ada83ce54cce3648f95e45/README.md) · CLI
- **Inputs and outputs**　code → code

### Requirements

The example uses Java + J2CL.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`docs/getting-started.md`](https://github.com/google/j2cl/blob/040e7411e3e4704640ada83ce54cce3648f95e45/README.md#L35) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/j2cl) recorded 1388 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:30:13Z](https://github.com/google/j2cl/commit/040e7411e3e4704640ada83ce54cce3648f95e45).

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
    "id": "j2cl",
    "name": "j2cl",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/j2cl",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NDg3NjMzNg==",
    "category": "development",
    "summary": {
      "zh-CN": "将 Java 源码转换为 JavaScript，复用浏览器和服务端逻辑。",
      "en": "Transpile Java to JavaScript and share logic across browser and server."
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
        "zh-CN": "将 Java 源码转换为 JavaScript，复用浏览器和服务端逻辑。上游示例或接入说明见 docs/getting-started.md。",
        "en": "Transpile Java to JavaScript and share logic across browser and server. See docs/getting-started.md in the upstream reference."
      },
      "source_url": "https://github.com/google/j2cl/blob/040e7411e3e4704640ada83ce54cce3648f95e45/README.md#L35"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/j2cl/commit/040e7411e3e4704640ada83ce54cce3648f95e45",
        "occurred_at": "2026-12-30T14:30:13Z",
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
        "url": "https://github.com/google/j2cl/blob/040e7411e3e4704640ada83ce54cce3648f95e45/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/j2cl/blob/040e7411e3e4704640ada83ce54cce3648f95e45/README.md#L35"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/j2cl"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "transpile-java-javascript-share-logic-across-browser-server",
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
    "full_name": "google/j2cl",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NDg3NjMzNg==",
    "stargazers_count": 1388,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/j2cl"
  }
}
```

</details>
