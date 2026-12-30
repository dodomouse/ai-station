# ms-swift

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[modelscope/ms-swift](https://github.com/modelscope/ms-swift)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 16394 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

用统一命令行微调、部署和评测语言及多模态模型，加载检查点验证输出。

### 环境要求

示例环境为 Python, ms-swift。安装与配置参见[对应版本的项目说明](https://github.com/modelscope/ms-swift/blob/3e34a17f18b84ed87152bb7f01430e8b723c1e38/README.md)。

### 使用限制

推理需提供模型标识或检查点，远程模式另需可用服务。

### 开始使用

1. 打开[上游用法](https://github.com/modelscope/ms-swift/blob/3e34a17f18b84ed87152bb7f01430e8b723c1e38/README.md#L101)，按示例准备输入和参数。入口为 `swift infer`。
2. 在同一验证集上对比微调检查点与基础模型的输出。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/modelscope/ms-swift)于 2026-12-30T14:29:16Z 记录 16394 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/modelscope/ms-swift/commit/3e34a17f18b84ed87152bb7f01430e8b723c1e38)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Fine-tune, serve and evaluate language and multimodal models with a shared CLI for checkpoint inspection.

### Requirements

The example uses Python, ms-swift. See the [project guide at the reviewed revision](https://github.com/modelscope/ms-swift/blob/3e34a17f18b84ed87152bb7f01430e8b723c1e38/README.md) for setup details.

### Limitations

Specify a model ID or checkpoint for inference. Remote mode requires an accessible service.

### Getting started

1. Follow the [upstream example](https://github.com/modelscope/ms-swift/blob/3e34a17f18b84ed87152bb7f01430e8b723c1e38/README.md#L101) to prepare the inputs and arguments for `swift infer`.
2. Compare the tuned checkpoint with the base model on one validation set.

### Review and sources

The [GitHub API](https://api.github.com/repos/modelscope/ms-swift) snapshot at 2026-12-30T14:29:16Z recorded 16394 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/modelscope/ms-swift/commit/3e34a17f18b84ed87152bb7f01430e8b723c1e38) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "ms-swift",
    "name": "ms-swift",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "modelscope/ms-swift",
    "repo_node_id": "R_kgDOKCN3PA",
    "category": "ai",
    "summary": {
      "zh-CN": "用统一命令行微调、部署和评测语言及多模态模型，加载检查点验证输出。",
      "en": "Fine-tune, serve and evaluate language and multimodal models with a shared CLI for checkpoint inspection."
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
        "zh-CN": "用统一命令行微调、部署和评测语言及多模态模型，加载检查点验证输出。",
        "en": "Fine-tune, serve and evaluate language and multimodal models with a shared CLI for checkpoint inspection."
      },
      "source_url": "https://github.com/modelscope/ms-swift/blob/3e34a17f18b84ed87152bb7f01430e8b723c1e38/README.md#L101"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/modelscope/ms-swift/commit/3e34a17f18b84ed87152bb7f01430e8b723c1e38",
        "occurred_at": "2026-12-30T11:18:38Z",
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
        "url": "https://github.com/modelscope/ms-swift/blob/3e34a17f18b84ed87152bb7f01430e8b723c1e38/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/modelscope/ms-swift/blob/3e34a17f18b84ed87152bb7f01430e8b723c1e38/README.md#L101"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/modelscope/ms-swift"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "model-fine-tuning",
        "model-evaluation"
      ],
      "inputs": [
        "model-weights",
        "text"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "swift infer",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "modelscope/ms-swift",
    "stargazers_count": 16394,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/modelscope/ms-swift",
    "repo_node_id": "R_kgDOKCN3PA",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
