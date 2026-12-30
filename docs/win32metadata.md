# win32metadata

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/win32metadata](https://github.com/microsoft/win32metadata)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1524 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

生成标准化 Win32 接口元数据，为不同语言的绑定生成器提供输入。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/README.md)了解技术资料。
- **输入与输出**　源代码 → 二进制文件

### 环境要求

示例使用 Windows SDK + .NET。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`Windows.Win32.winmd`](https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/README.md#L25) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/win32metadata) 在 2026-12-30T14:30:51Z 记录了 1524 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T01:12:55Z · commit](https://github.com/microsoft/win32metadata/commit/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc)。

本次为文档复核，未安装或运行上游项目。

## English

Generate Win32 interface metadata for language binding generators.

### Features

- [Upstream reference](https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/README.md) · documentation
- **Inputs and outputs**　code → binaries

### Requirements

The example uses Windows SDK + .NET.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`Windows.Win32.winmd`](https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/README.md#L25) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/win32metadata) recorded 1524 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T01:12:55Z](https://github.com/microsoft/win32metadata/commit/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc).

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
    "id": "win32metadata",
    "name": "win32metadata",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/win32metadata",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzA4Mzg0MDQ=",
    "category": "development",
    "summary": {
      "zh-CN": "生成标准化 Win32 接口元数据，为不同语言的绑定生成器提供输入。",
      "en": "Generate Win32 interface metadata for language binding generators."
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
        "zh-CN": "生成标准化 Win32 接口元数据，为不同语言的绑定生成器提供输入。上游示例或接入说明见 Windows.Win32.winmd。",
        "en": "Generate Win32 interface metadata for language binding generators. See Windows.Win32.winmd in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/README.md#L25"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/win32metadata/commit/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc",
        "occurred_at": "2026-12-29T01:12:55Z",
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
        "url": "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/README.md#L25"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/win32metadata"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "generate-win32-interface-metadata-language-binding-generators",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "windows"
      ],
      "constraints": [
        "windows-only"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/win32metadata",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzA4Mzg0MDQ=",
    "stargazers_count": 1524,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/win32metadata"
  }
}
```

</details>
