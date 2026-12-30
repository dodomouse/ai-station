# GenerativeAIExamples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/GenerativeAIExamples](https://github.com/NVIDIA/GenerativeAIExamples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4262 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

搭建本地文档检索问答示例，在网页中验证模型如何利用检索内容回答问题。

### 环境要求

示例环境为 Docker Compose, NVIDIA NIM, LangChain。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/GenerativeAIExamples/blob/20729c2b259be8f6b5425f800528c7a96fa1ccb1/README.md)。

### 使用限制

需进入 RAG/examples/basic_rag/langchain 目录并准备 NIM 服务所需资源。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/GenerativeAIExamples/blob/20729c2b259be8f6b5425f800528c7a96fa1ccb1/README.md#L112)，按示例准备输入和参数。入口为 `docker compose up -d --build`。
2. 选一个有参考答案的样本，保存逐项判定及分数，再检查汇总结果。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/GenerativeAIExamples)于 2026-12-30T14:29:20Z 记录 4262 Star，达到 1,000 Star 的收录门槛。[2026-12-07 的提交](https://github.com/NVIDIA/GenerativeAIExamples/commit/20729c2b259be8f6b5425f800528c7a96fa1ccb1)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Build a local document QA pipeline and inspect retrieval-grounded answers in a browser.

### Requirements

The example uses Docker Compose, NVIDIA NIM, LangChain. See the [project guide at the reviewed revision](https://github.com/NVIDIA/GenerativeAIExamples/blob/20729c2b259be8f6b5425f800528c7a96fa1ccb1/README.md) for setup details.

### Limitations

Use the RAG/examples/basic_rag/langchain directory and provision the resources for local NIM services.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/GenerativeAIExamples/blob/20729c2b259be8f6b5425f800528c7a96fa1ccb1/README.md#L112) to prepare the inputs and arguments for `docker compose up -d --build`.
2. Start with a labeled case. Inspect its individual verdict and score before interpreting an aggregate.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/GenerativeAIExamples) snapshot at 2026-12-30T14:29:20Z recorded 4262 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-07](https://github.com/NVIDIA/GenerativeAIExamples/commit/20729c2b259be8f6b5425f800528c7a96fa1ccb1) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "generativeaiexamples",
    "name": "GenerativeAIExamples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/GenerativeAIExamples",
    "repo_node_id": "R_kgDOKieVmA",
    "category": "ai",
    "summary": {
      "zh-CN": "搭建本地文档检索问答示例，在网页中验证模型如何利用检索内容回答问题。",
      "en": "Build a local document QA pipeline and inspect retrieval-grounded answers in a browser."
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
        "zh-CN": "搭建本地文档检索问答示例，在网页中验证模型如何利用检索内容回答问题。",
        "en": "Build a local document QA pipeline and inspect retrieval-grounded answers in a browser."
      },
      "source_url": "https://github.com/NVIDIA/GenerativeAIExamples/blob/20729c2b259be8f6b5425f800528c7a96fa1ccb1/README.md#L112"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/GenerativeAIExamples/commit/20729c2b259be8f6b5425f800528c7a96fa1ccb1",
        "occurred_at": "2026-12-07T16:39:19Z",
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
        "url": "https://github.com/NVIDIA/GenerativeAIExamples/blob/20729c2b259be8f6b5425f800528c7a96fa1ccb1/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/GenerativeAIExamples/blob/20729c2b259be8f6b5425f800528c7a96fa1ccb1/README.md#L112"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/GenerativeAIExamples"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "docker-service",
        "web-ui"
      ],
      "capabilities": [
        "retrieval-augmented-generation",
        "rag-playground"
      ],
      "inputs": [
        "pdf-document",
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "docker",
        "cuda-gpu"
      ],
      "callable_entrypoint": "docker compose up -d --build",
      "constraints": [
        "requires-docker"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/GenerativeAIExamples",
    "stargazers_count": 4262,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/GenerativeAIExamples",
    "repo_node_id": "R_kgDOKieVmA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
