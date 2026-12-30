# AutoFA

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/AutoFA](https://github.com/NVIDIA/AutoFA)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1058 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

从智能体执行轨迹中归纳反复出现的错误，用报告和高亮证据追溯失败步骤。

### 环境要求

示例环境为 Python 3.12, uv, AutoFA。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/AutoFA/blob/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f/README.md)。

### 使用限制

分析内容会发送到配置的模型服务，导入前应核对轨迹中可共享的字段。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/AutoFA/blob/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f/README.md#L104)，按示例准备输入和参数。入口为 `uv run --no-sync autofa`。
2. 抽查一条失败记录，沿证据定位到原始轨迹中的具体步骤。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/AutoFA)于 2026-12-30T14:29:20Z 记录 1058 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/AutoFA/commit/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Mine agent trajectories for recurring errors and inspect failure reports with highlighted evidence.

### Requirements

The example uses Python 3.12, uv, AutoFA. See the [project guide at the reviewed revision](https://github.com/NVIDIA/AutoFA/blob/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f/README.md) for setup details.

### Limitations

Analysis sends content to configured model providers. Review which trace fields may be shared before import.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/AutoFA/blob/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f/README.md#L104) to prepare the inputs and arguments for `uv run --no-sync autofa`.
2. Inspect a reported failure and trace the evidence to its originating step.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/AutoFA) snapshot at 2026-12-30T14:29:20Z recorded 1058 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/AutoFA/commit/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:52:12Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "autofa",
    "name": "AutoFA",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/AutoFA",
    "repo_node_id": "R_kgDOVxpDCA",
    "category": "ai",
    "summary": {
      "zh-CN": "从智能体执行轨迹中归纳反复出现的错误，用报告和高亮证据追溯失败步骤。",
      "en": "Mine agent trajectories for recurring errors and inspect failure reports with highlighted evidence."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:52:12Z",
        "en": "2026-12-30T14:52:12Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从智能体执行轨迹中归纳反复出现的错误，用报告和高亮证据追溯失败步骤。",
        "en": "Mine agent trajectories for recurring errors and inspect failure reports with highlighted evidence."
      },
      "source_url": "https://github.com/NVIDIA/AutoFA/blob/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f/README.md#L104"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/AutoFA/commit/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f",
        "occurred_at": "2026-12-30T10:22:58Z",
        "reviewed_at": "2026-12-30T14:52:12Z",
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
        "url": "https://github.com/NVIDIA/AutoFA/blob/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/AutoFA/blob/1f5fe5ef9f8ba1348cfa687bf583cd006f4f446f/README.md#L104"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/AutoFA"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "agent-failure-analysis",
        "trace-mining"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "uv run --no-sync autofa",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/AutoFA",
    "stargazers_count": 1058,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/AutoFA",
    "repo_node_id": "R_kgDOVxpDCA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
