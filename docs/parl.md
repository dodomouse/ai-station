# PARL

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PaddlePaddle/PARL](https://github.com/PaddlePaddle/PARL)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3456 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:13Z |

## 中文

### 主要功能

把强化学习中的采样对象分配到远程工作进程，让本地学习器并行收集经验。

### 环境要求

示例环境为 Python 3.8+, PARL。安装与配置参见[对应版本的项目说明](https://github.com/PaddlePaddle/PARL/blob/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41/README.md)。

### 使用限制

创建远程实例前须调用 parl.connect，示例的 localhost 端口要求已有服务监听。

### 开始使用

1. 打开[上游用法](https://github.com/PaddlePaddle/PARL/blob/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41/README.md#L60)，按示例准备输入和参数。入口为 `@parl.remote_class`。
2. 在远程 Agent 上调用 sum(1,5)，核对结果是否为 6。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/PaddlePaddle/PARL)于 2026-12-30T14:29:13Z 记录 3456 Star，达到 1,000 Star 的收录门槛。[2026-11-02 的提交](https://github.com/PaddlePaddle/PARL/commit/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Distribute reinforcement learning actors across workers so a local learner can collect experience in parallel.

### Requirements

The example uses Python 3.8+, PARL. See the [project guide at the reviewed revision](https://github.com/PaddlePaddle/PARL/blob/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41/README.md) for setup details.

### Limitations

Call parl.connect before instantiating remote actors. The localhost example assumes a listening service.

### Getting started

1. Follow the [upstream example](https://github.com/PaddlePaddle/PARL/blob/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41/README.md#L60) to prepare the inputs and arguments for `@parl.remote_class`.
2. Call sum(1,5) on the remote Agent and verify the result is 6.

### Review and sources

The [GitHub API](https://api.github.com/repos/PaddlePaddle/PARL) snapshot at 2026-12-30T14:29:13Z recorded 3456 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-02](https://github.com/PaddlePaddle/PARL/commit/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "parl",
    "name": "PARL",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "PaddlePaddle/PARL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzEwNDQxMjg=",
    "category": "ai",
    "summary": {
      "zh-CN": "把强化学习中的采样对象分配到远程工作进程，让本地学习器并行收集经验。",
      "en": "Distribute reinforcement learning actors across workers so a local learner can collect experience in parallel."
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
        "zh-CN": "把强化学习中的采样对象分配到远程工作进程，让本地学习器并行收集经验。",
        "en": "Distribute reinforcement learning actors across workers so a local learner can collect experience in parallel."
      },
      "source_url": "https://github.com/PaddlePaddle/PARL/blob/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41/README.md#L60"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PaddlePaddle/PARL/commit/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41",
        "occurred_at": "2026-11-02T03:08:38Z",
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
        "url": "https://github.com/PaddlePaddle/PARL/blob/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/PaddlePaddle/PARL/blob/89fc1ba5aa508f49fd84c4ae4a05c4a61954ac41/README.md#L60"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/PaddlePaddle/PARL"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "distributed-reinforcement-learning",
        "remote-actors"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "@parl.remote_class",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "PaddlePaddle/PARL",
    "stargazers_count": 3456,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/PaddlePaddle/PARL",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzEwNDQxMjg=",
    "last_success_at": "2026-12-30T14:29:13Z"
  }
}
```

</details>
