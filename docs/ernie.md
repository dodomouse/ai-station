# ERNIE

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 7740 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:13Z |

## 中文

### 主要功能

用 FastDeploy 离线运行 ERNIE 4.5，通过温度和 top-p 控制回答采样。

### 环境要求

示例环境为 Python, FastDeploy, baidu/ERNIE-4.5-0.3B-Paddle。安装与配置参见[对应版本的项目说明](https://github.com/PaddlePaddle/ERNIE/blob/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe/README.md)。

### 使用限制

此例使用 Paddle 版检查点，将最大序列长度设为 32768，其他权重需核对后端配置。

### 开始使用

1. 打开[上游用法](https://github.com/PaddlePaddle/ERNIE/blob/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe/README.md#L251)，按示例准备输入和参数。入口为 `llm.generate`。
2. 固定模型、输入与解码参数，保存首轮输出，再比较延迟和内存占用。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/PaddlePaddle/ERNIE)于 2026-12-30T14:29:13Z 记录 7740 Star，达到 1,000 Star 的收录门槛。[2026-11-26 的提交](https://github.com/PaddlePaddle/ERNIE/commit/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate responses offline with ERNIE 4.5 in FastDeploy and tune temperature and top-p sampling.

### Requirements

The example uses Python, FastDeploy, baidu/ERNIE-4.5-0.3B-Paddle. See the [project guide at the reviewed revision](https://github.com/PaddlePaddle/ERNIE/blob/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe/README.md) for setup details.

### Limitations

The example uses the Paddle checkpoint with a 32768-token sequence limit. Check backend settings for other weights.

### Getting started

1. Follow the [upstream example](https://github.com/PaddlePaddle/ERNIE/blob/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe/README.md#L251) to prepare the inputs and arguments for `llm.generate`.
2. Keep the model, input and decoding settings fixed. Save a baseline output before comparing latency and memory use.

### Review and sources

The [GitHub API](https://api.github.com/repos/PaddlePaddle/ERNIE) snapshot at 2026-12-30T14:29:13Z recorded 7740 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-26](https://github.com/PaddlePaddle/ERNIE/commit/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "ernie",
    "name": "ERNIE",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "PaddlePaddle/ERNIE",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzM1NDQ0NDA=",
    "category": "ai",
    "summary": {
      "zh-CN": "用 FastDeploy 离线运行 ERNIE 4.5，通过温度和 top-p 控制回答采样。",
      "en": "Generate responses offline with ERNIE 4.5 in FastDeploy and tune temperature and top-p sampling."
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
        "zh-CN": "用 FastDeploy 离线运行 ERNIE 4.5，通过温度和 top-p 控制回答采样。",
        "en": "Generate responses offline with ERNIE 4.5 in FastDeploy and tune temperature and top-p sampling."
      },
      "source_url": "https://github.com/PaddlePaddle/ERNIE/blob/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe/README.md#L251"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PaddlePaddle/ERNIE/commit/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe",
        "occurred_at": "2026-11-26T06:13:21Z",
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
        "url": "https://github.com/PaddlePaddle/ERNIE/blob/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/PaddlePaddle/ERNIE/blob/c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe/README.md#L251"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/PaddlePaddle/ERNIE"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "offline-text-generation",
        "sampling-control"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "llm.generate",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "PaddlePaddle/ERNIE",
    "stargazers_count": 7740,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/PaddlePaddle/ERNIE",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzM1NDQ0NDA=",
    "last_success_at": "2026-12-30T14:29:13Z"
  }
}
```

</details>
