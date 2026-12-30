# LongLive

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/LongLive](https://github.com/NVlabs/LongLive)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2992 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用智能体记录故事实体，为后续镜头生成参考画面，改善长视频中的角色一致性。

### 环境要求

示例环境为 Python, FlashAttention, Agentic-LongLive。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/LongLive/blob/53e5727b5977d4ad260e42a27b92e31195d1ebef/README.md)。

### 使用限制

真实生成需要另启规划与检查服务并下载权重，mock 配置只用于流程验证。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/LongLive/blob/53e5727b5977d4ad260e42a27b92e31195d1ebef/Agentic-LongLive/README.md#L175)，按示例准备输入和参数。入口为 `python scripts/run_story.py --config configs/longlive.yaml`。
2. 先用短片段检查首尾帧、画面尺寸与播放时长，再处理长序列。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/LongLive)于 2026-12-30T14:29:20Z 记录 2992 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVlabs/LongLive/commit/53e5727b5977d4ad260e42a27b92e31195d1ebef)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Track story entities with an agent and generate visual references to maintain consistency across long videos.

### Requirements

The example uses Python, FlashAttention, Agentic-LongLive. See the [project guide at the reviewed revision](https://github.com/NVlabs/LongLive/blob/53e5727b5977d4ad260e42a27b92e31195d1ebef/README.md) for setup details.

### Limitations

Provision weights and start planner and checker services for real generation. The mock configuration tests orchestration only.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/LongLive/blob/53e5727b5977d4ad260e42a27b92e31195d1ebef/Agentic-LongLive/README.md#L175) to prepare the inputs and arguments for `python scripts/run_story.py --config configs/longlive.yaml`.
2. Check the first and last frames, dimensions and duration of a short clip before scaling up.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/LongLive) snapshot at 2026-12-30T14:29:20Z recorded 2992 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVlabs/LongLive/commit/53e5727b5977d4ad260e42a27b92e31195d1ebef) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "longlive",
    "name": "LongLive",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/LongLive",
    "repo_node_id": "R_kgDOP09kGA",
    "category": "media",
    "summary": {
      "zh-CN": "用智能体记录故事实体，为后续镜头生成参考画面，改善长视频中的角色一致性。",
      "en": "Track story entities with an agent and generate visual references to maintain consistency across long videos."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用智能体记录故事实体，为后续镜头生成参考画面，改善长视频中的角色一致性。",
        "en": "Track story entities with an agent and generate visual references to maintain consistency across long videos."
      },
      "source_url": "https://github.com/NVlabs/LongLive/blob/53e5727b5977d4ad260e42a27b92e31195d1ebef/Agentic-LongLive/README.md#L175"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/LongLive/commit/53e5727b5977d4ad260e42a27b92e31195d1ebef",
        "occurred_at": "2026-12-29T10:38:32Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVlabs/LongLive/blob/53e5727b5977d4ad260e42a27b92e31195d1ebef/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/LongLive/blob/53e5727b5977d4ad260e42a27b92e31195d1ebef/Agentic-LongLive/README.md#L175"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/LongLive"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "long-video-generation",
        "entity-memory"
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
      "callable_entrypoint": "python scripts/run_story.py --config configs/longlive.yaml",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/LongLive",
    "stargazers_count": 2992,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/LongLive",
    "repo_node_id": "R_kgDOP09kGA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
