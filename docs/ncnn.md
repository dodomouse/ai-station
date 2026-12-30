# ncnn

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/ncnn](https://github.com/Tencent/ncnn)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 24342 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

将 PyTorch 网络转换为 ncnn 模型，在移动端 CPU 或 Vulkan GPU 上执行推理。

### 环境要求

示例环境为 Python, ncnn, pnnx。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/ncnn/blob/660ad009149cccbf2500554630260defcd7cf86e/README.md)。

### 使用限制

推理示例须加载配套的参数和权重文件，输入预处理要与转换前一致。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/ncnn/blob/660ad009149cccbf2500554630260defcd7cf86e/README.md#L88)，按示例准备输入和参数。入口为 `import ncnn`。
2. 固定模型、输入与解码参数，保存首轮输出，再比较延迟和内存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/ncnn)于 2026-12-30T14:29:14Z 记录 24342 Star，达到 1,000 Star 的收录门槛。[2026-12-27 的提交](https://github.com/Tencent/ncnn/commit/660ad009149cccbf2500554630260defcd7cf86e)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Convert PyTorch networks to ncnn and run inference on mobile CPUs or Vulkan GPUs.

### Requirements

The example uses Python, ncnn, pnnx. See the [project guide at the reviewed revision](https://github.com/Tencent/ncnn/blob/660ad009149cccbf2500554630260defcd7cf86e/README.md) for setup details.

### Limitations

Load matching parameter and weight files and preserve the original input preprocessing.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/ncnn/blob/660ad009149cccbf2500554630260defcd7cf86e/README.md#L88) to prepare the inputs and arguments for `import ncnn`.
2. Keep the model, input and decoding settings fixed. Save a baseline output before comparing latency and memory use.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/ncnn) snapshot at 2026-12-30T14:29:14Z recorded 24342 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-27](https://github.com/Tencent/ncnn/commit/660ad009149cccbf2500554630260defcd7cf86e) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "ncnn",
    "name": "ncnn",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/ncnn",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NTg3OTQyNg==",
    "category": "ai",
    "summary": {
      "zh-CN": "将 PyTorch 网络转换为 ncnn 模型，在移动端 CPU 或 Vulkan GPU 上执行推理。",
      "en": "Convert PyTorch networks to ncnn and run inference on mobile CPUs or Vulkan GPUs."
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
        "zh-CN": "将 PyTorch 网络转换为 ncnn 模型，在移动端 CPU 或 Vulkan GPU 上执行推理。",
        "en": "Convert PyTorch networks to ncnn and run inference on mobile CPUs or Vulkan GPUs."
      },
      "source_url": "https://github.com/Tencent/ncnn/blob/660ad009149cccbf2500554630260defcd7cf86e/README.md#L88"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/ncnn/commit/660ad009149cccbf2500554630260defcd7cf86e",
        "occurred_at": "2026-12-27T13:06:56Z",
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
        "url": "https://github.com/Tencent/ncnn/blob/660ad009149cccbf2500554630260defcd7cf86e/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/ncnn/blob/660ad009149cccbf2500554630260defcd7cf86e/README.md#L88"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/ncnn"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "c-cpp-sdk",
        "python-sdk"
      ],
      "capabilities": [
        "mobile-inference",
        "model-conversion"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "android",
        "ios",
        "cross-platform"
      ],
      "callable_entrypoint": "import ncnn",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/ncnn",
    "stargazers_count": 24342,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/ncnn",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NTg3OTQyNg==",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
