# gemma.cpp

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/gemma.cpp](https://github.com/google/gemma.cpp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 7123 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在原生 C++ 环境加载 Gemma 权重，执行本地文本推理。

### 主要功能

- 可从[上游文档](https://github.com/google/gemma.cpp/blob/3ed403e28707c0e3eb5f48b0e487b63a446d8e2e/README.md)了解命令行、C/C++接口。
- **输入与输出**　模型权重 / 自然语言指令 → 文本

### 环境要求

示例使用 C++ + CMake + Gemma weights。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`./gemma --weights`](https://github.com/google/gemma.cpp/blob/3ed403e28707c0e3eb5f48b0e487b63a446d8e2e/README.md#L288) 核对所需文件和配置。
2. 用一个短输入核对输出格式，再换成实际任务。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/gemma.cpp) 在 2026-12-30T14:29:23Z 记录了 7123 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-27T16:22:08Z · issue](https://github.com/google/gemma.cpp/issues/1140)。

本次为文档复核，未安装或运行上游项目。

## English

Load Gemma weights in C++ and generate text locally.

### Features

- [Upstream reference](https://github.com/google/gemma.cpp/blob/3ed403e28707c0e3eb5f48b0e487b63a446d8e2e/README.md) · CLI, C/C++ SDK
- **Inputs and outputs**　weights / prompts → text

### Requirements

The example uses C++ + CMake + Gemma weights.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`./gemma --weights`](https://github.com/google/gemma.cpp/blob/3ed403e28707c0e3eb5f48b0e487b63a446d8e2e/README.md#L288) and check the settings for that revision.
2. Check the response format on a short input before using real data.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/gemma.cpp) recorded 7123 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-27T16:22:08Z](https://github.com/google/gemma.cpp/issues/1140).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gemma-cpp",
    "name": "gemma.cpp",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/gemma.cpp",
    "repo_node_id": "R_kgDOLRntEg",
    "category": "ai",
    "summary": {
      "zh-CN": "在原生 C++ 环境加载 Gemma 权重，执行本地文本推理。",
      "en": "Load Gemma weights in C++ and generate text locally."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在原生 C++ 环境加载 Gemma 权重，执行本地文本推理。上游示例或接入说明见 ./gemma --weights。",
        "en": "Load Gemma weights in C++ and generate text locally. See ./gemma --weights in the upstream reference."
      },
      "source_url": "https://github.com/google/gemma.cpp/blob/3ed403e28707c0e3eb5f48b0e487b63a446d8e2e/README.md#L288"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/google/gemma.cpp/issues/1140",
        "occurred_at": "2026-12-27T16:22:08Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google/gemma.cpp/blob/3ed403e28707c0e3eb5f48b0e487b63a446d8e2e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/gemma.cpp/blob/3ed403e28707c0e3eb5f48b0e487b63a446d8e2e/README.md#L288"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/gemma.cpp"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "load-gemma-weights-c-generate-text-locally",
        "language-model-inference"
      ],
      "inputs": [
        "model-weights",
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/gemma.cpp",
    "repo_node_id": "R_kgDOLRntEg",
    "stargazers_count": 7123,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/gemma.cpp"
  }
}
```

</details>
