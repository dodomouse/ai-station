# hve-core

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/hve-core](https://github.com/microsoft/hve-core)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1720 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

组合工程智能体和技能，将需求转成实施计划与代码改动。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/hve-core/blob/9568b52ea42d65d97e4e37cf90b2054b110c4f6c/README.md)了解智能体技能。
- **输入与输出**　自然语言指令 → 源代码 / Markdown

### 环境要求

示例使用 Copilot CLI 或 VS Code。

### 使用限制

宿主须能读取技能文件。执行前检查技能引用的脚本和外部服务。

### 开始使用

1. 参照 [`Example prompts`](https://github.com/microsoft/hve-core/blob/9568b52ea42d65d97e4e37cf90b2054b110c4f6c/README.md#L27) 核对所需文件和配置。
2. 在独立项目中只启用一项技能，用明确的请求检查生成文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/hve-core) 在 2026-12-30T14:30:51Z 记录了 1720 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T21:01:22Z · commit](https://github.com/microsoft/hve-core/commit/9568b52ea42d65d97e4e37cf90b2054b110c4f6c)。

本次为文档复核，未安装或运行上游项目。

## English

Combine engineering agents and skills to turn requirements into plans and edits.

### Features

- [Upstream reference](https://github.com/microsoft/hve-core/blob/9568b52ea42d65d97e4e37cf90b2054b110c4f6c/README.md) · agent skill
- **Inputs and outputs**　prompts → code / Markdown

### Requirements

The example uses Copilot CLI or VS Code.

### Limitations

The host must read the skill format. Review referenced scripts and services before execution.

### Getting started

1. Open the upstream instructions at [`Example prompts`](https://github.com/microsoft/hve-core/blob/9568b52ea42d65d97e4e37cf90b2054b110c4f6c/README.md#L27) and check the settings for that revision.
2. Enable one skill in a scratch project and check its output against a specific request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/hve-core) recorded 1720 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T21:01:22Z](https://github.com/microsoft/hve-core/commit/9568b52ea42d65d97e4e37cf90b2054b110c4f6c).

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
    "id": "hve-core",
    "name": "hve-core",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/hve-core",
    "repo_node_id": "R_kgDOQN9nxQ",
    "category": "ai",
    "summary": {
      "zh-CN": "组合工程智能体和技能，将需求转成实施计划与代码改动。",
      "en": "Combine engineering agents and skills to turn requirements into plans and edits."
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
        "zh-CN": "组合工程智能体和技能，将需求转成实施计划与代码改动。上游示例或接入说明见 Example prompts。",
        "en": "Combine engineering agents and skills to turn requirements into plans and edits. See Example prompts in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/hve-core/blob/9568b52ea42d65d97e4e37cf90b2054b110c4f6c/README.md#L27"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/hve-core/commit/9568b52ea42d65d97e4e37cf90b2054b110c4f6c",
        "occurred_at": "2026-12-18T21:01:22Z",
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
        "url": "https://github.com/microsoft/hve-core/blob/9568b52ea42d65d97e4e37cf90b2054b110c4f6c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/hve-core/blob/9568b52ea42d65d97e4e37cf90b2054b110c4f6c/README.md#L27"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/hve-core"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "combine-engineering-agents-skills-turn-requirements-plans-edits",
        "agent-skill-integration"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code",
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
    "full_name": "microsoft/hve-core",
    "repo_node_id": "R_kgDOQN9nxQ",
    "stargazers_count": 1720,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/hve-core"
  }
}
```

</details>
