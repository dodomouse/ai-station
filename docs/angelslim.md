# AngelSlim

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/AngelSlim](https://github.com/Tencent/AngelSlim)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1879 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

用训练后量化将语言模型转换为动态 FP8 权重并保存压缩结果。

### 环境要求

示例环境为 Python, AngelSlim, Qwen3-1.7B。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/AngelSlim/blob/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae/README.md)。

### 使用限制

先初始化模型和 PTQ 压缩器，部署时还需核对推理后端支持的量化格式。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/AngelSlim/blob/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae/README.md#L340)，按示例准备输入和参数。入口为 `slim_engine.run()`。
2. 对照同一批提示，比较压缩前后的回答和显存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/AngelSlim)于 2026-12-30T14:29:14Z 记录 1879 Star，达到 1,000 Star 的收录门槛。[2026-12-28 的提交](https://github.com/Tencent/AngelSlim/commit/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Apply dynamic FP8 post-training quantization to a language model and save the compressed checkpoint.

### Requirements

The example uses Python, AngelSlim, Qwen3-1.7B. See the [project guide at the reviewed revision](https://github.com/Tencent/AngelSlim/blob/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae/README.md) for setup details.

### Limitations

Initialize the model and PTQ compressor first. Check the target runtime for support of the quantized format.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/AngelSlim/blob/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae/README.md#L340) to prepare the inputs and arguments for `slim_engine.run()`.
2. Compare responses and memory usage on identical prompts before and after compression.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/AngelSlim) snapshot at 2026-12-30T14:29:14Z recorded 1879 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-28](https://github.com/Tencent/AngelSlim/commit/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "angelslim",
    "name": "AngelSlim",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/AngelSlim",
    "repo_node_id": "R_kgDOPGiuzg",
    "category": "ai",
    "summary": {
      "zh-CN": "用训练后量化将语言模型转换为动态 FP8 权重并保存压缩结果。",
      "en": "Apply dynamic FP8 post-training quantization to a language model and save the compressed checkpoint."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用训练后量化将语言模型转换为动态 FP8 权重并保存压缩结果。",
        "en": "Apply dynamic FP8 post-training quantization to a language model and save the compressed checkpoint."
      },
      "source_url": "https://github.com/Tencent/AngelSlim/blob/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae/README.md#L340"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/AngelSlim/commit/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae",
        "occurred_at": "2026-12-28T13:20:15Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent/AngelSlim/blob/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/AngelSlim/blob/4f5509bb43aeec08805ab38fc6ab57b2dce2a1ae/README.md#L340"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/AngelSlim"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "post-training-quantization",
        "fp8-compression"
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
      "callable_entrypoint": "slim_engine.run()",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/AngelSlim",
    "stargazers_count": 1879,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/AngelSlim",
    "repo_node_id": "R_kgDOPGiuzg",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
