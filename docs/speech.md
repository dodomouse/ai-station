# Speech

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/Speech](https://github.com/NVIDIA-NeMo/Speech)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 18887 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用预训练语音模型批量转写录音，也提供语音合成和训练组件。

### 环境要求

示例环境为 Python, NeMo Speech, PyTorch。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/Speech/blob/f2b577beefb0baca939c3b589f9004a6bdd9c007/README.md)。

### 使用限制

在 examples/asr 目录指定模型和音频来源，只安装 TTS 组件无法运行此示例。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/Speech/blob/f2b577beefb0baca939c3b589f9004a6bdd9c007/examples/asr/transcribe_speech.py#L90)，按示例准备输入和参数。入口为 `python transcribe_speech.py`。
2. 从短录音开始，将输出与实际语音内容和时间位置对照。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/Speech)于 2026-12-30T14:29:20Z 记录 18887 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA-NeMo/Speech/commit/f2b577beefb0baca939c3b589f9004a6bdd9c007)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Transcribe recordings with pretrained models and reuse speech synthesis and training components.

### Requirements

The example uses Python, NeMo Speech, PyTorch. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/Speech/blob/f2b577beefb0baca939c3b589f9004a6bdd9c007/README.md) for setup details.

### Limitations

Choose a model and audio source in examples/asr. Install the ASR dependencies for this workflow.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/Speech/blob/f2b577beefb0baca939c3b589f9004a6bdd9c007/examples/asr/transcribe_speech.py#L90) to prepare the inputs and arguments for `python transcribe_speech.py`.
2. Start with a short recording and compare the output with the speech and timing in the clip.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/Speech) snapshot at 2026-12-30T14:29:20Z recorded 18887 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA-NeMo/Speech/commit/f2b577beefb0baca939c3b589f9004a6bdd9c007) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "speech",
    "name": "Speech",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/Speech",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDA3MjI2NzA=",
    "category": "media",
    "summary": {
      "zh-CN": "用预训练语音模型批量转写录音，也提供语音合成和训练组件。",
      "en": "Transcribe recordings with pretrained models and reuse speech synthesis and training components."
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
        "zh-CN": "用预训练语音模型批量转写录音，也提供语音合成和训练组件。",
        "en": "Transcribe recordings with pretrained models and reuse speech synthesis and training components."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/Speech/blob/f2b577beefb0baca939c3b589f9004a6bdd9c007/examples/asr/transcribe_speech.py#L90"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/Speech/commit/f2b577beefb0baca939c3b589f9004a6bdd9c007",
        "occurred_at": "2026-12-30T04:33:17Z",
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
        "url": "https://github.com/NVIDIA-NeMo/Speech/blob/f2b577beefb0baca939c3b589f9004a6bdd9c007/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/Speech/blob/f2b577beefb0baca939c3b589f9004a6bdd9c007/examples/asr/transcribe_speech.py#L90"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/Speech"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "speech-recognition",
        "speech-synthesis"
      ],
      "inputs": [
        "audio"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python transcribe_speech.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/Speech",
    "stargazers_count": 18887,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/Speech",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDA3MjI2NzA=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
