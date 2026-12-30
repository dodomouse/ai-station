# RULER

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/RULER](https://github.com/NVIDIA/RULER)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1663 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

按上下文长度生成合成检索与推理任务，对比标称窗口和模型能有效利用的长度。

### 环境要求

示例环境为 Bash, Python, RULER。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/RULER/blob/db43f92ff634bbce1c33d1fb15858aec4bba509a/README.md)。

### 使用限制

这是 scripts 目录的旧版复现实验入口，上游建议新评测使用 rulerv1-ns 分支。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/RULER/blob/db43f92ff634bbce1c33d1fb15858aec4bba509a/README.md#L134)，按示例准备输入和参数。入口为 `bash run.sh YOUR_MODEL_NAME synthetic`。
2. 固定任务模板，按长度记录准确率并找出开始明显下降的区间。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/RULER)于 2026-12-30T14:29:20Z 记录 1663 Star，达到 1,000 Star 的收录门槛。[2026-11-03 的提交](https://github.com/NVIDIA/RULER/commit/db43f92ff634bbce1c33d1fb15858aec4bba509a)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compare advertised and effective context length using synthetic retrieval and reasoning tasks of increasing size.

### Requirements

The example uses Bash, Python, RULER. See the [project guide at the reviewed revision](https://github.com/NVIDIA/RULER/blob/db43f92ff634bbce1c33d1fb15858aec4bba509a/README.md) for setup details.

### Limitations

This scripts directory command reproduces the older workflow. Upstream recommends rulerv1-ns for new evaluations.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/RULER/blob/db43f92ff634bbce1c33d1fb15858aec4bba509a/README.md#L134) to prepare the inputs and arguments for `bash run.sh YOUR_MODEL_NAME synthetic`.
2. Hold prompts fixed and record accuracy by length to locate the onset of degradation.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/RULER) snapshot at 2026-12-30T14:29:20Z recorded 1663 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-03](https://github.com/NVIDIA/RULER/commit/db43f92ff634bbce1c33d1fb15858aec4bba509a) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:50:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ruler",
    "name": "RULER",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/RULER",
    "repo_node_id": "R_kgDOLsITrQ",
    "category": "ai",
    "summary": {
      "zh-CN": "按上下文长度生成合成检索与推理任务，对比标称窗口和模型能有效利用的长度。",
      "en": "Compare advertised and effective context length using synthetic retrieval and reasoning tasks of increasing size."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:50:51Z",
        "en": "2026-12-30T14:50:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按上下文长度生成合成检索与推理任务，对比标称窗口和模型能有效利用的长度。",
        "en": "Compare advertised and effective context length using synthetic retrieval and reasoning tasks of increasing size."
      },
      "source_url": "https://github.com/NVIDIA/RULER/blob/db43f92ff634bbce1c33d1fb15858aec4bba509a/README.md#L134"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/RULER/commit/db43f92ff634bbce1c33d1fb15858aec4bba509a",
        "occurred_at": "2026-11-03T17:25:22Z",
        "reviewed_at": "2026-12-30T14:50:51Z",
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
        "url": "https://github.com/NVIDIA/RULER/blob/db43f92ff634bbce1c33d1fb15858aec4bba509a/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/RULER/blob/db43f92ff634bbce1c33d1fb15858aec4bba509a/README.md#L134"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/RULER"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "long-context-evaluation",
        "synthetic-retrieval"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "bash run.sh YOUR_MODEL_NAME synthetic",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/RULER",
    "stargazers_count": 1663,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/RULER",
    "repo_node_id": "R_kgDOLsITrQ",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
