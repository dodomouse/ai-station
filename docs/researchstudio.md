# ResearchStudio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/ResearchStudio](https://github.com/microsoft/ResearchStudio)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4120 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

按研究阶段组合技能，从问题定义推进到论文草稿。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/ResearchStudio/blob/e1aa159942687f5828b935eace36c02fb64ad7f3/README.md)了解智能体技能。
- **输入与输出**　自然语言指令 → Markdown

### 环境要求

示例使用 Python ≥ 3.10 + Bash。

### 使用限制

宿主须能读取技能文件。执行前检查技能引用的脚本和外部服务。

### 开始使用

1. 参照 [`bash install.sh`](https://github.com/microsoft/ResearchStudio/blob/e1aa159942687f5828b935eace36c02fb64ad7f3/README.md#L84) 核对所需文件和配置。
2. 用一个研究问题生成初步提纲，对照原始文献逐条核实引用。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/ResearchStudio) 在 2026-12-30T14:30:51Z 记录了 4120 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-25T05:19:54Z · commit](https://github.com/microsoft/ResearchStudio/commit/e1aa159942687f5828b935eace36c02fb64ad7f3)。

本次为文档复核，未安装或运行上游项目。

## English

Combine research skills and turn a problem statement into a paper draft.

### Features

- [Upstream reference](https://github.com/microsoft/ResearchStudio/blob/e1aa159942687f5828b935eace36c02fb64ad7f3/README.md) · agent skill
- **Inputs and outputs**　prompts → Markdown

### Requirements

The example uses Python ≥ 3.10 + Bash.

### Limitations

The host must read the skill format. Review referenced scripts and services before execution.

### Getting started

1. Open the upstream instructions at [`bash install.sh`](https://github.com/microsoft/ResearchStudio/blob/e1aa159942687f5828b935eace36c02fb64ad7f3/README.md#L84) and check the settings for that revision.
2. Draft an outline for one research question and verify each citation against the original work.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/ResearchStudio) recorded 4120 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-25T05:19:54Z](https://github.com/microsoft/ResearchStudio/commit/e1aa159942687f5828b935eace36c02fb64ad7f3).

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
    "id": "researchstudio",
    "name": "ResearchStudio",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/ResearchStudio",
    "repo_node_id": "R_kgDOSNorwg",
    "category": "ai",
    "summary": {
      "zh-CN": "按研究阶段组合技能，从问题定义推进到论文草稿。",
      "en": "Combine research skills and turn a problem statement into a paper draft."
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
        "zh-CN": "按研究阶段组合技能，从问题定义推进到论文草稿。上游示例或接入说明见 bash install.sh。",
        "en": "Combine research skills and turn a problem statement into a paper draft. See bash install.sh in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/ResearchStudio/blob/e1aa159942687f5828b935eace36c02fb64ad7f3/README.md#L84"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/ResearchStudio/commit/e1aa159942687f5828b935eace36c02fb64ad7f3",
        "occurred_at": "2026-12-25T05:19:54Z",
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
        "url": "https://github.com/microsoft/ResearchStudio/blob/e1aa159942687f5828b935eace36c02fb64ad7f3/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/ResearchStudio/blob/e1aa159942687f5828b935eace36c02fb64ad7f3/README.md#L84"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/ResearchStudio"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "combine-research-skills-turn-problem-statement-paper-draft",
        "agent-skill-integration"
      ],
      "inputs": [
        "natural-language-prompt"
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
    "full_name": "microsoft/ResearchStudio",
    "repo_node_id": "R_kgDOSNorwg",
    "stargazers_count": 4120,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/ResearchStudio"
  }
}
```

</details>
