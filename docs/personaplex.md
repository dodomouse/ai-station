# personaplex

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/personaplex](https://github.com/NVIDIA/personaplex)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 12883 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

按角色描述和声音条件生成全双工语音对话，离线保存回复音频与文字。

### 环境要求

示例环境为 Python, PyTorch, libopus, Moshi。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/personaplex/blob/5eaf65760b25b076478166b62a7b84c44bb81124/README.md)。

### 使用限制

模型下载需要获准访问权重并配置 HF_TOKEN，输入音频与角色提示需单独提供。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/personaplex/blob/5eaf65760b25b076478166b62a7b84c44bb81124/README.md#L90)，按示例准备输入和参数。入口为 `python -m moshi.offline`。
2. 用短输入音频试听回复并核对文本，检查说话风格与对话角色是否一致。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/personaplex)于 2026-12-30T14:29:20Z 记录 12883 Star，达到 1,000 Star 的收录门槛。[2026-11-30 的提交](https://github.com/NVIDIA/personaplex/commit/5eaf65760b25b076478166b62a7b84c44bb81124)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Condition full-duplex spoken dialogue on a persona and voice and save offline audio and text replies.

### Requirements

The example uses Python, PyTorch, libopus, Moshi. See the [project guide at the reviewed revision](https://github.com/NVIDIA/personaplex/blob/5eaf65760b25b076478166b62a7b84c44bb81124/README.md) for setup details.

### Limitations

Obtain checkpoint access and configure HF_TOKEN. Supply input audio and persona prompts separately.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/personaplex/blob/5eaf65760b25b076478166b62a7b84c44bb81124/README.md#L90) to prepare the inputs and arguments for `python -m moshi.offline`.
2. Try a short utterance and compare the reply audio and transcript with the requested persona.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/personaplex) snapshot at 2026-12-30T14:29:20Z recorded 12883 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-30](https://github.com/NVIDIA/personaplex/commit/5eaf65760b25b076478166b62a7b84c44bb81124) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "personaplex",
    "name": "personaplex",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/personaplex",
    "repo_node_id": "R_kgDOQ0Pttw",
    "category": "media",
    "summary": {
      "zh-CN": "按角色描述和声音条件生成全双工语音对话，离线保存回复音频与文字。",
      "en": "Condition full-duplex spoken dialogue on a persona and voice and save offline audio and text replies."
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
        "zh-CN": "按角色描述和声音条件生成全双工语音对话，离线保存回复音频与文字。",
        "en": "Condition full-duplex spoken dialogue on a persona and voice and save offline audio and text replies."
      },
      "source_url": "https://github.com/NVIDIA/personaplex/blob/5eaf65760b25b076478166b62a7b84c44bb81124/README.md#L90"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/personaplex/commit/5eaf65760b25b076478166b62a7b84c44bb81124",
        "occurred_at": "2026-11-30T02:03:00Z",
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
        "url": "https://github.com/NVIDIA/personaplex/blob/5eaf65760b25b076478166b62a7b84c44bb81124/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/personaplex/blob/5eaf65760b25b076478166b62a7b84c44bb81124/README.md#L90"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/personaplex"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "full-duplex-dialogue",
        "persona-conditioning"
      ],
      "inputs": [
        "audio",
        "natural-language-prompt"
      ],
      "outputs": [
        "audio",
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python -m moshi.offline",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/personaplex",
    "stargazers_count": 12883,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/personaplex",
    "repo_node_id": "R_kgDOQ0Pttw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
