# poml

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/poml](https://github.com/microsoft/poml)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4967 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

用标记语言组织提示模板，渲染上下文与示例供模型使用。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/poml/blob/9ccd5290ff4404570a508bad019f247f96efb576/README.md)了解Python接口、JS/TS接口。
- **输入与输出**　Markdown → 文本

### 环境要求

示例使用 Python + POML。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`pip install poml`](https://github.com/microsoft/poml/blob/9ccd5290ff4404570a508bad019f247f96efb576/README.md#L72) 核对所需文件和配置。
2. 用一个短输入核对输出格式，再换成实际任务。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/poml) 在 2026-12-30T14:29:26Z 记录了 4967 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-07T09:29:55Z · commit](https://github.com/microsoft/poml/commit/9ccd5290ff4404570a508bad019f247f96efb576)。

本次为文档复核，未安装或运行上游项目。

## English

Structure prompts in markup and render context and examples for a model.

### Features

- [Upstream reference](https://github.com/microsoft/poml/blob/9ccd5290ff4404570a508bad019f247f96efb576/README.md) · Python SDK, JS/TS SDK
- **Inputs and outputs**　Markdown → text

### Requirements

The example uses Python + POML.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`pip install poml`](https://github.com/microsoft/poml/blob/9ccd5290ff4404570a508bad019f247f96efb576/README.md#L72) and check the settings for that revision.
2. Check the response format on a short input before using real data.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/poml) recorded 4967 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-07T09:29:55Z](https://github.com/microsoft/poml/commit/9ccd5290ff4404570a508bad019f247f96efb576).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "poml",
    "name": "poml",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/poml",
    "repo_node_id": "R_kgDONWbChw",
    "category": "ai",
    "summary": {
      "zh-CN": "用标记语言组织提示模板，渲染上下文与示例供模型使用。",
      "en": "Structure prompts in markup and render context and examples for a model."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用标记语言组织提示模板，渲染上下文与示例供模型使用。上游示例或接入说明见 pip install poml。",
        "en": "Structure prompts in markup and render context and examples for a model. See pip install poml in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/poml/blob/9ccd5290ff4404570a508bad019f247f96efb576/README.md#L72"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/poml/commit/9ccd5290ff4404570a508bad019f247f96efb576",
        "occurred_at": "2026-12-07T09:29:55Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/poml/blob/9ccd5290ff4404570a508bad019f247f96efb576/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/poml/blob/9ccd5290ff4404570a508bad019f247f96efb576/README.md#L72"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/poml"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "python-sdk",
        "js-ts-sdk"
      ],
      "capabilities": [
        "structure-prompts-markup-render-context-examples-model",
        "language-model-inference"
      ],
      "inputs": [
        "markdown"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install poml"
    }
  },
  "snapshot": {
    "full_name": "microsoft/poml",
    "repo_node_id": "R_kgDONWbChw",
    "stargazers_count": 4967,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/poml"
  }
}
```

</details>
