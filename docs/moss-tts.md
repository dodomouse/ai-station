# MOSS-TTS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4495 |
| 评估时间 / Evaluated at | 2026-12-25T07:31:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:23:05Z |

## 中文

MOSS-TTS 用于多语种长篇配音，可控制发音与时长，并通过 llama.cpp 和 ONNX 在本地合成语音。

Codex 或 Gemini 可逐段调用 Python 模块，把中文解说稿转成 WAV。为每段指定不同的输出文件，便于按时间轴插入旁白。

### 主要功能

- MOSS-TTS v1.5 覆盖中文、粤语、英语等 31 种语言，支持混合语言朗读、拼音或 IPA 发音控制及词元级时长控制。
- 本地 MOSS-TTS-Delay 后端用 llama.cpp 加载 GGUF 权重，用 ONNX Runtime 处理音频。可选 `--reference` 指定已获说话人授权的参考录音。

### 环境要求

下面的 Linux CPU 示例使用 Python 3.12、GCC、CMake 和 [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli)。需先下载权重并编译桥接库，之后可免费本地推理，无需付费 API。

### 使用限制

语言与控制方式取决于模型和后端。示例使用 GGUF 版的基础文本合成，v1.5 的全部控制功能不能直接套用到这个命令。长稿应按段切开，避免超过上下文长度。

### 开始使用

将 MOSS-TTS 与 llama.cpp 源码放在同级目录。按下方后端指南在 `llama.cpp/build` 编译共享库，再进入 MOSS-TTS 根目录，在全新 Python 环境中执行下列命令。

```sh
python -m pip install -e ".[llama-cpp]" onnxruntime huggingface_hub
hf download OpenMOSS-Team/MOSS-TTS-GGUF --local-dir weights/MOSS-TTS-GGUF
hf download OpenMOSS-Team/MOSS-Audio-Tokenizer-ONNX --local-dir weights/MOSS-Audio-Tokenizer-ONNX
bash moss_tts_delay/llama_cpp/build_bridge.sh ../llama.cpp
python -m moss_tts_delay.llama_cpp --config configs/llama_cpp/cpu-only.yaml \
  --text "夜幕降临，小镇的灯火逐渐亮起。" --output narration.wav
```

### 收录与来源

[GitHub](https://api.github.com/repos/OpenMOSS/MOSS-TTS) 在 2026-12-25T07:23:05Z 记录了 4495 个 Star，达到 1,000 个 Star 的门槛。窗口内有提交记录 [2026-11-28 · commit](https://github.com/OpenMOSS/MOSS-TTS/commit/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0)。本次仅核对文档，未安装或运行项目。

- [Official README](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/README.md)
- [llama.cpp inference guide](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/moss_tts_delay/llama_cpp/README.md)
- [CPU configuration](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/configs/llama_cpp/cpu-only.yaml)
- [CLI arguments](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/moss_tts_delay/llama_cpp/pipeline.py)
- [Python package](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/pyproject.toml)

## English

MOSS-TTS supports long-form multilingual narration, pronunciation and duration controls, and local inference with llama.cpp and ONNX.

Codex or Gemini can invoke a Python module for each paragraph of a script, saving separate WAV files for placement on a video timeline.

### Features

- MOSS-TTS v1.5 supports 31 languages including Mandarin, Cantonese and English. It can switch languages, specify pronunciations with Pinyin or IPA and control token durations.
- The local MOSS-TTS-Delay backend loads GGUF weights with llama.cpp and processes audio using ONNX Runtime. Use `--reference` only with the speaker’s permission.

### Requirements

The Linux CPU example uses Python 3.12, GCC, CMake and the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli). Download the weights and build the bridge before inference. Local synthesis is free and requires no paid API.

### Limitations

Language coverage and controls depend on the checkpoint and backend. This GGUF command demonstrates basic synthesis. Some v1.5 controls require other interfaces. Split long scripts into paragraphs to stay within the context window.

### Getting started

Place the MOSS-TTS and llama.cpp source directories side by side. Follow the backend guide below to build shared libraries in `llama.cpp/build`. Run the following from the MOSS-TTS root in a fresh Python environment.

```sh
python -m pip install -e ".[llama-cpp]" onnxruntime huggingface_hub
hf download OpenMOSS-Team/MOSS-TTS-GGUF --local-dir weights/MOSS-TTS-GGUF
hf download OpenMOSS-Team/MOSS-Audio-Tokenizer-ONNX --local-dir weights/MOSS-Audio-Tokenizer-ONNX
bash moss_tts_delay/llama_cpp/build_bridge.sh ../llama.cpp
python -m moss_tts_delay.llama_cpp --config configs/llama_cpp/cpu-only.yaml \
  --text "At dusk, the town lights up." --output narration.wav
```

### Review and sources

[GitHub](https://api.github.com/repos/OpenMOSS/MOSS-TTS) recorded 4495 Stars at 2026-12-25T07:23:05Z, above the 1,000-Star threshold. Recent activity includes this [2026-11-28 · commit](https://github.com/OpenMOSS/MOSS-TTS/commit/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0). We reviewed the documentation without installing or running the project.

- [Official README](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/README.md)
- [llama.cpp inference guide](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/moss_tts_delay/llama_cpp/README.md)
- [CPU configuration](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/configs/llama_cpp/cpu-only.yaml)
- [CLI arguments](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/moss_tts_delay/llama_cpp/pipeline.py)
- [Python package](https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/pyproject.toml)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:31:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "moss-tts",
    "name": "MOSS-TTS",
    "repository": "OpenMOSS/MOSS-TTS",
    "repo_node_id": "R_kgDORK0TMg",
    "category": "media",
    "summary": {
      "zh-CN": "覆盖中粤英等 31 种语言的长篇语音合成工具，支持拼音/IPA 发音与时长控制，并可通过 llama.cpp（GGUF）与 ONNX 在本地离线推理。",
      "en": "Multilingual long-form text-to-speech toolkit (31 languages) with pinyin/IPA pronunciation and duration controls, supporting local GGUF + ONNX inference via llama.cpp."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:31:50Z",
        "en": "2026-12-25T07:31:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "Codex 或 Gemini 可逐段调用 Python 模块，把中文解说稿转成 WAV。为每段指定不同的输出文件，便于按时间轴插入旁白。",
        "en": "Codex or Gemini can invoke a Python module for each paragraph of a script, saving separate WAV files for placement on a video timeline."
      },
      "source_url": "https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/OpenMOSS/MOSS-TTS/commit/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0",
        "occurred_at": "2026-11-28T06:18:43Z",
        "reviewed_at": "2026-12-25T07:31:50Z",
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
        "url": "https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/README.md"
      },
      {
        "title": "llama.cpp inference guide",
        "url": "https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/moss_tts_delay/llama_cpp/README.md"
      },
      {
        "title": "CPU configuration",
        "url": "https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/configs/llama_cpp/cpu-only.yaml"
      },
      {
        "title": "CLI arguments",
        "url": "https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/moss_tts_delay/llama_cpp/pipeline.py"
      },
      {
        "title": "Python package",
        "url": "https://github.com/OpenMOSS/MOSS-TTS/blob/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0/pyproject.toml"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "multilingual-longform-tts",
        "pinyin-ipa-pronunciation-control",
        "token-level-duration-control",
        "llamacpp-gguf-onnx-local-inference"
      ],
      "inputs": [
        "text",
        "audio",
        "json-yaml"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "cuda-gpu"
      ],
      "callable_entrypoint": "python -m moss_tts_delay.llama_cpp",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "OpenMOSS/MOSS-TTS",
    "repo_node_id": "R_kgDORK0TMg",
    "stargazers_count": 4495,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:05Z",
    "source_url": "https://api.github.com/repos/OpenMOSS/MOSS-TTS"
  }
}
```

</details>
