# vcpkg

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vcpkg](https://github.com/microsoft/vcpkg)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 27697 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

解析 C++ 库依赖，将头文件与库接入 CMake 构建。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vcpkg/blob/aa9dfb73181a77c46d9e034856451a8da0ea1868/README.md)了解命令行。
- **输入与输出**　文本 → 源代码

### 环境要求

示例使用 CMake + C++。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`vcpkg help`](https://github.com/microsoft/vcpkg/blob/aa9dfb73181a77c46d9e034856451a8da0ea1868/README.md#L75) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vcpkg) 在 2026-12-30T14:29:26Z 记录了 27697 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:28:06Z · commit](https://github.com/microsoft/vcpkg/commit/aa9dfb73181a77c46d9e034856451a8da0ea1868)。

本次为文档复核，未安装或运行上游项目。

## English

Resolve C++ dependencies and integrate libraries and headers into CMake builds.

### Features

- [Upstream reference](https://github.com/microsoft/vcpkg/blob/aa9dfb73181a77c46d9e034856451a8da0ea1868/README.md) · CLI
- **Inputs and outputs**　text → code

### Requirements

The example uses CMake + C++.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`vcpkg help`](https://github.com/microsoft/vcpkg/blob/aa9dfb73181a77c46d9e034856451a8da0ea1868/README.md#L75) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vcpkg) recorded 27697 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:28:06Z](https://github.com/microsoft/vcpkg/commit/aa9dfb73181a77c46d9e034856451a8da0ea1868).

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
    "id": "vcpkg",
    "name": "vcpkg",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vcpkg",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2ODMxMjIzMw==",
    "category": "development",
    "summary": {
      "zh-CN": "解析 C++ 库依赖，将头文件与库接入 CMake 构建。",
      "en": "Resolve C++ dependencies and integrate libraries and headers into CMake builds."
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
        "zh-CN": "解析 C++ 库依赖，将头文件与库接入 CMake 构建。上游示例或接入说明见 vcpkg help。",
        "en": "Resolve C++ dependencies and integrate libraries and headers into CMake builds. See vcpkg help in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vcpkg/blob/aa9dfb73181a77c46d9e034856451a8da0ea1868/README.md#L75"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vcpkg/commit/aa9dfb73181a77c46d9e034856451a8da0ea1868",
        "occurred_at": "2026-12-30T13:28:06Z",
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
        "url": "https://github.com/microsoft/vcpkg/blob/aa9dfb73181a77c46d9e034856451a8da0ea1868/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vcpkg/blob/aa9dfb73181a77c46d9e034856451a8da0ea1868/README.md#L75"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vcpkg"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "resolve-c-dependencies-integrate-libraries-headers-cmake-builds",
        "developer-tooling"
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
      "callable_entrypoint": "vcpkg help"
    }
  },
  "snapshot": {
    "full_name": "microsoft/vcpkg",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2ODMxMjIzMw==",
    "stargazers_count": 27697,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/vcpkg"
  }
}
```

</details>
