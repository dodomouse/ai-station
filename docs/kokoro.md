# Kokoro

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[hexgrad/kokoro](https://github.com/hexgrad/kokoro)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 11014 |
| 评估时间 / Evaluated at | 2026-12-25T07:31:28Z |

## 中文

Kokoro 是 Kokoro-82M 的 Python 推理库。Codex 或 Gemini 可将解说稿按段落交给 `KPipeline`，把返回的音频逐段写成 24 kHz WAV。改动一句台词时，可以只重新合成对应片段。模型可免费在本地 CPU 上运行，无需付费语音 API。

### 语言与依赖

- 普通话使用 `lang_code="z"` 和匹配的中文音色，如 `zf_xiaobei`。美式英语可选 `"a"` 和 `af_heart`。其他语种和音色组合见[官方音色表](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md)。
- 初次使用要下载模型和音色文件。中文分词与读音转换依赖 `misaki[zh]`。英语遇到词典外的读音以及部分其他语种还需要系统安装 `espeak-ng`。
- 用于成片前先试听专有名词、多音字和数字。涉及商业发布时，分别确认所用音色包与合成内容的使用条件。

### 开始使用

在独立 Python 环境运行 `python -m pip install "kokoro>=0.9.4" "misaki[zh]" soundfile`。将[下方示例](#本地示例--local-example)保存为 `voiceover.py`，然后运行 `python voiceover.py`。输出按返回顺序从 `take-001.wav` 开始编号，剪辑时可按文件名排序。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/hexgrad/kokoro)于 2026-12-25T07:23:05Z 记录 11014 Star，达到总量门槛。[2026-12-24 · issue #417](https://github.com/hexgrad/kokoro/issues/417) 记录了用户反馈。本次仅复核文档，未安装或运行上游项目。

## English

Kokoro is the Python inference library for Kokoro-82M. Codex or Gemini can feed paragraphs to `KPipeline` and write each audio segment to a separate 24 kHz WAV. This lets an editor replace a revised line without regenerating the entire narration. Local CPU inference is free and requires no paid speech API.

### Languages and dependencies

- Pair Mandarin `lang_code="z"` with a Chinese voice such as `zf_xiaobei`. For American English, try `"a"` with `af_heart`. The [official voice list](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) covers other combinations.
- The first run downloads model and voice files. Mandarin text processing requires `misaki[zh]`. Install the system package `espeak-ng` for English pronunciation fallback and some other languages.
- Check names, ambiguous pronunciations and numbers before editing. For commercial distribution, check the terms for the selected voice pack and the resulting audio.

### Getting started

In an isolated Python environment, run `python -m pip install "kokoro>=0.9.4" "misaki[zh]" soundfile`. Save the [example below](#本地示例--local-example) as `voiceover.py` and run `python voiceover.py`. The script numbers the returned clips starting at `take-001.wav` so they sort in playback order.

### Review and sources

The [GitHub repository snapshot](https://api.github.com/repos/hexgrad/kokoro) recorded 11014 Stars at 2026-12-25T07:23:05Z, meeting the total-Star threshold. [Issue #417](https://github.com/hexgrad/kokoro/issues/417) was opened on 2026-12-24. This review covered documentation only. We did not install or run the software.

## 本地示例 / Local example

```python
import soundfile as sf
from kokoro import KPipeline

pipeline = KPipeline(lang_code="z", device="cpu")
script = "沿着河岸向北走。\n过了石桥，就能看见灯塔。"
segments = pipeline(script, voice="zf_xiaobei", split_pattern=r"\n+")
for index, (_, _, audio) in enumerate(segments, start=1):
    sf.write(f"take-{index:03d}.wav", audio, 24000)
```

## Review evidence

- [Official README](https://github.com/hexgrad/kokoro/blob/main/README.md)
- [KPipeline implementation](https://github.com/hexgrad/kokoro/blob/main/kokoro/pipeline.py)
- [Kokoro-82M voice list](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:31:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "kokoro",
    "name": "Kokoro",
    "repository": "hexgrad/kokoro",
    "repo_node_id": "R_kgDONoqeNg",
    "category": "media",
    "summary": {
      "zh-CN": "Kokoro-82M 轻量语音模型的 Python 推理库（KPipeline），支持在本地 CPU 上分段合成普通话、英语等多语种 24 kHz WAV。",
      "en": "Python inference library (from kokoro import KPipeline) for Kokoro-82M that synthesizes Mandarin, English, and multilingual narration segments on CPU into 24 kHz WAVs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:31:28Z",
        "en": "2026-12-25T07:31:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "Codex 或 Gemini 可通过 KPipeline 按段合成台词，保留可单独替换的音频片段。",
        "en": "Codex or Gemini can use KPipeline to produce individually replaceable narration clips."
      },
      "source_url": "https://github.com/hexgrad/kokoro/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/hexgrad/kokoro/issues/417",
        "occurred_at": "2026-12-24T04:16:08Z",
        "reviewed_at": "2026-12-25T07:31:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "用户在复核期内询问了合成音频与音色包的商业使用条件。",
          "en": "A user asked about commercial use of generated audio and voice packs during the review window."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/hexgrad/kokoro/blob/main/README.md"
      },
      {
        "title": "KPipeline implementation",
        "url": "https://github.com/hexgrad/kokoro/blob/main/kokoro/pipeline.py"
      },
      {
        "title": "Kokoro-82M voice list",
        "url": "https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "kokoro-82m-cpu-tts-inference",
        "mandarin-english-multilingual-voices",
        "paragraph-segmented-wav-synthesis",
        "phoneme-g2p-pipeline"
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
      "callable_entrypoint": "from kokoro import KPipeline",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "hexgrad/kokoro",
    "repo_node_id": "R_kgDONoqeNg",
    "stargazers_count": 11014,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:05Z",
    "source_url": "https://api.github.com/repos/hexgrad/kokoro"
  }
}
```

</details>
