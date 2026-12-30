# aws-graviton-getting-started

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-graviton-getting-started](https://github.com/aws/aws-graviton-getting-started)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1073 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

按语言检查 Arm64 迁移条件，比较 Graviton 上的构建与性能结果。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-graviton-getting-started/blob/2c5f2c61165703763291cf64fd1727addda5d1d8/README.md)了解技术资料。
- **输入与输出**　源代码 → 运行指标

### 环境要求

示例使用 AWS Graviton + Arm64。

### 使用限制

各课的示例环境相互独立，先检查所选练习的依赖和服务凭据。

### 开始使用

1. 参照 [`optimizing.md`](https://github.com/aws/aws-graviton-getting-started/blob/2c5f2c61165703763291cf64fd1727addda5d1d8/README.md#L8) 核对所需文件和配置。
2. 在 Arm64 和对照机器编译相同程序，使用一致的输入比较耗时。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-graviton-getting-started) 在 2026-12-30T14:29:18Z 记录了 1073 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T18:45:11Z · commit](https://github.com/aws/aws-graviton-getting-started/commit/2c5f2c61165703763291cf64fd1727addda5d1d8)。

本次为文档复核，未安装或运行上游项目。

## English

Review Arm64 migration requirements and compare builds and profiles on Graviton.

### Features

- [Upstream reference](https://github.com/aws/aws-graviton-getting-started/blob/2c5f2c61165703763291cf64fd1727addda5d1d8/README.md) · documentation
- **Inputs and outputs**　code → metrics

### Requirements

The example uses AWS Graviton + Arm64.

### Limitations

Check dependencies and service credentials for the chosen exercise. Lessons can use different environments.

### Getting started

1. Open the upstream instructions at [`optimizing.md`](https://github.com/aws/aws-graviton-getting-started/blob/2c5f2c61165703763291cf64fd1727addda5d1d8/README.md#L8) and check the settings for that revision.
2. Build the same program on Arm64 and a reference machine and compare latency on identical inputs.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-graviton-getting-started) recorded 1073 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T18:45:11Z](https://github.com/aws/aws-graviton-getting-started/commit/2c5f2c61165703763291cf64fd1727addda5d1d8).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:47:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "aws-graviton-getting-started",
    "name": "aws-graviton-getting-started",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-graviton-getting-started",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzY4NDE5Mjg=",
    "category": "knowledge",
    "summary": {
      "zh-CN": "按语言检查 Arm64 迁移条件，比较 Graviton 上的构建与性能结果。",
      "en": "Review Arm64 migration requirements and compare builds and profiles on Graviton."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:47:50Z",
        "en": "2026-12-30T14:47:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按语言检查 Arm64 迁移条件，比较 Graviton 上的构建与性能结果。上游示例或接入说明见 optimizing.md。",
        "en": "Review Arm64 migration requirements and compare builds and profiles on Graviton. See optimizing.md in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-graviton-getting-started/blob/2c5f2c61165703763291cf64fd1727addda5d1d8/README.md#L8"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-graviton-getting-started/commit/2c5f2c61165703763291cf64fd1727addda5d1d8",
        "occurred_at": "2026-12-28T18:45:11Z",
        "reviewed_at": "2026-12-30T14:47:50Z",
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
        "url": "https://github.com/aws/aws-graviton-getting-started/blob/2c5f2c61165703763291cf64fd1727addda5d1d8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-graviton-getting-started/blob/2c5f2c61165703763291cf64fd1727addda5d1d8/README.md#L8"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-graviton-getting-started"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "review-arm64-migration-requirements-compare-builds-profiles-graviton",
        "guided-programming-exercises"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/aws-graviton-getting-started",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzY4NDE5Mjg=",
    "stargazers_count": 1073,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-graviton-getting-started"
  }
}
```

</details>
