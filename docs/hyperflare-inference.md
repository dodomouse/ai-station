# hyperflare-inference

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1132 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

检查本机显存预算并启动预编译的模型运行包，提供本地推理服务。

### 环境要求

示例环境为 NVIDIA GPU, Flare, Helios。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/hyperflare-inference/blob/3aaf16e66896e09b74ed522f22af05ad14c7ad52/README.md)。

### 使用限制

运行包必须匹配 GPU 架构、数量和拓扑，普通模型检查点不能直接启动。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/hyperflare-inference/blob/3aaf16e66896e09b74ed522f22af05ad14c7ad52/QUICKSTART.md#L45)，按示例准备输入和参数。入口为 `flare run`。
2. 固定模型、输入与解码参数，保存首轮输出，再比较延迟和内存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/hyperflare-inference)于 2026-12-30T14:29:20Z 记录 1132 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/hyperflare-inference/commit/3aaf16e66896e09b74ed522f22af05ad14c7ad52)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Check device memory budgets and serve a prepared model core through a local inference endpoint.

### Requirements

The example uses NVIDIA GPU, Flare, Helios. See the [project guide at the reviewed revision](https://github.com/NVIDIA/hyperflare-inference/blob/3aaf16e66896e09b74ed522f22af05ad14c7ad52/README.md) for setup details.

### Limitations

Match the prepared core to GPU architecture, count and topology. Raw checkpoints need preparation first.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/hyperflare-inference/blob/3aaf16e66896e09b74ed522f22af05ad14c7ad52/QUICKSTART.md#L45) to prepare the inputs and arguments for `flare run`.
2. Keep the model, input and decoding settings fixed. Save a baseline output before comparing latency and memory use.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/hyperflare-inference) snapshot at 2026-12-30T14:29:20Z recorded 1132 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/hyperflare-inference/commit/3aaf16e66896e09b74ed522f22af05ad14c7ad52) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "hyperflare-inference",
    "name": "hyperflare-inference",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/hyperflare-inference",
    "repo_node_id": "R_kgDOVRNQZA",
    "category": "ai",
    "summary": {
      "zh-CN": "检查本机显存预算并启动预编译的模型运行包，提供本地推理服务。",
      "en": "Check device memory budgets and serve a prepared model core through a local inference endpoint."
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
        "zh-CN": "检查本机显存预算并启动预编译的模型运行包，提供本地推理服务。",
        "en": "Check device memory budgets and serve a prepared model core through a local inference endpoint."
      },
      "source_url": "https://github.com/NVIDIA/hyperflare-inference/blob/3aaf16e66896e09b74ed522f22af05ad14c7ad52/QUICKSTART.md#L45"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/hyperflare-inference/commit/3aaf16e66896e09b74ed522f22af05ad14c7ad52",
        "occurred_at": "2026-12-30T06:17:50Z",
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
        "url": "https://github.com/NVIDIA/hyperflare-inference/blob/3aaf16e66896e09b74ed522f22af05ad14c7ad52/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/hyperflare-inference/blob/3aaf16e66896e09b74ed522f22af05ad14c7ad52/QUICKSTART.md#L45"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/hyperflare-inference"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli",
        "http-api"
      ],
      "capabilities": [
        "local-model-serving",
        "inference-capacity-planning"
      ],
      "inputs": [
        "model-weights",
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "flare run",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/hyperflare-inference",
    "stargazers_count": 1132,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/hyperflare-inference",
    "repo_node_id": "R_kgDOVRNQZA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
