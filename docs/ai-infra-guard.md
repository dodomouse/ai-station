# AI-Infra-Guard

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 8128 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

用本地合规评测页面检查模型对测试集的拒答表现，供团队复核异常结果。

### 环境要求

示例环境为 Python, pip, aig-compliance。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/AI-Infra-Guard/blob/7083fc4d88c95bcb0cc249826e57a800e3edfcbf/README.md)。

### 使用限制

评测需从仓库根目录读取 data/eval，或通过 AIG_EVAL_DIR 指定样本目录。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/AI-Infra-Guard/blob/7083fc4d88c95bcb0cc249826e57a800e3edfcbf/README.md#L137)，按示例准备输入和参数。入口为 `aig-compliance`。
2. 用已标注的用例逐项复核误拒和应拒未拒的回答。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/AI-Infra-Guard)于 2026-12-30T14:29:14Z 记录 8128 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/Tencent/AI-Infra-Guard/commit/7083fc4d88c95bcb0cc249826e57a800e3edfcbf)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Review model refusal behavior on a compliance dataset using a local evaluation interface.

### Requirements

The example uses Python, pip, aig-compliance. See the [project guide at the reviewed revision](https://github.com/Tencent/AI-Infra-Guard/blob/7083fc4d88c95bcb0cc249826e57a800e3edfcbf/README.md) for setup details.

### Limitations

Run from the repository root to load data/eval or set AIG_EVAL_DIR to the evaluation directory.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/AI-Infra-Guard/blob/7083fc4d88c95bcb0cc249826e57a800e3edfcbf/README.md#L137) to prepare the inputs and arguments for `aig-compliance`.
2. Review both false refusals and missed refusals against labeled compliance cases.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/AI-Infra-Guard) snapshot at 2026-12-30T14:29:14Z recorded 8128 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/Tencent/AI-Infra-Guard/commit/7083fc4d88c95bcb0cc249826e57a800e3edfcbf) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ai-infra-guard",
    "name": "AI-Infra-Guard",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/AI-Infra-Guard",
    "repo_node_id": "R_kgDONiCg_A",
    "category": "ai",
    "summary": {
      "zh-CN": "用本地合规评测页面检查模型对测试集的拒答表现，供团队复核异常结果。",
      "en": "Review model refusal behavior on a compliance dataset using a local evaluation interface."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用本地合规评测页面检查模型对测试集的拒答表现，供团队复核异常结果。",
        "en": "Review model refusal behavior on a compliance dataset using a local evaluation interface."
      },
      "source_url": "https://github.com/Tencent/AI-Infra-Guard/blob/7083fc4d88c95bcb0cc249826e57a800e3edfcbf/README.md#L137"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/AI-Infra-Guard/commit/7083fc4d88c95bcb0cc249826e57a800e3edfcbf",
        "occurred_at": "2026-12-30T09:44:21Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent/AI-Infra-Guard/blob/7083fc4d88c95bcb0cc249826e57a800e3edfcbf/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/AI-Infra-Guard/blob/7083fc4d88c95bcb0cc249826e57a800e3edfcbf/README.md#L137"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/AI-Infra-Guard"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "model-compliance-evaluation",
        "refusal-analysis"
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
      "callable_entrypoint": "aig-compliance",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/AI-Infra-Guard",
    "stargazers_count": 8128,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/AI-Infra-Guard",
    "repo_node_id": "R_kgDONiCg_A",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
