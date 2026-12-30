# wil

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/wil](https://github.com/microsoft/wil)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3016 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

用 C++ 资源包装器管理 Windows 句柄，降低遗漏资源释放的风险。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/wil/blob/8bab4b25e77415ee737d2f3cd547c989c73bd920/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Windows + C++。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`include/wil/resource.h`](https://github.com/microsoft/wil/blob/8bab4b25e77415ee737d2f3cd547c989c73bd920/README.md#L10) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/wil) 在 2026-12-30T14:30:51Z 记录了 3016 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-14T21:46:15Z · commit](https://github.com/microsoft/wil/commit/8bab4b25e77415ee737d2f3cd547c989c73bd920)。

本次为文档复核，未安装或运行上游项目。

## English

Manage Windows handles through C++ resource wrappers and automate cleanup.

### Features

- [Upstream reference](https://github.com/microsoft/wil/blob/8bab4b25e77415ee737d2f3cd547c989c73bd920/README.md) · C/C++ SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses Windows + C++.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`include/wil/resource.h`](https://github.com/microsoft/wil/blob/8bab4b25e77415ee737d2f3cd547c989c73bd920/README.md#L10) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/wil) recorded 3016 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-14T21:46:15Z](https://github.com/microsoft/wil/commit/8bab4b25e77415ee737d2f3cd547c989c73bd920).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:51:41Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "wil",
    "name": "wil",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/wil",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTY2MTQ0MDk=",
    "category": "development",
    "summary": {
      "zh-CN": "用 C++ 资源包装器管理 Windows 句柄，降低遗漏资源释放的风险。",
      "en": "Manage Windows handles through C++ resource wrappers and automate cleanup."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:51:41Z",
        "en": "2026-12-30T14:51:41Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 C++ 资源包装器管理 Windows 句柄，降低遗漏资源释放的风险。上游示例或接入说明见 include/wil/resource.h。",
        "en": "Manage Windows handles through C++ resource wrappers and automate cleanup. See include/wil/resource.h in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/wil/blob/8bab4b25e77415ee737d2f3cd547c989c73bd920/README.md#L10"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/wil/commit/8bab4b25e77415ee737d2f3cd547c989c73bd920",
        "occurred_at": "2026-12-14T21:46:15Z",
        "reviewed_at": "2026-12-30T14:51:41Z",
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
        "url": "https://github.com/microsoft/wil/blob/8bab4b25e77415ee737d2f3cd547c989c73bd920/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/wil/blob/8bab4b25e77415ee737d2f3cd547c989c73bd920/README.md#L10"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/wil"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "manage-windows-handles-through-c-resource-wrappers-automate-cleanup",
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
    "full_name": "microsoft/wil",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTY2MTQ0MDk=",
    "stargazers_count": 3016,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/wil"
  }
}
```

</details>
