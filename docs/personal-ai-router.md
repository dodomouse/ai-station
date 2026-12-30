# Personal-AI-Router

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/Personal-AI-Router](https://github.com/NVIDIA/Personal-AI-Router)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1870 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

发现局域网中的推理节点，根据模型可用性和负载把独立请求转发到合适的机器。

### 环境要求

示例环境为 NVIDIA PAIR, HTTP。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/Personal-AI-Router/blob/b76ecd19dbf1454b0a090e27f479e4c171970d78/README.md)。

### 使用限制

每次请求只交给一台机器，多个节点的显存不能合并来加载同一模型。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/Personal-AI-Router/blob/b76ecd19dbf1454b0a090e27f479e4c171970d78/README.md#L133)，按示例准备输入和参数。入口为 `POST /v1/chat/completions`。
2. 固定模型、输入与解码参数，保存首轮输出，再比较延迟和内存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/Personal-AI-Router)于 2026-12-30T14:29:20Z 记录 1870 Star，达到 1,000 Star 的收录门槛。[2026-12-28 的提交](https://github.com/NVIDIA/Personal-AI-Router/commit/b76ecd19dbf1454b0a090e27f479e4c171970d78)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Discover local inference nodes and route individual requests by available models and current load.

### Requirements

The example uses NVIDIA PAIR, HTTP. See the [project guide at the reviewed revision](https://github.com/NVIDIA/Personal-AI-Router/blob/b76ecd19dbf1454b0a090e27f479e4c171970d78/README.md) for setup details.

### Limitations

One node handles each request. Available memory cannot be pooled across machines for one model.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/Personal-AI-Router/blob/b76ecd19dbf1454b0a090e27f479e4c171970d78/README.md#L133) to prepare the inputs and arguments for `POST /v1/chat/completions`.
2. Keep the model, input and decoding settings fixed. Save a baseline output before comparing latency and memory use.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/Personal-AI-Router) snapshot at 2026-12-30T14:29:20Z recorded 1870 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-28](https://github.com/NVIDIA/Personal-AI-Router/commit/b76ecd19dbf1454b0a090e27f479e4c171970d78) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "personal-ai-router",
    "name": "Personal-AI-Router",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/Personal-AI-Router",
    "repo_node_id": "R_kgDOTL6qVg",
    "category": "ai",
    "summary": {
      "zh-CN": "发现局域网中的推理节点，根据模型可用性和负载把独立请求转发到合适的机器。",
      "en": "Discover local inference nodes and route individual requests by available models and current load."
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
        "zh-CN": "发现局域网中的推理节点，根据模型可用性和负载把独立请求转发到合适的机器。",
        "en": "Discover local inference nodes and route individual requests by available models and current load."
      },
      "source_url": "https://github.com/NVIDIA/Personal-AI-Router/blob/b76ecd19dbf1454b0a090e27f479e4c171970d78/README.md#L133"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/Personal-AI-Router/commit/b76ecd19dbf1454b0a090e27f479e4c171970d78",
        "occurred_at": "2026-12-28T17:04:17Z",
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
        "url": "https://github.com/NVIDIA/Personal-AI-Router/blob/b76ecd19dbf1454b0a090e27f479e4c171970d78/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/Personal-AI-Router/blob/b76ecd19dbf1454b0a090e27f479e4c171970d78/README.md#L133"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/Personal-AI-Router"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "http-api",
        "desktop-app"
      ],
      "capabilities": [
        "local-inference-routing",
        "node-discovery"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "POST /v1/chat/completions",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/Personal-AI-Router",
    "stargazers_count": 1870,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/Personal-AI-Router",
    "repo_node_id": "R_kgDOTL6qVg",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
