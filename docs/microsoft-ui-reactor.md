# microsoft-ui-reactor

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/microsoft-ui-reactor](https://github.com/microsoft/microsoft-ui-reactor)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1035 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

让编程助手按 Reactor 技能生成原生 Windows 界面，检查构建诊断。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/microsoft-ui-reactor/blob/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6/README.md)了解智能体技能、命令行。
- **输入与输出**　自然语言指令 → 源代码

### 环境要求

示例使用 Windows + C# + Microsoft.UI.Reactor。

### 使用限制

扩展仍属实验项目，需区分预览功能和稳定接口。

### 开始使用

1. 参照 [`reactor-dev`](https://github.com/microsoft/microsoft-ui-reactor/blob/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6/README.md#L131) 核对所需文件和配置。
2. 从单窗口组件开始，运行 mur check 并按诊断核对生成代码。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/microsoft-ui-reactor) 在 2026-12-30T14:30:54Z 记录了 1035 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:07:51Z · commit](https://github.com/microsoft/microsoft-ui-reactor/commit/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6)。

本次为文档复核，未安装或运行上游项目。

## English

Guide coding agents through native C# interface generation and inspect Reactor build diagnostics.

### Features

- [Upstream reference](https://github.com/microsoft/microsoft-ui-reactor/blob/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6/README.md) · agent skill, CLI
- **Inputs and outputs**　prompts → code

### Requirements

The example uses Windows + C# + Microsoft.UI.Reactor.

### Limitations

These extensions are experimental. Distinguish preview features from stable APIs.

### Getting started

1. Open the upstream instructions at [`reactor-dev`](https://github.com/microsoft/microsoft-ui-reactor/blob/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6/README.md#L131) and check the settings for that revision.
2. Start with a single-window component and review generated code against mur check diagnostics.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/microsoft-ui-reactor) recorded 1035 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:07:51Z](https://github.com/microsoft/microsoft-ui-reactor/commit/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:51:41Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "microsoft-ui-reactor",
    "name": "microsoft-ui-reactor",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/microsoft-ui-reactor",
    "repo_node_id": "R_kgDOSEuU7Q",
    "category": "ai",
    "summary": {
      "zh-CN": "让编程助手按 Reactor 技能生成原生 Windows 界面，检查构建诊断。",
      "en": "Guide coding agents through native C# interface generation and inspect Reactor build diagnostics."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:51:41Z",
        "en": "2026-12-30T14:51:41Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "让编程助手按 Reactor 技能生成原生 Windows 界面，检查构建诊断。上游示例或接入说明见 reactor-dev。",
        "en": "Guide coding agents through native C# interface generation and inspect Reactor build diagnostics. See reactor-dev in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/microsoft-ui-reactor/blob/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6/README.md#L131"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/microsoft-ui-reactor/commit/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6",
        "occurred_at": "2026-12-29T19:07:51Z",
        "reviewed_at": "2026-12-30T14:51:41Z",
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
        "url": "https://github.com/microsoft/microsoft-ui-reactor/blob/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/microsoft-ui-reactor/blob/f6dc1babdef3c9dd65d95cf82a27db3c6d00dad6/README.md#L131"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/microsoft-ui-reactor"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "guide-coding-agents-through-native-c-interface-generation-inspect-reactor-b",
        "agent-skill-integration"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "windows"
      ],
      "constraints": [
        "windows-only"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/microsoft-ui-reactor",
    "repo_node_id": "R_kgDOSEuU7Q",
    "stargazers_count": 1035,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/microsoft-ui-reactor"
  }
}
```

</details>
