# science-skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/science-skills](https://github.com/google-deepmind/science-skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3913 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

为科研智能体加载任务技能，按说明组织分析步骤与代码。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/science-skills/blob/370f8f33e5bb27dffe8289ea9bdec436686613ce/README.md)了解智能体技能。
- **输入与输出**　自然语言指令 → Markdown / 源代码

### 环境要求

示例使用 Node.js + npx。

### 使用限制

宿主须能读取技能文件。执行前检查技能引用的脚本和外部服务。

### 开始使用

1. 参照 [`npx skills add google-deepmind/science-skills/`](https://github.com/google-deepmind/science-skills/blob/370f8f33e5bb27dffe8289ea9bdec436686613ce/README.md#L42) 核对所需文件和配置。
2. 在独立项目中只启用一项技能，用明确的请求检查生成文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/science-skills) 在 2026-12-30T14:29:23Z 记录了 3913 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-10T18:45:29Z · commit](https://github.com/google-deepmind/science-skills/commit/370f8f33e5bb27dffe8289ea9bdec436686613ce)。

本次为文档复核，未安装或运行上游项目。

## English

Load scientific skills into agents and organize analysis steps and code.

### Features

- [Upstream reference](https://github.com/google-deepmind/science-skills/blob/370f8f33e5bb27dffe8289ea9bdec436686613ce/README.md) · agent skill
- **Inputs and outputs**　prompts → Markdown / code

### Requirements

The example uses Node.js + npx.

### Limitations

The host must read the skill format. Review referenced scripts and services before execution.

### Getting started

1. Open the upstream instructions at [`npx skills add google-deepmind/science-skills/`](https://github.com/google-deepmind/science-skills/blob/370f8f33e5bb27dffe8289ea9bdec436686613ce/README.md#L42) and check the settings for that revision.
2. Enable one skill in a scratch project and check its output against a specific request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/science-skills) recorded 3913 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-10T18:45:29Z](https://github.com/google-deepmind/science-skills/commit/370f8f33e5bb27dffe8289ea9bdec436686613ce).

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
    "id": "science-skills",
    "name": "science-skills",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/science-skills",
    "repo_node_id": "R_kgDOSckI6Q",
    "category": "ai",
    "summary": {
      "zh-CN": "为科研智能体加载任务技能，按说明组织分析步骤与代码。",
      "en": "Load scientific skills into agents and organize analysis steps and code."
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
        "zh-CN": "为科研智能体加载任务技能，按说明组织分析步骤与代码。上游示例或接入说明见 npx skills add google-deepmind/science-skills/。",
        "en": "Load scientific skills into agents and organize analysis steps and code. See npx skills add google-deepmind/science-skills/ in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/science-skills/blob/370f8f33e5bb27dffe8289ea9bdec436686613ce/README.md#L42"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/science-skills/commit/370f8f33e5bb27dffe8289ea9bdec436686613ce",
        "occurred_at": "2026-11-10T18:45:29Z",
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
        "url": "https://github.com/google-deepmind/science-skills/blob/370f8f33e5bb27dffe8289ea9bdec436686613ce/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/science-skills/blob/370f8f33e5bb27dffe8289ea9bdec436686613ce/README.md#L42"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/science-skills"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "load-scientific-skills-agents-organize-analysis-steps-code",
        "agent-skill-integration"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "markdown",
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
    "full_name": "google-deepmind/science-skills",
    "repo_node_id": "R_kgDOSckI6Q",
    "stargazers_count": 3913,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-deepmind/science-skills"
  }
}
```

</details>
