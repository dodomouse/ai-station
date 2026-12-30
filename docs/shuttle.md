# shuttle

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/shuttle](https://github.com/awslabs/shuttle)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1169 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

随机调度 Rust 并发测试，重现线程交错引起的错误。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/shuttle/blob/401a2b83305807e6d8ea8e46a7fb518d4c6fc272/README.md)了解Rust库。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Rust + Cargo。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`shuttle::check_random`](https://github.com/awslabs/shuttle/blob/401a2b83305807e6d8ea8e46a7fb518d4c6fc272/README.md#L54) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/shuttle) 在 2026-12-30T14:29:18Z 记录了 1169 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T23:58:32Z · commit](https://github.com/awslabs/shuttle/commit/401a2b83305807e6d8ea8e46a7fb518d4c6fc272)。

本次为文档复核，未安装或运行上游项目。

## English

Randomize Rust concurrency schedules and reproduce failures caused by interleavings.

### Features

- [Upstream reference](https://github.com/awslabs/shuttle/blob/401a2b83305807e6d8ea8e46a7fb518d4c6fc272/README.md) · Rust crate
- **Inputs and outputs**　code → text

### Requirements

The example uses Rust + Cargo.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`shuttle::check_random`](https://github.com/awslabs/shuttle/blob/401a2b83305807e6d8ea8e46a7fb518d4c6fc272/README.md#L54) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/shuttle) recorded 1169 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T23:58:32Z](https://github.com/awslabs/shuttle/commit/401a2b83305807e6d8ea8e46a7fb518d4c6fc272).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "shuttle",
    "name": "shuttle",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/shuttle",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNDM1NDg3OTM=",
    "category": "development",
    "summary": {
      "zh-CN": "随机调度 Rust 并发测试，重现线程交错引起的错误。",
      "en": "Randomize Rust concurrency schedules and reproduce failures caused by interleavings."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "随机调度 Rust 并发测试，重现线程交错引起的错误。上游示例或接入说明见 shuttle::check_random。",
        "en": "Randomize Rust concurrency schedules and reproduce failures caused by interleavings. See shuttle::check_random in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/shuttle/blob/401a2b83305807e6d8ea8e46a7fb518d4c6fc272/README.md#L54"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/shuttle/commit/401a2b83305807e6d8ea8e46a7fb518d4c6fc272",
        "occurred_at": "2026-12-22T23:58:32Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/awslabs/shuttle/blob/401a2b83305807e6d8ea8e46a7fb518d4c6fc272/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/shuttle/blob/401a2b83305807e6d8ea8e46a7fb518d4c6fc272/README.md#L54"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/shuttle"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "rust-crate"
      ],
      "capabilities": [
        "randomize-rust-concurrency-schedules-reproduce-failures-caused-by-interleav",
        "automated-testing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "awslabs/shuttle",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNDM1NDg3OTM=",
    "stargazers_count": 1169,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/shuttle"
  }
}
```

</details>
