# debugpy

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/debugpy](https://github.com/microsoft/debugpy)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2496 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

将 Python 进程接入调试适配器，检查断点处的变量与调用栈。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/debugpy/blob/b09d0bd40cc36ec9f84267cca91da17605aeb69c/README.md)了解Python接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Python + debugpy。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`import debugpy`](https://github.com/microsoft/debugpy/blob/b09d0bd40cc36ec9f84267cca91da17605aeb69c/README.md#L100) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/debugpy) 在 2026-12-30T14:30:51Z 记录了 2496 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T18:42:59Z · commit](https://github.com/microsoft/debugpy/commit/b09d0bd40cc36ec9f84267cca91da17605aeb69c)。

本次为文档复核，未安装或运行上游项目。

## English

Attach Python processes to a debug adapter and inspect stack frames and variables.

### Features

- [Upstream reference](https://github.com/microsoft/debugpy/blob/b09d0bd40cc36ec9f84267cca91da17605aeb69c/README.md) · Python SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses Python + debugpy.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`import debugpy`](https://github.com/microsoft/debugpy/blob/b09d0bd40cc36ec9f84267cca91da17605aeb69c/README.md#L100) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/debugpy) recorded 2496 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T18:42:59Z](https://github.com/microsoft/debugpy/commit/b09d0bd40cc36ec9f84267cca91da17605aeb69c).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "debugpy",
    "name": "debugpy",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/debugpy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzQxODczOTE=",
    "category": "development",
    "summary": {
      "zh-CN": "将 Python 进程接入调试适配器，检查断点处的变量与调用栈。",
      "en": "Attach Python processes to a debug adapter and inspect stack frames and variables."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将 Python 进程接入调试适配器，检查断点处的变量与调用栈。上游示例或接入说明见 import debugpy。",
        "en": "Attach Python processes to a debug adapter and inspect stack frames and variables. See import debugpy in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/debugpy/blob/b09d0bd40cc36ec9f84267cca91da17605aeb69c/README.md#L100"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/debugpy/commit/b09d0bd40cc36ec9f84267cca91da17605aeb69c",
        "occurred_at": "2026-12-18T18:42:59Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/debugpy/blob/b09d0bd40cc36ec9f84267cca91da17605aeb69c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/debugpy/blob/b09d0bd40cc36ec9f84267cca91da17605aeb69c/README.md#L100"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/debugpy"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "attach-python-processes-debug-adapter-inspect-stack-frames-variables",
        "software-integration"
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
      "callable_entrypoint": "import debugpy"
    }
  },
  "snapshot": {
    "full_name": "microsoft/debugpy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzQxODczOTE=",
    "stargazers_count": 2496,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/debugpy"
  }
}
```

</details>
