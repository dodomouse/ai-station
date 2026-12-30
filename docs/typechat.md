# TypeChat

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/TypeChat](https://github.com/microsoft/TypeChat)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 8777 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

将自然语言指令转换为 JSON，按 TypeScript 类型校验模型响应。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/TypeChat/blob/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da/README.md)了解JS/TS接口。
- **输入与输出**　自然语言指令 → JSON/YAML

### 环境要求

示例使用 Node.js ≥ 24.22.1。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`npm install typechat`](https://github.com/microsoft/TypeChat/blob/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da/README.md#L32) 核对所需文件和配置。
2. 声明包含枚举字段的类型，分别输入有效值和无效值，检查结构化答复。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/TypeChat) 在 2026-12-30T14:29:26Z 记录了 8777 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T20:23:29Z · commit](https://github.com/microsoft/TypeChat/commit/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da)。

本次为文档复核，未安装或运行上游项目。

## English

Translate natural language into JSON and validate model responses against TypeScript types.

### Features

- [Upstream reference](https://github.com/microsoft/TypeChat/blob/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da/README.md) · JS/TS SDK
- **Inputs and outputs**　prompts → JSON/YAML

### Requirements

The example uses Node.js ≥ 24.22.1.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`npm install typechat`](https://github.com/microsoft/TypeChat/blob/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da/README.md#L32) and check the settings for that revision.
2. Declare a type containing an enum and compare responses to valid and invalid values.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/TypeChat) recorded 8777 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T20:23:29Z](https://github.com/microsoft/TypeChat/commit/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da).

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
    "id": "typechat",
    "name": "TypeChat",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/TypeChat",
    "repo_node_id": "R_kgDOJxj6wg",
    "category": "ai",
    "summary": {
      "zh-CN": "将自然语言指令转换为 JSON，按 TypeScript 类型校验模型响应。",
      "en": "Translate natural language into JSON and validate model responses against TypeScript types."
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
        "zh-CN": "将自然语言指令转换为 JSON，按 TypeScript 类型校验模型响应。上游示例或接入说明见 npm install typechat。",
        "en": "Translate natural language into JSON and validate model responses against TypeScript types. See npm install typechat in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/TypeChat/blob/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da/README.md#L32"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/TypeChat/commit/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da",
        "occurred_at": "2026-12-29T20:23:29Z",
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
        "url": "https://github.com/microsoft/TypeChat/blob/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/TypeChat/blob/ded37f1b20b84ff7f88b0abdf3f0023dd22bf9da/README.md#L32"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/TypeChat"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "translate-natural-language-json-validate-model-responses-against-typescript",
        "language-model-inference"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install typechat"
    }
  },
  "snapshot": {
    "full_name": "microsoft/TypeChat",
    "repo_node_id": "R_kgDOJxj6wg",
    "stargazers_count": 8777,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/TypeChat"
  }
}
```

</details>
