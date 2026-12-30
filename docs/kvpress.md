# kvpress

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/kvpress](https://github.com/NVIDIA/kvpress)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1290 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

在语言模型预填充阶段压缩键值缓存，比较不同保留比例下的长文问答表现。

### 环境要求

示例环境为 Python, Transformers, kvpress。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/kvpress/blob/0c911702741198df6f5120efe9b4302b6969d849/README.md)。

### 使用限制

解码阶段压缩仍为实验功能，应在相同模型和上下文上核对质量变化。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/kvpress/blob/0c911702741198df6f5120efe9b4302b6969d849/README.md#L43)，按示例准备输入和参数。入口为 `ExpectedAttentionPress`。
2. 固定模型、输入与解码参数，保存首轮输出，再比较延迟和内存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/kvpress)于 2026-12-30T14:29:20Z 记录 1290 Star，达到 1,000 Star 的收录门槛。[2026-12-07 的提交](https://github.com/NVIDIA/kvpress/commit/0c911702741198df6f5120efe9b4302b6969d849)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compress attention caches during prefill and compare long-context answers across retention ratios.

### Requirements

The example uses Python, Transformers, kvpress. See the [project guide at the reviewed revision](https://github.com/NVIDIA/kvpress/blob/0c911702741198df6f5120efe9b4302b6969d849/README.md) for setup details.

### Limitations

Decode-time compression is experimental. Compare quality using the same model and context.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/kvpress/blob/0c911702741198df6f5120efe9b4302b6969d849/README.md#L43) to prepare the inputs and arguments for `ExpectedAttentionPress`.
2. Keep the model, input and decoding settings fixed. Save a baseline output before comparing latency and memory use.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/kvpress) snapshot at 2026-12-30T14:29:20Z recorded 1290 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-07](https://github.com/NVIDIA/kvpress/commit/0c911702741198df6f5120efe9b4302b6969d849) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "kvpress",
    "name": "kvpress",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/kvpress",
    "repo_node_id": "R_kgDONLesdg",
    "category": "ai",
    "summary": {
      "zh-CN": "在语言模型预填充阶段压缩键值缓存，比较不同保留比例下的长文问答表现。",
      "en": "Compress attention caches during prefill and compare long-context answers across retention ratios."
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
        "zh-CN": "在语言模型预填充阶段压缩键值缓存，比较不同保留比例下的长文问答表现。",
        "en": "Compress attention caches during prefill and compare long-context answers across retention ratios."
      },
      "source_url": "https://github.com/NVIDIA/kvpress/blob/0c911702741198df6f5120efe9b4302b6969d849/README.md#L43"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/kvpress/commit/0c911702741198df6f5120efe9b4302b6969d849",
        "occurred_at": "2026-12-07T10:35:17Z",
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
        "url": "https://github.com/NVIDIA/kvpress/blob/0c911702741198df6f5120efe9b4302b6969d849/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/kvpress/blob/0c911702741198df6f5120efe9b4302b6969d849/README.md#L43"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/kvpress"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "kv-cache-compression",
        "long-context-inference"
      ],
      "inputs": [
        "text",
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "ExpectedAttentionPress",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/kvpress",
    "stargazers_count": 1290,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/kvpress",
    "repo_node_id": "R_kgDONLesdg",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
