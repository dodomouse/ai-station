# cppwinrt

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/cppwinrt](https://github.com/microsoft/cppwinrt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1881 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

使用标准 C++ 访问 Windows 运行时，通过头文件调用平台 API。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/cppwinrt/blob/de3af5715a9c7bf7a188aa16d949888bd2bf72d1/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Windows + C++。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`cppwinrt.sln`](https://github.com/microsoft/cppwinrt/blob/de3af5715a9c7bf7a188aa16d949888bd2bf72d1/README.md#L19) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/cppwinrt) 在 2026-12-30T14:30:51Z 记录了 1881 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T18:45:42Z · commit](https://github.com/microsoft/cppwinrt/commit/de3af5715a9c7bf7a188aa16d949888bd2bf72d1)。

本次为文档复核，未安装或运行上游项目。

## English

Access Windows Runtime APIs through standard C++ header projections.

### Features

- [Upstream reference](https://github.com/microsoft/cppwinrt/blob/de3af5715a9c7bf7a188aa16d949888bd2bf72d1/README.md) · C/C++ SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses Windows + C++.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`cppwinrt.sln`](https://github.com/microsoft/cppwinrt/blob/de3af5715a9c7bf7a188aa16d949888bd2bf72d1/README.md#L19) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/cppwinrt) recorded 1881 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T18:45:42Z](https://github.com/microsoft/cppwinrt/commit/de3af5715a9c7bf7a188aa16d949888bd2bf72d1).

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
    "id": "cppwinrt",
    "name": "cppwinrt",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/cppwinrt",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2ODIyMzMyNg==",
    "category": "development",
    "summary": {
      "zh-CN": "使用标准 C++ 访问 Windows 运行时，通过头文件调用平台 API。",
      "en": "Access Windows Runtime APIs through standard C++ header projections."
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
        "zh-CN": "使用标准 C++ 访问 Windows 运行时，通过头文件调用平台 API。上游示例或接入说明见 cppwinrt.sln。",
        "en": "Access Windows Runtime APIs through standard C++ header projections. See cppwinrt.sln in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/cppwinrt/blob/de3af5715a9c7bf7a188aa16d949888bd2bf72d1/README.md#L19"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/cppwinrt/commit/de3af5715a9c7bf7a188aa16d949888bd2bf72d1",
        "occurred_at": "2026-12-18T18:45:42Z",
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
        "url": "https://github.com/microsoft/cppwinrt/blob/de3af5715a9c7bf7a188aa16d949888bd2bf72d1/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/cppwinrt/blob/de3af5715a9c7bf7a188aa16d949888bd2bf72d1/README.md#L19"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/cppwinrt"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "access-windows-runtime-apis-through-standard-c-header-projections",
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
    "full_name": "microsoft/cppwinrt",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2ODIyMzMyNg==",
    "stargazers_count": 1881,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/cppwinrt"
  }
}
```

</details>
