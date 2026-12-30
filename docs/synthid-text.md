# synthid-text

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/synthid-text](https://github.com/google-deepmind/synthid-text)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1289 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在生成文本中加入 SynthID 水印，并评测检测结果。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/synthid-text/blob/e674f6dbfebb5a08a117c4be83207ed598a80528/README.md)了解Python接口。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Python + Colab。

### 使用限制

该参考实现面向研究，未针对生产部署设计。

### 开始使用

1. 参照 [`Python Notebook example`](https://github.com/google-deepmind/synthid-text/blob/e674f6dbfebb5a08a117c4be83207ed598a80528/README.md#L7) 核对所需文件和配置。
2. 用一个已知结果的样例校验评测流程，保留逐项结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/synthid-text) 在 2026-12-30T14:30:46Z 记录了 1289 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-12T02:36:31Z · commit](https://github.com/google-deepmind/synthid-text/commit/e674f6dbfebb5a08a117c4be83207ed598a80528)。

本次为文档复核，未安装或运行上游项目。

## English

Apply SynthID text watermarks and evaluate detection results.

### Features

- [Upstream reference](https://github.com/google-deepmind/synthid-text/blob/e674f6dbfebb5a08a117c4be83207ed598a80528/README.md) · Python SDK
- **Inputs and outputs**　text → text

### Requirements

The example uses Python + Colab.

### Limitations

The reference implementation targets research and is not intended for production.

### Getting started

1. Open the upstream instructions at [`Python Notebook example`](https://github.com/google-deepmind/synthid-text/blob/e674f6dbfebb5a08a117c4be83207ed598a80528/README.md#L7) and check the settings for that revision.
2. Check the evaluation against a known case and retain per-case results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/synthid-text) recorded 1289 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-12T02:36:31Z](https://github.com/google-deepmind/synthid-text/commit/e674f6dbfebb5a08a117c4be83207ed598a80528).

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
    "id": "synthid-text",
    "name": "synthid-text",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/synthid-text",
    "repo_node_id": "R_kgDONEpbBA",
    "category": "ai",
    "summary": {
      "zh-CN": "在生成文本中加入 SynthID 水印，并评测检测结果。",
      "en": "Apply SynthID text watermarks and evaluate detection results."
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
        "zh-CN": "在生成文本中加入 SynthID 水印，并评测检测结果。上游示例或接入说明见 Python Notebook example。",
        "en": "Apply SynthID text watermarks and evaluate detection results. See Python Notebook example in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/synthid-text/blob/e674f6dbfebb5a08a117c4be83207ed598a80528/README.md#L7"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/synthid-text/commit/e674f6dbfebb5a08a117c4be83207ed598a80528",
        "occurred_at": "2026-12-12T02:36:31Z",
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
        "url": "https://github.com/google-deepmind/synthid-text/blob/e674f6dbfebb5a08a117c4be83207ed598a80528/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/synthid-text/blob/e674f6dbfebb5a08a117c4be83207ed598a80528/README.md#L7"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/synthid-text"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "apply-synthid-text-watermarks-evaluate-detection-results",
        "model-evaluation"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/synthid-text",
    "repo_node_id": "R_kgDONEpbBA",
    "stargazers_count": 1289,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/synthid-text"
  }
}
```

</details>
