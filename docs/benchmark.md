# benchmark

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/benchmark](https://github.com/google/benchmark)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 10595 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

编写 C++ 微基准，比较不同实现的耗时。

### 主要功能

- 可从[上游文档](https://github.com/google/benchmark/blob/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 运行指标

### 环境要求

示例使用 C++ + CMake。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`benchmark_main`](https://github.com/google/benchmark/blob/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc/README.md#L27) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/benchmark) 在 2026-12-30T14:29:23Z 记录了 10595 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T20:29:21Z · commit](https://github.com/google/benchmark/commit/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc)。

本次为文档复核，未安装或运行上游项目。

## English

Write C++ microbenchmarks and compare execution time across implementations.

### Features

- [Upstream reference](https://github.com/google/benchmark/blob/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc/README.md) · C/C++ SDK
- **Inputs and outputs**　code → metrics

### Requirements

The example uses C++ + CMake.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`benchmark_main`](https://github.com/google/benchmark/blob/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc/README.md#L27) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/benchmark) recorded 10595 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T20:29:21Z](https://github.com/google/benchmark/commit/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc).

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
    "id": "benchmark",
    "name": "benchmark",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/benchmark",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTEyMjgwNg==",
    "category": "development",
    "summary": {
      "zh-CN": "编写 C++ 微基准，比较不同实现的耗时。",
      "en": "Write C++ microbenchmarks and compare execution time across implementations."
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
        "zh-CN": "编写 C++ 微基准，比较不同实现的耗时。上游示例或接入说明见 benchmark_main。",
        "en": "Write C++ microbenchmarks and compare execution time across implementations. See benchmark_main in the upstream reference."
      },
      "source_url": "https://github.com/google/benchmark/blob/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc/README.md#L27"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/benchmark/commit/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc",
        "occurred_at": "2026-12-22T20:29:21Z",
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
        "url": "https://github.com/google/benchmark/blob/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/benchmark/blob/44fe2bc08fd94dc07c531b8aa8c839e49f1314fc/README.md#L27"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/benchmark"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "write-c-microbenchmarks-compare-execution-time-across-implementations",
        "automated-testing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/benchmark",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTEyMjgwNg==",
    "stargazers_count": 10595,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/benchmark"
  }
}
```

</details>
