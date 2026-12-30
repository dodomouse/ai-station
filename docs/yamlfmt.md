# yamlfmt

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/yamlfmt](https://github.com/google/yamlfmt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1859 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

格式化 YAML 文件，统一缩进和序列布局。

### 主要功能

- 可从[上游文档](https://github.com/google/yamlfmt/blob/dea0b791be9796b82c2e7cf6864cb7dc36023d0b/README.md)了解命令行、Go接口。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Go + yamlfmt。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`go install github.com/google/yamlfmt/cmd/yamlfmt@latest`](https://github.com/google/yamlfmt/blob/dea0b791be9796b82c2e7cf6864cb7dc36023d0b/README.md#L25) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/yamlfmt) 在 2026-12-30T14:30:46Z 记录了 1859 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-13T18:28:34Z · commit](https://github.com/google/yamlfmt/commit/dea0b791be9796b82c2e7cf6864cb7dc36023d0b)。

本次为文档复核，未安装或运行上游项目。

## English

Format YAML files and standardize indentation and sequence layout.

### Features

- [Upstream reference](https://github.com/google/yamlfmt/blob/dea0b791be9796b82c2e7cf6864cb7dc36023d0b/README.md) · CLI, Go SDK
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Go + yamlfmt.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`go install github.com/google/yamlfmt/cmd/yamlfmt@latest`](https://github.com/google/yamlfmt/blob/dea0b791be9796b82c2e7cf6864cb7dc36023d0b/README.md#L25) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/yamlfmt) recorded 1859 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-13T18:28:34Z](https://github.com/google/yamlfmt/commit/dea0b791be9796b82c2e7cf6864cb7dc36023d0b).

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
    "id": "yamlfmt",
    "name": "yamlfmt",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/yamlfmt",
    "repo_node_id": "R_kgDOHzLjyw",
    "category": "development",
    "summary": {
      "zh-CN": "格式化 YAML 文件，统一缩进和序列布局。",
      "en": "Format YAML files and standardize indentation and sequence layout."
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
        "zh-CN": "格式化 YAML 文件，统一缩进和序列布局。上游示例或接入说明见 go install github.com/google/yamlfmt/cmd/yamlfmt@latest。",
        "en": "Format YAML files and standardize indentation and sequence layout. See go install github.com/google/yamlfmt/cmd/yamlfmt@latest in the upstream reference."
      },
      "source_url": "https://github.com/google/yamlfmt/blob/dea0b791be9796b82c2e7cf6864cb7dc36023d0b/README.md#L25"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/yamlfmt/commit/dea0b791be9796b82c2e7cf6864cb7dc36023d0b",
        "occurred_at": "2026-10-13T18:28:34Z",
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
        "url": "https://github.com/google/yamlfmt/blob/dea0b791be9796b82c2e7cf6864cb7dc36023d0b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/yamlfmt/blob/dea0b791be9796b82c2e7cf6864cb7dc36023d0b/README.md#L25"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/yamlfmt"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli",
        "go-sdk"
      ],
      "capabilities": [
        "format-yaml-files-standardize-indentation-sequence-layout",
        "developer-tooling"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "go install github.com/google/yamlfmt/cmd/yamlfmt@latest"
    }
  },
  "snapshot": {
    "full_name": "google/yamlfmt",
    "repo_node_id": "R_kgDOHzLjyw",
    "stargazers_count": 1859,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/yamlfmt"
  }
}
```

</details>
