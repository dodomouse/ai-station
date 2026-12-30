# MNN

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/MNN](https://github.com/alibaba/MNN)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 16882 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

在移动设备上加载 MNN 模型，按后端配置建立推理会话并读取输出张量。

### 环境要求

示例环境为 C++, MNN。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/MNN/blob/1a157b24fda192192d6b5a8a880e54e9354fd5a8/README.md)。

### 使用限制

加载文件后还要创建会话，输入形状与算子支持取决于模型和后端。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/MNN/blob/1a157b24fda192192d6b5a8a880e54e9354fd5a8/include/MNN/Interpreter.hpp#L113)，按示例准备输入和参数。入口为 `MNN::Interpreter::createFromFile`。
2. 固定模型、输入与解码参数，保存首轮输出，再比较延迟和内存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/MNN)于 2026-12-30T14:29:16Z 记录 16882 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/alibaba/MNN/commit/1a157b24fda192192d6b5a8a880e54e9354fd5a8)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Load MNN models on mobile devices, create backend-specific sessions and read inference tensors.

### Requirements

The example uses C++, MNN. See the [project guide at the reviewed revision](https://github.com/alibaba/MNN/blob/1a157b24fda192192d6b5a8a880e54e9354fd5a8/README.md) for setup details.

### Limitations

Create a session after loading. Input shapes and operator availability depend on the model and backend.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/MNN/blob/1a157b24fda192192d6b5a8a880e54e9354fd5a8/include/MNN/Interpreter.hpp#L113) to prepare the inputs and arguments for `MNN::Interpreter::createFromFile`.
2. Keep the model, input and decoding settings fixed. Save a baseline output before comparing latency and memory use.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/MNN) snapshot at 2026-12-30T14:29:16Z recorded 16882 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/alibaba/MNN/commit/1a157b24fda192192d6b5a8a880e54e9354fd5a8) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "mnn",
    "name": "MNN",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/MNN",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODE0MzY3OTk=",
    "category": "ai",
    "summary": {
      "zh-CN": "在移动设备上加载 MNN 模型，按后端配置建立推理会话并读取输出张量。",
      "en": "Load MNN models on mobile devices, create backend-specific sessions and read inference tensors."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在移动设备上加载 MNN 模型，按后端配置建立推理会话并读取输出张量。",
        "en": "Load MNN models on mobile devices, create backend-specific sessions and read inference tensors."
      },
      "source_url": "https://github.com/alibaba/MNN/blob/1a157b24fda192192d6b5a8a880e54e9354fd5a8/include/MNN/Interpreter.hpp#L113"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/MNN/commit/1a157b24fda192192d6b5a8a880e54e9354fd5a8",
        "occurred_at": "2026-12-30T11:10:48Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/alibaba/MNN/blob/1a157b24fda192192d6b5a8a880e54e9354fd5a8/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/MNN/blob/1a157b24fda192192d6b5a8a880e54e9354fd5a8/include/MNN/Interpreter.hpp#L113"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/MNN"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "c-cpp-sdk",
        "python-sdk"
      ],
      "capabilities": [
        "mobile-model-inference",
        "session-management"
      ],
      "inputs": [
        "model-weights",
        "image"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "android",
        "ios"
      ],
      "callable_entrypoint": "MNN::Interpreter::createFromFile",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/MNN",
    "stargazers_count": 16882,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/MNN",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODE0MzY3OTk=",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
