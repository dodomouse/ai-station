# skywater-pdk

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/skywater-pdk](https://github.com/google/skywater-pdk)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3867 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

为开源芯片设计流程准备 SKY130 工艺数据，生成时序库。

### 主要功能

- 可从[上游文档](https://github.com/google/skywater-pdk/blob/7198cf647113f56041e02abf3eb623692820c5e1/README.rst)了解命令行。
- **输入与输出**　CAD图纸 → 文本

### 环境要求

示例使用 Make + SKY130 PDK。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`make timing`](https://github.com/google/skywater-pdk/blob/7198cf647113f56041e02abf3eb623692820c5e1/README.rst#L131) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/skywater-pdk) 在 2026-12-30T14:29:23Z 记录了 3867 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-22T15:38:37Z · issue](https://github.com/google/skywater-pdk/issues/453)。

本次为文档复核，未安装或运行上游项目。

## English

Prepare SKY130 process data and generate timing libraries for chip design.

### Features

- [Upstream reference](https://github.com/google/skywater-pdk/blob/7198cf647113f56041e02abf3eb623692820c5e1/README.rst) · CLI
- **Inputs and outputs**　CAD → text

### Requirements

The example uses Make + SKY130 PDK.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`make timing`](https://github.com/google/skywater-pdk/blob/7198cf647113f56041e02abf3eb623692820c5e1/README.rst#L131) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/skywater-pdk) recorded 3867 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-11-22T15:38:37Z](https://github.com/google/skywater-pdk/issues/453).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "skywater-pdk",
    "name": "skywater-pdk",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/skywater-pdk",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjE4OTg0OTQ=",
    "category": "development",
    "summary": {
      "zh-CN": "为开源芯片设计流程准备 SKY130 工艺数据，生成时序库。",
      "en": "Prepare SKY130 process data and generate timing libraries for chip design."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为开源芯片设计流程准备 SKY130 工艺数据，生成时序库。上游示例或接入说明见 make timing。",
        "en": "Prepare SKY130 process data and generate timing libraries for chip design. See make timing in the upstream reference."
      },
      "source_url": "https://github.com/google/skywater-pdk/blob/7198cf647113f56041e02abf3eb623692820c5e1/README.rst#L131"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/google/skywater-pdk/issues/453",
        "occurred_at": "2026-11-22T15:38:37Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google/skywater-pdk/blob/7198cf647113f56041e02abf3eb623692820c5e1/README.rst"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/skywater-pdk/blob/7198cf647113f56041e02abf3eb623692820c5e1/README.rst#L131"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/skywater-pdk"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "prepare-sky130-process-data-generate-timing-libraries-chip-design",
        "software-integration"
      ],
      "inputs": [
        "cad-step-pcb"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "make timing"
    }
  },
  "snapshot": {
    "full_name": "google/skywater-pdk",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjE4OTg0OTQ=",
    "stargazers_count": 3867,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/skywater-pdk"
  }
}
```

</details>
