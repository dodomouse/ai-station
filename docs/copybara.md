# copybara

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/copybara](https://github.com/google/copybara)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3996 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在代码仓库间迁移源码，按规则变换路径与文件内容。

### 主要功能

- 可从[上游文档](https://github.com/google/copybara/blob/1915ee679fd7eb7de72c2c6d346d63f68a963b1e/README.md)了解命令行。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Bazel + Copybara。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`docs/examples.md`](https://github.com/google/copybara/blob/1915ee679fd7eb7de72c2c6d346d63f68a963b1e/README.md#L250) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/copybara) 在 2026-12-30T14:29:23Z 记录了 3996 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T19:29:34Z · commit](https://github.com/google/copybara/commit/1915ee679fd7eb7de72c2c6d346d63f68a963b1e)。

本次为文档复核，未安装或运行上游项目。

## English

Migrate sources across repositories and transform paths and contents.

### Features

- [Upstream reference](https://github.com/google/copybara/blob/1915ee679fd7eb7de72c2c6d346d63f68a963b1e/README.md) · CLI
- **Inputs and outputs**　code → code

### Requirements

The example uses Bazel + Copybara.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`docs/examples.md`](https://github.com/google/copybara/blob/1915ee679fd7eb7de72c2c6d346d63f68a963b1e/README.md#L250) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/copybara) recorded 3996 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T19:29:34Z](https://github.com/google/copybara/commit/1915ee679fd7eb7de72c2c6d346d63f68a963b1e).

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
    "id": "copybara",
    "name": "copybara",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/copybara",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NzcyMjAxNw==",
    "category": "development",
    "summary": {
      "zh-CN": "在代码仓库间迁移源码，按规则变换路径与文件内容。",
      "en": "Migrate sources across repositories and transform paths and contents."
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
        "zh-CN": "在代码仓库间迁移源码，按规则变换路径与文件内容。上游示例或接入说明见 docs/examples.md。",
        "en": "Migrate sources across repositories and transform paths and contents. See docs/examples.md in the upstream reference."
      },
      "source_url": "https://github.com/google/copybara/blob/1915ee679fd7eb7de72c2c6d346d63f68a963b1e/README.md#L250"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/copybara/commit/1915ee679fd7eb7de72c2c6d346d63f68a963b1e",
        "occurred_at": "2026-12-22T19:29:34Z",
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
        "url": "https://github.com/google/copybara/blob/1915ee679fd7eb7de72c2c6d346d63f68a963b1e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/copybara/blob/1915ee679fd7eb7de72c2c6d346d63f68a963b1e/README.md#L250"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/copybara"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "migrate-sources-across-repositories-transform-paths-contents",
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
    "full_name": "google/copybara",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NzcyMjAxNw==",
    "stargazers_count": 3996,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/copybara"
  }
}
```

</details>
