# MInference

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/MInference](https://github.com/microsoft/MInference)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1233 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

对长上下文应用稀疏注意力，减少模型预填充计算量。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/MInference/blob/eaa226e211caf3ae2d523e5abc3805b354b2770f/README.md)了解Python接口。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Python + MInference。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`pip install minference`](https://github.com/microsoft/MInference/blob/eaa226e211caf3ae2d523e5abc3805b354b2770f/README.md#L76) 核对所需文件和配置。
2. 固定模型和输入长度，对比预填充耗时与输出质量。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/MInference) 在 2026-12-30T14:30:54Z 记录了 1233 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-18T09:14:20Z · commit](https://github.com/microsoft/MInference/commit/eaa226e211caf3ae2d523e5abc3805b354b2770f)。

本次为文档复核，未安装或运行上游项目。

## English

Apply sparse attention to long contexts and reduce model prefill computation.

### Features

- [Upstream reference](https://github.com/microsoft/MInference/blob/eaa226e211caf3ae2d523e5abc3805b354b2770f/README.md) · Python SDK
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Python + MInference.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`pip install minference`](https://github.com/microsoft/MInference/blob/eaa226e211caf3ae2d523e5abc3805b354b2770f/README.md#L76) and check the settings for that revision.
2. Hold model and context length constant and compare prefill latency and output quality.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/MInference) recorded 1233 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-18T09:14:20Z](https://github.com/microsoft/MInference/commit/eaa226e211caf3ae2d523e5abc3805b354b2770f).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "minference",
    "name": "MInference",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/MInference",
    "repo_node_id": "R_kgDOL_GXJw",
    "category": "ai",
    "summary": {
      "zh-CN": "对长上下文应用稀疏注意力，减少模型预填充计算量。",
      "en": "Apply sparse attention to long contexts and reduce model prefill computation."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "对长上下文应用稀疏注意力，减少模型预填充计算量。上游示例或接入说明见 pip install minference。",
        "en": "Apply sparse attention to long contexts and reduce model prefill computation. See pip install minference in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/MInference/blob/eaa226e211caf3ae2d523e5abc3805b354b2770f/README.md#L76"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/MInference/commit/eaa226e211caf3ae2d523e5abc3805b354b2770f",
        "occurred_at": "2026-11-18T09:14:20Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/MInference/blob/eaa226e211caf3ae2d523e5abc3805b354b2770f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/MInference/blob/eaa226e211caf3ae2d523e5abc3805b354b2770f/README.md#L76"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/MInference"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "apply-sparse-attention-long-contexts-reduce-model-prefill-computation",
        "language-model-inference"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install minference"
    }
  },
  "snapshot": {
    "full_name": "microsoft/MInference",
    "repo_node_id": "R_kgDOL_GXJw",
    "stargazers_count": 1233,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/MInference"
  }
}
```

</details>
