# aws-fpga

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-fpga](https://github.com/aws/aws-fpga)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1704 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

按开发套件示例设计和仿真 FPGA 加速逻辑，准备云端硬件测试。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-fpga/blob/c0671419010779e0ebcc136987ba2c8fd167b063/README.md)了解技术资料。
- **输入与输出**　源代码 → 二进制文件

### 环境要求

示例使用 AWS EC2 F2 + FPGA Development Kit。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`F2 FPGA Interactive Workshop`](https://github.com/aws/aws-fpga/blob/c0671419010779e0ebcc136987ba2c8fd167b063/README.md#L14) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-fpga) 在 2026-12-30T14:29:18Z 记录了 1704 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-16T15:39:07Z · commit](https://github.com/aws/aws-fpga/commit/c0671419010779e0ebcc136987ba2c8fd167b063)。

本次为文档复核，未安装或运行上游项目。

## English

Design and simulate FPGA accelerators and prepare hardware tests on EC2 F2.

### Features

- [Upstream reference](https://github.com/aws/aws-fpga/blob/c0671419010779e0ebcc136987ba2c8fd167b063/README.md) · documentation
- **Inputs and outputs**　code → binaries

### Requirements

The example uses AWS EC2 F2 + FPGA Development Kit.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`F2 FPGA Interactive Workshop`](https://github.com/aws/aws-fpga/blob/c0671419010779e0ebcc136987ba2c8fd167b063/README.md#L14) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-fpga) recorded 1704 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-16T15:39:07Z](https://github.com/aws/aws-fpga/commit/c0671419010779e0ebcc136987ba2c8fd167b063).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "aws-fpga",
    "name": "aws-fpga",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-fpga",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3Mjg4ODczNQ==",
    "category": "development",
    "summary": {
      "zh-CN": "按开发套件示例设计和仿真 FPGA 加速逻辑，准备云端硬件测试。",
      "en": "Design and simulate FPGA accelerators and prepare hardware tests on EC2 F2."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按开发套件示例设计和仿真 FPGA 加速逻辑，准备云端硬件测试。上游示例或接入说明见 F2 FPGA Interactive Workshop。",
        "en": "Design and simulate FPGA accelerators and prepare hardware tests on EC2 F2. See F2 FPGA Interactive Workshop in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-fpga/blob/c0671419010779e0ebcc136987ba2c8fd167b063/README.md#L14"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-fpga/commit/c0671419010779e0ebcc136987ba2c8fd167b063",
        "occurred_at": "2026-12-16T15:39:07Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/aws/aws-fpga/blob/c0671419010779e0ebcc136987ba2c8fd167b063/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-fpga/blob/c0671419010779e0ebcc136987ba2c8fd167b063/README.md#L14"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-fpga"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "design-simulate-fpga-accelerators-prepare-hardware-tests-ec2-f2",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/aws-fpga",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3Mjg4ODczNQ==",
    "stargazers_count": 1704,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-fpga"
  }
}
```

</details>
