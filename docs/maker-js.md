# maker.js

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/maker.js](https://github.com/microsoft/maker.js)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2091 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

用 JavaScript 描述参数化几何形状，生成切割或绘图用矢量图。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/maker.js/blob/88eede39a1dfeb61be4c697fad14bf838eff4e97/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → SVG / CAD图纸

### 环境要求

示例使用 Node.js + Maker.js。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`npm install makerjs --save`](https://github.com/microsoft/maker.js/blob/88eede39a1dfeb61be4c697fad14bf838eff4e97/README.md#L141) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/maker.js) 在 2026-12-30T14:30:51Z 记录了 2091 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-11T05:37:05Z · commit](https://github.com/microsoft/maker.js/commit/88eede39a1dfeb61be4c697fad14bf838eff4e97)。

本次为文档复核，未安装或运行上游项目。

## English

Model parametric shapes in JavaScript and generate vector drawings for cutting.

### Features

- [Upstream reference](https://github.com/microsoft/maker.js/blob/88eede39a1dfeb61be4c697fad14bf838eff4e97/README.md) · JS/TS SDK
- **Inputs and outputs**　code → SVG / CAD

### Requirements

The example uses Node.js + Maker.js.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`npm install makerjs --save`](https://github.com/microsoft/maker.js/blob/88eede39a1dfeb61be4c697fad14bf838eff4e97/README.md#L141) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/maker.js) recorded 2091 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-11T05:37:05Z](https://github.com/microsoft/maker.js/commit/88eede39a1dfeb61be4c697fad14bf838eff4e97).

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
    "id": "maker-js",
    "name": "maker.js",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/maker.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTI5ODI1MA==",
    "category": "media",
    "summary": {
      "zh-CN": "用 JavaScript 描述参数化几何形状，生成切割或绘图用矢量图。",
      "en": "Model parametric shapes in JavaScript and generate vector drawings for cutting."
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
        "zh-CN": "用 JavaScript 描述参数化几何形状，生成切割或绘图用矢量图。上游示例或接入说明见 npm install makerjs --save。",
        "en": "Model parametric shapes in JavaScript and generate vector drawings for cutting. See npm install makerjs --save in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/maker.js/blob/88eede39a1dfeb61be4c697fad14bf838eff4e97/README.md#L141"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/maker.js/commit/88eede39a1dfeb61be4c697fad14bf838eff4e97",
        "occurred_at": "2026-12-11T05:37:05Z",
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
        "url": "https://github.com/microsoft/maker.js/blob/88eede39a1dfeb61be4c697fad14bf838eff4e97/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/maker.js/blob/88eede39a1dfeb61be4c697fad14bf838eff4e97/README.md#L141"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/maker.js"
      }
    ],
    "ai_profile": {
      "subdomain": "diagrams-visualization",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "model-parametric-shapes-javascript-generate-vector-drawings-cutting",
        "graphics-processing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "svg-diagram",
        "cad-step-pcb"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install makerjs --save"
    }
  },
  "snapshot": {
    "full_name": "microsoft/maker.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTI5ODI1MA==",
    "stargazers_count": 2091,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/maker.js"
  }
}
```

</details>
