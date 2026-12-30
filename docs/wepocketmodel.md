# WePocketModel

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/WePocketModel](https://github.com/Tencent/WePocketModel)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1311 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

在同一小型多模态模型上切换文本生成、向量提取和决策任务。

### 环境要求

示例环境为 Apple silicon, Python, MLX。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/WePocketModel/blob/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f/README.md)。

### 使用限制

示例选用 MLX 路线，CPU 上的 GGUF 运行时使用另一套脚本和权重。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/WePocketModel/blob/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f/README.md#L183)，按示例准备输入和参数。入口为 `python runtime/infer_mlx.py`。
2. 固定模型、输入与解码参数，保存首轮输出，再比较延迟和内存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/WePocketModel)于 2026-12-30T14:29:14Z 记录 1311 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/Tencent/WePocketModel/commit/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Switch a compact multimodal model between generation, embedding and decision tasks.

### Requirements

The example uses Apple silicon, Python, MLX. See the [project guide at the reviewed revision](https://github.com/Tencent/WePocketModel/blob/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f/README.md) for setup details.

### Limitations

This example uses MLX. The CPU GGUF runtime has separate scripts and weights.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/WePocketModel/blob/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f/README.md#L183) to prepare the inputs and arguments for `python runtime/infer_mlx.py`.
2. Keep the model, input and decoding settings fixed. Save a baseline output before comparing latency and memory use.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/WePocketModel) snapshot at 2026-12-30T14:29:14Z recorded 1311 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/Tencent/WePocketModel/commit/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "wepocketmodel",
    "name": "WePocketModel",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/WePocketModel",
    "repo_node_id": "R_kgDOVwUVMQ",
    "category": "ai",
    "summary": {
      "zh-CN": "在同一小型多模态模型上切换文本生成、向量提取和决策任务。",
      "en": "Switch a compact multimodal model between generation, embedding and decision tasks."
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
        "zh-CN": "在同一小型多模态模型上切换文本生成、向量提取和决策任务。",
        "en": "Switch a compact multimodal model between generation, embedding and decision tasks."
      },
      "source_url": "https://github.com/Tencent/WePocketModel/blob/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f/README.md#L183"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/WePocketModel/commit/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f",
        "occurred_at": "2026-12-30T11:24:37Z",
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
        "url": "https://github.com/Tencent/WePocketModel/blob/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/WePocketModel/blob/c0e7d0e72971b6b1f83c8b28a30269de6fc59a6f/README.md#L183"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/WePocketModel"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "compact-multimodal-inference",
        "embedding-extraction"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "text",
        "vector-embedding"
      ],
      "platforms": [
        "apple-silicon",
        "cuda-gpu",
        "cross-platform"
      ],
      "callable_entrypoint": "python runtime/infer_mlx.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/WePocketModel",
    "stargazers_count": 1311,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/WePocketModel",
    "repo_node_id": "R_kgDOVwUVMQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
