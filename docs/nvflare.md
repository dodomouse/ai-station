# NVFlare

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/NVFlare](https://github.com/NVIDIA/NVFlare)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1048 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

模拟多个客户端在本地训练并汇总更新，检查联邦学习的逐轮结果。

### 环境要求

示例环境为 Python, NVFLARE, PyTorch。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/NVFlare/blob/2dc1b17525505d9e4ab5755f42f92852e31ff66b/README.md)。

### 使用限制

先用 nvflare examples get hello-pt 获取样例，再进入对应目录安装依赖。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/NVFlare/blob/2dc1b17525505d9e4ab5755f42f92852e31ff66b/README.md#L69)，按示例准备输入和参数。入口为 `python job.py --log_config progress`。
2. 核对三轮模拟训练后作业状态、每轮聚合结果与客户端日志。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/NVFlare)于 2026-12-30T14:29:20Z 记录 1048 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/NVFlare/commit/2dc1b17525505d9e4ab5755f42f92852e31ff66b)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Simulate local training across multiple clients and aggregate updates in a federated learning job.

### Requirements

The example uses Python, NVFLARE, PyTorch. See the [project guide at the reviewed revision](https://github.com/NVIDIA/NVFlare/blob/2dc1b17525505d9e4ab5755f42f92852e31ff66b/README.md) for setup details.

### Limitations

Retrieve hello-pt with nvflare examples get and install requirements in the downloaded directory.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/NVFlare/blob/2dc1b17525505d9e4ab5755f42f92852e31ff66b/README.md#L69) to prepare the inputs and arguments for `python job.py --log_config progress`.
2. Check job status, round aggregates and client logs after three simulated training rounds.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/NVFlare) snapshot at 2026-12-30T14:29:20Z recorded 1048 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/NVFlare/commit/2dc1b17525505d9e4ab5755f42f92852e31ff66b) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "nvflare",
    "name": "NVFlare",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/NVFlare",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODg4NzY4MzM=",
    "category": "ai",
    "summary": {
      "zh-CN": "模拟多个客户端在本地训练并汇总更新，检查联邦学习的逐轮结果。",
      "en": "Simulate local training across multiple clients and aggregate updates in a federated learning job."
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
        "zh-CN": "模拟多个客户端在本地训练并汇总更新，检查联邦学习的逐轮结果。",
        "en": "Simulate local training across multiple clients and aggregate updates in a federated learning job."
      },
      "source_url": "https://github.com/NVIDIA/NVFlare/blob/2dc1b17525505d9e4ab5755f42f92852e31ff66b/README.md#L69"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/NVFlare/commit/2dc1b17525505d9e4ab5755f42f92852e31ff66b",
        "occurred_at": "2026-12-30T01:28:28Z",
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
        "url": "https://github.com/NVIDIA/NVFlare/blob/2dc1b17525505d9e4ab5755f42f92852e31ff66b/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/NVFlare/blob/2dc1b17525505d9e4ab5755f42f92852e31ff66b/README.md#L69"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/NVFlare"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "federated-training",
        "client-aggregation"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "python job.py --log_config progress",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/NVFlare",
    "stargazers_count": 1048,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/NVFlare",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODg4NzY4MzM=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
