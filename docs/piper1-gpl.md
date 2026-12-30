# Piper

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 6747 |
| 评估时间 / Evaluated at | 2026-12-25T07:31:30Z |

## 中文

Piper 在本机把文字合成为语音。Codex 或 Gemini 可以调用命令行工具，从解说稿生成 WAV 旁白。做分镜配音时，把每个镜头的台词写成一行，就能批量导出独立音频。

### 主要功能

- 用 `--input-file lines.txt --output-dir wavs` 按非空行生成 WAV。文件名默认是数字，按数值排序即可还原台词顺序。
- 用 `--sentence-silence` 调整句间停顿，用 `--volume` 控制音量。Python 程序可加载一次 `PiperVoice`，反复调用 `synthesize_wav`。

### 环境要求

- Python 3.9 或更高版本。每个声音需要配套的 `.onnx` 和 `.onnx.json` 文件。准备好资源后可免费离线推理，无需付费 API。
- 支持英语、简体中文等语种。中文可安装 `python3 -m pip install 'piper-tts[zh]'` 并选择 `zh_CN` 声音。部分声音首次运行会下载 g2pW 模型，离线部署前需预先缓存。

### 使用限制

每次启动 CLI 都要重新加载模型。批量任务宜使用逐行导出或常驻 Python 进程。引擎采用 GPL-3.0-or-later，声音模型需要另行核对。发布前请检查各声音 `MODEL_CARD` 的数据来源和微调链，数据集许可不能单独证明模型授权。

### 开始使用

在同一目录运行以下命令，下载美式英语声音并生成 `narration.wav`。

```sh
python3 -m pip install 'piper-tts==1.9.2'
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f narration.wav -- 'Welcome to the first scene.'
```

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/OHF-Voice/piper1-gpl)在 2026-12-25T07:23:04Z 记录了 6747 Star，达到 1,000 Star 门槛。[2026-12-24 的提交](https://github.com/OHF-Voice/piper1-gpl/commit/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14)在近三个日历月内。本次仅核对官方文档和示例，未安装或运行项目。

- [CLI](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/CLI.md)
- [Python API](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/API_PYTHON.md)
- [Voices](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/VOICES.md)
- [Voice licensing](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/LICENSING.md)
- [Python dependencies](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/setup.py)

## English

Piper turns text into speech on the local machine. Codex or Gemini can invoke the CLI to narrate a script. For a storyboard, put each shot’s dialogue on a separate line and export one WAV file per shot.

### Features

- Use `--input-file lines.txt --output-dir wavs` to write a WAV file for each nonempty line. Sort the default filenames numerically to preserve script order.
- Set pauses with `--sentence-silence` and gain with `--volume`. In Python, load a `PiperVoice` once and call `synthesize_wav` repeatedly.

### Requirements

- Python 3.9 or later and a matching pair of `.onnx` and `.onnx.json` files for each voice. Inference runs offline for free once the assets are available. No paid API is required.
- Voices include English and Simplified Chinese. For Chinese, install `python3 -m pip install 'piper-tts[zh]'` and choose a `zh_CN` voice. Some voices download a g2pW model on first use. Cache it before going offline.

### Limitations

Each CLI launch reloads the model. For batches, use line-by-line export or keep a Python process running. GPL-3.0-or-later covers the engine. Check the dataset and fine-tuning history in each voice’s `MODEL_CARD` before publication. The dataset license alone does not establish rights to the model.

### Getting started

Run these commands in one directory to download a US English voice and produce `narration.wav`.

```sh
python3 -m pip install 'piper-tts==1.9.2'
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f narration.wav -- 'Welcome to the first scene.'
```

### Review and sources

The [GitHub API](https://api.github.com/repos/OHF-Voice/piper1-gpl) recorded 6747 stars at 2026-12-25T07:23:04Z, meeting the 1,000-star threshold. The [commit on 2026-12-24](https://github.com/OHF-Voice/piper1-gpl/commit/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14) falls within the three-month window. This review covered official documentation and examples. The software was not installed or run.

- [CLI](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/CLI.md)
- [Python API](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/API_PYTHON.md)
- [Voices](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/VOICES.md)
- [Voice licensing](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/LICENSING.md)
- [Python dependencies](https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/setup.py)

## Review evidence

- [GitHub activity](https://github.com/OHF-Voice/piper1-gpl/commit/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14) (2026-12-24T20:01:58Z)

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
    "id": "piper1-gpl",
    "name": "Piper",
    "repository": "OHF-Voice/piper1-gpl",
    "repo_node_id": "R_kgDOOQd_FA",
    "category": "media",
    "summary": {
      "zh-CN": "基于 ONNX 的高速本地离线语音合成 CLI 与 Python 库（PiperVoice），支持中英文等多语种及按解说稿逐行批量导出 WAV。",
      "en": "Fast local ONNX neural text-to-speech CLI (python3 -m piper_tts) and Python API (PiperVoice) for offline multilingual WAV synthesis and line-by-line script export."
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
        "zh-CN": "Piper 在本机把文字合成为语音。Codex 或 Gemini 可以调用命令行工具，从解说稿生成 WAV 旁白。做分镜配音时，把每个镜头的台词写成一行，就能批量导出独立音频。",
        "en": "Piper turns text into speech on the local machine. Codex or Gemini can invoke the CLI to narrate a script. For a storyboard, put each shot’s dialogue on a separate line and export one WAV file per shot."
      },
      "source_url": "https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/CLI.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/OHF-Voice/piper1-gpl/commit/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14",
        "occurred_at": "2026-12-24T20:01:58Z",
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
        "title": "CLI",
        "url": "https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/CLI.md"
      },
      {
        "title": "Python API",
        "url": "https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/API_PYTHON.md"
      },
      {
        "title": "Voices",
        "url": "https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/VOICES.md"
      },
      {
        "title": "Voice licensing",
        "url": "https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/docs/LICENSING.md"
      },
      {
        "title": "Python dependencies",
        "url": "https://github.com/OHF-Voice/piper1-gpl/blob/b51e7d8a1db5771ee42c7b35cca8ab7d775e3e14/setup.py"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "local-onnx-neural-tts",
        "line-by-line-batch-wav-export",
        "persistent-python-voice-synthesis",
        "multilingual-offline-narration"
      ],
      "inputs": [
        "text",
        "model-weights"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "python3 -m piper_tts",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "OHF-Voice/piper1-gpl",
    "repo_node_id": "R_kgDOOQd_FA",
    "stargazers_count": 6747,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:04Z",
    "source_url": "https://api.github.com/repos/OHF-Voice/piper1-gpl"
  }
}
```

</details>
