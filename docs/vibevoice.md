# VibeVoice

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/VibeVoice](https://github.com/microsoft/VibeVoice)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 57978 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

对长音频执行语音识别，生成按说话人区分的转录文本。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/README.md)了解Web界面。
- **输入与输出**　音频 → 文本

### 环境要求

示例使用 浏览器与在线演示。

### 使用限制

在线演示需要上传音频，先使用获准共享的短录音。

### 开始使用

1. 参照 [`ASR Playground`](https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/README.md#L9) 核对所需文件和配置。
2. 选择获准分享的对话片段，核对转录中的说话人切换与时间戳。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/VibeVoice) 在 2026-12-30T14:29:26Z 记录了 57978 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-08T05:29:28Z · commit](https://github.com/microsoft/VibeVoice/commit/16fb2cb1217c9934a886e1948ffb06120caa2df5)。

本次为文档复核，未安装或运行上游项目。

## English

Transcribe long recordings and distinguish speakers in the transcript.

### Features

- [Upstream reference](https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/README.md) · web UI
- **Inputs and outputs**　audio → text

### Requirements

The example uses a browser with the hosted demo.

### Limitations

The hosted demo receives uploaded audio. Start with a short recording cleared for sharing.

### Getting started

1. Open the upstream instructions at [`ASR Playground`](https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/README.md#L9) and check the settings for that revision.
2. Use a shareable dialogue clip and check speaker changes and timestamps.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/VibeVoice) recorded 57978 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-08T05:29:28Z](https://github.com/microsoft/VibeVoice/commit/16fb2cb1217c9934a886e1948ffb06120caa2df5).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "vibevoice",
    "name": "VibeVoice",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/VibeVoice",
    "repo_node_id": "R_kgDOPj60Ig",
    "category": "media",
    "summary": {
      "zh-CN": "对长音频执行语音识别，生成按说话人区分的转录文本。",
      "en": "Transcribe long recordings and distinguish speakers in the transcript."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "对长音频执行语音识别，生成按说话人区分的转录文本。上游示例或接入说明见 ASR Playground。",
        "en": "Transcribe long recordings and distinguish speakers in the transcript. See ASR Playground in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/README.md#L9"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/VibeVoice/commit/16fb2cb1217c9934a886e1948ffb06120caa2df5",
        "occurred_at": "2026-10-08T05:29:28Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/README.md#L9"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/VibeVoice"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "transcribe-long-recordings-distinguish-speakers-transcript",
        "language-model-inference"
      ],
      "inputs": [
        "audio"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/VibeVoice",
    "repo_node_id": "R_kgDOPj60Ig",
    "stargazers_count": 57978,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/VibeVoice"
  }
}
```

</details>
