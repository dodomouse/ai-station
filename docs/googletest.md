# googletest

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/googletest](https://github.com/google/googletest)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 39954 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

编写 C++ 测试断言，通过 CMake 构建并批量执行测试。

### 主要功能

- 可从[上游文档](https://github.com/google/googletest/blob/4d92401b26ef192855e3604714c9b03a243c8526/docs/quickstart-cmake.md)了解C/C++接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 C++ + CMake + CTest。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`cd build && ctest`](https://github.com/google/googletest/blob/4d92401b26ef192855e3604714c9b03a243c8526/docs/quickstart-cmake.md#L139) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/googletest) 在 2026-12-30T14:29:23Z 记录了 39954 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T08:37:51Z · commit](https://github.com/google/googletest/commit/4d92401b26ef192855e3604714c9b03a243c8526)。

本次为文档复核，未安装或运行上游项目。

## English

Write C++ assertions and run test suites through CMake and CTest.

### Features

- [Upstream reference](https://github.com/google/googletest/blob/4d92401b26ef192855e3604714c9b03a243c8526/docs/quickstart-cmake.md) · C/C++ SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses C++ + CMake + CTest.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`cd build && ctest`](https://github.com/google/googletest/blob/4d92401b26ef192855e3604714c9b03a243c8526/docs/quickstart-cmake.md#L139) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/googletest) recorded 39954 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T08:37:51Z](https://github.com/google/googletest/commit/4d92401b26ef192855e3604714c9b03a243c8526).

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
    "id": "googletest",
    "name": "googletest",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/googletest",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTg0MDkzMg==",
    "category": "development",
    "summary": {
      "zh-CN": "编写 C++ 测试断言，通过 CMake 构建并批量执行测试。",
      "en": "Write C++ assertions and run test suites through CMake and CTest."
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
        "zh-CN": "编写 C++ 测试断言，通过 CMake 构建并批量执行测试。上游示例或接入说明见 cd build && ctest。",
        "en": "Write C++ assertions and run test suites through CMake and CTest. See cd build && ctest in the upstream reference."
      },
      "source_url": "https://github.com/google/googletest/blob/4d92401b26ef192855e3604714c9b03a243c8526/docs/quickstart-cmake.md#L139"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/googletest/commit/4d92401b26ef192855e3604714c9b03a243c8526",
        "occurred_at": "2026-12-30T08:37:51Z",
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
        "url": "https://github.com/google/googletest/blob/4d92401b26ef192855e3604714c9b03a243c8526/docs/quickstart-cmake.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/googletest/blob/4d92401b26ef192855e3604714c9b03a243c8526/docs/quickstart-cmake.md#L139"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/googletest"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "write-c-assertions-run-test-suites-through-cmake-ctest",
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
      "callable_entrypoint": "cd build && ctest"
    }
  },
  "snapshot": {
    "full_name": "google/googletest",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTg0MDkzMg==",
    "stargazers_count": 39954,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/googletest"
  }
}
```

</details>
