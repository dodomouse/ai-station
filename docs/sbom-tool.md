# sbom-tool

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/sbom-tool](https://github.com/microsoft/sbom-tool)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2107 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

扫描构建产物和依赖，生成可机器读取的软件物料清单。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/sbom-tool/blob/b4b88061abbb03dbf751b70bce29d60aa14c56ad/README.md)了解命令行。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 SBOM Tool CLI。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`brew install sbom-tool`](https://github.com/microsoft/sbom-tool/blob/b4b88061abbb03dbf751b70bce29d60aa14c56ad/README.md#L39) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/sbom-tool) 在 2026-12-30T14:30:51Z 记录了 2107 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-04T19:14:23Z · commit](https://github.com/microsoft/sbom-tool/commit/b4b88061abbb03dbf751b70bce29d60aa14c56ad)。

本次为文档复核，未安装或运行上游项目。

## English

Inspect build artifacts and dependencies and produce software bills of materials.

### Features

- [Upstream reference](https://github.com/microsoft/sbom-tool/blob/b4b88061abbb03dbf751b70bce29d60aa14c56ad/README.md) · CLI
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses SBOM Tool CLI.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`brew install sbom-tool`](https://github.com/microsoft/sbom-tool/blob/b4b88061abbb03dbf751b70bce29d60aa14c56ad/README.md#L39) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/sbom-tool) recorded 2107 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-04T19:14:23Z](https://github.com/microsoft/sbom-tool/commit/b4b88061abbb03dbf751b70bce29d60aa14c56ad).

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
    "id": "sbom-tool",
    "name": "sbom-tool",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/sbom-tool",
    "repo_node_id": "R_kgDOHbt0iA",
    "category": "development",
    "summary": {
      "zh-CN": "扫描构建产物和依赖，生成可机器读取的软件物料清单。",
      "en": "Inspect build artifacts and dependencies and produce software bills of materials."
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
        "zh-CN": "扫描构建产物和依赖，生成可机器读取的软件物料清单。上游示例或接入说明见 brew install sbom-tool。",
        "en": "Inspect build artifacts and dependencies and produce software bills of materials. See brew install sbom-tool in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/sbom-tool/blob/b4b88061abbb03dbf751b70bce29d60aa14c56ad/README.md#L39"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/sbom-tool/commit/b4b88061abbb03dbf751b70bce29d60aa14c56ad",
        "occurred_at": "2026-12-04T19:14:23Z",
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
        "url": "https://github.com/microsoft/sbom-tool/blob/b4b88061abbb03dbf751b70bce29d60aa14c56ad/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/sbom-tool/blob/b4b88061abbb03dbf751b70bce29d60aa14c56ad/README.md#L39"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/sbom-tool"
      }
    ],
    "ai_profile": {
      "subdomain": "terminal-shell-cli",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "inspect-build-artifacts-dependencies-produce-software-bills-materials",
        "developer-tooling"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "brew install sbom-tool"
    }
  },
  "snapshot": {
    "full_name": "microsoft/sbom-tool",
    "repo_node_id": "R_kgDOHbt0iA",
    "stargazers_count": 2107,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/sbom-tool"
  }
}
```

</details>
