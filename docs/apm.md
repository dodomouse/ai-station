# apm

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/apm](https://github.com/microsoft/apm)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4683 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

解析智能体项目清单，安装技能依赖并生成锁文件。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/apm/blob/c4c9fcdd194174e9fa0079ce7183516e1d837d62/README.md)了解命令行。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Python + apm-cli。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`apm install`](https://github.com/microsoft/apm/blob/c4c9fcdd194174e9fa0079ce7183516e1d837d62/README.md#L20) 核对所需文件和配置。
2. 在测试目录安装清单中的依赖，比较生成的锁文件与声明的来源。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/apm) 在 2026-12-30T14:29:26Z 记录了 4683 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-26T19:11:43Z · commit](https://github.com/microsoft/apm/commit/c4c9fcdd194174e9fa0079ce7183516e1d837d62)。

本次为文档复核，未安装或运行上游项目。

## English

Resolve agent package manifests and lock skill dependencies.

### Features

- [Upstream reference](https://github.com/microsoft/apm/blob/c4c9fcdd194174e9fa0079ce7183516e1d837d62/README.md) · CLI
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Python + apm-cli.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`apm install`](https://github.com/microsoft/apm/blob/c4c9fcdd194174e9fa0079ce7183516e1d837d62/README.md#L20) and check the settings for that revision.
2. Install manifest dependencies in a test directory and compare locked versions with declared sources.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/apm) recorded 4683 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-26T19:11:43Z](https://github.com/microsoft/apm/commit/c4c9fcdd194174e9fa0079ce7183516e1d837d62).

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
    "id": "apm",
    "name": "apm",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/apm",
    "repo_node_id": "R_kgDOPyZEpQ",
    "category": "ai",
    "summary": {
      "zh-CN": "解析智能体项目清单，安装技能依赖并生成锁文件。",
      "en": "Resolve agent package manifests and lock skill dependencies."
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
        "zh-CN": "解析智能体项目清单，安装技能依赖并生成锁文件。上游示例或接入说明见 apm install。",
        "en": "Resolve agent package manifests and lock skill dependencies. See apm install in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/apm/blob/c4c9fcdd194174e9fa0079ce7183516e1d837d62/README.md#L20"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/apm/commit/c4c9fcdd194174e9fa0079ce7183516e1d837d62",
        "occurred_at": "2026-12-26T19:11:43Z",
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
        "url": "https://github.com/microsoft/apm/blob/c4c9fcdd194174e9fa0079ce7183516e1d837d62/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/apm/blob/c4c9fcdd194174e9fa0079ce7183516e1d837d62/README.md#L20"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/apm"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "resolve-agent-package-manifests-lock-skill-dependencies",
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
      "callable_entrypoint": "apm install"
    }
  },
  "snapshot": {
    "full_name": "microsoft/apm",
    "repo_node_id": "R_kgDOPyZEpQ",
    "stargazers_count": 4683,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/apm"
  }
}
```

</details>
