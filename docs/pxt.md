# pxt

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/pxt](https://github.com/microsoft/pxt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2318 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

搭建 MakeCode 编程环境，为指定硬件目标编译项目。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/pxt/blob/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3/README.md)了解命令行、JS/TS接口。
- **输入与输出**　源代码 → 二进制文件

### 环境要求

示例使用 Node.js + npm。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`npm install -g pxt`](https://github.com/microsoft/pxt/blob/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3/README.md#L52) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/pxt) 在 2026-12-30T14:30:51Z 记录了 2318 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-10T23:33:15Z · commit](https://github.com/microsoft/pxt/commit/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3)。

本次为文档复核，未安装或运行上游项目。

## English

Set up MakeCode and compile projects for a selected hardware target.

### Features

- [Upstream reference](https://github.com/microsoft/pxt/blob/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3/README.md) · CLI, JS/TS SDK
- **Inputs and outputs**　code → binaries

### Requirements

The example uses Node.js + npm.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`npm install -g pxt`](https://github.com/microsoft/pxt/blob/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3/README.md#L52) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/pxt) recorded 2318 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-10T23:33:15Z](https://github.com/microsoft/pxt/commit/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3).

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
    "id": "pxt",
    "name": "pxt",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/pxt",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDMwNDI3OQ==",
    "category": "development",
    "summary": {
      "zh-CN": "搭建 MakeCode 编程环境，为指定硬件目标编译项目。",
      "en": "Set up MakeCode and compile projects for a selected hardware target."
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
        "zh-CN": "搭建 MakeCode 编程环境，为指定硬件目标编译项目。上游示例或接入说明见 npm install -g pxt。",
        "en": "Set up MakeCode and compile projects for a selected hardware target. See npm install -g pxt in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/pxt/blob/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3/README.md#L52"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/pxt/commit/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3",
        "occurred_at": "2026-12-10T23:33:15Z",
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
        "url": "https://github.com/microsoft/pxt/blob/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/pxt/blob/a124ae650d9a0e3ef8ec0fc8237ed8b1883f33e3/README.md#L52"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/pxt"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "set-up-makecode-compile-projects-selected-hardware-target",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install -g pxt"
    }
  },
  "snapshot": {
    "full_name": "microsoft/pxt",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDMwNDI3OQ==",
    "stargazers_count": 2318,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/pxt"
  }
}
```

</details>
