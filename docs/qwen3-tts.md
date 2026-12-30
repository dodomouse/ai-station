# Qwen3-TTS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 15474 |
| 评估时间 / Evaluated at | 2026-12-25T07:31:02Z |

## 中文

Qwen3-TTS 可在本地免费合成中文、英语、日语等十种语言的语音，无需开通付费云端 API。为讲解视频配音时，Codex 或 Gemini 可按镜头整理台词、语言和说话人，调用 Python 脚本批量生成 WAV，再按镜头编号交给剪辑工具。

### 选择模型

- **CustomVoice** 提供九种预设音色。1.7B 版本可用自然语言指定语气和语速。0.6B 版本也能选音色，官方表格仅为 1.7B 版本列出指令控制。
- **VoiceDesign** 根据文字描述设计音色。**Base** 可使用参考录音复现声音，仅使用获得授权的录音和声音。

### 环境与入门

1. 按[官方指南](https://github.com/QwenLM/Qwen3-TTS/blob/main/README.md)创建独立 Python 3.12 环境，运行 `python -m pip install -U qwen-tts soundfile`。首次使用需下载模型，也可以给 `from_pretrained` 传本地模型目录。
2. [下方示例](#本地示例--local-example)使用支持 BF16 的 CUDA 显卡和匹配的 PyTorch。先确认显存能容纳 1.7B 模型。FlashAttention 2 是可选加速项。
3. 将示例保存为 `narrate.py`，运行 `python narrate.py` 生成 `scene-01.wav`。批量处理时给 `text`、`language`、`speaker` 和 `instruct` 传入一一对应的列表，按返回的采样率逐条写入文件。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/QwenLM/Qwen3-TTS)于 2026-12-25T07:23:04Z 记录 15474 Star，达到总量门槛。[2026-12-16 · issue #411](https://github.com/QwenLM/Qwen3-TTS/issues/411) 记录了用户反馈。本次仅复核文档，未安装或运行上游项目。

## English

Qwen3-TTS synthesizes speech locally in ten languages, including Chinese, English and Japanese. The local workflow is free to run without a paid API. Codex or Gemini can prepare a script for each scene, batch the lines by speaker and save numbered WAV clips for a video editor.

### Choosing a model

- **CustomVoice** offers nine preset speakers. Choose the 1.7B version to direct tone and pace with natural language. The 0.6B version supports speaker selection but lacks the instruction control listed for 1.7B.
- **VoiceDesign** creates a voice from a description. **Base** can reproduce a voice from reference audio. Use only recordings and voices you have permission to use.

### Requirements and first run

1. Follow the [official guide](https://github.com/QwenLM/Qwen3-TTS/blob/main/README.md) to set up an isolated Python 3.12 environment. Run `python -m pip install -U qwen-tts soundfile`. Allow the initial model download, or pass a local directory to `from_pretrained`.
2. The [example below](#本地示例--local-example) assumes a BF16-capable CUDA GPU, compatible PyTorch and enough video memory for the 1.7B model. FlashAttention 2 is optional.
3. Save the example as `narrate.py` and run `python narrate.py` to create `scene-01.wav`. To batch scenes, pass aligned lists for `text`, `language`, `speaker` and `instruct`, then save each waveform at the returned sample rate.

### Review and sources

The [GitHub repository snapshot](https://api.github.com/repos/QwenLM/Qwen3-TTS) recorded 15474 Stars at 2026-12-25T07:23:04Z, meeting the total-Star threshold. [Issue #411](https://github.com/QwenLM/Qwen3-TTS/issues/411) was opened on 2026-12-16. This review covered documentation only. We did not install or run the software.

## 本地示例 / Local example

```python
import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel

model = Qwen3TTSModel.from_pretrained(
    "Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice",
    device_map="cuda:0",
    dtype=torch.bfloat16,
)
clips, sample_rate = model.generate_custom_voice(
    text="第一颗星星亮起时，湖面上的雾刚刚散开。",
    language="Chinese",
    speaker="Vivian",
    instruct="轻声讲述，语速稍慢。",
)
sf.write("scene-01.wav", clips[0], sample_rate)
```

## Review evidence

- [Official README](https://github.com/QwenLM/Qwen3-TTS/blob/main/README.md)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:31:02Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "qwen3-tts",
    "name": "Qwen3-TTS",
    "repository": "QwenLM/Qwen3-TTS",
    "repo_node_id": "R_kgDOQ-D4bA",
    "category": "media",
    "summary": {
      "zh-CN": "基于 qwen-tts Python 库的本地十语种语音合成模型，支持预设音色、自然语言语气控制、音色设计、参考音频克隆与批量 WAV 生成。",
      "en": "Local Python speech-synthesis SDK (qwen-tts) generating voiceovers in ten languages with preset speakers, prosody instructions, voice design, cloning, and batch WAV export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:31:02Z",
        "en": "2026-12-25T07:31:02Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "Codex 或 Gemini 可调用 Python 脚本，把分镜台词和语气指令转为可剪辑的 WAV 文件。",
        "en": "Codex or Gemini can run a Python script to convert scene dialogue and style instructions into WAV clips for editing."
      },
      "source_url": "https://github.com/QwenLM/Qwen3-TTS/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/QwenLM/Qwen3-TTS/issues/411",
        "occurred_at": "2026-12-16T19:30:24Z",
        "reviewed_at": "2026-12-25T07:31:02Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "用户在复核期内提交了针对西班牙语地区口音控制的反馈。",
          "en": "A user requested regional accent control for Spanish in VoiceDesign during the review window."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/QwenLM/Qwen3-TTS/blob/main/README.md"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "multilingual-tts-synthesis",
        "instruction-controlled-prosody",
        "text-prompted-voice-design",
        "reference-audio-voice-cloning",
        "batch-wav-narration"
      ],
      "inputs": [
        "text",
        "natural-language-prompt",
        "audio",
        "model-weights"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "cross-platform",
        "cuda-gpu"
      ],
      "callable_entrypoint": "from qwen_tts import Qwen3TTSModel",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "QwenLM/Qwen3-TTS",
    "repo_node_id": "R_kgDOQ-D4bA",
    "stargazers_count": 15474,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:04Z",
    "source_url": "https://api.github.com/repos/QwenLM/Qwen3-TTS"
  }
}
```

</details>
