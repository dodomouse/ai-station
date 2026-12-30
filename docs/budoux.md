# budoux

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/budoux](https://github.com/google/budoux)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 文档与效率 / Documents and productivity |
| 状态 / Status | 已收录 / Included |
| Star | 1829 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

用轻量模型识别短语边界，改善东亚文字排版换行。

### 主要功能

- 可从[上游文档](https://github.com/google/budoux/blob/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56/README.md)了解Python接口。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Python + BudouX。

### 使用限制

语言模型需与文本语言匹配，建议断点的显示还受浏览器排版影响。

### 开始使用

1. 参照 [`pip install budoux`](https://github.com/google/budoux/blob/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56/README.md#L63) 核对所需文件和配置。
2. 输入一段东亚文字，在不同列宽下核对建议断行的位置。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/budoux) 在 2026-12-30T14:30:46Z 记录了 1829 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T07:52:01Z · commit](https://github.com/google/budoux/commit/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56)。

本次为文档复核，未安装或运行上游项目。

## English

Predict phrase boundaries and improve line breaks in East Asian text.

### Features

- [Upstream reference](https://github.com/google/budoux/blob/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56/README.md) · Python SDK
- **Inputs and outputs**　text → text

### Requirements

The example uses Python + BudouX.

### Limitations

Match the segmentation model to the language. Browser layout affects visible breaks.

### Getting started

1. Open the upstream instructions at [`pip install budoux`](https://github.com/google/budoux/blob/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56/README.md#L63) and check the settings for that revision.
2. Check suggested phrase breaks at different display widths.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/budoux) recorded 1829 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T07:52:01Z](https://github.com/google/budoux/commit/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56).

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
    "id": "budoux",
    "name": "budoux",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/budoux",
    "repo_node_id": "R_kgDOGZW99w",
    "category": "productivity",
    "summary": {
      "zh-CN": "用轻量模型识别短语边界，改善东亚文字排版换行。",
      "en": "Predict phrase boundaries and improve line breaks in East Asian text."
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
        "zh-CN": "用轻量模型识别短语边界，改善东亚文字排版换行。上游示例或接入说明见 pip install budoux。",
        "en": "Predict phrase boundaries and improve line breaks in East Asian text. See pip install budoux in the upstream reference."
      },
      "source_url": "https://github.com/google/budoux/blob/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56/README.md#L63"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/budoux/commit/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56",
        "occurred_at": "2026-12-30T07:52:01Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/budoux/blob/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/budoux/blob/1d19ac395272c2ed1cca70b7f5ecda2d4eadac56/README.md#L63"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/budoux"
      }
    ],
    "ai_profile": {
      "subdomain": "documents-office-publishing",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "predict-phrase-boundaries-improve-line-breaks-east-asian-text",
        "language-model-inference"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install budoux"
    }
  },
  "snapshot": {
    "full_name": "google/budoux",
    "repo_node_id": "R_kgDOGZW99w",
    "stargazers_count": 1829,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/budoux"
  }
}
```

</details>
