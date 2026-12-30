# PyRIT

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/PyRIT](https://github.com/microsoft/PyRIT)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5489 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在图形界面复核已授权的生成式 AI 安全评测，比较模型输出与评分。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/PyRIT/blob/545ee9c42675b10abb9f4be060dd363001527e4c/README.md)了解Web界面、Python接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Python + CoPyRIT。

### 使用限制

评测支持的功能因模型而异，文档版本应与本地安装版本一致。

### 开始使用

1. 参照 [`CoPyRIT GUI`](https://github.com/microsoft/PyRIT/blob/545ee9c42675b10abb9f4be060dd363001527e4c/README.md#L34) 核对所需文件和配置。
2. 在图形界面打开一次已有评测，人工复核评分与文本回答是否一致。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/PyRIT) 在 2026-12-30T14:29:26Z 记录了 5489 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T11:01:14Z · commit](https://github.com/microsoft/PyRIT/commit/545ee9c42675b10abb9f4be060dd363001527e4c)。

本次为文档复核，未安装或运行上游项目。

## English

Review authorized generative AI safety evaluations in a browser and compare model results.

### Features

- [Upstream reference](https://github.com/microsoft/PyRIT/blob/545ee9c42675b10abb9f4be060dd363001527e4c/README.md) · web UI, Python SDK
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Python + CoPyRIT.

### Limitations

Features vary by model. Match documentation to the installed release.

### Getting started

1. Open the upstream instructions at [`CoPyRIT GUI`](https://github.com/microsoft/PyRIT/blob/545ee9c42675b10abb9f4be060dd363001527e4c/README.md#L34) and check the settings for that revision.
2. Open an existing assessment in the GUI and compare scores with the actual responses.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/PyRIT) recorded 5489 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T11:01:14Z](https://github.com/microsoft/PyRIT/commit/545ee9c42675b10abb9f4be060dd363001527e4c).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:47:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pyrit",
    "name": "PyRIT",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/PyRIT",
    "repo_node_id": "R_kgDOK45rdQ",
    "category": "ai",
    "summary": {
      "zh-CN": "在图形界面复核已授权的生成式 AI 安全评测，比较模型输出与评分。",
      "en": "Review authorized generative AI safety evaluations in a browser and compare model results."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:47:50Z",
        "en": "2026-12-30T14:47:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在图形界面复核已授权的生成式 AI 安全评测，比较模型输出与评分。上游示例或接入说明见 CoPyRIT GUI。",
        "en": "Review authorized generative AI safety evaluations in a browser and compare model results. See CoPyRIT GUI in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/PyRIT/blob/545ee9c42675b10abb9f4be060dd363001527e4c/README.md#L34"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/PyRIT/commit/545ee9c42675b10abb9f4be060dd363001527e4c",
        "occurred_at": "2026-12-30T11:01:14Z",
        "reviewed_at": "2026-12-30T14:47:50Z",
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
        "url": "https://github.com/microsoft/PyRIT/blob/545ee9c42675b10abb9f4be060dd363001527e4c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/PyRIT/blob/545ee9c42675b10abb9f4be060dd363001527e4c/README.md#L34"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/PyRIT"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "web-ui",
        "python-sdk"
      ],
      "capabilities": [
        "review-authorized-generative-ai-safety-evaluations-browser-compare-model-re",
        "model-evaluation"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/PyRIT",
    "repo_node_id": "R_kgDOK45rdQ",
    "stargazers_count": 5489,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/PyRIT"
  }
}
```

</details>
