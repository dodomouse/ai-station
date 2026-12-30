# PhiCookBook

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/PhiCookBook](https://github.com/microsoft/PhiCookBook)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 3917 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

通过 Phi 小模型教程配置本地推理，对照示例生成对话回复。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/PhiCookBook/blob/77dea67509297c56b150abf1ccc5329b69d6b018/README.md)了解技术资料。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Ollama + Phi。

### 使用限制

各课的示例环境相互独立，先检查所选练习的依赖和服务凭据。

### 开始使用

1. 参照 [`04.Ollama.md`](https://github.com/microsoft/PhiCookBook/blob/77dea67509297c56b150abf1ccc5329b69d6b018/README.md#L74) 核对所需文件和配置。
2. 选一课，完成练习并对照参考实现。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/PhiCookBook) 在 2026-12-30T14:30:51Z 记录了 3917 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-09T22:34:41Z · commit](https://github.com/microsoft/PhiCookBook/commit/77dea67509297c56b150abf1ccc5329b69d6b018)。

本次为文档复核，未安装或运行上游项目。

## English

Set up local inference for Phi language models and generate chat responses.

### Features

- [Upstream reference](https://github.com/microsoft/PhiCookBook/blob/77dea67509297c56b150abf1ccc5329b69d6b018/README.md) · documentation
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Ollama + Phi.

### Limitations

Check dependencies and service credentials for the chosen exercise. Lessons can use different environments.

### Getting started

1. Open the upstream instructions at [`04.Ollama.md`](https://github.com/microsoft/PhiCookBook/blob/77dea67509297c56b150abf1ccc5329b69d6b018/README.md#L74) and check the settings for that revision.
2. Complete one exercise and compare your solution with its reference.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/PhiCookBook) recorded 3917 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-09T22:34:41Z](https://github.com/microsoft/PhiCookBook/commit/77dea67509297c56b150abf1ccc5329b69d6b018).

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
    "id": "phicookbook",
    "name": "PhiCookBook",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/PhiCookBook",
    "repo_node_id": "R_kgDOL4hb2w",
    "category": "knowledge",
    "summary": {
      "zh-CN": "通过 Phi 小模型教程配置本地推理，对照示例生成对话回复。",
      "en": "Set up local inference for Phi language models and generate chat responses."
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
        "zh-CN": "通过 Phi 小模型教程配置本地推理，对照示例生成对话回复。上游示例或接入说明见 04.Ollama.md。",
        "en": "Set up local inference for Phi language models and generate chat responses. See 04.Ollama.md in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/PhiCookBook/blob/77dea67509297c56b150abf1ccc5329b69d6b018/README.md#L74"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/PhiCookBook/commit/77dea67509297c56b150abf1ccc5329b69d6b018",
        "occurred_at": "2026-12-09T22:34:41Z",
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
        "url": "https://github.com/microsoft/PhiCookBook/blob/77dea67509297c56b150abf1ccc5329b69d6b018/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/PhiCookBook/blob/77dea67509297c56b150abf1ccc5329b69d6b018/README.md#L74"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/PhiCookBook"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "set-up-local-inference-phi-language-models-generate-chat-responses",
        "guided-programming-exercises"
      ],
      "inputs": [
        "natural-language-prompt"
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
    "full_name": "microsoft/PhiCookBook",
    "repo_node_id": "R_kgDOL4hb2w",
    "stargazers_count": 3917,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/PhiCookBook"
  }
}
```

</details>
