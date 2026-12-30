# Switchyard

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/Switchyard](https://github.com/NVIDIA-NeMo/Switchyard)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3958 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

根据请求内容与工具反馈在不同模型间路由，返回所选模型标识。

### 环境要求

示例环境为 Python, Switchyard。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/Switchyard/blob/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1/README.md)。

### 使用限制

路由器负责选择模型，调用方仍需连接对应的推理服务。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/Switchyard/blob/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1/README.md#L103)，按示例准备输入和参数。入口为 `algorithms.stage_router`。
2. 保持输入不变，比较不同候选模型集合下的路由事件和最终模型 ID。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/Switchyard)于 2026-12-30T14:29:20Z 记录 3958 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA-NeMo/Switchyard/commit/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Route requests among models using request content and tool feedback and return the chosen model ID.

### Requirements

The example uses Python, Switchyard. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/Switchyard/blob/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1/README.md) for setup details.

### Limitations

The router selects a model. The caller must still connect to the corresponding inference service.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/Switchyard/blob/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1/README.md#L103) to prepare the inputs and arguments for `algorithms.stage_router`.
2. Keep the request fixed and inspect routing events and the chosen model ID across candidate sets.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/Switchyard) snapshot at 2026-12-30T14:29:20Z recorded 3958 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA-NeMo/Switchyard/commit/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "switchyard",
    "name": "Switchyard",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/Switchyard",
    "repo_node_id": "R_kgDOSiRAsA",
    "category": "ai",
    "summary": {
      "zh-CN": "根据请求内容与工具反馈在不同模型间路由，返回所选模型标识。",
      "en": "Route requests among models using request content and tool feedback and return the chosen model ID."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "根据请求内容与工具反馈在不同模型间路由，返回所选模型标识。",
        "en": "Route requests among models using request content and tool feedback and return the chosen model ID."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/Switchyard/blob/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1/README.md#L103"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/Switchyard/commit/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1",
        "occurred_at": "2026-12-29T23:30:05Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVIDIA-NeMo/Switchyard/blob/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/Switchyard/blob/fab3787b4060368cd677f40d62f5bc0cf2d5b5f1/README.md#L103"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/Switchyard"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk",
        "rust-crate",
        "js-ts-sdk"
      ],
      "capabilities": [
        "request-routing",
        "model-selection"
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
      "callable_entrypoint": "algorithms.stage_router",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/Switchyard",
    "stargazers_count": 3958,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/Switchyard",
    "repo_node_id": "R_kgDOSiRAsA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
