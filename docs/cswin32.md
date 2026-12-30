# CsWin32

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/CsWin32](https://github.com/microsoft/CsWin32)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2529 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

根据指定 API 和 Win32 元数据，在编译期生成 C# 互操作声明。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/CsWin32/blob/b2882bb5212999668d540042a629c21b59c64888/README.md)了解技术资料。
- **输入与输出**　文本 → 源代码

### 环境要求

示例使用 C# + .NET。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`Microsoft.Windows.SDK.Win32Metadata`](https://github.com/microsoft/CsWin32/blob/b2882bb5212999668d540042a629c21b59c64888/README.md#L10) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/CsWin32) 在 2026-12-30T14:30:51Z 记录了 2529 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T22:47:36Z · commit](https://github.com/microsoft/CsWin32/commit/b2882bb5212999668d540042a629c21b59c64888)。

本次为文档复核，未安装或运行上游项目。

## English

Select Win32 metadata and generate C# interop declarations during compilation.

### Features

- [Upstream reference](https://github.com/microsoft/CsWin32/blob/b2882bb5212999668d540042a629c21b59c64888/README.md) · documentation
- **Inputs and outputs**　text → code

### Requirements

The example uses C# + .NET.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`Microsoft.Windows.SDK.Win32Metadata`](https://github.com/microsoft/CsWin32/blob/b2882bb5212999668d540042a629c21b59c64888/README.md#L10) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/CsWin32) recorded 2529 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T22:47:36Z](https://github.com/microsoft/CsWin32/commit/b2882bb5212999668d540042a629c21b59c64888).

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
    "id": "cswin32",
    "name": "CsWin32",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/CsWin32",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTc2MzkzODQ=",
    "category": "development",
    "summary": {
      "zh-CN": "根据指定 API 和 Win32 元数据，在编译期生成 C# 互操作声明。",
      "en": "Select Win32 metadata and generate C# interop declarations during compilation."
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
        "zh-CN": "根据指定 API 和 Win32 元数据，在编译期生成 C# 互操作声明。上游示例或接入说明见 Microsoft.Windows.SDK.Win32Metadata。",
        "en": "Select Win32 metadata and generate C# interop declarations during compilation. See Microsoft.Windows.SDK.Win32Metadata in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/CsWin32/blob/b2882bb5212999668d540042a629c21b59c64888/README.md#L10"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/CsWin32/commit/b2882bb5212999668d540042a629c21b59c64888",
        "occurred_at": "2026-12-29T22:47:36Z",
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
        "url": "https://github.com/microsoft/CsWin32/blob/b2882bb5212999668d540042a629c21b59c64888/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/CsWin32/blob/b2882bb5212999668d540042a629c21b59c64888/README.md#L10"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/CsWin32"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "select-win32-metadata-generate-c-interop-declarations-during-compilation",
        "software-integration"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/CsWin32",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTc2MzkzODQ=",
    "stargazers_count": 2529,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/CsWin32"
  }
}
```

</details>
