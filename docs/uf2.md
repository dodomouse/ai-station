# uf2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/uf2](https://github.com/microsoft/uf2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1047 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

识别 UF2 固件块结构，在工具链与引导程序之间交换固件。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/uf2/blob/70fdee51cf15a487526e88ada2d52346596f80af/README.md)了解技术资料。
- **输入与输出**　二进制文件 → 二进制文件

### 环境要求

示例使用 UF2 + microcontroller。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`0x0A324655`](https://github.com/microsoft/uf2/blob/70fdee51cf15a487526e88ada2d52346596f80af/README.md#L38) 核对所需文件和配置。
2. 读取样例固件块的头部，检查标识常量、块号与载荷长度。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/uf2) 在 2026-12-30T14:30:54Z 记录了 1047 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-10T13:58:53Z · commit](https://github.com/microsoft/uf2/commit/70fdee51cf15a487526e88ada2d52346596f80af)。

本次为文档复核，未安装或运行上游项目。

## English

Interpret UF2 blocks and exchange firmware between toolchains and bootloaders.

### Features

- [Upstream reference](https://github.com/microsoft/uf2/blob/70fdee51cf15a487526e88ada2d52346596f80af/README.md) · documentation
- **Inputs and outputs**　binaries → binaries

### Requirements

The example uses UF2 + microcontroller.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`0x0A324655`](https://github.com/microsoft/uf2/blob/70fdee51cf15a487526e88ada2d52346596f80af/README.md#L38) and check the settings for that revision.
2. Inspect a sample block header and verify magic values, block index and payload length.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/uf2) recorded 1047 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-10T13:58:53Z](https://github.com/microsoft/uf2/commit/70fdee51cf15a487526e88ada2d52346596f80af).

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
    "id": "uf2",
    "name": "uf2",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/uf2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3NTQzNTYzMQ==",
    "category": "development",
    "summary": {
      "zh-CN": "识别 UF2 固件块结构，在工具链与引导程序之间交换固件。",
      "en": "Interpret UF2 blocks and exchange firmware between toolchains and bootloaders."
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
        "zh-CN": "识别 UF2 固件块结构，在工具链与引导程序之间交换固件。上游示例或接入说明见 0x0A324655。",
        "en": "Interpret UF2 blocks and exchange firmware between toolchains and bootloaders. See 0x0A324655 in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/uf2/blob/70fdee51cf15a487526e88ada2d52346596f80af/README.md#L38"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/uf2/commit/70fdee51cf15a487526e88ada2d52346596f80af",
        "occurred_at": "2026-11-10T13:58:53Z",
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
        "url": "https://github.com/microsoft/uf2/blob/70fdee51cf15a487526e88ada2d52346596f80af/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/uf2/blob/70fdee51cf15a487526e88ada2d52346596f80af/README.md#L38"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/uf2"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "interpret-uf2-blocks-exchange-firmware-between-toolchains-bootloaders",
        "software-integration"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "embedded-mcu"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/uf2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3NTQzNTYzMQ==",
    "stargazers_count": 1047,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/uf2"
  }
}
```

</details>
