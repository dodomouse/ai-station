# prompty

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/prompty](https://github.com/microsoft/prompty)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1293 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

在提示文件中管理模型配置和模板，渲染并测试模型请求。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/prompty/blob/a9d6c49acd6e40f73883ca732fb2c92757a3a805/README.md)了解Python接口。
- **输入与输出**　Markdown → 文本

### 环境要求

示例使用 Python + Jinja2 + OpenAI。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`uv pip install "prompty[jinja2,openai]"`](https://github.com/microsoft/prompty/blob/a9d6c49acd6e40f73883ca732fb2c92757a3a805/README.md#L48) 核对所需文件和配置。
2. 用一个短输入核对输出格式，再换成实际任务。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/prompty) 在 2026-12-30T14:30:54Z 记录了 1293 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T02:13:17Z · commit](https://github.com/microsoft/prompty/commit/a9d6c49acd6e40f73883ca732fb2c92757a3a805)。

本次为文档复核，未安装或运行上游项目。

## English

Manage templates and model settings in prompt files and test rendered requests.

### Features

- [Upstream reference](https://github.com/microsoft/prompty/blob/a9d6c49acd6e40f73883ca732fb2c92757a3a805/README.md) · Python SDK
- **Inputs and outputs**　Markdown → text

### Requirements

The example uses Python + Jinja2 + OpenAI.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`uv pip install "prompty[jinja2,openai]"`](https://github.com/microsoft/prompty/blob/a9d6c49acd6e40f73883ca732fb2c92757a3a805/README.md#L48) and check the settings for that revision.
2. Check the response format on a short input before using real data.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/prompty) recorded 1293 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T02:13:17Z](https://github.com/microsoft/prompty/commit/a9d6c49acd6e40f73883ca732fb2c92757a3a805).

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
    "id": "prompty",
    "name": "prompty",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/prompty",
    "repo_node_id": "R_kgDOLxtGAw",
    "category": "ai",
    "summary": {
      "zh-CN": "在提示文件中管理模型配置和模板，渲染并测试模型请求。",
      "en": "Manage templates and model settings in prompt files and test rendered requests."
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
        "zh-CN": "在提示文件中管理模型配置和模板，渲染并测试模型请求。上游示例或接入说明见 uv pip install \"prompty[jinja2,openai]\"。",
        "en": "Manage templates and model settings in prompt files and test rendered requests. See uv pip install \"prompty[jinja2,openai]\" in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/prompty/blob/a9d6c49acd6e40f73883ca732fb2c92757a3a805/README.md#L48"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/prompty/commit/a9d6c49acd6e40f73883ca732fb2c92757a3a805",
        "occurred_at": "2026-12-30T02:13:17Z",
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
        "url": "https://github.com/microsoft/prompty/blob/a9d6c49acd6e40f73883ca732fb2c92757a3a805/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/prompty/blob/a9d6c49acd6e40f73883ca732fb2c92757a3a805/README.md#L48"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/prompty"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "manage-templates-model-settings-prompt-files-test-rendered-requests",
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
      "callable_entrypoint": "uv pip install \"prompty[jinja2,openai]\""
    }
  },
  "snapshot": {
    "full_name": "microsoft/prompty",
    "repo_node_id": "R_kgDOLxtGAw",
    "stargazers_count": 1293,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/prompty"
  }
}
```

</details>
