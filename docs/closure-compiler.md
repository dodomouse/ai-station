# closure-compiler

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/closure-compiler](https://github.com/google/closure-compiler)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 7715 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

检查并优化 JavaScript，输出体积更小的脚本。

### 主要功能

- 可从[上游文档](https://github.com/google/closure-compiler/blob/e1d7ec89d224674c2a52b827477d416ee8d740ca/README.md)了解命令行。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Java + Closure Compiler。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`java -jar bazel-bin/compiler_uberjar_deploy.jar [...args]`](https://github.com/google/closure-compiler/blob/e1d7ec89d224674c2a52b827477d416ee8d740ca/README.md#L444) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/closure-compiler) 在 2026-12-30T14:29:23Z 记录了 7715 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T17:41:51Z · commit](https://github.com/google/closure-compiler/commit/e1d7ec89d224674c2a52b827477d416ee8d740ca)。

本次为文档复核，未安装或运行上游项目。

## English

Check and optimize JavaScript and emit smaller scripts.

### Features

- [Upstream reference](https://github.com/google/closure-compiler/blob/e1d7ec89d224674c2a52b827477d416ee8d740ca/README.md) · CLI
- **Inputs and outputs**　code → code

### Requirements

The example uses Java + Closure Compiler.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`java -jar bazel-bin/compiler_uberjar_deploy.jar [...args]`](https://github.com/google/closure-compiler/blob/e1d7ec89d224674c2a52b827477d416ee8d740ca/README.md#L444) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/closure-compiler) recorded 7715 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T17:41:51Z](https://github.com/google/closure-compiler/commit/e1d7ec89d224674c2a52b827477d416ee8d740ca).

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
    "id": "closure-compiler",
    "name": "closure-compiler",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/closure-compiler",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODg0NTAyNA==",
    "category": "development",
    "summary": {
      "zh-CN": "检查并优化 JavaScript，输出体积更小的脚本。",
      "en": "Check and optimize JavaScript and emit smaller scripts."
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
        "zh-CN": "检查并优化 JavaScript，输出体积更小的脚本。上游示例或接入说明见 java -jar bazel-bin/compiler_uberjar_deploy.jar [...args]。",
        "en": "Check and optimize JavaScript and emit smaller scripts. See java -jar bazel-bin/compiler_uberjar_deploy.jar [...args] in the upstream reference."
      },
      "source_url": "https://github.com/google/closure-compiler/blob/e1d7ec89d224674c2a52b827477d416ee8d740ca/README.md#L444"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/closure-compiler/commit/e1d7ec89d224674c2a52b827477d416ee8d740ca",
        "occurred_at": "2026-12-29T17:41:51Z",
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
        "url": "https://github.com/google/closure-compiler/blob/e1d7ec89d224674c2a52b827477d416ee8d740ca/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/closure-compiler/blob/e1d7ec89d224674c2a52b827477d416ee8d740ca/README.md#L444"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/closure-compiler"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "check-optimize-javascript-emit-smaller-scripts",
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
    "full_name": "google/closure-compiler",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODg0NTAyNA==",
    "stargazers_count": 7715,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/closure-compiler"
  }
}
```

</details>
