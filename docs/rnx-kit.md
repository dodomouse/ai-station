# rnx-kit

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/rnx-kit](https://github.com/microsoft/rnx-kit)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1741 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

核对 React Native 工程的依赖版本，按兼容规则统一清单。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/rnx-kit/blob/5e0b38833f2cc1c0c30e0198513565b634702435/README.md)了解命令行。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Node.js + React Native。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`align-deps`](https://github.com/microsoft/rnx-kit/blob/5e0b38833f2cc1c0c30e0198513565b634702435/README.md#L19) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/rnx-kit) 在 2026-12-30T14:30:51Z 记录了 1741 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T06:01:57Z · commit](https://github.com/microsoft/rnx-kit/commit/5e0b38833f2cc1c0c30e0198513565b634702435)。

本次为文档复核，未安装或运行上游项目。

## English

Check React Native dependency versions and align package manifests.

### Features

- [Upstream reference](https://github.com/microsoft/rnx-kit/blob/5e0b38833f2cc1c0c30e0198513565b634702435/README.md) · CLI
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Node.js + React Native.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`align-deps`](https://github.com/microsoft/rnx-kit/blob/5e0b38833f2cc1c0c30e0198513565b634702435/README.md#L19) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/rnx-kit) recorded 1741 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T06:01:57Z](https://github.com/microsoft/rnx-kit/commit/5e0b38833f2cc1c0c30e0198513565b634702435).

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
    "id": "rnx-kit",
    "name": "rnx-kit",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/rnx-kit",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjIwMDczMzA=",
    "category": "development",
    "summary": {
      "zh-CN": "核对 React Native 工程的依赖版本，按兼容规则统一清单。",
      "en": "Check React Native dependency versions and align package manifests."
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
        "zh-CN": "核对 React Native 工程的依赖版本，按兼容规则统一清单。上游示例或接入说明见 align-deps。",
        "en": "Check React Native dependency versions and align package manifests. See align-deps in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/rnx-kit/blob/5e0b38833f2cc1c0c30e0198513565b634702435/README.md#L19"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/rnx-kit/commit/5e0b38833f2cc1c0c30e0198513565b634702435",
        "occurred_at": "2026-12-29T06:01:57Z",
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
        "url": "https://github.com/microsoft/rnx-kit/blob/5e0b38833f2cc1c0c30e0198513565b634702435/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/rnx-kit/blob/5e0b38833f2cc1c0c30e0198513565b634702435/README.md#L19"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/rnx-kit"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "check-react-native-dependency-versions-align-package-manifests",
        "developer-tooling"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/rnx-kit",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjIwMDczMzA=",
    "stargazers_count": 1741,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/rnx-kit"
  }
}
```

</details>
