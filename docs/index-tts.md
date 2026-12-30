# IndexTTS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[index-tts/index-tts](https://github.com/index-tts/index-tts)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 25665 |
| 评估时间 / Evaluated at | 2026-12-25T07:34:00Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:30:00Z |

## 中文

IndexTTS 用参考录音合成多语种配音，可分别控制音色和情绪，2.5 版还可调节语速。

Codex 或 Gemini 可调用本地 Python 脚本，为同一角色生成多语种台词。每句输出单独的 WAV 文件，方便试听和替换。

### 主要功能

- IndexTTS-2.5 支持中文、英语、日语、西班牙语和阿拉伯语。可用拼音指定中文读音。
- Python 接口 `tts.infer()` 可用 `emo_audio_prompt` 提供情绪参考，用 `emo_alpha` 调节强度。2.5 版的 `duration_factor` 大于 1 时放慢，小于 1 时加快。
- 配好 2.5 版权重后，运行 `uv run webui.py` 可在浏览器中试听。需要部署推理服务时，可参考官方 README 链接的 vLLM 部署指南。

### 环境要求

使用 Python 3.10 或 3.11、uv 和 PyTorch。2.5 版会检测 CUDA、Apple MPS 等设备，也有 CPU 路径。可用 `tools/gpu_check.py` 确认设备。首次运行需要下载权重和辅助模型。

### 使用限制

在协议允许范围内可免费本地推理，无需付费 API。项目采用自定义 bilibili Model Use License Agreement，部分组织须另获书面许可。商用、分发或训练其他模型前，请核对对应版本的代码和权重授权。参考录音须获说话人明确同意。

### 开始使用

在仓库根目录准备已授权的 `reference.wav`。以下命令面向 2.5 版，使用 Bash 和预先安装的 uv。若使用 2 版，将 `IndexTeam/IndexTTS-2` 下载至 `checkpoints_2`，按 README 从 `indextts.infer_v2` 导入 `IndexTTS2` 并显式指定该目录和配置文件。直接运行 `infer_v2.py` 会进入基准测试。

```sh
uv sync
uv tool install huggingface-hub
hf download IndexTeam/IndexTTS-2.5 --local-dir checkpoints
uv run tools/gpu_check.py
PYTHONPATH="$PYTHONPATH:." uv run indextts/infer_v2_5.py \
  --cfg_path checkpoints/config.yaml --model_dir checkpoints \
  --prompt_wav reference.wav --lang ZH \
  --text "雨停了，我们去码头看看吧。" --output scene-01.wav
```

### 收录与来源

[GitHub](https://api.github.com/repos/index-tts/index-tts) 在 2026-12-25T07:30:00Z 记录了 25665 个 Star，达到 1,000 个 Star 的门槛。窗口内有提交记录 [2026-09-29 · commit](https://github.com/index-tts/index-tts/commit/d9e41aac89fd00b3d71497fddb287b7f24613712)。本次仅核对文档，未安装或运行项目。

- [Official README](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/README.md)
- [IndexTTS-2.5 CLI and Python API](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/indextts/infer_v2_5.py)
- [IndexTTS-2 Python API](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/indextts/infer_v2.py)
- [bilibili Model Use License Agreement](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/LICENSE)
- [Python package](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/pyproject.toml)
- [IndexTTS-2.5 model card](https://huggingface.co/IndexTeam/IndexTTS-2.5)

## English

IndexTTS synthesizes multilingual speech from a reference clip with separate voice and emotion controls. Version 2.5 also adjusts speaking speed.

Codex or Gemini can run a local Python script to voice one character in multiple languages, rendering each line to a separate WAV file for review and replacement.

### Features

- IndexTTS-2.5 supports Chinese, English, Japanese, Spanish and Arabic. Pinyin can guide Mandarin pronunciation.
- The Python method `tts.infer()` accepts a separate emotion clip via `emo_audio_prompt` and scales its influence with `emo_alpha`. In 2.5, a `duration_factor` above 1 slows speech and a value below 1 speeds it up.
- With the 2.5 weights in place, run `uv run webui.py` to preview voices in a browser. For a shared inference service, see the vLLM deployment guide linked in the official README.

### Requirements

Use Python 3.10 or 3.11, uv and PyTorch. Version 2.5 detects accelerators including CUDA and Apple MPS and includes a CPU path. Check the device with `tools/gpu_check.py`. Allow for checkpoint and auxiliary model downloads on first use.

### Limitations

Local inference is free within the terms of the custom bilibili Model Use License Agreement. No paid API is required. Some organizations need separate written permission. Check the applicable code and weight terms before commercial use, redistribution or training other models. Get explicit consent for reference recordings.

### Getting started

Place an authorized `reference.wav` in the repository root. Run this 2.5 example in Bash with uv installed. For version 2, download `IndexTeam/IndexTTS-2` into `checkpoints_2`, import `IndexTTS2` from `indextts.infer_v2` and pass that directory and its config file as shown in the README. Running `infer_v2.py` directly starts a benchmark.

```sh
uv sync
uv tool install huggingface-hub
hf download IndexTeam/IndexTTS-2.5 --local-dir checkpoints
uv run tools/gpu_check.py
PYTHONPATH="$PYTHONPATH:." uv run indextts/infer_v2_5.py \
  --cfg_path checkpoints/config.yaml --model_dir checkpoints \
  --prompt_wav reference.wav --lang EN \
  --text "The rain has stopped. Let’s walk down to the pier." --output scene-01.wav
```

### Review and sources

[GitHub](https://api.github.com/repos/index-tts/index-tts) recorded 25665 Stars at 2026-12-25T07:30:00Z, above the 1,000-Star threshold. Recent activity includes this [2026-09-29 · commit](https://github.com/index-tts/index-tts/commit/d9e41aac89fd00b3d71497fddb287b7f24613712). We reviewed the documentation without installing or running the project.

- [Official README](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/README.md)
- [IndexTTS-2.5 CLI and Python API](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/indextts/infer_v2_5.py)
- [IndexTTS-2 Python API](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/indextts/infer_v2.py)
- [bilibili Model Use License Agreement](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/LICENSE)
- [Python package](https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/pyproject.toml)
- [IndexTTS-2.5 model card](https://huggingface.co/IndexTeam/IndexTTS-2.5)

## Review evidence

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
    "id": "index-tts",
    "name": "IndexTTS",
    "repository": "index-tts/index-tts",
    "repo_node_id": "R_kgDON1G5Sg",
    "category": "media",
    "summary": {
      "zh-CN": "支持中英日西阿多语种的本地声音克隆套件（IndexTTS-2.5，提供 Python/CLI/WebUI），支持拼音纠音、音色与情绪分离控制及语速调节。",
      "en": "Local Python SDK, CLI, and WebUI (IndexTTS-2.5) for multilingual voice cloning (ZH/EN/JA/ES/AR) with decoupled voice and emotion controls and speaking-speed adjustment."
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
        "zh-CN": "Codex 或 Gemini 可调用本地 Python 脚本，为同一角色生成多语种台词。每句输出单独的 WAV 文件，方便试听和替换。",
        "en": "Codex or Gemini can run a local Python script to voice one character in multiple languages, rendering each line to a separate WAV file for review and replacement."
      },
      "source_url": "https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/index-tts/index-tts/commit/d9e41aac89fd00b3d71497fddb287b7f24613712",
        "occurred_at": "2026-09-29T16:06:52Z",
        "reviewed_at": "2026-12-25T07:34:00Z",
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
        "url": "https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/README.md"
      },
      {
        "title": "IndexTTS-2.5 CLI and Python API",
        "url": "https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/indextts/infer_v2_5.py"
      },
      {
        "title": "IndexTTS-2 Python API",
        "url": "https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/indextts/infer_v2.py"
      },
      {
        "title": "bilibili Model Use License Agreement",
        "url": "https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/LICENSE"
      },
      {
        "title": "Python package",
        "url": "https://github.com/index-tts/index-tts/blob/d9e41aac89fd00b3d71497fddb287b7f24613712/pyproject.toml"
      },
      {
        "title": "IndexTTS-2.5 model card",
        "url": "https://huggingface.co/IndexTeam/IndexTTS-2.5"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "python-sdk",
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "multilingual-zero-shot-voice-cloning",
        "decoupled-voice-and-emotion-control",
        "speaking-duration-speed-control",
        "chinese-pinyin-pronunciation-override"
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
        "cuda-gpu",
        "apple-silicon"
      ],
      "callable_entrypoint": "uv run webui.py",
      "constraints": [
        "local-offline-capable",
        "source-available-components"
      ]
    }
  },
  "snapshot": {
    "full_name": "index-tts/index-tts",
    "repo_node_id": "R_kgDON1G5Sg",
    "stargazers_count": 25665,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:30:00Z",
    "source_url": "https://api.github.com/repos/index-tts/index-tts"
  }
}
```

</details>
