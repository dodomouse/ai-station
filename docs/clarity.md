# clarity

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/clarity](https://github.com/microsoft/clarity)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2832 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

记录网页 DOM 变化，分析用户交互与页面行为。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/clarity/blob/90dcebe670924a1d845917a4aea191129c6f2302/README.md)了解JS/TS接口。
- **输入与输出**　页面元素 → 传感器数据

### 环境要求

示例使用 TypeScript + browser。

### 使用限制

使用前审查数据采集范围与遮罩规则，避免记录敏感输入。

### 开始使用

1. 参照 [`clarity-js`](https://github.com/microsoft/clarity/blob/90dcebe670924a1d845917a4aea191129c6f2302/README.md#L11) 核对所需文件和配置。
2. 在测试页触发一次布局变化，用解码与回放模块检查事件顺序。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/clarity) 在 2026-12-30T14:30:51Z 记录了 2832 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-03T19:10:19Z · commit](https://github.com/microsoft/clarity/commit/90dcebe670924a1d845917a4aea191129c6f2302)。

本次为文档复核，未安装或运行上游项目。

## English

Capture DOM mutations and analyze user interactions on web pages.

### Features

- [Upstream reference](https://github.com/microsoft/clarity/blob/90dcebe670924a1d845917a4aea191129c6f2302/README.md) · JS/TS SDK
- **Inputs and outputs**　DOM elements → observations

### Requirements

The example uses TypeScript + browser.

### Limitations

Check capture scope and masking rules to avoid recording sensitive inputs.

### Getting started

1. Open the upstream instructions at [`clarity-js`](https://github.com/microsoft/clarity/blob/90dcebe670924a1d845917a4aea191129c6f2302/README.md#L11) and check the settings for that revision.
2. Trigger a layout change on a test page and check event order through decoding and replay.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/clarity) recorded 2832 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-03T19:10:19Z](https://github.com/microsoft/clarity/commit/90dcebe670924a1d845917a4aea191129c6f2302).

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
    "id": "clarity",
    "name": "clarity",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/clarity",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjAyMDg3MTU=",
    "category": "data",
    "summary": {
      "zh-CN": "记录网页 DOM 变化，分析用户交互与页面行为。",
      "en": "Capture DOM mutations and analyze user interactions on web pages."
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
        "zh-CN": "记录网页 DOM 变化，分析用户交互与页面行为。上游示例或接入说明见 clarity-js。",
        "en": "Capture DOM mutations and analyze user interactions on web pages. See clarity-js in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/clarity/blob/90dcebe670924a1d845917a4aea191129c6f2302/README.md#L11"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/clarity/commit/90dcebe670924a1d845917a4aea191129c6f2302",
        "occurred_at": "2026-12-03T19:10:19Z",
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
        "url": "https://github.com/microsoft/clarity/blob/90dcebe670924a1d845917a4aea191129c6f2302/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/clarity/blob/90dcebe670924a1d845917a4aea191129c6f2302/README.md#L11"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/clarity"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "capture-dom-mutations-analyze-user-interactions-web-pages",
        "structured-data-processing"
      ],
      "inputs": [
        "browser-dom"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/clarity",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjAyMDg3MTU=",
    "stargazers_count": 2832,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/clarity"
  }
}
```

</details>
