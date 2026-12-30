# deep-learning-containers

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/deep-learning-containers](https://github.com/aws/deep-learning-containers)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1216 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

使用预构建深度学习容器启动 vLLM 服务，向模型发送推理请求。

### 主要功能

- 可从[上游文档](https://github.com/aws/deep-learning-containers/blob/405aa353931954688a8db72cdc5a9334eb1bfe8c/README.md)了解Docker服务、HTTP接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Docker + NVIDIA GPU + vLLM。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`public.ecr.aws/deep-learning-containers/vllm:server-cuda`](https://github.com/aws/deep-learning-containers/blob/405aa353931954688a8db72cdc5a9334eb1bfe8c/README.md#L45) 核对所需文件和配置。
2. 用一个短输入核对输出格式，再换成实际任务。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/deep-learning-containers) 在 2026-12-30T14:29:18Z 记录了 1216 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T23:44:33Z · commit](https://github.com/aws/deep-learning-containers/commit/405aa353931954688a8db72cdc5a9334eb1bfe8c)。

本次为文档复核，未安装或运行上游项目。

## English

Start vLLM with prebuilt deep learning containers and submit inference requests.

### Features

- [Upstream reference](https://github.com/aws/deep-learning-containers/blob/405aa353931954688a8db72cdc5a9334eb1bfe8c/README.md) · Docker service, HTTP API
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Docker + NVIDIA GPU + vLLM.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`public.ecr.aws/deep-learning-containers/vllm:server-cuda`](https://github.com/aws/deep-learning-containers/blob/405aa353931954688a8db72cdc5a9334eb1bfe8c/README.md#L45) and check the settings for that revision.
2. Check the response format on a short input before using real data.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/deep-learning-containers) recorded 1216 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T23:44:33Z](https://github.com/aws/deep-learning-containers/commit/405aa353931954688a8db72cdc5a9334eb1bfe8c).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "deep-learning-containers",
    "name": "deep-learning-containers",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/deep-learning-containers",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzQ2MzQxNjQ=",
    "category": "ai",
    "summary": {
      "zh-CN": "使用预构建深度学习容器启动 vLLM 服务，向模型发送推理请求。",
      "en": "Start vLLM with prebuilt deep learning containers and submit inference requests."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "使用预构建深度学习容器启动 vLLM 服务，向模型发送推理请求。上游示例或接入说明见 public.ecr.aws/deep-learning-containers/vllm:server-cuda。",
        "en": "Start vLLM with prebuilt deep learning containers and submit inference requests. See public.ecr.aws/deep-learning-containers/vllm:server-cuda in the upstream reference."
      },
      "source_url": "https://github.com/aws/deep-learning-containers/blob/405aa353931954688a8db72cdc5a9334eb1bfe8c/README.md#L45"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/deep-learning-containers/commit/405aa353931954688a8db72cdc5a9334eb1bfe8c",
        "occurred_at": "2026-12-29T23:44:33Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/aws/deep-learning-containers/blob/405aa353931954688a8db72cdc5a9334eb1bfe8c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/deep-learning-containers/blob/405aa353931954688a8db72cdc5a9334eb1bfe8c/README.md#L45"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/deep-learning-containers"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "docker-service",
        "http-api"
      ],
      "capabilities": [
        "start-vllm-prebuilt-deep-learning-containers-submit-inference-requests",
        "language-model-inference"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu",
        "docker"
      ],
      "constraints": [
        "requires-gpu",
        "requires-docker"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/deep-learning-containers",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzQ2MzQxNjQ=",
    "stargazers_count": 1216,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/deep-learning-containers"
  }
}
```

</details>
