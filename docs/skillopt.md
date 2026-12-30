# SkillOpt

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/SkillOpt](https://github.com/microsoft/SkillOpt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 20403 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

用任务样例优化自然语言技能，生成可反复使用的技能说明。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/SkillOpt/blob/602f485026d66bef63bd39f1b4c0c8815775678f/README.md)了解Python接口、Web界面。
- **输入与输出**　文本 → Markdown

### 环境要求

示例使用 Python + SkillOpt。

### 使用限制

优化的是技能文本。更换任务或基础模型后需要重新验证效果。

### 开始使用

1. 参照 [`python -m skillopt_webui.app`](https://github.com/microsoft/SkillOpt/blob/602f485026d66bef63bd39f1b4c0c8815775678f/README.md#L102) 核对所需文件和配置。
2. 给定相同的训练样例和独立任务，比较修改技能文本前后的成功率。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/SkillOpt) 在 2026-12-30T14:29:26Z 记录了 20403 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T02:12:41Z · commit](https://github.com/microsoft/SkillOpt/commit/602f485026d66bef63bd39f1b4c0c8815775678f)。

本次为文档复核，未安装或运行上游项目。

## English

Optimize natural-language skills on task examples and export reusable instructions.

### Features

- [Upstream reference](https://github.com/microsoft/SkillOpt/blob/602f485026d66bef63bd39f1b4c0c8815775678f/README.md) · Python SDK, web UI
- **Inputs and outputs**　text → Markdown

### Requirements

The example uses Python + SkillOpt.

### Limitations

Optimization changes skill text. Re-evaluate after a task or base model change.

### Getting started

1. Open the upstream instructions at [`python -m skillopt_webui.app`](https://github.com/microsoft/SkillOpt/blob/602f485026d66bef63bd39f1b4c0c8815775678f/README.md#L102) and check the settings for that revision.
2. Compare success on held-out tasks before and after optimizing the skill text.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/SkillOpt) recorded 20403 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T02:12:41Z](https://github.com/microsoft/SkillOpt/commit/602f485026d66bef63bd39f1b4c0c8815775678f).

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
    "id": "skillopt",
    "name": "SkillOpt",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/SkillOpt",
    "repo_node_id": "R_kgDOSXkMwg",
    "category": "ai",
    "summary": {
      "zh-CN": "用任务样例优化自然语言技能，生成可反复使用的技能说明。",
      "en": "Optimize natural-language skills on task examples and export reusable instructions."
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
        "zh-CN": "用任务样例优化自然语言技能，生成可反复使用的技能说明。上游示例或接入说明见 python -m skillopt_webui.app。",
        "en": "Optimize natural-language skills on task examples and export reusable instructions. See python -m skillopt_webui.app in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/SkillOpt/blob/602f485026d66bef63bd39f1b4c0c8815775678f/README.md#L102"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/SkillOpt/commit/602f485026d66bef63bd39f1b4c0c8815775678f",
        "occurred_at": "2026-12-30T02:12:41Z",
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
        "url": "https://github.com/microsoft/SkillOpt/blob/602f485026d66bef63bd39f1b4c0c8815775678f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/SkillOpt/blob/602f485026d66bef63bd39f1b4c0c8815775678f/README.md#L102"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/SkillOpt"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "python-sdk",
        "web-ui"
      ],
      "capabilities": [
        "optimize-natural-language-skills-task-examples-export-reusable-instructions",
        "model-training"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "python -m skillopt_webui.app"
    }
  },
  "snapshot": {
    "full_name": "microsoft/SkillOpt",
    "repo_node_id": "R_kgDOSXkMwg",
    "stargazers_count": 20403,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/SkillOpt"
  }
}
```

</details>
