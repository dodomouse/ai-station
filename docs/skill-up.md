# skill-up

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/skill-up](https://github.com/alibaba/skill-up)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1605 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

按 YAML 测试用例评估智能体技能，检查答复、工具调用和文件改动并生成报告。

### 环境要求

示例环境为 skill-up, Codex / Claude Code。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/skill-up/blob/0442fcd85924c2e18314e1ff4be412a495ad41ee/README.md)。

### 使用限制

用例依赖指定的智能体环境和工作区，真实与模拟 MCP 服务的结果要分开比较。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/skill-up/blob/0442fcd85924c2e18314e1ff4be412a495ad41ee/README.md#L204)，按示例准备输入和参数。入口为 `skill-up run ./evals/eval.yaml`。
2. 核对报告中的回答断言、工具调用与文件变更。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/skill-up)于 2026-12-30T14:29:16Z 记录 1605 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/alibaba/skill-up/commit/0442fcd85924c2e18314e1ff4be412a495ad41ee)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Evaluate skills with YAML cases that check responses, tool calls and file changes and produce reports.

### Requirements

The example uses skill-up, Codex / Claude Code. See the [project guide at the reviewed revision](https://github.com/alibaba/skill-up/blob/0442fcd85924c2e18314e1ff4be412a495ad41ee/README.md) for setup details.

### Limitations

Cases depend on the selected agent and workspace. Compare live and mocked MCP runs separately.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/skill-up/blob/0442fcd85924c2e18314e1ff4be412a495ad41ee/README.md#L204) to prepare the inputs and arguments for `skill-up run ./evals/eval.yaml`.
2. Review response assertions, tool calls and file changes in the report.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/skill-up) snapshot at 2026-12-30T14:29:16Z recorded 1605 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/alibaba/skill-up/commit/0442fcd85924c2e18314e1ff4be412a495ad41ee) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "skill-up",
    "name": "skill-up",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/skill-up",
    "repo_node_id": "R_kgDOSYmVeA",
    "category": "ai",
    "summary": {
      "zh-CN": "按 YAML 测试用例评估智能体技能，检查答复、工具调用和文件改动并生成报告。",
      "en": "Evaluate skills with YAML cases that check responses, tool calls and file changes and produce reports."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按 YAML 测试用例评估智能体技能，检查答复、工具调用和文件改动并生成报告。",
        "en": "Evaluate skills with YAML cases that check responses, tool calls and file changes and produce reports."
      },
      "source_url": "https://github.com/alibaba/skill-up/blob/0442fcd85924c2e18314e1ff4be412a495ad41ee/README.md#L204"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/skill-up/commit/0442fcd85924c2e18314e1ff4be412a495ad41ee",
        "occurred_at": "2026-12-30T10:03:36Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/alibaba/skill-up/blob/0442fcd85924c2e18314e1ff4be412a495ad41ee/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/skill-up/blob/0442fcd85924c2e18314e1ff4be412a495ad41ee/README.md#L204"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/skill-up"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "skill-evaluation",
        "tool-call-verification"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "skill-up run ./evals/eval.yaml",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/skill-up",
    "stargazers_count": 1605,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/skill-up",
    "repo_node_id": "R_kgDOSYmVeA",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
