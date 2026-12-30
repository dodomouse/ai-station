# cosmos

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cosmos](https://github.com/NVIDIA/cosmos)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 12746 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

根据物理场景描述生成视频，例如机器人穿过仓库通道的运动序列。

### 环境要求

示例环境为 Python 3.13, Diffusers, Cosmos3-Nano。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cosmos/blob/0005b7febf5cb1bc94657baf9ba67409e9ff6d12/README.md)。

### 使用限制

示例在 CUDA 上使用 bfloat16 并以 24 帧每秒导出，生成画面无法验证实际动力学。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cosmos/blob/0005b7febf5cb1bc94657baf9ba67409e9ff6d12/README.md#L116)，按示例准备输入和参数。入口为 `Cosmos3OmniPipeline.from_pretrained`。
2. 先用短片段检查首尾帧、画面尺寸与播放时长，再处理长序列。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cosmos)于 2026-12-30T14:29:20Z 记录 12746 Star，达到 1,000 Star 的收录门槛。[2026-12-28 的提交](https://github.com/NVIDIA/cosmos/commit/0005b7febf5cb1bc94657baf9ba67409e9ff6d12)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate physical scene videos such as a robot traversing a warehouse aisle from a prompt.

### Requirements

The example uses Python 3.13, Diffusers, Cosmos3-Nano. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cosmos/blob/0005b7febf5cb1bc94657baf9ba67409e9ff6d12/README.md) for setup details.

### Limitations

The example uses CUDA bfloat16 and exports at 24 fps. Generated frames do not validate physical dynamics.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cosmos/blob/0005b7febf5cb1bc94657baf9ba67409e9ff6d12/README.md#L116) to prepare the inputs and arguments for `Cosmos3OmniPipeline.from_pretrained`.
2. Check the first and last frames, dimensions and duration of a short clip before scaling up.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cosmos) snapshot at 2026-12-30T14:29:20Z recorded 12746 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-28](https://github.com/NVIDIA/cosmos/commit/0005b7febf5cb1bc94657baf9ba67409e9ff6d12) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "cosmos",
    "name": "cosmos",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cosmos",
    "repo_node_id": "R_kgDONkAyFQ",
    "category": "media",
    "summary": {
      "zh-CN": "根据物理场景描述生成视频，例如机器人穿过仓库通道的运动序列。",
      "en": "Generate physical scene videos such as a robot traversing a warehouse aisle from a prompt."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:50Z",
        "en": "2026-12-30T14:46:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "根据物理场景描述生成视频，例如机器人穿过仓库通道的运动序列。",
        "en": "Generate physical scene videos such as a robot traversing a warehouse aisle from a prompt."
      },
      "source_url": "https://github.com/NVIDIA/cosmos/blob/0005b7febf5cb1bc94657baf9ba67409e9ff6d12/README.md#L116"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cosmos/commit/0005b7febf5cb1bc94657baf9ba67409e9ff6d12",
        "occurred_at": "2026-12-28T14:15:05Z",
        "reviewed_at": "2026-12-30T14:46:50Z",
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
        "url": "https://github.com/NVIDIA/cosmos/blob/0005b7febf5cb1bc94657baf9ba67409e9ff6d12/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cosmos/blob/0005b7febf5cb1bc94657baf9ba67409e9ff6d12/README.md#L116"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cosmos"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "physical-world-modeling",
        "text-to-video"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "Cosmos3OmniPipeline.from_pretrained",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cosmos",
    "stargazers_count": 12746,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cosmos",
    "repo_node_id": "R_kgDONkAyFQ",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
