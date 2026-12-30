# WindowsDeveloperConfig

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/WindowsDeveloperConfig](https://github.com/microsoft/WindowsDeveloperConfig)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 3664 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

识别本机计算设备并配置对应的 PyTorch 环境，按需添加本地模型运行时。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/WindowsDeveloperConfig/blob/f7d39831d7bfc196100c9b99df7133a424b397e2/README.md)了解命令行。
- **输入与输出**　JSON/YAML → 文本

### 环境要求

示例使用 Windows + PowerShell。

### 使用限制

配置会改变本机环境，应先阅读脚本并确认 GPU 和驱动支持情况。

### 开始使用

1. 参照 [`AI tooling workloads`](https://github.com/microsoft/WindowsDeveloperConfig/blob/f7d39831d7bfc196100c9b99df7133a424b397e2/README.md#L142) 核对所需文件和配置。
2. 查看硬件检测结果，核对匹配的 PyTorch 后端与自检结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/WindowsDeveloperConfig) 在 2026-12-30T14:30:51Z 记录了 3664 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-12T15:36:54Z · commit](https://github.com/microsoft/WindowsDeveloperConfig/commit/f7d39831d7bfc196100c9b99df7133a424b397e2)。

本次为文档复核，未安装或运行上游项目。

## English

Detect local hardware and configure matching PyTorch builds and optional model runtimes.

### Features

- [Upstream reference](https://github.com/microsoft/WindowsDeveloperConfig/blob/f7d39831d7bfc196100c9b99df7133a424b397e2/README.md) · CLI
- **Inputs and outputs**　JSON/YAML → text

### Requirements

The example uses Windows + PowerShell.

### Limitations

Setup changes installed software. Review scripts and check GPU and driver support first.

### Getting started

1. Open the upstream instructions at [`AI tooling workloads`](https://github.com/microsoft/WindowsDeveloperConfig/blob/f7d39831d7bfc196100c9b99df7133a424b397e2/README.md#L142) and check the settings for that revision.
2. Check the detected device and compare the selected PyTorch backend with its self-test.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/WindowsDeveloperConfig) recorded 3664 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-12T15:36:54Z](https://github.com/microsoft/WindowsDeveloperConfig/commit/f7d39831d7bfc196100c9b99df7133a424b397e2).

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
    "id": "windowsdeveloperconfig",
    "name": "WindowsDeveloperConfig",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/WindowsDeveloperConfig",
    "repo_node_id": "R_kgDOSkFy5g",
    "category": "operations",
    "summary": {
      "zh-CN": "识别本机计算设备并配置对应的 PyTorch 环境，按需添加本地模型运行时。",
      "en": "Detect local hardware and configure matching PyTorch builds and optional model runtimes."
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
        "zh-CN": "识别本机计算设备并配置对应的 PyTorch 环境，按需添加本地模型运行时。上游示例或接入说明见 AI tooling workloads。",
        "en": "Detect local hardware and configure matching PyTorch builds and optional model runtimes. See AI tooling workloads in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/WindowsDeveloperConfig/blob/f7d39831d7bfc196100c9b99df7133a424b397e2/README.md#L142"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/WindowsDeveloperConfig/commit/f7d39831d7bfc196100c9b99df7133a424b397e2",
        "occurred_at": "2026-12-12T15:36:54Z",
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
        "url": "https://github.com/microsoft/WindowsDeveloperConfig/blob/f7d39831d7bfc196100c9b99df7133a424b397e2/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/WindowsDeveloperConfig/blob/f7d39831d7bfc196100c9b99df7133a424b397e2/README.md#L142"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/WindowsDeveloperConfig"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "detect-local-hardware-configure-matching-pytorch-builds-optional-model-runt",
        "environment-automation"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "text"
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
    "full_name": "microsoft/WindowsDeveloperConfig",
    "repo_node_id": "R_kgDOSkFy5g",
    "stargazers_count": 3664,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/WindowsDeveloperConfig"
  }
}
```

</details>
