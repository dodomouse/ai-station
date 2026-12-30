# DNS-Challenge

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/DNS-Challenge](https://github.com/microsoft/DNS-Challenge)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1494 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

合成含噪与干净语音配对样本，用于降噪训练与评测。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/DNS-Challenge/blob/785ab12275d5cf9341c5e946b0eee9f8825ece3b/README.md)了解数据集、命令行。
- **输入与输出**　音频 → 音频

### 环境要求

示例使用 Python + SpeechBrain。

### 使用限制

指标取决于数据集、采样方法和评分规则，跨配置比较前需对齐这些条件。

### 开始使用

1. 参照 [`noisyspeech_synthesizer_singleprocess.py`](https://github.com/microsoft/DNS-Challenge/blob/785ab12275d5cf9341c5e946b0eee9f8825ece3b/README.md#L47) 核对所需文件和配置。
2. 对一小组语音生成含噪版本，按文件名和采样长度检查样本配对。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/DNS-Challenge) 在 2026-12-30T14:30:54Z 记录了 1494 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-10T10:57:16Z · commit](https://github.com/microsoft/DNS-Challenge/commit/785ab12275d5cf9341c5e946b0eee9f8825ece3b)。

本次为文档复核，未安装或运行上游项目。

## English

Synthesize paired clean and noisy speech for noise suppression training and evaluation.

### Features

- [Upstream reference](https://github.com/microsoft/DNS-Challenge/blob/785ab12275d5cf9341c5e946b0eee9f8825ece3b/README.md) · dataset, CLI
- **Inputs and outputs**　audio → audio

### Requirements

The example uses Python + SpeechBrain.

### Limitations

Scores depend on the dataset, sampling and scoring rules. Align those conditions before comparing runs.

### Getting started

1. Open the upstream instructions at [`noisyspeech_synthesizer_singleprocess.py`](https://github.com/microsoft/DNS-Challenge/blob/785ab12275d5cf9341c5e946b0eee9f8825ece3b/README.md#L47) and check the settings for that revision.
2. Generate noisy versions of a few clips and check pairing by filename and sample length.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/DNS-Challenge) recorded 1494 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-10T10:57:16Z](https://github.com/microsoft/DNS-Challenge/commit/785ab12275d5cf9341c5e946b0eee9f8825ece3b).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "dns-challenge",
    "name": "DNS-Challenge",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/DNS-Challenge",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzM5MTIwMDE=",
    "category": "ai",
    "summary": {
      "zh-CN": "合成含噪与干净语音配对样本，用于降噪训练与评测。",
      "en": "Synthesize paired clean and noisy speech for noise suppression training and evaluation."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "合成含噪与干净语音配对样本，用于降噪训练与评测。上游示例或接入说明见 noisyspeech_synthesizer_singleprocess.py。",
        "en": "Synthesize paired clean and noisy speech for noise suppression training and evaluation. See noisyspeech_synthesizer_singleprocess.py in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/DNS-Challenge/blob/785ab12275d5cf9341c5e946b0eee9f8825ece3b/README.md#L47"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/DNS-Challenge/commit/785ab12275d5cf9341c5e946b0eee9f8825ece3b",
        "occurred_at": "2026-11-10T10:57:16Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/DNS-Challenge/blob/785ab12275d5cf9341c5e946b0eee9f8825ece3b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/DNS-Challenge/blob/785ab12275d5cf9341c5e946b0eee9f8825ece3b/README.md#L47"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/DNS-Challenge"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "dataset-corpus",
        "cli"
      ],
      "capabilities": [
        "synthesize-paired-clean-noisy-speech-noise-suppression-training-evaluation",
        "model-evaluation"
      ],
      "inputs": [
        "audio"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/DNS-Challenge",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzM5MTIwMDE=",
    "stargazers_count": 1494,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/DNS-Challenge"
  }
}
```

</details>
