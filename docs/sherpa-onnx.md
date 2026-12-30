# sherpa-onnx

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 16874 |
| 评估时间 / Evaluated at | 2026-12-25T07:31:30Z |

## 中文

sherpa-onnx 是本地语音处理工具包。Codex 或 Gemini 可以运行官方 Python 脚本，把中文解说词合成为 WAV，再把音频交给视频剪辑工具。

### 主要功能

- 离线合成脚本支持 VITS、Matcha 和 Kokoro 等模型。可用 `--speed` 调整语速，多说话人模型可用 `--sid` 选择声音。
- 用相应模型还可识别语音、区分说话人，或将文字与录音时间对齐。

### 环境要求

- 示例使用 Python 3、`sherpa-onnx` 和 `soundfile`，默认在 CPU 上运行。下载示例和模型需要网络、`curl` 以及能解压 bzip2 的 `tar`。
- 准备好本地资源后可免费离线合成，无需付费 API。工具包提供 Python、C++ 等接口，可部署到桌面和移动平台。

### 使用限制

语言和可选声音由模型决定。下例使用中文 AISHELL-3 模型，英文可另选官方示例中的 Amy 模型。切换模型时须一并更换对应的词表、发音词典和文本处理规则，并核对模型的使用条款。

### 开始使用

在空目录中运行以下命令。脚本选用 21 号声音，将普通话旁白写入 `narration.wav`。

```sh
python3 -m pip install sherpa-onnx soundfile
curl -fL -o offline-tts.py https://raw.githubusercontent.com/k2-fsa/sherpa-onnx/e08581f0079f56b6579d33e36ee4bc92c78fce8f/python-api-examples/offline-tts.py
model=vits-icefall-zh-aishell3
curl -fL -o "$model.tar.bz2" "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$model.tar.bz2"
tar -xjf "$model.tar.bz2"
python3 offline-tts.py \
  --vits-model="$model/model.onnx" --vits-tokens="$model/tokens.txt" \
  --vits-lexicon="$model/lexicon.txt" \
  --tts-rule-fsts="$model/phone.fst,$model/date.fst,$model/number.fst" \
  --sid=21 --output-filename=narration.wav '欢迎收看今天的动画短片。'
```

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/k2-fsa/sherpa-onnx)在 2026-12-25T07:23:04Z 记录了 16874 Star，达到 1,000 Star 门槛。[2026-12-25 的提交](https://github.com/k2-fsa/sherpa-onnx/commit/e08581f0079f56b6579d33e36ee4bc92c78fce8f)在近三个日历月内。本次仅核对官方文档和示例，未安装或运行项目。

- [Offline TTS example](https://github.com/k2-fsa/sherpa-onnx/blob/e08581f0079f56b6579d33e36ee4bc92c78fce8f/python-api-examples/offline-tts.py)
- [Supported platforms and tasks](https://github.com/k2-fsa/sherpa-onnx/blob/e08581f0079f56b6579d33e36ee4bc92c78fce8f/README.md)
- [TTS models](https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models)

## English

sherpa-onnx is a toolkit for local speech processing. Codex or Gemini can run its Python example to turn a Mandarin script into a WAV file for a video editor.

### Features

- The offline script supports VITS, Matcha and Kokoro models. Adjust the speaking rate with `--speed` or select a speaker with `--sid` on a multi-speaker model.
- With the corresponding models, the toolkit can also transcribe speech, separate speaker turns and align text with a recording.

### Requirements

- The example uses Python 3, `sherpa-onnx` and `soundfile` on the CPU by default. Downloads require a network connection, `curl` and a bzip2-capable `tar`.
- Once the files are on disk, synthesis runs offline for free without a paid API. The toolkit offers Python and C++ bindings among others, with desktop and mobile deployment options.

### Limitations

Each model determines the available languages and voices. This example uses Mandarin AISHELL-3. For English, see the Amy model in the upstream script. When switching models, use matching tokens, pronunciation lexicons and text normalization rules. Check each model’s terms separately.

### Getting started

Run these commands in an empty directory. The script uses speaker 21 and saves the Mandarin narration to `narration.wav`.

```sh
python3 -m pip install sherpa-onnx soundfile
curl -fL -o offline-tts.py https://raw.githubusercontent.com/k2-fsa/sherpa-onnx/e08581f0079f56b6579d33e36ee4bc92c78fce8f/python-api-examples/offline-tts.py
model=vits-icefall-zh-aishell3
curl -fL -o "$model.tar.bz2" "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$model.tar.bz2"
tar -xjf "$model.tar.bz2"
python3 offline-tts.py \
  --vits-model="$model/model.onnx" --vits-tokens="$model/tokens.txt" \
  --vits-lexicon="$model/lexicon.txt" \
  --tts-rule-fsts="$model/phone.fst,$model/date.fst,$model/number.fst" \
  --sid=21 --output-filename=narration.wav '欢迎收看今天的动画短片。'
```

### Review and sources

The [GitHub API](https://api.github.com/repos/k2-fsa/sherpa-onnx) recorded 16874 stars at 2026-12-25T07:23:04Z, meeting the 1,000-star threshold. The [commit on 2026-12-25](https://github.com/k2-fsa/sherpa-onnx/commit/e08581f0079f56b6579d33e36ee4bc92c78fce8f) falls within the three-month window. This review covered official documentation and examples. The software was not installed or run.

- [Offline TTS example](https://github.com/k2-fsa/sherpa-onnx/blob/e08581f0079f56b6579d33e36ee4bc92c78fce8f/python-api-examples/offline-tts.py)
- [Supported platforms and tasks](https://github.com/k2-fsa/sherpa-onnx/blob/e08581f0079f56b6579d33e36ee4bc92c78fce8f/README.md)
- [TTS models](https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models)

## Review evidence

- [GitHub activity](https://github.com/k2-fsa/sherpa-onnx/commit/e08581f0079f56b6579d33e36ee4bc92c78fce8f) (2026-12-25T03:36:55Z)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:31:30Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sherpa-onnx",
    "name": "sherpa-onnx",
    "repository": "k2-fsa/sherpa-onnx",
    "repo_node_id": "R_kgDOH6w6Yw",
    "category": "media",
    "summary": {
      "zh-CN": "基于本地 ONNX 模型的跨平台语音工具包，提供 Python/C++ 接口与离线脚本，支持中英文语音合成、语音识别、说话人分离与强制对齐。",
      "en": "Offline ONNX speech toolkit with Python/C++ SDKs and CLI scripts for local Mandarin and English TTS, speech recognition, speaker diarization, and forced alignment."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:31:30Z",
        "en": "2026-12-25T07:31:30Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "sherpa-onnx 是本地语音处理工具包。Codex 或 Gemini 可以运行官方 Python 脚本，把中文解说词合成为 WAV，再把音频交给视频剪辑工具。",
        "en": "sherpa-onnx is a toolkit for local speech processing. Codex or Gemini can run its Python example to turn a Mandarin script into a WAV file for a video editor."
      },
      "source_url": "https://github.com/k2-fsa/sherpa-onnx/blob/e08581f0079f56b6579d33e36ee4bc92c78fce8f/python-api-examples/offline-tts.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/k2-fsa/sherpa-onnx/commit/e08581f0079f56b6579d33e36ee4bc92c78fce8f",
        "occurred_at": "2026-12-25T03:36:55Z",
        "reviewed_at": "2026-12-25T07:31:30Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的提交时间在本次复核前三个日历月内。",
          "en": "The GitHub commit falls within the three-calendar-month activity window."
        }
      }
    ],
    "sources": [
      {
        "title": "Offline TTS example",
        "url": "https://github.com/k2-fsa/sherpa-onnx/blob/e08581f0079f56b6579d33e36ee4bc92c78fce8f/python-api-examples/offline-tts.py"
      },
      {
        "title": "Supported platforms and tasks",
        "url": "https://github.com/k2-fsa/sherpa-onnx/blob/e08581f0079f56b6579d33e36ee4bc92c78fce8f/README.md"
      },
      {
        "title": "TTS models",
        "url": "https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk",
        "cli"
      ],
      "capabilities": [
        "offline-onnx-tts-synthesis",
        "local-speech-recognition",
        "speaker-diarization",
        "transcript-forced-alignment"
      ],
      "inputs": [
        "text",
        "audio",
        "model-weights"
      ],
      "outputs": [
        "audio",
        "text",
        "subtitle-srt"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "android",
        "ios"
      ],
      "callable_entrypoint": "python3 offline-tts.py",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "k2-fsa/sherpa-onnx",
    "repo_node_id": "R_kgDOH6w6Yw",
    "stargazers_count": 16874,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:04Z",
    "source_url": "https://api.github.com/repos/k2-fsa/sherpa-onnx"
  }
}
```

</details>
