# TensorRT

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/TensorRT](https://github.com/NVIDIA/TensorRT)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 13562 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

将 ONNX 网络构建为 GPU 推理引擎，测量吞吐量和延迟。

### 环境要求

示例环境为 TensorRT, CUDA, trtexec。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/TensorRT/blob/6a80822b2d23e938587036385c6b38f2efae0629/README.md)。

### 使用限制

trtexec 默认生成随机输入，核对业务输出时应通过 --loadInputs 提供真实样本。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/TensorRT/blob/6a80822b2d23e938587036385c6b38f2efae0629/samples/trtexec/README.md#L50)，按示例准备输入和参数。入口为 `./trtexec --onnx=model.onnx`。
2. 固定模型、输入与解码参数，保存首轮输出，再比较延迟和内存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/TensorRT)于 2026-12-30T14:29:20Z 记录 13562 Star，达到 1,000 Star 的收录门槛。[2026-12-28 的提交](https://github.com/NVIDIA/TensorRT/commit/6a80822b2d23e938587036385c6b38f2efae0629)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Build GPU inference engines from ONNX networks and measure throughput and latency.

### Requirements

The example uses TensorRT, CUDA, trtexec. See the [project guide at the reviewed revision](https://github.com/NVIDIA/TensorRT/blob/6a80822b2d23e938587036385c6b38f2efae0629/README.md) for setup details.

### Limitations

trtexec defaults to random inputs. Supply representative data with --loadInputs to check outputs.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/TensorRT/blob/6a80822b2d23e938587036385c6b38f2efae0629/samples/trtexec/README.md#L50) to prepare the inputs and arguments for `./trtexec --onnx=model.onnx`.
2. Keep the model, input and decoding settings fixed. Save a baseline output before comparing latency and memory use.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/TensorRT) snapshot at 2026-12-30T14:29:20Z recorded 13562 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-28](https://github.com/NVIDIA/TensorRT/commit/6a80822b2d23e938587036385c6b38f2efae0629) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "tensorrt",
    "name": "TensorRT",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/TensorRT",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODQ2NTczMjg=",
    "category": "ai",
    "summary": {
      "zh-CN": "将 ONNX 网络构建为 GPU 推理引擎，测量吞吐量和延迟。",
      "en": "Build GPU inference engines from ONNX networks and measure throughput and latency."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:50Z",
        "en": "2026-12-30T14:46:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将 ONNX 网络构建为 GPU 推理引擎，测量吞吐量和延迟。",
        "en": "Build GPU inference engines from ONNX networks and measure throughput and latency."
      },
      "source_url": "https://github.com/NVIDIA/TensorRT/blob/6a80822b2d23e938587036385c6b38f2efae0629/samples/trtexec/README.md#L50"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/TensorRT/commit/6a80822b2d23e938587036385c6b38f2efae0629",
        "occurred_at": "2026-12-28T18:49:58Z",
        "reviewed_at": "2026-12-30T14:46:50Z",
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
        "url": "https://github.com/NVIDIA/TensorRT/blob/6a80822b2d23e938587036385c6b38f2efae0629/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/TensorRT/blob/6a80822b2d23e938587036385c6b38f2efae0629/samples/trtexec/README.md#L50"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/TensorRT"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "inference-engine-building",
        "onnx-benchmarking"
      ],
      "inputs": [
        "model-weights",
        "firmware-binary"
      ],
      "outputs": [
        "firmware-binary",
        "system-metrics"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "./trtexec --onnx=model.onnx",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/TensorRT",
    "stargazers_count": 13562,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/TensorRT",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODQ2NTczMjg=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
