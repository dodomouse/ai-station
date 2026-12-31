# SFX Kit

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[wyzowl/sfx-kit](https://github.com/wyzowl/sfx-kit)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1098 |
| 许可证 / License | [CC0 1.0](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/LICENSE) |
| 评估时间 / Evaluated at | 2026-12-31T05:32:03Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:30:12Z |

## 中文

### 主要功能

从 28 类、320 个 CC0 音效中为视频转场、动画和界面交互选音，按同步点对齐画面并调整旁白下的音量。

[分类目录](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/catalogue.md)涵盖按钮点击、滑动、文字出现、键盘输入、图表增长和标志揭晓等画面。智能体可读取 [sounds.json](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds.json)，按用途、避用场景和动作时长筛选，再把文件路径、入点和音量写入剪辑时间线。

### 环境与限制

下载仓库后可离线使用。剪辑软件需支持 48 kHz、24 位 PCM WAV。自动选音只需能解析 JSON 的脚本，实际混音由剪辑软件或 FFmpeg 完成。仓库提供合成好的短音效和测量数据，未附合成器源码。209 个音效短于一秒，长场景的持续环境声需另配。

### 开始使用

1. 按[使用指南](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/GUIDE.md)查看动作类型。卡片快速滑入可选 [whoosh-fast-medium](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds/whooshes/whoosh-fast-medium.wav)，适配 0.12 至 0.44 秒的动作。
2. 在仓库根目录运行下方 Python 3 示例。假设卡片在第 3 秒速度最快，原速播放时应提前 0.096 秒起播。旁白期间建议降低 3 dB。
3. 在时间线上核对动作和声音。若调整播放速率，先用同步点除以速率，再从目标时间减去结果。

```python
import json
from pathlib import Path

kit = json.loads(Path("sounds.json").read_text(encoding="utf-8"))
cue = next(s for s in kit["sounds"] if s["id"] == "whoosh-fast-medium")
rate = 1.0
start = 3.0 - cue["sync"]["at"] / rate
print(cue["file"], round(start, 3), cue["under_voiceover_db"])
```

### 核验与收录

逐项核对了 320 个 WAV 的 SHA-256、声道、时长与采样格式，清单通过 [JSON Schema](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds.schema.json) 校验。实测 228 个单声道、92 个立体声。用 FFmpeg 四倍过采样估算，最高真峰值约为 −3.24 dBTP。另抽听 11 个样本。

[GitHub API](https://api.github.com/repos/wyzowl/sfx-kit) 于 2026-12-31T05:30:12Z 记录 1,098 Star。[2026-10-20 的提交](https://github.com/wyzowl/sfx-kit/commit/92780e7ab0cdfb557497a988089c47f46e8c7412)补充了数据集链接，符合本次三个月的活动窗口。经用户授权，[活动时限豁免](../catalog-policy.json)只适用于此专业音效库，后续复核仍须提供可追溯的活动记录，核验 AI 用途和 Star 条件。

## English

### Features

Choose from 320 CC0 sound effects in 28 categories for transitions, animation and UI feedback. Use sync points and gain guidance to align effects with motion and narration.

The [catalogue](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/catalogue.md) covers clicks, swipes, typing, chart movements and logo reveals. An agent can filter [sounds.json](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds.json) by intended use, exclusions and action duration, then pass file paths, start times and gain settings to an editor.

### Requirements and limitations

Use the downloaded library offline with any editor that reads 48 kHz, 24-bit PCM WAV. A script can parse the JSON and pass cues to an editor or FFmpeg for mixing. The repository ships rendered effects and measurements without the synthesizer source. Of the 320 effects, 209 last less than a second. Plan separate ambience for longer scenes.

### Getting started

1. Use the [guide](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/GUIDE.md) to match an effect to an action. For a card sliding in over 0.12 to 0.44 seconds, try [whoosh-fast-medium](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds/whooshes/whoosh-fast-medium.wav).
2. Run the Python 3 example [above](#开始使用) from the repository root. A card reaching peak speed at 3 seconds needs this effect to start at 2.904 seconds at normal speed. The suggested gain under narration is −3 dB.
3. Preview the edit. If playback speed changes, divide the sync offset by the new rate before subtracting it from the target time.

### Verification and admission

All 320 WAV files matched their SHA-256 hashes, channel counts, durations and sample format. The manifest passed [schema validation](https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds.schema.json). The kit contains 228 mono and 92 stereo files. Fourfold oversampling with FFmpeg gave an estimated maximum true peak of −3.24 dBTP. We also auditioned 11 samples.

The [GitHub API](https://api.github.com/repos/wyzowl/sfx-kit) reported 1,098 stars at 2026-12-31T05:30:12Z. A [commit on 2026-10-20](https://github.com/wyzowl/sfx-kit/commit/92780e7ab0cdfb557497a988089c47f46e8c7412) added a dataset link within this review’s three-month window. The user authorized an [activity window exemption](../catalog-policy.json) for this sound library alone. Future reviews still require a dated activity record, AI task utility and the Star threshold.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:32:03Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars",
    "activity_window_exception": "sfx-kit-activity-2026-12-31"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sfx-kit",
    "name": "SFX Kit",
    "aliases": {
      "zh-CN": [
        "音效库",
        "视频音效库"
      ],
      "en": [
        "Wyzowl SFX Kit",
        "sfx-kit"
      ]
    },
    "repository": "wyzowl/sfx-kit",
    "repo_node_id": "R_kgDOVPt-AQ",
    "category": "media",
    "summary": {
      "zh-CN": "从 28 类、320 个 CC0 音效中为视频转场、动画和界面交互选音，按同步点对齐画面并调整旁白下的音量。",
      "en": "Choose from 320 CC0 sound effects in 28 categories for transitions, animation and UI feedback. Use sync points and gain guidance to align effects with motion and narration."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:32:03Z",
        "en": "2026-12-31T05:32:03Z"
      },
      "verification_level": "source"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可按 use_for、avoid_for 和 fits_seconds 筛选短音效，再根据 sync.at 和 under_voiceover_db 输出 WAV 路径、起播时间和增益。",
        "en": "An agent can filter by use_for, avoid_for and fits_seconds, then use sync.at and under_voiceover_db to return a WAV path, start time and gain."
      },
      "source_url": "https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/GUIDE.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/wyzowl/sfx-kit/commit/92780e7ab0cdfb557497a988089c47f46e8c7412",
        "occurred_at": "2026-10-20T07:49:06Z",
        "reviewed_at": "2026-12-31T05:32:03Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "上游在 README 中补充了 Hugging Face 数据集链接。",
          "en": "The README added a link to the Hugging Face dataset."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/README.md"
      },
      {
        "title": "GUIDE.md",
        "url": "https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/GUIDE.md"
      },
      {
        "title": "sounds.json",
        "url": "https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds.json"
      },
      {
        "title": "sounds.schema.json",
        "url": "https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds.schema.json"
      },
      {
        "title": "catalogue.md",
        "url": "https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/catalogue.md"
      },
      {
        "title": "analysis.json",
        "url": "https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/analysis.json"
      },
      {
        "title": "sounds/whooshes/whoosh-fast-medium.wav",
        "url": "https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds/whooshes/whoosh-fast-medium.wav"
      },
      {
        "title": "LICENSE",
        "url": "https://github.com/wyzowl/sfx-kit/blob/92780e7ab0cdfb557497a988089c47f46e8c7412/LICENSE"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/wyzowl/sfx-kit"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "sound-effects",
        "foley",
        "ui-sounds",
        "audio-synchronization",
        "sound-effect-selection"
      ],
      "inputs": [
        "text",
        "json-yaml"
      ],
      "outputs": [
        "audio",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "sounds.json",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "wyzowl/sfx-kit",
    "stargazers_count": 1098,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/wyzowl/sfx-kit",
    "repo_node_id": "R_kgDOVPt-AQ",
    "last_success_at": "2026-12-31T05:30:12Z"
  }
}
```

</details>
