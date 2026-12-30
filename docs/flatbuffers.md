# flatbuffers

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/flatbuffers](https://github.com/google/flatbuffers)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 26718 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

从模式定义生成读写代码，直接访问序列化缓冲区。

### 主要功能

- 可从[上游文档](https://github.com/google/flatbuffers/blob/0eece1ac88cc05b524632552654a9c007227f90b/README.md)了解命令行、C/C++接口。
- **输入与输出**　文本 → 源代码 / 二进制文件

### 环境要求

示例使用 CMake + FlatBuffers。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`flatc`](https://github.com/google/flatbuffers/blob/0eece1ac88cc05b524632552654a9c007227f90b/README.md#L16) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/flatbuffers) 在 2026-12-30T14:29:23Z 记录了 26718 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-15T19:02:08Z · commit](https://github.com/google/flatbuffers/commit/0eece1ac88cc05b524632552654a9c007227f90b)。

本次为文档复核，未安装或运行上游项目。

## English

Generate accessors from schemas and read serialized buffers directly.

### Features

- [Upstream reference](https://github.com/google/flatbuffers/blob/0eece1ac88cc05b524632552654a9c007227f90b/README.md) · CLI, C/C++ SDK
- **Inputs and outputs**　text → code / binaries

### Requirements

The example uses CMake + FlatBuffers.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`flatc`](https://github.com/google/flatbuffers/blob/0eece1ac88cc05b524632552654a9c007227f90b/README.md#L16) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/flatbuffers) recorded 26718 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-15T19:02:08Z](https://github.com/google/flatbuffers/commit/0eece1ac88cc05b524632552654a9c007227f90b).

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
    "id": "flatbuffers",
    "name": "flatbuffers",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/flatbuffers",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTk1MzA0NA==",
    "category": "development",
    "summary": {
      "zh-CN": "从模式定义生成读写代码，直接访问序列化缓冲区。",
      "en": "Generate accessors from schemas and read serialized buffers directly."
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
        "zh-CN": "从模式定义生成读写代码，直接访问序列化缓冲区。上游示例或接入说明见 flatc。",
        "en": "Generate accessors from schemas and read serialized buffers directly. See flatc in the upstream reference."
      },
      "source_url": "https://github.com/google/flatbuffers/blob/0eece1ac88cc05b524632552654a9c007227f90b/README.md#L16"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/flatbuffers/commit/0eece1ac88cc05b524632552654a9c007227f90b",
        "occurred_at": "2026-12-15T19:02:08Z",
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
        "url": "https://github.com/google/flatbuffers/blob/0eece1ac88cc05b524632552654a9c007227f90b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/flatbuffers/blob/0eece1ac88cc05b524632552654a9c007227f90b/README.md#L16"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/flatbuffers"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "generate-accessors-schemas-read-serialized-buffers-directly",
        "software-integration"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "source-code",
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/flatbuffers",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTk1MzA0NA==",
    "stargazers_count": 26718,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/flatbuffers"
  }
}
```

</details>
