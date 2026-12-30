# fuzztest

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/fuzztest](https://github.com/google/fuzztest)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1092 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

为自有 C++ 函数编写性质测试，检查多组输入下的不变量。

### 主要功能

- 可从[上游文档](https://github.com/google/fuzztest/blob/2b07cc305b30a2ebfc412e019704ff513299e6a5/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 C++ + GoogleTest。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`FUZZ_TEST`](https://github.com/google/fuzztest/blob/2b07cc305b30a2ebfc412e019704ff513299e6a5/README.md#L17) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/fuzztest) 在 2026-12-30T14:30:46Z 记录了 1092 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:57:59Z · commit](https://github.com/google/fuzztest/commit/2b07cc305b30a2ebfc412e019704ff513299e6a5)。

本次为文档复核，未安装或运行上游项目。

## English

Express properties for local C++ functions and check invariants across inputs.

### Features

- [Upstream reference](https://github.com/google/fuzztest/blob/2b07cc305b30a2ebfc412e019704ff513299e6a5/README.md) · C/C++ SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses C++ + GoogleTest.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`FUZZ_TEST`](https://github.com/google/fuzztest/blob/2b07cc305b30a2ebfc412e019704ff513299e6a5/README.md#L17) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/fuzztest) recorded 1092 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:57:59Z](https://github.com/google/fuzztest/commit/2b07cc305b30a2ebfc412e019704ff513299e6a5).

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
    "id": "fuzztest",
    "name": "fuzztest",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/fuzztest",
    "repo_node_id": "R_kgDOHzPilQ",
    "category": "development",
    "summary": {
      "zh-CN": "为自有 C++ 函数编写性质测试，检查多组输入下的不变量。",
      "en": "Express properties for local C++ functions and check invariants across inputs."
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
        "zh-CN": "为自有 C++ 函数编写性质测试，检查多组输入下的不变量。上游示例或接入说明见 FUZZ_TEST。",
        "en": "Express properties for local C++ functions and check invariants across inputs. See FUZZ_TEST in the upstream reference."
      },
      "source_url": "https://github.com/google/fuzztest/blob/2b07cc305b30a2ebfc412e019704ff513299e6a5/README.md#L17"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/fuzztest/commit/2b07cc305b30a2ebfc412e019704ff513299e6a5",
        "occurred_at": "2026-12-29T19:57:59Z",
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
        "url": "https://github.com/google/fuzztest/blob/2b07cc305b30a2ebfc412e019704ff513299e6a5/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/fuzztest/blob/2b07cc305b30a2ebfc412e019704ff513299e6a5/README.md#L17"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/fuzztest"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "express-properties-local-c-functions-check-invariants-across-inputs",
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
    "full_name": "google/fuzztest",
    "repo_node_id": "R_kgDOHzPilQ",
    "stargazers_count": 1092,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/fuzztest"
  }
}
```

</details>
