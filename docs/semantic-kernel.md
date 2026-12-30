# semantic-kernel

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 28924 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

把模型和插件组合到应用中，用内核调度函数调用。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/semantic-kernel/blob/f63e0ed87184485933684c2178660f161731f73e/README.md)了解Python接口、技术资料。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 .NET + Microsoft.SemanticKernel。

### 使用限制

上游将 Microsoft Agent Framework 指定为后继项目。维护现有工程时应区分两套 SDK。

### 开始使用

1. 参照 [`Kernel.CreateBuilder`](https://github.com/microsoft/semantic-kernel/blob/f63e0ed87184485933684c2178660f161731f73e/README.md#L106) 核对所需文件和配置。
2. 注册一个只读函数，用短提示检查内核选择的插件和实际入参。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/semantic-kernel) 在 2026-12-30T14:29:26Z 记录了 28924 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T19:22:33Z · commit](https://github.com/microsoft/semantic-kernel/commit/f63e0ed87184485933684c2178660f161731f73e)。

本次为文档复核，未安装或运行上游项目。

## English

Combine models and plugins in an application and dispatch function calls through the kernel.

### Features

- [Upstream reference](https://github.com/microsoft/semantic-kernel/blob/f63e0ed87184485933684c2178660f161731f73e/README.md) · Python SDK, documentation
- **Inputs and outputs**　prompts → text

### Requirements

The example uses .NET + Microsoft.SemanticKernel.

### Limitations

Upstream identifies Microsoft Agent Framework as the successor. Keep SDK versions distinct in existing applications.

### Getting started

1. Open the upstream instructions at [`Kernel.CreateBuilder`](https://github.com/microsoft/semantic-kernel/blob/f63e0ed87184485933684c2178660f161731f73e/README.md#L106) and check the settings for that revision.
2. Register one read-only function and check the selected plugin and arguments.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/semantic-kernel) recorded 28924 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T19:22:33Z](https://github.com/microsoft/semantic-kernel/commit/f63e0ed87184485933684c2178660f161731f73e).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "semantic-kernel",
    "name": "semantic-kernel",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/semantic-kernel",
    "repo_node_id": "R_kgDOJDJ_YQ",
    "category": "ai",
    "summary": {
      "zh-CN": "把模型和插件组合到应用中，用内核调度函数调用。",
      "en": "Combine models and plugins in an application and dispatch function calls through the kernel."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把模型和插件组合到应用中，用内核调度函数调用。上游示例或接入说明见 Kernel.CreateBuilder。",
        "en": "Combine models and plugins in an application and dispatch function calls through the kernel. See Kernel.CreateBuilder in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/semantic-kernel/blob/f63e0ed87184485933684c2178660f161731f73e/README.md#L106"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/semantic-kernel/commit/f63e0ed87184485933684c2178660f161731f73e",
        "occurred_at": "2026-12-18T19:22:33Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/semantic-kernel/blob/f63e0ed87184485933684c2178660f161731f73e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/semantic-kernel/blob/f63e0ed87184485933684c2178660f161731f73e/README.md#L106"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/semantic-kernel"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "python-sdk",
        "documentation-book"
      ],
      "capabilities": [
        "combine-models-plugins-application-dispatch-function-calls-through-kernel",
        "agent-workflow-execution"
      ],
      "inputs": [
        "natural-language-prompt"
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
    "full_name": "microsoft/semantic-kernel",
    "repo_node_id": "R_kgDOJDJ_YQ",
    "stargazers_count": 28924,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/semantic-kernel"
  }
}
```

</details>
