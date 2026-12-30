# breakpad

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/breakpad](https://github.com/google/breakpad)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2908 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

捕获程序崩溃转储，解析调用栈辅助定位故障。

### 主要功能

- 可从[上游文档](https://github.com/google/breakpad/blob/676e50e8a63a224e94df938c5c6823798ff41a49/README.md)了解C/C++接口。
- **输入与输出**　二进制文件 → 文本

### 环境要求

示例使用 C/C++ + Make。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`make install`](https://github.com/google/breakpad/blob/676e50e8a63a224e94df938c5c6823798ff41a49/README.md#L57) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/breakpad) 在 2026-12-30T14:30:46Z 记录了 2908 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-15T16:26:37Z · commit](https://github.com/google/breakpad/commit/676e50e8a63a224e94df938c5c6823798ff41a49)。

本次为文档复核，未安装或运行上游项目。

## English

Collect crash dumps and resolve stack frames for diagnostics.

### Features

- [Upstream reference](https://github.com/google/breakpad/blob/676e50e8a63a224e94df938c5c6823798ff41a49/README.md) · C/C++ SDK
- **Inputs and outputs**　binaries → text

### Requirements

The example uses C/C++ + Make.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`make install`](https://github.com/google/breakpad/blob/676e50e8a63a224e94df938c5c6823798ff41a49/README.md#L57) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/breakpad) recorded 2908 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-15T16:26:37Z](https://github.com/google/breakpad/commit/676e50e8a63a224e94df938c5c6823798ff41a49).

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
    "id": "breakpad",
    "name": "breakpad",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/breakpad",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MjgwNDc1MA==",
    "category": "development",
    "summary": {
      "zh-CN": "捕获程序崩溃转储，解析调用栈辅助定位故障。",
      "en": "Collect crash dumps and resolve stack frames for diagnostics."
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
        "zh-CN": "捕获程序崩溃转储，解析调用栈辅助定位故障。上游示例或接入说明见 make install。",
        "en": "Collect crash dumps and resolve stack frames for diagnostics. See make install in the upstream reference."
      },
      "source_url": "https://github.com/google/breakpad/blob/676e50e8a63a224e94df938c5c6823798ff41a49/README.md#L57"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/breakpad/commit/676e50e8a63a224e94df938c5c6823798ff41a49",
        "occurred_at": "2026-12-15T16:26:37Z",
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
        "url": "https://github.com/google/breakpad/blob/676e50e8a63a224e94df938c5c6823798ff41a49/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/breakpad/blob/676e50e8a63a224e94df938c5c6823798ff41a49/README.md#L57"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/breakpad"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "collect-crash-dumps-resolve-stack-frames-diagnostics",
        "software-integration"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "make install"
    }
  },
  "snapshot": {
    "full_name": "google/breakpad",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MjgwNDc1MA==",
    "stargazers_count": 2908,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/breakpad"
  }
}
```

</details>
