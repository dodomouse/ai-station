# PaddleFormers

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PaddlePaddle/PaddleFormers](https://github.com/PaddlePaddle/PaddleFormers)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 12957 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:13Z |

## 中文

### 主要功能

用统一的分词器和因果语言模型接口加载预训练权重，生成文本续写。

### 环境要求

示例环境为 PaddleFormers, PaddlePaddle, Qwen3-0.6B-Base。安装与配置参见[对应版本的项目说明](https://github.com/PaddlePaddle/PaddleFormers/blob/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7/README.md)。

### 使用限制

示例以 bfloat16 加载基础模型，设备需支持所选精度，分词器要与权重一致。

### 开始使用

1. 打开[上游用法](https://github.com/PaddlePaddle/PaddleFormers/blob/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7/README.md#L410)，按示例准备输入和参数。入口为 `model.generate`。
2. 固定模型、输入与解码参数，保存首轮输出，再比较延迟和内存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/PaddlePaddle/PaddleFormers)于 2026-12-30T14:29:13Z 记录 12957 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/PaddlePaddle/PaddleFormers/commit/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Load pretrained weights with matching tokenizer and causal language model interfaces to generate continuations.

### Requirements

The example uses PaddleFormers, PaddlePaddle, Qwen3-0.6B-Base. See the [project guide at the reviewed revision](https://github.com/PaddlePaddle/PaddleFormers/blob/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7/README.md) for setup details.

### Limitations

The example loads a base model in bfloat16. Match the tokenizer to the weights and the precision to the device.

### Getting started

1. Follow the [upstream example](https://github.com/PaddlePaddle/PaddleFormers/blob/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7/README.md#L410) to prepare the inputs and arguments for `model.generate`.
2. Keep the model, input and decoding settings fixed. Save a baseline output before comparing latency and memory use.

### Review and sources

The [GitHub API](https://api.github.com/repos/PaddlePaddle/PaddleFormers) snapshot at 2026-12-30T14:29:13Z recorded 12957 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/PaddlePaddle/PaddleFormers/commit/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "paddleformers",
    "name": "PaddleFormers",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "PaddlePaddle/PaddleFormers",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjI2NzI1Nzc=",
    "category": "ai",
    "summary": {
      "zh-CN": "用统一的分词器和因果语言模型接口加载预训练权重，生成文本续写。",
      "en": "Load pretrained weights with matching tokenizer and causal language model interfaces to generate continuations."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用统一的分词器和因果语言模型接口加载预训练权重，生成文本续写。",
        "en": "Load pretrained weights with matching tokenizer and causal language model interfaces to generate continuations."
      },
      "source_url": "https://github.com/PaddlePaddle/PaddleFormers/blob/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7/README.md#L410"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PaddlePaddle/PaddleFormers/commit/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7",
        "occurred_at": "2026-12-30T07:02:04Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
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
        "url": "https://github.com/PaddlePaddle/PaddleFormers/blob/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/PaddlePaddle/PaddleFormers/blob/39bb612b1c970c6f5d4ea523cf42a2b733d6cac7/README.md#L410"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/PaddlePaddle/PaddleFormers"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "text-generation",
        "model-tokenization"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "model.generate",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "PaddlePaddle/PaddleFormers",
    "stargazers_count": 12957,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/PaddlePaddle/PaddleFormers",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjI2NzI1Nzc=",
    "last_success_at": "2026-12-30T14:29:13Z"
  }
}
```

</details>
