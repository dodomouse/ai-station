# MOSS-TTS-Nano

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[OpenMOSS/MOSS-TTS-Nano](https://github.com/OpenMOSS/MOSS-TTS-Nano)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4823 |
| 评估时间 / Evaluated at | 2026-12-25T07:31:17Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:24:51Z |

## 中文

MOSS-TTS-Nano 是支持中文等 20 种语言的轻量语音合成模型，可用 ONNX 在 CPU 上生成旁白。

Codex 或 Gemini 可从终端调用 `moss-tts-nano generate`，给动画分镜配音。用同一预设音色生成多段 WAV，方便剪辑时按镜头替换台词。

### 主要功能

- `--text` 接收单句，`--text-file` 读取 UTF-8 长稿。用 `--output` 为不同镜头指定文件名。
- ONNX 支持预设音色和参考录音。也可用 `python infer_onnx.py` 或 `moss-tts-nano serve --backend onnx` 启动推理或本地演示。

### 环境要求

官方示例使用 Python 3.12。ONNX 默认用 CPU 推理，完整安装仍会安装 PyTorch。首次运行会将缺少的语音模型和音频分词器下载到 `models/`。本地推理免费，无需付费 API。

### 使用限制

ONNX 后端支持 `voice_clone` 模式，续写模式需切换到 PyTorch。如要替换预设音色，请仅对已获说话人授权的录音使用 `--prompt-speech`。

### 开始使用

激活独立 Python 环境后执行下列命令。示例使用内置音色 `Junhao`，无需准备参考录音。

```sh
git clone https://github.com/OpenMOSS/MOSS-TTS-Nano.git
cd MOSS-TTS-Nano
python -m pip install -r requirements.txt
python -m pip install -e .
moss-tts-nano generate --backend onnx --voice Junhao \
  --text "太阳升起，海面渐渐亮了。" --output scene-01.wav
```

### 收录与来源

[GitHub](https://api.github.com/repos/OpenMOSS/MOSS-TTS-Nano) 在 2026-12-25T07:24:51Z 记录了 4823 个 Star，达到 1,000 个 Star 的门槛。窗口内有提交记录 [2026-11-28 · commit](https://github.com/OpenMOSS/MOSS-TTS-Nano/commit/dc75ef90620157bc73cd2950614c79b4eba3ee01)。本次仅核对文档，未安装或运行项目。

- [Official README](https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/README.md)
- [CLI and ONNX options](https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/moss_tts_nano/cli.py)
- [Python package](https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/pyproject.toml)

## English

MOSS-TTS-Nano synthesizes speech in 20 languages including Chinese and runs locally on CPU via ONNX.

Codex or Gemini can call `moss-tts-nano generate` in a terminal to narrate animated scenes. Generate separate WAV files with one preset voice to simplify line edits.

### Features

- Use `--text` for one line or `--text-file` for a longer UTF-8 script. Set `--output` per shot.
- The ONNX backend accepts preset voices and reference audio. Run `python infer_onnx.py` for direct inference or `moss-tts-nano serve --backend onnx` for a local demo.

### Requirements

The upstream example uses Python 3.12. ONNX runs on CPU by default. The full package also installs PyTorch. On first use, missing speech model and audio tokenizer files download to `models/`. Local inference is free and requires no paid API.

### Limitations

ONNX supports `voice_clone` mode. Continuation requires PyTorch. Use `--prompt-speech` only with a recording the speaker has authorized for voice cloning.

### Getting started

Activate a fresh Python environment. This example uses the built-in Junhao voice without a reference recording.

```sh
git clone https://github.com/OpenMOSS/MOSS-TTS-Nano.git
cd MOSS-TTS-Nano
python -m pip install -r requirements.txt
python -m pip install -e .
moss-tts-nano generate --backend onnx --voice Junhao \
  --text "At sunrise, light spreads across the sea." --output scene-01.wav
```

### Review and sources

[GitHub](https://api.github.com/repos/OpenMOSS/MOSS-TTS-Nano) recorded 4823 Stars at 2026-12-25T07:24:51Z, above the 1,000-Star threshold. Recent activity includes this [2026-11-28 · commit](https://github.com/OpenMOSS/MOSS-TTS-Nano/commit/dc75ef90620157bc73cd2950614c79b4eba3ee01). We reviewed the documentation without installing or running the project.

- [Official README](https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/README.md)
- [CLI and ONNX options](https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/moss_tts_nano/cli.py)
- [Python package](https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/pyproject.toml)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:31:17Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "moss-tts-nano",
    "name": "MOSS-TTS-Nano",
    "repository": "OpenMOSS/MOSS-TTS-Nano",
    "repo_node_id": "R_kgDOR_Oz7Q",
    "category": "media",
    "summary": {
      "zh-CN": "支持中文等 20 种语言的轻量级本地语音合成 CLI 与服务，可通过 ONNX 在 CPU 上免费合成多镜头 WAV 旁白与授权音色克隆。",
      "en": "Lightweight 20-language text-to-speech CLI and local server (moss-tts-nano) running on CPU via ONNX for Chinese/multilingual WAV voiceovers and authorized voice cloning."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:31:17Z",
        "en": "2026-12-25T07:31:17Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "Codex 或 Gemini 可从终端调用 `moss-tts-nano generate`，给动画分镜配音。用同一预设音色生成多段 WAV，方便剪辑时按镜头替换台词。",
        "en": "Codex or Gemini can call `moss-tts-nano generate` in a terminal to narrate animated scenes. Generate separate WAV files with one preset voice to simplify line edits."
      },
      "source_url": "https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/OpenMOSS/MOSS-TTS-Nano/commit/dc75ef90620157bc73cd2950614c79b4eba3ee01",
        "occurred_at": "2026-11-28T05:48:08Z",
        "reviewed_at": "2026-12-25T07:31:17Z",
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
        "url": "https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/README.md"
      },
      {
        "title": "CLI and ONNX options",
        "url": "https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/moss_tts_nano/cli.py"
      },
      {
        "title": "Python package",
        "url": "https://github.com/OpenMOSS/MOSS-TTS-Nano/blob/dc75ef90620157bc73cd2950614c79b4eba3ee01/pyproject.toml"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "cli",
        "http-api",
        "python-sdk"
      ],
      "capabilities": [
        "cpu-onnx-multilingual-tts",
        "20-language-speech-synthesis",
        "preset-and-cloned-voice-narration",
        "local-wav-batch-generation"
      ],
      "inputs": [
        "text",
        "audio"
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
      "callable_entrypoint": "moss-tts-nano generate --backend onnx",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "OpenMOSS/MOSS-TTS-Nano",
    "repo_node_id": "R_kgDOR_Oz7Q",
    "stargazers_count": 4823,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:24:51Z",
    "source_url": "https://api.github.com/repos/OpenMOSS/MOSS-TTS-Nano"
  }
}
```

</details>
