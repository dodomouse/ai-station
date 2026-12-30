# elephant-goldfish-model

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 28710 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

分开软件规格设计与独立评审，循环修订设计文档。

### 主要功能

- 可从[上游文档](https://github.com/google/elephant-goldfish-model/blob/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496/README.md)了解智能体技能。
- **输入与输出**　Markdown → Markdown

### 环境要求

示例使用 Claude Code。

### 使用限制

宿主须能读取技能文件。执行前检查技能引用的脚本和外部服务。

### 开始使用

1. 参照 [`/egm-review-loop`](https://github.com/google/elephant-goldfish-model/blob/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496/README.md#L23) 核对所需文件和配置。
2. 在独立项目中只启用一项技能，用明确的请求检查生成文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/elephant-goldfish-model) 在 2026-12-30T14:29:23Z 记录了 28710 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T02:26:43Z · commit](https://github.com/google/elephant-goldfish-model/commit/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496)。

本次为文档复核，未安装或运行上游项目。

## English

Separate specification drafting from independent review and iterate on design documents.

### Features

- [Upstream reference](https://github.com/google/elephant-goldfish-model/blob/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496/README.md) · agent skill
- **Inputs and outputs**　Markdown → Markdown

### Requirements

The example uses Claude Code.

### Limitations

The host must read the skill format. Review referenced scripts and services before execution.

### Getting started

1. Open the upstream instructions at [`/egm-review-loop`](https://github.com/google/elephant-goldfish-model/blob/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496/README.md#L23) and check the settings for that revision.
2. Enable one skill in a scratch project and check its output against a specific request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/elephant-goldfish-model) recorded 28710 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T02:26:43Z](https://github.com/google/elephant-goldfish-model/commit/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "elephant-goldfish-model",
    "name": "elephant-goldfish-model",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/elephant-goldfish-model",
    "repo_node_id": "R_kgDOUZMgZg",
    "category": "ai",
    "summary": {
      "zh-CN": "分开软件规格设计与独立评审，循环修订设计文档。",
      "en": "Separate specification drafting from independent review and iterate on design documents."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "分开软件规格设计与独立评审，循环修订设计文档。上游示例或接入说明见 /egm-review-loop。",
        "en": "Separate specification drafting from independent review and iterate on design documents. See /egm-review-loop in the upstream reference."
      },
      "source_url": "https://github.com/google/elephant-goldfish-model/blob/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496/README.md#L23"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/elephant-goldfish-model/commit/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496",
        "occurred_at": "2026-12-29T02:26:43Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/elephant-goldfish-model/blob/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/elephant-goldfish-model/blob/b3f67f34b64fa86fee6fb5998915a2f1fb5cb496/README.md#L23"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/elephant-goldfish-model"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "separate-specification-drafting-independent-review-iterate-design-documents",
        "agent-skill-integration"
      ],
      "inputs": [
        "markdown"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/elephant-goldfish-model",
    "repo_node_id": "R_kgDOUZMgZg",
    "stargazers_count": 28710,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/elephant-goldfish-model"
  }
}
```

</details>
