# WindowsAppSDK

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/WindowsAppSDK](https://github.com/microsoft/WindowsAppSDK)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4763 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在桌面应用接入 Windows 平台 API，复用窗口与界面组件。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/WindowsAppSDK/blob/188f36c9a145c5941c652a67dbca120c42a7a780/README.md)了解技术资料。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Windows + Windows App SDK。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`Samples`](https://github.com/microsoft/WindowsAppSDK/blob/188f36c9a145c5941c652a67dbca120c42a7a780/README.md#L16) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/WindowsAppSDK) 在 2026-12-30T14:29:26Z 记录了 4763 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T10:22:57Z · commit](https://github.com/microsoft/WindowsAppSDK/commit/188f36c9a145c5941c652a67dbca120c42a7a780)。

本次为文档复核，未安装或运行上游项目。

## English

Access Windows platform APIs and reuse desktop windowing and UI components.

### Features

- [Upstream reference](https://github.com/microsoft/WindowsAppSDK/blob/188f36c9a145c5941c652a67dbca120c42a7a780/README.md) · documentation
- **Inputs and outputs**　code → code

### Requirements

The example uses Windows + Windows App SDK.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`Samples`](https://github.com/microsoft/WindowsAppSDK/blob/188f36c9a145c5941c652a67dbca120c42a7a780/README.md#L16) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/WindowsAppSDK) recorded 4763 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T10:22:57Z](https://github.com/microsoft/WindowsAppSDK/commit/188f36c9a145c5941c652a67dbca120c42a7a780).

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
    "id": "windowsappsdk",
    "name": "WindowsAppSDK",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/WindowsAppSDK",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTYwNDkyMzM=",
    "category": "development",
    "summary": {
      "zh-CN": "在桌面应用接入 Windows 平台 API，复用窗口与界面组件。",
      "en": "Access Windows platform APIs and reuse desktop windowing and UI components."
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
        "zh-CN": "在桌面应用接入 Windows 平台 API，复用窗口与界面组件。上游示例或接入说明见 Samples。",
        "en": "Access Windows platform APIs and reuse desktop windowing and UI components. See Samples in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/WindowsAppSDK/blob/188f36c9a145c5941c652a67dbca120c42a7a780/README.md#L16"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/WindowsAppSDK/commit/188f36c9a145c5941c652a67dbca120c42a7a780",
        "occurred_at": "2026-12-22T10:22:57Z",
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
        "url": "https://github.com/microsoft/WindowsAppSDK/blob/188f36c9a145c5941c652a67dbca120c42a7a780/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/WindowsAppSDK/blob/188f36c9a145c5941c652a67dbca120c42a7a780/README.md#L16"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/WindowsAppSDK"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "access-windows-platform-apis-reuse-desktop-windowing-ui-components",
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
    "full_name": "microsoft/WindowsAppSDK",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTYwNDkyMzM=",
    "stargazers_count": 4763,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/WindowsAppSDK"
  }
}
```

</details>
