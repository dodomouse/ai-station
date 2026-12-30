# cudnn-frontend

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cudnn-frontend](https://github.com/NVIDIA/cudnn-frontend)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1038 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

把卷积和张量描述组合为 cuDNN 运算图，构建执行计划并运行前向计算。

### 环境要求

示例环境为 Python, cuDNN Frontend, PyTorch, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cudnn-frontend/blob/98e3d0933ae0aaf03e63f28169559732d72b941a/README.md)。

### 使用限制

示例需要可用的 CUDA 设备和匹配的 cuDNN 库，张量布局需与描述符一致。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cudnn-frontend/blob/98e3d0933ae0aaf03e63f28169559732d72b941a/samples/python/00_introduction.ipynb#L228)，按示例准备输入和参数。入口为 `cudnn.pygraph`。
2. 对照框架参考卷积核对输出形状、步幅和数值误差。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cudnn-frontend)于 2026-12-30T14:29:20Z 记录 1038 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/cudnn-frontend/commit/98e3d0933ae0aaf03e63f28169559732d72b941a)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compose tensors and convolutions into cuDNN graphs and build execution plans for forward passes.

### Requirements

The example uses Python, cuDNN Frontend, PyTorch, CUDA. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cudnn-frontend/blob/98e3d0933ae0aaf03e63f28169559732d72b941a/README.md) for setup details.

### Limitations

Use a CUDA device and compatible cuDNN installation. Tensor layouts must match their descriptors.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cudnn-frontend/blob/98e3d0933ae0aaf03e63f28169559732d72b941a/samples/python/00_introduction.ipynb#L228) to prepare the inputs and arguments for `cudnn.pygraph`.
2. Compare output shape, strides and numerical error with a reference convolution.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cudnn-frontend) snapshot at 2026-12-30T14:29:20Z recorded 1038 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/cudnn-frontend/commit/98e3d0933ae0aaf03e63f28169559732d72b941a) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cudnn-frontend",
    "name": "cudnn-frontend",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cudnn-frontend",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzE5OTgzOTI=",
    "category": "ai",
    "summary": {
      "zh-CN": "把卷积和张量描述组合为 cuDNN 运算图，构建执行计划并运行前向计算。",
      "en": "Compose tensors and convolutions into cuDNN graphs and build execution plans for forward passes."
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
        "zh-CN": "把卷积和张量描述组合为 cuDNN 运算图，构建执行计划并运行前向计算。",
        "en": "Compose tensors and convolutions into cuDNN graphs and build execution plans for forward passes."
      },
      "source_url": "https://github.com/NVIDIA/cudnn-frontend/blob/98e3d0933ae0aaf03e63f28169559732d72b941a/samples/python/00_introduction.ipynb#L228"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cudnn-frontend/commit/98e3d0933ae0aaf03e63f28169559732d72b941a",
        "occurred_at": "2026-12-30T12:41:57Z",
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
        "url": "https://github.com/NVIDIA/cudnn-frontend/blob/98e3d0933ae0aaf03e63f28169559732d72b941a/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cudnn-frontend/blob/98e3d0933ae0aaf03e63f28169559732d72b941a/samples/python/00_introduction.ipynb#L228"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cudnn-frontend"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "cudnn-operation-graphs",
        "convolution-inference"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "cudnn.pygraph",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cudnn-frontend",
    "stargazers_count": 1038,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cudnn-frontend",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzE5OTgzOTI=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
