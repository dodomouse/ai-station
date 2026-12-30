# Pocket TTS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[kyutai-labs/pocket-tts](https://github.com/kyutai-labs/pocket-tts)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 10737 |
| 评估时间 / Evaluated at | 2026-12-25T07:31:00Z |

## 中文

Pocket TTS 可以在本机 CPU 上把解说词合成为 WAV。具备终端权限的 Codex 或 Gemini 可以按镜头调用命令行生成旁白，也可以用 Python 批量处理台词。使用预设音色在本地免费合成，无需 GPU 或付费语音 API。

### 开始使用

在 Python 3.10–3.14 虚拟环境中运行以下命令。Python 包依赖 PyTorch 2.5 或更高版本。首次使用通常需要联网下载模型和音色。

```bash
python -m pip install pocket-tts
pocket-tts generate --language english --voice alba --text "Watch the moon rise over the lake."
```

默认输出为当前目录下的 `tts_output.wav`。逐段生成时，每次先将文件改为对应镜头名，再运行下一次命令。批量处理时，可按[官方示例](https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/README.md#using-it-as-a-python-library)用 `TTSModel.load_model()` 加载一次模型，调用 `get_state_for_audio_prompt("alba")` 取得音色状态，逐段传给 `generate_audio()`。也可运行 `pocket-tts serve`，通过本地 HTTP 接口复用已加载的模型。

### 语种与限制

- [官方模型](https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/README.md#main-takeaways)覆盖英语、法语、德语、葡萄牙语、意大利语、西班牙语和荷兰语。中文需另选模型，例如社区的 [PocketTTS-ZH-6L](https://huggingface.co/hustfyb/PocketTTS-ZH-6L)，按其说明安装额外依赖和运行脚本。
- 使用预设音色前请查看[各音色授权](https://huggingface.co/kyutai/tts-voices)。克隆音色须取得说话人明确授权，并按[模型页面](https://huggingface.co/kyutai/pocket-tts)要求申请访问、登录 Hugging Face。无克隆权限时，支持回退的配置仍可使用预设音色。
- 本次仅核对文档和源代码，未安装或运行项目。

## English

Pocket TTS turns narration scripts into WAV files on a local CPU. With terminal access, Codex or Gemini can generate one clip per scene through the CLI or process a batch in Python. Local synthesis with preset voices is free and requires neither a GPU nor a paid speech API.

### Getting started

Run these commands in a Python 3.10–3.14 virtual environment. The package requires PyTorch 2.5 or later. The first run typically downloads the model and voice files.

```bash
python -m pip install pocket-tts
pocket-tts generate --language english --voice alba --text "Watch the moon rise over the lake."
```

The default output is `tts_output.wav` in the working directory. Rename it for each scene before generating the next clip. For batches, follow the [Python example](https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/README.md#using-it-as-a-python-library) to load the model once with `TTSModel.load_model()`, obtain the voice state with `get_state_for_audio_prompt("alba")`, and reuse it in each call to `generate_audio()`. The `pocket-tts serve` command keeps the model in memory for local HTTP requests.

### Languages and limitations

- [Official models](https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/README.md#main-takeaways) cover English, French, German, Portuguese, Italian, Spanish and Dutch. Chinese requires a separate model such as the community project [PocketTTS-ZH-6L](https://huggingface.co/hustfyb/PocketTTS-ZH-6L). Follow its own setup and demo instructions.
- Check the [terms for each preset](https://huggingface.co/kyutai/tts-voices). Voice cloning requires the speaker’s explicit permission, access to the [gated model](https://huggingface.co/kyutai/pocket-tts) and a Hugging Face login. Configurations with fallback weights can still use presets without cloning access.
- This review covered documentation and source code. We did not install or run the project.

## Review evidence

[GitHub 仓库快照 / Repository metadata](https://api.github.com/repos/kyutai-labs/pocket-tts) · 2026-12-25T07:23:04Z · 10,737 Stars ≥ 1,000

[2026-12-18 · 英文引号规范化 / Normalize English quotation marks](https://github.com/kyutai-labs/pocket-tts/commit/796abfa0037a4172e9334566b3cfbf6df8eec240) · [Python 依赖 / Dependencies](https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/pyproject.toml) · [音色加载 / Voice loading](https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/pocket_tts/models/tts_model.py)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:31:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pocket-tts",
    "name": "Pocket TTS",
    "repository": "kyutai-labs/pocket-tts",
    "repo_node_id": "R_kgDOQ1hYwA",
    "category": "media",
    "summary": {
      "zh-CN": "Kyutai 开源的本地 CPU 语音合成 CLI 与 Python 库，官方模型支持 7 种语言离线生成 WAV 旁白、HTTP 复用与授权音色克隆。",
      "en": "Kyutai's local CPU text-to-speech CLI (pocket-tts generate / serve) and Python SDK synthesizing offline WAV narration in 7 languages with authorized voice cloning."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:31:00Z",
        "en": "2026-12-25T07:31:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "Codex 或 Gemini 可调用本地命令或 Python 接口，为视频分镜批量合成旁白。",
        "en": "Codex or Gemini can use local commands or Python to synthesize narration for each scene in a video."
      },
      "source_url": "https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/kyutai-labs/pocket-tts/commit/796abfa0037a4172e9334566b3cfbf6df8eec240",
        "occurred_at": "2026-12-18T16:20:11Z",
        "reviewed_at": "2026-12-25T07:31:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交统一英文模型对弯双引号的处理，位于三个月复核期内。",
          "en": "This commit normalized curly double quotes for English models within the three-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/README.md"
      },
      {
        "title": "Package requirements",
        "url": "https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/pyproject.toml"
      },
      {
        "title": "Voice loading",
        "url": "https://github.com/kyutai-labs/pocket-tts/blob/796abfa0037a4172e9334566b3cfbf6df8eec240/pocket_tts/models/tts_model.py"
      },
      {
        "title": "Model card",
        "url": "https://huggingface.co/kyutai/pocket-tts"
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
        "local-cpu-wav-narration",
        "persistent-http-tts-server",
        "preset-and-authorized-voice-cloning",
        "batch-python-scene-voiceover"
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
      "callable_entrypoint": "pocket-tts generate",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "kyutai-labs/pocket-tts",
    "repo_node_id": "R_kgDOQ1hYwA",
    "stargazers_count": 10737,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:04Z",
    "source_url": "https://api.github.com/repos/kyutai-labs/pocket-tts"
  }
}
```

</details>
