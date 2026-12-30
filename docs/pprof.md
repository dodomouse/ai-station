# pprof

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/pprof](https://github.com/google/pprof)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 9347 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

读取性能采样文件，按调用关系展示资源热点。

### 主要功能

- 可从[上游文档](https://github.com/google/pprof/blob/bc282936bd86afacc62ba407b5df9c8d7ba97ca6/README.md)了解命令行、Web界面。
- **输入与输出**　运行指标 → 文本

### 环境要求

示例使用 Go + pprof。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`go install github.com/google/pprof@latest`](https://github.com/google/pprof/blob/bc282936bd86afacc62ba407b5df9c8d7ba97ca6/README.md#L43) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/pprof) 在 2026-12-30T14:29:23Z 记录了 9347 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T17:25:43Z · commit](https://github.com/google/pprof/commit/bc282936bd86afacc62ba407b5df9c8d7ba97ca6)。

本次为文档复核，未安装或运行上游项目。

## English

Read sampled profiles and display resource hotspots by call path.

### Features

- [Upstream reference](https://github.com/google/pprof/blob/bc282936bd86afacc62ba407b5df9c8d7ba97ca6/README.md) · CLI, web UI
- **Inputs and outputs**　metrics → text

### Requirements

The example uses Go + pprof.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`go install github.com/google/pprof@latest`](https://github.com/google/pprof/blob/bc282936bd86afacc62ba407b5df9c8d7ba97ca6/README.md#L43) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/pprof) recorded 9347 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T17:25:43Z](https://github.com/google/pprof/commit/bc282936bd86afacc62ba407b5df9c8d7ba97ca6).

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
    "id": "pprof",
    "name": "pprof",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/pprof",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDYyOTE0NQ==",
    "category": "development",
    "summary": {
      "zh-CN": "读取性能采样文件，按调用关系展示资源热点。",
      "en": "Read sampled profiles and display resource hotspots by call path."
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
        "zh-CN": "读取性能采样文件，按调用关系展示资源热点。上游示例或接入说明见 go install github.com/google/pprof@latest。",
        "en": "Read sampled profiles and display resource hotspots by call path. See go install github.com/google/pprof@latest in the upstream reference."
      },
      "source_url": "https://github.com/google/pprof/blob/bc282936bd86afacc62ba407b5df9c8d7ba97ca6/README.md#L43"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/pprof/commit/bc282936bd86afacc62ba407b5df9c8d7ba97ca6",
        "occurred_at": "2026-12-29T17:25:43Z",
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
        "url": "https://github.com/google/pprof/blob/bc282936bd86afacc62ba407b5df9c8d7ba97ca6/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/pprof/blob/bc282936bd86afacc62ba407b5df9c8d7ba97ca6/README.md#L43"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/pprof"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "read-sampled-profiles-display-resource-hotspots-by-call-path",
        "developer-tooling"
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
      "callable_entrypoint": "go install github.com/google/pprof@latest"
    }
  },
  "snapshot": {
    "full_name": "google/pprof",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDYyOTE0NQ==",
    "stargazers_count": 9347,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/pprof"
  }
}
```

</details>
