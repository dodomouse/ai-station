# Google Skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/skills](https://github.com/google/skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 27985 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

为编程智能体安装 Google 产品技能，按项目上下文生成集成代码。

### 主要功能

- 可从[上游文档](https://github.com/google/skills/blob/a1997c6750fd9130f05c22ec68b7e0afff743cf4/README.md)了解智能体技能。
- **输入与输出**　自然语言指令 → 源代码

### 环境要求

示例使用 Node.js + npx。

### 使用限制

宿主须能读取技能文件。执行前检查技能引用的脚本和外部服务。

### 开始使用

1. 参照 [`npx skills add google/skills`](https://github.com/google/skills/blob/a1997c6750fd9130f05c22ec68b7e0afff743cf4/README.md#L11) 核对所需文件和配置。
2. 在独立项目中只启用一项技能，用明确的请求检查生成文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/skills) 在 2026-12-30T14:29:23Z 记录了 27985 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:11:23Z · commit](https://github.com/google/skills/commit/a1997c6750fd9130f05c22ec68b7e0afff743cf4)。

本次为文档复核，未安装或运行上游项目。

## English

Install Google product skills and guide coding agents through service integration.

### Features

- [Upstream reference](https://github.com/google/skills/blob/a1997c6750fd9130f05c22ec68b7e0afff743cf4/README.md) · agent skill
- **Inputs and outputs**　prompts → code

### Requirements

The example uses Node.js + npx.

### Limitations

The host must read the skill format. Review referenced scripts and services before execution.

### Getting started

1. Open the upstream instructions at [`npx skills add google/skills`](https://github.com/google/skills/blob/a1997c6750fd9130f05c22ec68b7e0afff743cf4/README.md#L11) and check the settings for that revision.
2. Enable one skill in a scratch project and check its output against a specific request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/skills) recorded 27985 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:11:23Z](https://github.com/google/skills/commit/a1997c6750fd9130f05c22ec68b7e0afff743cf4).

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
    "id": "google-skills",
    "name": "Google Skills",
    "aliases": {
      "zh-CN": [],
      "en": [
        "skills"
      ]
    },
    "repository": "google/skills",
    "repo_node_id": "R_kgDOR2K4PA",
    "category": "ai",
    "summary": {
      "zh-CN": "为编程智能体安装 Google 产品技能，按项目上下文生成集成代码。",
      "en": "Install Google product skills and guide coding agents through service integration."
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
        "zh-CN": "为编程智能体安装 Google 产品技能，按项目上下文生成集成代码。上游示例或接入说明见 npx skills add google/skills。",
        "en": "Install Google product skills and guide coding agents through service integration. See npx skills add google/skills in the upstream reference."
      },
      "source_url": "https://github.com/google/skills/blob/a1997c6750fd9130f05c22ec68b7e0afff743cf4/README.md#L11"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/skills/commit/a1997c6750fd9130f05c22ec68b7e0afff743cf4",
        "occurred_at": "2026-12-30T13:11:23Z",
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
        "url": "https://github.com/google/skills/blob/a1997c6750fd9130f05c22ec68b7e0afff743cf4/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/skills/blob/a1997c6750fd9130f05c22ec68b7e0afff743cf4/README.md#L11"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/skills"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "install-google-product-skills-guide-coding-agents-through-service-integrati",
        "agent-skill-integration"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/skills",
    "repo_node_id": "R_kgDOR2K4PA",
    "stargazers_count": 27985,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/skills"
  }
}
```

</details>
