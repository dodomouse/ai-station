# qdk

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/qdk](https://github.com/microsoft/qdk)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1065 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

在 Python 中调用 Q# 工具链，编译并模拟量子程序。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/qdk/blob/e37d88b4c48456d4dfbba3afa31a9a9adb590fba/README.md)了解Python接口、Web界面、编辑器扩展。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Python + QDK。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`qdk_package`](https://github.com/microsoft/qdk/blob/e37d88b4c48456d4dfbba3afa31a9a9adb590fba/README.md#L14) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/qdk) 在 2026-12-30T14:30:54Z 记录了 1065 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-24T18:13:16Z · commit](https://github.com/microsoft/qdk/commit/e37d88b4c48456d4dfbba3afa31a9a9adb590fba)。

本次为文档复核，未安装或运行上游项目。

## English

Invoke Q# tooling from Python and simulate compiled quantum programs.

### Features

- [Upstream reference](https://github.com/microsoft/qdk/blob/e37d88b4c48456d4dfbba3afa31a9a9adb590fba/README.md) · Python SDK, web UI, IDE extension
- **Inputs and outputs**　code → text

### Requirements

The example uses Python + QDK.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`qdk_package`](https://github.com/microsoft/qdk/blob/e37d88b4c48456d4dfbba3afa31a9a9adb590fba/README.md#L14) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/qdk) recorded 1065 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-24T18:13:16Z](https://github.com/microsoft/qdk/commit/e37d88b4c48456d4dfbba3afa31a9a9adb590fba).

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
    "id": "qdk",
    "name": "qdk",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/qdk",
    "repo_node_id": "R_kgDOI2RFZw",
    "category": "development",
    "summary": {
      "zh-CN": "在 Python 中调用 Q# 工具链，编译并模拟量子程序。",
      "en": "Invoke Q# tooling from Python and simulate compiled quantum programs."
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
        "zh-CN": "在 Python 中调用 Q# 工具链，编译并模拟量子程序。上游示例或接入说明见 qdk_package。",
        "en": "Invoke Q# tooling from Python and simulate compiled quantum programs. See qdk_package in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/qdk/blob/e37d88b4c48456d4dfbba3afa31a9a9adb590fba/README.md#L14"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/qdk/commit/e37d88b4c48456d4dfbba3afa31a9a9adb590fba",
        "occurred_at": "2026-12-24T18:13:16Z",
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
        "url": "https://github.com/microsoft/qdk/blob/e37d88b4c48456d4dfbba3afa31a9a9adb590fba/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/qdk/blob/e37d88b4c48456d4dfbba3afa31a9a9adb590fba/README.md#L14"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/qdk"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk",
        "web-ui",
        "ide-plugin"
      ],
      "capabilities": [
        "invoke-q-tooling-python-simulate-compiled-quantum-programs",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/qdk",
    "repo_node_id": "R_kgDOI2RFZw",
    "stargazers_count": 1065,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/qdk"
  }
}
```

</details>
