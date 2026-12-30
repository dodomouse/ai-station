# Hy-Memory

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/Hy-Memory](https://github.com/Tencent-Hunyuan/Hy-Memory)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1937 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

提取聊天中的长期偏好，按用户标识召回与当前问题相关的记忆。

### 环境要求

示例环境为 Python, hy-memory 2.0.4, ChromaDB。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/Hy-Memory/blob/adee09a832e0791b1d1e1631cf8393af2186721a/README.md)。

### 使用限制

需配置语言模型和嵌入服务，向量维度必须与嵌入模型一致。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/Hy-Memory/blob/adee09a832e0791b1d1e1631cf8393af2186721a/README.md#L124)，按示例准备输入和参数。入口为 `client.search`。
2. 写入一条可识别的测试事实，在新一轮提问中核对检索结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/Hy-Memory)于 2026-12-30T14:29:14Z 记录 1937 Star，达到 1,000 Star 的收录门槛。[2026-12-24 的提交](https://github.com/Tencent-Hunyuan/Hy-Memory/commit/adee09a832e0791b1d1e1631cf8393af2186721a)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Extract persistent preferences from chat and retrieve memories relevant to a question by user ID.

### Requirements

The example uses Python, hy-memory 2.0.4, ChromaDB. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/Hy-Memory/blob/adee09a832e0791b1d1e1631cf8393af2186721a/README.md) for setup details.

### Limitations

Configure both language and embedding endpoints and match the embedding dimension to the model.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/Hy-Memory/blob/adee09a832e0791b1d1e1631cf8393af2186721a/README.md#L124) to prepare the inputs and arguments for `client.search`.
2. Store a distinctive test fact and check whether a subsequent query retrieves it.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/Hy-Memory) snapshot at 2026-12-30T14:29:14Z recorded 1937 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-24](https://github.com/Tencent-Hunyuan/Hy-Memory/commit/adee09a832e0791b1d1e1631cf8393af2186721a) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "hy-memory",
    "name": "Hy-Memory",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/Hy-Memory",
    "repo_node_id": "R_kgDOVK7UKA",
    "category": "ai",
    "summary": {
      "zh-CN": "提取聊天中的长期偏好，按用户标识召回与当前问题相关的记忆。",
      "en": "Extract persistent preferences from chat and retrieve memories relevant to a question by user ID."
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
        "zh-CN": "提取聊天中的长期偏好，按用户标识召回与当前问题相关的记忆。",
        "en": "Extract persistent preferences from chat and retrieve memories relevant to a question by user ID."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/Hy-Memory/blob/adee09a832e0791b1d1e1631cf8393af2186721a/README.md#L124"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/Hy-Memory/commit/adee09a832e0791b1d1e1631cf8393af2186721a",
        "occurred_at": "2026-12-24T13:53:11Z",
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
        "url": "https://github.com/Tencent-Hunyuan/Hy-Memory/blob/adee09a832e0791b1d1e1631cf8393af2186721a/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/Hy-Memory/blob/adee09a832e0791b1d1e1631cf8393af2186721a/README.md#L124"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/Hy-Memory"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-memory-context",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "conversation-memory",
        "user-scoped-recall"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "client.search",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/Hy-Memory",
    "stargazers_count": 1937,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/Hy-Memory",
    "repo_node_id": "R_kgDOVK7UKA",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
