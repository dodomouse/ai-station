# XNNPACK

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/XNNPACK](https://github.com/google/XNNPACK)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2557 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

为机器学习框架接入优化算子，在多种处理器上加速神经网络推理。

### 主要功能

- 可从[上游文档](https://github.com/google/XNNPACK/blob/3203f18a7912277d0da7d35f455fd3fbd2561315/include/xnnpack.h)了解C/C++接口。
- **输入与输出**　向量 → 向量

### 环境要求

示例使用 C/C++ + XNNPACK。

### 使用限制

面向框架集成，需要上层运行时管理模型加载和算子调度。

### 开始使用

1. 参照 [`xnn_initialize`](https://github.com/google/XNNPACK/blob/3203f18a7912277d0da7d35f455fd3fbd2561315/include/xnnpack.h#L227) 核对所需文件和配置。
2. 在框架测试中初始化算子库，将小张量结果与参考后端进行比较。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/XNNPACK) 在 2026-12-30T14:30:46Z 记录了 2557 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T04:43:44Z · commit](https://github.com/google/XNNPACK/commit/3203f18a7912277d0da7d35f455fd3fbd2561315)。

本次为文档复核，未安装或运行上游项目。

## English

Integrate optimized neural inference operators across processor architectures.

### Features

- [Upstream reference](https://github.com/google/XNNPACK/blob/3203f18a7912277d0da7d35f455fd3fbd2561315/include/xnnpack.h) · C/C++ SDK
- **Inputs and outputs**　vectors → vectors

### Requirements

The example uses C/C++ + XNNPACK.

### Limitations

Framework integrations need a runtime for model loading and operator scheduling.

### Getting started

1. Open the upstream instructions at [`xnn_initialize`](https://github.com/google/XNNPACK/blob/3203f18a7912277d0da7d35f455fd3fbd2561315/include/xnnpack.h#L227) and check the settings for that revision.
2. Initialize the operator library in a framework test and compare small tensor outputs with a reference backend.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/XNNPACK) recorded 2557 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T04:43:44Z](https://github.com/google/XNNPACK/commit/3203f18a7912277d0da7d35f455fd3fbd2561315).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "xnnpack",
    "name": "XNNPACK",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/XNNPACK",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDgzNjQxMjg=",
    "category": "ai",
    "summary": {
      "zh-CN": "为机器学习框架接入优化算子，在多种处理器上加速神经网络推理。",
      "en": "Integrate optimized neural inference operators across processor architectures."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为机器学习框架接入优化算子，在多种处理器上加速神经网络推理。上游示例或接入说明见 xnn_initialize。",
        "en": "Integrate optimized neural inference operators across processor architectures. See xnn_initialize in the upstream reference."
      },
      "source_url": "https://github.com/google/XNNPACK/blob/3203f18a7912277d0da7d35f455fd3fbd2561315/include/xnnpack.h#L227"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/XNNPACK/commit/3203f18a7912277d0da7d35f455fd3fbd2561315",
        "occurred_at": "2026-12-30T04:43:44Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/XNNPACK/blob/3203f18a7912277d0da7d35f455fd3fbd2561315/include/xnnpack.h"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/XNNPACK/blob/3203f18a7912277d0da7d35f455fd3fbd2561315/include/xnnpack.h#L227"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/XNNPACK"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "integrate-optimized-neural-inference-operators-across-processor-architectur",
        "language-model-inference"
      ],
      "inputs": [
        "vector-embedding"
      ],
      "outputs": [
        "vector-embedding"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/XNNPACK",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDgzNjQxMjg=",
    "stargazers_count": 2557,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/XNNPACK"
  }
}
```

</details>
