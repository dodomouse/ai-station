# AuK

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/AuK](https://github.com/Tencent-Hunyuan/AuK)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1660 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

把对话文本合成为语音，按指定时长返回音频样本和采样率。

### 环境要求

示例环境为 Python 3.10, uv, AuK。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/AuK/blob/752cff85df7406b2c72ab97a5fdfb723fa84704f/README.md)。

### 使用限制

生成秒数需适配文本长度，上游降低显存占用的卸载选项仅适用于 CUDA。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/AuK/blob/752cff85df7406b2c72ab97a5fdfb723fa84704f/README.md#L558)，按示例准备输入和参数。入口为 `engine.generate`。
2. 用一句短文本试听生成结果，检查发音、停顿和音频长度。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/AuK)于 2026-12-30T14:29:14Z 记录 1660 Star，达到 1,000 Star 的收录门槛。[2026-12-23 的提交](https://github.com/Tencent-Hunyuan/AuK/commit/752cff85df7406b2c72ab97a5fdfb723fa84704f)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Synthesize dialogue into speech and return waveform samples and a sample rate for a requested duration.

### Requirements

The example uses Python 3.10, uv, AuK. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/AuK/blob/752cff85df7406b2c72ab97a5fdfb723fa84704f/README.md) for setup details.

### Limitations

Match the requested seconds to the text length. The documented memory offload option is CUDA-specific.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/AuK/blob/752cff85df7406b2c72ab97a5fdfb723fa84704f/README.md#L558) to prepare the inputs and arguments for `engine.generate`.
2. Generate one short utterance and listen for pronunciation, pauses and duration.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/AuK) snapshot at 2026-12-30T14:29:14Z recorded 1660 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-23](https://github.com/Tencent-Hunyuan/AuK/commit/752cff85df7406b2c72ab97a5fdfb723fa84704f) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "auk",
    "name": "AuK",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/AuK",
    "repo_node_id": "R_kgDOT89UAQ",
    "category": "media",
    "summary": {
      "zh-CN": "把对话文本合成为语音，按指定时长返回音频样本和采样率。",
      "en": "Synthesize dialogue into speech and return waveform samples and a sample rate for a requested duration."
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
        "zh-CN": "把对话文本合成为语音，按指定时长返回音频样本和采样率。",
        "en": "Synthesize dialogue into speech and return waveform samples and a sample rate for a requested duration."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/AuK/blob/752cff85df7406b2c72ab97a5fdfb723fa84704f/README.md#L558"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/AuK/commit/752cff85df7406b2c72ab97a5fdfb723fa84704f",
        "occurred_at": "2026-12-23T13:51:29Z",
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
        "url": "https://github.com/Tencent-Hunyuan/AuK/blob/752cff85df7406b2c72ab97a5fdfb723fa84704f/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/AuK/blob/752cff85df7406b2c72ab97a5fdfb723fa84704f/README.md#L558"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/AuK"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "speech-synthesis",
        "duration-control"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "engine.generate",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/AuK",
    "stargazers_count": 1660,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/AuK",
    "repo_node_id": "R_kgDOT89UAQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
