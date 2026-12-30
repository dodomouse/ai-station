# Windows for Rust

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/windows-rs](https://github.com/microsoft/windows-rs)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 13163 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

为 Rust 程序选择 Windows API 功能集，通过类型绑定调用 Win32 或 WinRT。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/windows-rs/blob/57d6458e4166e21a8393635369e5cb079ceaec84/crates/libs/windows/readme.md)了解Rust库。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Rust + Cargo + Windows。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`Data_Xml_Dom`](https://github.com/microsoft/windows-rs/blob/57d6458e4166e21a8393635369e5cb079ceaec84/crates/libs/windows/readme.md#L20) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/windows-rs) 在 2026-12-30T14:29:26Z 记录了 13163 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:19:22Z · commit](https://github.com/microsoft/windows-rs/commit/57d6458e4166e21a8393635369e5cb079ceaec84)。

本次为文档复核，未安装或运行上游项目。

## English

Select Windows API features in Rust and call Win32 or WinRT through typed bindings.

### Features

- [Upstream reference](https://github.com/microsoft/windows-rs/blob/57d6458e4166e21a8393635369e5cb079ceaec84/crates/libs/windows/readme.md) · Rust crate
- **Inputs and outputs**　code → code

### Requirements

The example uses Rust + Cargo + Windows.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`Data_Xml_Dom`](https://github.com/microsoft/windows-rs/blob/57d6458e4166e21a8393635369e5cb079ceaec84/crates/libs/windows/readme.md#L20) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/windows-rs) recorded 13163 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:19:22Z](https://github.com/microsoft/windows-rs/commit/57d6458e4166e21a8393635369e5cb079ceaec84).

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
    "id": "windows-rs",
    "name": "Windows for Rust",
    "aliases": {
      "zh-CN": [],
      "en": [
        "windows-rs"
      ]
    },
    "repository": "microsoft/windows-rs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDgxMDIyNTA=",
    "category": "development",
    "summary": {
      "zh-CN": "为 Rust 程序选择 Windows API 功能集，通过类型绑定调用 Win32 或 WinRT。",
      "en": "Select Windows API features in Rust and call Win32 or WinRT through typed bindings."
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
        "zh-CN": "为 Rust 程序选择 Windows API 功能集，通过类型绑定调用 Win32 或 WinRT。上游示例或接入说明见 Data_Xml_Dom。",
        "en": "Select Windows API features in Rust and call Win32 or WinRT through typed bindings. See Data_Xml_Dom in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/windows-rs/blob/57d6458e4166e21a8393635369e5cb079ceaec84/crates/libs/windows/readme.md#L20"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/windows-rs/commit/57d6458e4166e21a8393635369e5cb079ceaec84",
        "occurred_at": "2026-12-30T14:19:22Z",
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
        "url": "https://github.com/microsoft/windows-rs/blob/57d6458e4166e21a8393635369e5cb079ceaec84/crates/libs/windows/readme.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/windows-rs/blob/57d6458e4166e21a8393635369e5cb079ceaec84/crates/libs/windows/readme.md#L20"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/windows-rs"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "rust-crate"
      ],
      "capabilities": [
        "select-windows-api-features-rust-call-win32-or-winrt-through-typed-bindings",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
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
    "full_name": "microsoft/windows-rs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDgxMDIyNTA=",
    "stargazers_count": 13163,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/windows-rs"
  }
}
```

</details>
