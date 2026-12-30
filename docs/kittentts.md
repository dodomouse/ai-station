# KittenTTS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[KittenML/KittenTTS](https://github.com/KittenML/KittenTTS)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 17336 |
| 评估时间 / Evaluated at | 2026-12-25T07:30:59Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:24:51Z |

## 中文

KittenTTS 用 Python 合成多语种旁白，轻量模型可在 CPU 上调节语速并输出 WAV。

Codex 或 Gemini 可在本地执行 Python 脚本，为每个镜头生成单独的配音文件。调整台词后，只需重新合成对应镜头。

### 主要功能

- Pico 和 Nano 各支持八种语言，Mini 支持十六种。用 `model.available_voices` 查询各语种的预设音色。
- `generate_stream()` 分段返回长文本的音频。用 `speed` 调整语速，再按实际时长对齐画面。

### 环境要求

使用 Python 3.10 或更高版本。Nano 默认用 ONNX Runtime 在 CPU 上推理。完整的 `kittenml` 包也会安装 PyTorch，首次合成英文需下载模型和 spaCy 资源。可免费本地运行，无需付费 API。

### 使用限制

上述三款轻量模型均不支持中文。中文配音可选 `KittenML/kitten-tts-2`，需要更多内存。使用参考录音克隆音色前须取得说话人授权。

### 开始使用

在独立环境运行 `python -m pip install kittenml soundfile`，将下面的脚本保存为 `narrate.py`，再运行 `python narrate.py`。

```python
from kittenml import KittenTTS
import soundfile as sf

model = KittenTTS("KittenML/kitten-tts-2-nano")
audio = model.generate("The camera moves toward the river.", voice="Eleanor", speed=1.05)
sf.write("scene-01.wav", audio, model.sample_rate)
```

### 收录与来源

[GitHub](https://api.github.com/repos/KittenML/KittenTTS) 在 2026-12-25T07:24:51Z 记录了 17336 个 Star，达到 1,000 个 Star 的门槛。窗口内有提交记录 [2026-12-14 · commit](https://github.com/KittenML/KittenTTS/commit/7dbd28f8d5183a2c1657675977813c91fb6d2c0c)。本次仅核对文档，未安装或运行项目。

- [Official README](https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/README.md)
- [Pico, Nano and Mini inference](https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/docs/kitten-tts-2-tiny.md)
- [Python package](https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/pyproject.toml)

## English

KittenTTS generates multilingual narration in Python with adjustable speech speed and lightweight CPU models.

Codex or Gemini can run a local Python script to render a WAV file per scene and regenerate individual lines after script edits.

### Features

- Pico and Nano each support eight languages. Mini supports sixteen. Inspect `model.available_voices` for presets by language.
- Stream longer passages with `generate_stream()`. Adjust `speed`, then align the rendered audio with the shot.

### Requirements

Use Python 3.10 or later. Nano defaults to ONNX Runtime on CPU. The full `kittenml` package also installs PyTorch. The first English run downloads model and spaCy assets. Local synthesis is free and requires no paid API.

### Limitations

Pico, Nano and Mini lack Chinese support. For Chinese, use the larger `KittenML/kitten-tts-2` model and allow more memory. Obtain the speaker’s permission before cloning a voice from a recording.

### Getting started

In a virtual environment, run `python -m pip install kittenml soundfile`. Save the script as `narrate.py` and run `python narrate.py`.

```python
from kittenml import KittenTTS
import soundfile as sf

model = KittenTTS("KittenML/kitten-tts-2-nano")
audio = model.generate("The camera moves toward the river.", voice="Eleanor", speed=1.05)
sf.write("scene-01.wav", audio, model.sample_rate)
```

### Review and sources

[GitHub](https://api.github.com/repos/KittenML/KittenTTS) recorded 17336 Stars at 2026-12-25T07:24:51Z, above the 1,000-Star threshold. Recent activity includes this [2026-12-14 · commit](https://github.com/KittenML/KittenTTS/commit/7dbd28f8d5183a2c1657675977813c91fb6d2c0c). We reviewed the documentation without installing or running the project.

- [Official README](https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/README.md)
- [Pico, Nano and Mini inference](https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/docs/kitten-tts-2-tiny.md)
- [Python package](https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/pyproject.toml)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:30:59Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "kittentts",
    "name": "KittenTTS",
    "repository": "KittenML/KittenTTS",
    "repo_node_id": "R_kgDOPYbcgQ",
    "category": "media",
    "summary": {
      "zh-CN": "轻量多语种 Python 语音合成库（KittenTTS），支持在本地 CPU 上通过 ONNX Runtime 流式合成、调节语速并导出 WAV 旁白。",
      "en": "Lightweight Python TTS library (from kittenml import KittenTTS) running CPU ONNX models for multilingual voiceovers, streaming generation, and speed-adjusted WAV export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:30:59Z",
        "en": "2026-12-25T07:30:59Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "Codex 或 Gemini 可在本地执行 Python 脚本，为每个镜头生成单独的配音文件。调整台词后，只需重新合成对应镜头。",
        "en": "Codex or Gemini can run a local Python script to render a WAV file per scene and regenerate individual lines after script edits."
      },
      "source_url": "https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/KittenML/KittenTTS/commit/7dbd28f8d5183a2c1657675977813c91fb6d2c0c",
        "occurred_at": "2026-12-14T14:50:01Z",
        "reviewed_at": "2026-12-25T07:30:59Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "GitHub records a commit within three calendar months of this review."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/README.md"
      },
      {
        "title": "Pico, Nano and Mini inference",
        "url": "https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/docs/kitten-tts-2-tiny.md"
      },
      {
        "title": "Python package",
        "url": "https://github.com/KittenML/KittenTTS/blob/7dbd28f8d5183a2c1657675977813c91fb6d2c0c/pyproject.toml"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "lightweight-cpu-onnx-tts",
        "multilingual-preset-voice-narration",
        "streaming-long-text-synthesis",
        "speaking-speed-adjustment"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "from kittenml import KittenTTS",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "KittenML/KittenTTS",
    "repo_node_id": "R_kgDOPYbcgQ",
    "stargazers_count": 17336,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:24:51Z",
    "source_url": "https://api.github.com/repos/KittenML/KittenTTS"
  }
}
```

</details>
