# FunClip

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[modelscope/FunClip](https://github.com/modelscope/FunClip)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 6748 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

转写视频或录音，按选中的文字截取对应片段并生成字幕。

### 环境要求

示例环境为 Python 3.12, FunASR。安装与配置参见[对应版本的项目说明](https://github.com/modelscope/FunClip/blob/f0c2162484f4a1e93b48992854d4c20a98f130fc/README.md)。

### 使用限制

第二阶段裁剪需要第一阶段的识别结果，源文件和输出目录应保持对应。

### 开始使用

1. 打开[上游用法](https://github.com/modelscope/FunClip/blob/f0c2162484f4a1e93b48992854d4c20a98f130fc/README.md#L234)，按示例准备输入和参数。入口为 `python funclip/videoclipper.py`。
2. 从短录音开始，将输出与实际语音内容和时间位置对照。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/modelscope/FunClip)于 2026-12-30T14:29:16Z 记录 6748 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/modelscope/FunClip/commit/f0c2162484f4a1e93b48992854d4c20a98f130fc)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Transcribe media, select clips by transcript text and generate subtitles.

### Requirements

The example uses Python 3.12, FunASR. See the [project guide at the reviewed revision](https://github.com/modelscope/FunClip/blob/f0c2162484f4a1e93b48992854d4c20a98f130fc/README.md) for setup details.

### Limitations

Stage two relies on stage one recognition results. Keep source media paired with the correct output directory.

### Getting started

1. Follow the [upstream example](https://github.com/modelscope/FunClip/blob/f0c2162484f4a1e93b48992854d4c20a98f130fc/README.md#L234) to prepare the inputs and arguments for `python funclip/videoclipper.py`.
2. Start with a short recording and compare the output with the speech and timing in the clip.

### Review and sources

The [GitHub API](https://api.github.com/repos/modelscope/FunClip) snapshot at 2026-12-30T14:29:16Z recorded 6748 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/modelscope/FunClip/commit/f0c2162484f4a1e93b48992854d4c20a98f130fc) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "funclip",
    "name": "FunClip",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "modelscope/FunClip",
    "repo_node_id": "R_kgDOJkEEHA",
    "category": "media",
    "summary": {
      "zh-CN": "转写视频或录音，按选中的文字截取对应片段并生成字幕。",
      "en": "Transcribe media, select clips by transcript text and generate subtitles."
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
        "zh-CN": "转写视频或录音，按选中的文字截取对应片段并生成字幕。",
        "en": "Transcribe media, select clips by transcript text and generate subtitles."
      },
      "source_url": "https://github.com/modelscope/FunClip/blob/f0c2162484f4a1e93b48992854d4c20a98f130fc/README.md#L234"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/modelscope/FunClip/commit/f0c2162484f4a1e93b48992854d4c20a98f130fc",
        "occurred_at": "2026-12-30T14:03:16Z",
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
        "url": "https://github.com/modelscope/FunClip/blob/f0c2162484f4a1e93b48992854d4c20a98f130fc/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/modelscope/FunClip/blob/f0c2162484f4a1e93b48992854d4c20a98f130fc/README.md#L234"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/modelscope/FunClip"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "speech-transcription",
        "transcript-clipping"
      ],
      "inputs": [
        "video",
        "audio"
      ],
      "outputs": [
        "subtitle-srt",
        "video"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "python funclip/videoclipper.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "modelscope/FunClip",
    "stargazers_count": 6748,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/modelscope/FunClip",
    "repo_node_id": "R_kgDOJkEEHA",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
