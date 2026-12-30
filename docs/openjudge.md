# OpenJudge

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[agentscope-ai/OpenJudge](https://github.com/agentscope-ai/OpenJudge)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1179 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

为模型回答配置评分规则或模型裁判，异步返回逐条评分与解释。

### 环境要求

示例环境为 Python 3.10+, py-openjudge。安装与配置参见[对应版本的项目说明](https://github.com/agentscope-ai/OpenJudge/blob/c8f89860ac85baf06941e0e4b06dd7042dff294d/README.md)。

### 使用限制

样本字段需匹配评分器，模型评分还依赖所配置的推理服务。

### 开始使用

1. 打开[上游用法](https://github.com/agentscope-ai/OpenJudge/blob/c8f89860ac85baf06941e0e4b06dd7042dff294d/README.md#L184)，按示例准备输入和参数。入口为 `grader.aevaluate`。
2. 选一个有参考答案的样本，保存逐项判定及分数，再检查汇总结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/agentscope-ai/OpenJudge)于 2026-12-30T14:29:16Z 记录 1179 Star，达到 1,000 Star 的收录门槛。[2026-12-21 的提交](https://github.com/agentscope-ai/OpenJudge/commit/c8f89860ac85baf06941e0e4b06dd7042dff294d)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Evaluate answers asynchronously with rules or model-based graders and collect scores and explanations.

### Requirements

The example uses Python 3.10+, py-openjudge. See the [project guide at the reviewed revision](https://github.com/agentscope-ai/OpenJudge/blob/c8f89860ac85baf06941e0e4b06dd7042dff294d/README.md) for setup details.

### Limitations

Match input fields to the grader. Model-based scoring also depends on the configured inference endpoint.

### Getting started

1. Follow the [upstream example](https://github.com/agentscope-ai/OpenJudge/blob/c8f89860ac85baf06941e0e4b06dd7042dff294d/README.md#L184) to prepare the inputs and arguments for `grader.aevaluate`.
2. Start with a labeled case. Inspect its individual verdict and score before interpreting an aggregate.

### Review and sources

The [GitHub API](https://api.github.com/repos/agentscope-ai/OpenJudge) snapshot at 2026-12-30T14:29:16Z recorded 1179 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-21](https://github.com/agentscope-ai/OpenJudge/commit/c8f89860ac85baf06941e0e4b06dd7042dff294d) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "openjudge",
    "name": "OpenJudge",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "agentscope-ai/OpenJudge",
    "repo_node_id": "R_kgDOPIyuFQ",
    "category": "ai",
    "summary": {
      "zh-CN": "为模型回答配置评分规则或模型裁判，异步返回逐条评分与解释。",
      "en": "Evaluate answers asynchronously with rules or model-based graders and collect scores and explanations."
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
        "zh-CN": "为模型回答配置评分规则或模型裁判，异步返回逐条评分与解释。",
        "en": "Evaluate answers asynchronously with rules or model-based graders and collect scores and explanations."
      },
      "source_url": "https://github.com/agentscope-ai/OpenJudge/blob/c8f89860ac85baf06941e0e4b06dd7042dff294d/README.md#L184"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/agentscope-ai/OpenJudge/commit/c8f89860ac85baf06941e0e4b06dd7042dff294d",
        "occurred_at": "2026-12-21T03:20:50Z",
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
        "url": "https://github.com/agentscope-ai/OpenJudge/blob/c8f89860ac85baf06941e0e4b06dd7042dff294d/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/agentscope-ai/OpenJudge/blob/c8f89860ac85baf06941e0e4b06dd7042dff294d/README.md#L184"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/agentscope-ai/OpenJudge"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "rubric-evaluation",
        "model-grading"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "grader.aevaluate",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "agentscope-ai/OpenJudge",
    "stargazers_count": 1179,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/agentscope-ai/OpenJudge",
    "repo_node_id": "R_kgDOPIyuFQ",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
