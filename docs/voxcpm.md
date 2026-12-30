# VoxCPM

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 44623 |
| 评估时间 / Evaluated at | 2026-12-25T07:34:00Z |

## 中文

VoxCPM 是开源语音合成项目。Codex 或 Gemini 可调用 VoxCPM2 的命令行接口，按文字描述设计声音，把分镜台词逐条合成为 48 kHz WAV，再导出时间戳供字幕工具使用。

### 主要功能

- `voxcpm design` 用 `--control` 描述语气和语速，无需参考录音。VoxCPM2 支持中文、英语、日语等 30 种语言，合成时无需指定语种。
- `voxcpm clone --reference-audio ref.wav --text '早上好。' --output greeting.wav` 使用授权录音的音色。续读模式还需要与提示音频完全对应的文字。
- `voxcpm batch --input lines.txt --output-dir takes` 按行生成音频。加上 `--timestamps` 可通过 stable-ts 在合成后对齐文本，另存 JSON。
- Python 可用 `VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)` 加载模型，再调用 `generate(text=...)`。
- 多个客户端共享模型时，可另装 vLLM-Omni，运行 `vllm serve openbmb/VoxCPM2 --omni --port 8000`，通过兼容 OpenAI 的 `/v1/audio/speech` 接口请求本地合成。

### 环境要求

- 按官方快速入门使用 Python 3.10–3.12、PyTorch 2.5 或更高版本。下例需 Git。首次运行需下载模型和对齐资源，之后可在本机免费推理，无需付费 API。
- NVIDIA 路径按官方说明使用 CUDA 12.0 或更高版本。上游估算 VoxCPM2 约占 8 GB 显存。CLI 也支持 `--device cpu` 和 Apple Silicon 上的 `--device mps`，实际速度取决于硬件。

### 使用限制

- 项目注明代码和模型权重采用 Apache-2.0。克隆他人声音前请取得本人授权。上游禁止冒充他人、诈骗和传播虚假信息，建议明确标识合成语音。
- 同一描述的音色可能随生成变化。字符时间戳由词级对齐推算，交付前应试听并检查字幕切点。

### 开始使用

PyPI 的 2.0.3 版未声明 `timestamps` 扩展。下例从已核对的 Git 提交安装，在独立 Python 环境中生成 `narration.wav` 和 `narration.timestamps.json`。只需音频时可移除 `[timestamps]`、`--timestamps` 和 `--timestamp-language zh`。

```sh
python3 -m pip install 'voxcpm[timestamps] @ git+https://github.com/OpenBMB/VoxCPM.git@300e4260b509066151d623dc9c0aa922cf82232b'
voxcpm design --text '第一幕，太阳从海面升起。' --control '平静、清晰，语速稍慢' \
  --no-denoiser --output narration.wav --timestamps --timestamp-language zh
```

### 收录与来源

[GitHub API](https://api.github.com/repos/OpenBMB/VoxCPM) 在 2026-12-25T07:30:00Z 记录了 44623 Star，达到 1,000 Star 门槛。[2026-11-09 的提交](https://github.com/OpenBMB/VoxCPM/commit/300e4260b509066151d623dc9c0aa922cf82232b)在近三个日历月内。本次仅复核官方文档和代码，未安装或运行项目。

- [VoxCPM2 README](https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/README.md)
- [Command-line interface](https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/src/voxcpm/cli.py)
- [Python dependencies](https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/pyproject.toml)
- [VoxCPM2 model card](https://huggingface.co/openbmb/VoxCPM2)
- [PyPI 2.0.3 metadata](https://pypi.org/pypi/voxcpm/2.0.3/json)

## English

VoxCPM is an open-source speech synthesis project. Codex or Gemini can use the VoxCPM2 CLI to design a voice from text, narrate a storyboard one shot at a time and export 48 kHz WAV files with timestamps for captioning.

### Features

- `voxcpm design` takes a description of tone and pace via `--control`. No recording is needed. VoxCPM2 supports 30 languages, including Chinese, English and Japanese, without language tags for synthesis.
- `voxcpm clone --reference-audio ref.wav --text 'Good morning.' --output greeting.wav` uses an authorized recording to match a voice. Continuation mode also needs an exact transcript of the prompt audio.
- `voxcpm batch --input lines.txt --output-dir takes` renders one line per clip. Add `--timestamps` to align the text after synthesis with stable-ts and save timing data as JSON.
- In Python, load the model with `VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)` and call `generate(text=...)`.
- To share a model across clients, install vLLM-Omni separately and run `vllm serve openbmb/VoxCPM2 --omni --port 8000`. Clients can then request local synthesis through the OpenAI-compatible `/v1/audio/speech` endpoint.

### Requirements

- The quick start specifies Python 3.10–3.12 and PyTorch 2.5 or later. The example requires Git. Download the model and alignment assets on first use. Local inference is free and requires no paid API.
- The NVIDIA setup uses CUDA 12.0 or later. The project estimates about 8 GB of VRAM for VoxCPM2. The CLI also accepts `--device cpu` and `--device mps` on supported Apple Silicon systems. Performance varies by device.

### Limitations

- The project lists Apache-2.0 for code and model weights. Obtain the speaker’s permission before cloning their voice. The project prohibits impersonation, fraud and disinformation and recommends labeling synthetic audio.
- Voice design can vary between runs. Character timestamps are estimates derived from word alignment. Check the narration and subtitle boundaries before publication.

### Getting started

PyPI release 2.0.3 does not declare the `timestamps` extra. Run the following in a virtual environment to install the reviewed Git revision and produce `narration.wav` and `narration.timestamps.json` in Mandarin. For audio alone, omit `[timestamps]`, `--timestamps` and `--timestamp-language zh`.

```sh
python3 -m pip install 'voxcpm[timestamps] @ git+https://github.com/OpenBMB/VoxCPM.git@300e4260b509066151d623dc9c0aa922cf82232b'
voxcpm design --text '第一幕，太阳从海面升起。' --control '平静、清晰，语速稍慢' \
  --no-denoiser --output narration.wav --timestamps --timestamp-language zh
```

### Review and sources

The [GitHub API](https://api.github.com/repos/OpenBMB/VoxCPM) recorded 44623 stars at 2026-12-25T07:30:00Z, meeting the 1,000-star threshold. The [November 9, 2026 commit](https://github.com/OpenBMB/VoxCPM/commit/300e4260b509066151d623dc9c0aa922cf82232b) falls within the three-month window. This review covered official documentation and source code. The software was not installed or run.

- [VoxCPM2 README](https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/README.md)
- [Command-line interface](https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/src/voxcpm/cli.py)
- [Python dependencies](https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/pyproject.toml)
- [VoxCPM2 model card](https://huggingface.co/openbmb/VoxCPM2)
- [PyPI 2.0.3 metadata](https://pypi.org/pypi/voxcpm/2.0.3/json)

## Review evidence

- [GitHub activity](https://github.com/OpenBMB/VoxCPM/commit/300e4260b509066151d623dc9c0aa922cf82232b) (2026-11-09T07:36:57Z)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:34:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "voxcpm",
    "name": "VoxCPM",
    "repository": "OpenBMB/VoxCPM",
    "repo_node_id": "R_kgDOPwqvLQ",
    "category": "media",
    "summary": {
      "zh-CN": "提供 voxcpm CLI 与 Python 接口的 30 语种 48 kHz 语音合成模型，支持文字设计音色、声音克隆及带时间戳的批量旁白生成。",
      "en": "Open-source voxcpm CLI and Python SDK for 30-language 48 kHz voice design, reference voice cloning, batch narration with JSON word timestamps, and vLLM-Omni serving."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:34:00Z",
        "en": "2026-12-25T07:34:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "VoxCPM 是开源语音合成项目。Codex 或 Gemini 可调用 VoxCPM2 的命令行接口，按文字描述设计声音，把分镜台词逐条合成为 48 kHz WAV，再导出时间戳供字幕工具使用。",
        "en": "VoxCPM is an open-source speech synthesis project. Codex or Gemini can use the VoxCPM2 CLI to design a voice from text, narrate a storyboard one shot at a time and export 48 kHz WAV files with timestamps for captioning."
      },
      "source_url": "https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/src/voxcpm/cli.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/OpenBMB/VoxCPM/commit/300e4260b509066151d623dc9c0aa922cf82232b",
        "occurred_at": "2026-11-09T07:36:57Z",
        "reviewed_at": "2026-12-25T07:34:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 提交时间在复核前三个日历月内。",
          "en": "The commit falls within the three-calendar-month activity window."
        }
      }
    ],
    "sources": [
      {
        "title": "VoxCPM2 README",
        "url": "https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/README.md"
      },
      {
        "title": "Command-line interface",
        "url": "https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/src/voxcpm/cli.py"
      },
      {
        "title": "Python dependencies",
        "url": "https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/pyproject.toml"
      },
      {
        "title": "VoxCPM2 model card",
        "url": "https://huggingface.co/openbmb/VoxCPM2"
      },
      {
        "title": "PyPI 2.0.3 metadata",
        "url": "https://pypi.org/pypi/voxcpm/2.0.3/json"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "cli",
        "python-sdk",
        "http-api"
      ],
      "capabilities": [
        "prompt-controlled-voice-design",
        "multilingual-48khz-tts",
        "reference-audio-voice-cloning",
        "batch-narration-with-timestamps",
        "openai-compatible-speech-serving"
      ],
      "inputs": [
        "text",
        "natural-language-prompt",
        "audio",
        "model-weights"
      ],
      "outputs": [
        "audio",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "cuda-gpu",
        "apple-silicon"
      ],
      "callable_entrypoint": "voxcpm design",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "OpenBMB/VoxCPM",
    "repo_node_id": "R_kgDOPwqvLQ",
    "stargazers_count": 44623,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:30:00Z",
    "source_url": "https://api.github.com/repos/OpenBMB/VoxCPM"
  }
}
```

</details>
