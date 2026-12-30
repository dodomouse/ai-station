# PowerToys

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/PowerToys](https://github.com/microsoft/PowerToys)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 文档与效率 / Documents and productivity |
| 状态 / Status | 已收录 / Included |
| Star | 143273 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

从屏幕区域识别文字，给文档整理和智能体输入准备可编辑文本。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/PowerToys/blob/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b/README.md)了解桌面应用。
- **输入与输出**　桌面画面 → 文本

### 环境要求

示例使用 Windows + PowerToys。

### 使用限制

识别精度受字体、分辨率和语言影响。使用前核对编号与标点。

### 开始使用

1. 参照 [`Text Extractor`](https://github.com/microsoft/PowerToys/blob/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b/README.md#L38) 核对所需文件和配置。
2. 打开文字提取器，在一张样图上框选文本，粘贴到编辑器中核对。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/PowerToys) 在 2026-12-30T14:29:26Z 记录了 143273 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T06:26:48Z · commit](https://github.com/microsoft/PowerToys/commit/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b)。

本次为文档复核，未安装或运行上游项目。

## English

Extract text from screen regions and supply editable input to document and agent workflows.

### Features

- [Upstream reference](https://github.com/microsoft/PowerToys/blob/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b/README.md) · desktop app
- **Inputs and outputs**　screenshots → text

### Requirements

The example uses Windows + PowerToys.

### Limitations

Fonts, resolution and language affect recognition. Check identifiers and punctuation.

### Getting started

1. Open the upstream instructions at [`Text Extractor`](https://github.com/microsoft/PowerToys/blob/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b/README.md#L38) and check the settings for that revision.
2. Select text on a sample image with Text Extractor and paste it into an editor for comparison.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/PowerToys) recorded 143273 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T06:26:48Z](https://github.com/microsoft/PowerToys/commit/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b).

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
    "id": "powertoys",
    "name": "PowerToys",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/PowerToys",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODQ0NTYyNTE=",
    "category": "productivity",
    "summary": {
      "zh-CN": "从屏幕区域识别文字，给文档整理和智能体输入准备可编辑文本。",
      "en": "Extract text from screen regions and supply editable input to document and agent workflows."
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
        "zh-CN": "从屏幕区域识别文字，给文档整理和智能体输入准备可编辑文本。上游示例或接入说明见 Text Extractor。",
        "en": "Extract text from screen regions and supply editable input to document and agent workflows. See Text Extractor in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/PowerToys/blob/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b/README.md#L38"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/PowerToys/commit/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b",
        "occurred_at": "2026-12-30T06:26:48Z",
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
        "url": "https://github.com/microsoft/PowerToys/blob/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/PowerToys/blob/997649d1a9a3b01f0bad83d4f06e0de38f2cd53b/README.md#L38"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/PowerToys"
      }
    ],
    "ai_profile": {
      "subdomain": "personal-productivity-utilities",
      "interfaces": [
        "desktop-app"
      ],
      "capabilities": [
        "extract-text-screen-regions-supply-editable-input-document-agent-workflows",
        "developer-tooling"
      ],
      "inputs": [
        "desktop-screen"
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
    "full_name": "microsoft/PowerToys",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODQ0NTYyNTE=",
    "stargazers_count": 143273,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/PowerToys"
  }
}
```

</details>
