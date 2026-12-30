# edge-tts

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[rany2/edge-tts](https://github.com/rany2/edge-tts)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 12935 |
| 评估时间 / Evaluated at | 2026-12-25T07:34:00Z |

## 中文

**合成需要联网，台词会发送给微软。** edge-tts 是一个开源 Python 客户端，通过 WebSocket 调用 Microsoft Edge 在线语音服务。Codex 或 Gemini 可在本机运行一条命令，为每个镜头生成同名的 MP3 配音与 SRT 定时字幕。当前用法无需付费 API 密钥、Edge 浏览器、GPU 或本地模型权重。

### 开始使用

准备 Python 3.9 或更高版本及 uv。先列出当前可用音色，确认列表中有示例所用的普通话音色，或换成其他中文、英语等语种的音色。生成后把两个文件一起导入剪辑工具。

```sh
uvx edge-tts --list-voices
uvx edge-tts --voice zh-CN-XiaoxiaoNeural --text "小船慢慢驶进港口。" \
  --write-media scene-01.mp3 --write-subtitles scene-01.srt
```

### 调整与限制

- 用 `--rate=-10%` 放慢语速，或通过 `--pitch` 和 `--volume` 调整音高与音量。服务不接受自定义 SSML。
- 也可用 `python -m pip install edge-tts` 安装 Python 库。只需音频时，调用 `edge_tts.Communicate(text, voice).save_sync("scene-01.mp3")`。
- 这是第三方客户端。音色可用性和服务接口可能变化，批量请求可能受限。出现 `NoAudioReceived` 时先降低请求频率，再查看[故障排查指南](https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/TROUBLESHOOTING.md)。需在本机处理的保密稿件应选离线模型。

### 收录与来源

[仓库元数据](https://api.github.com/repos/rany2/edge-tts)在 2026-12-25T07:30:00Z 记录了 12935 Star，达到总量门槛。[2026-12-24 的提交](https://github.com/rany2/edge-tts/commit/9176e8bed3575e5572127044f2bf0d0ced5337d2)修复了进度条在处理含控制字符的文本时停滞的问题。本次仅核对文档和源码，未安装或运行上游项目。

## English

**Speech synthesis requires an internet connection and sends the script to Microsoft.** The open-source edge-tts Python client connects to the Microsoft Edge online speech service over WebSocket. Codex or Gemini can run one local command per scene to produce an MP3 voiceover and a matching SRT subtitle file. The documented workflow requires no paid API key, Edge browser, GPU or local model weights.

### Getting started

Use Python 3.9 or later and uv. List the currently available voices first. Check that the Mandarin voice below is available, or substitute another listed voice for Chinese, English or another language. Import both files into your video editor.

```sh
uvx edge-tts --list-voices
uvx edge-tts --voice zh-CN-XiaoxiaoNeural --text "小船慢慢驶进港口。" \
  --write-media scene-01.mp3 --write-subtitles scene-01.srt
```

### Controls and limitations

- Add `--rate=-10%` to slow the speech down, or adjust `--pitch` and `--volume`. The service does not accept custom SSML.
- For Python, run `python -m pip install edge-tts`. For audio alone, call `edge_tts.Communicate(text, voice).save_sync("scene-01.mp3")`.
- This is a third-party client. Available voices and the service interface can change, and bulk requests may be rate-limited. If you see `NoAudioReceived`, slow down requests and consult the [troubleshooting guide](https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/TROUBLESHOOTING.md). Choose an offline model for scripts that must stay on your machine.

### Review and sources

The [repository metadata](https://api.github.com/repos/rany2/edge-tts) showed 12935 Stars at 2026-12-25T07:30:00Z, meeting the total-Star threshold. A [commit on 2026-12-24](https://github.com/rany2/edge-tts/commit/9176e8bed3575e5572127044f2bf0d0ced5337d2) fixed progress reporting for text containing control characters. We reviewed the documentation and source code without installing or running the software.

## Review evidence

- [Official README](https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/README.md)
- [Python requirements](https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/pyproject.toml)
- [WebSocket client and Python API](https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/src/edge_tts/communicate.py)
- [Troubleshooting](https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/TROUBLESHOOTING.md)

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
    "id": "edge-tts",
    "name": "edge-tts",
    "repository": "rany2/edge-tts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNjYxNDY0NDc=",
    "category": "media",
    "summary": {
      "zh-CN": "通过命令行与 Python 库调用 Microsoft Edge 在线语音服务，无需 API 密钥即可同步生成 MP3 配音与 SRT 定时字幕。",
      "en": "Python CLI and library that calls the Microsoft Edge online speech service over WebSocket to synthesize MP3 voiceovers and matching SRT subtitles without an API key."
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
        "zh-CN": "Codex 或 Gemini 可按镜头运行命令，将公开台词转成同名音频与定时字幕文件，交给剪辑工具。",
        "en": "Codex or Gemini can run the CLI for each scene to produce a matched pair of audio and timed subtitle files for a video editor."
      },
      "source_url": "https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/rany2/edge-tts/commit/9176e8bed3575e5572127044f2bf0d0ced5337d2",
        "occurred_at": "2026-12-24T10:55:47Z",
        "reviewed_at": "2026-12-25T07:34:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交修复了文本含控制字符时命令行进度条停滞的问题。",
          "en": "The commit fixed a stalled CLI progress bar when input contained control characters."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/README.md"
      },
      {
        "title": "Python requirements",
        "url": "https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/pyproject.toml"
      },
      {
        "title": "WebSocket client and Python API",
        "url": "https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/src/edge_tts/communicate.py"
      },
      {
        "title": "Troubleshooting",
        "url": "https://github.com/rany2/edge-tts/blob/9176e8bed3575e5572127044f2bf0d0ced5337d2/TROUBLESHOOTING.md"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "text-to-speech-synthesis",
        "srt-subtitle-generation",
        "multilingual-neural-voices",
        "prosody-rate-pitch-control"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "audio",
        "subtitle-srt"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "uvx edge-tts --list-voices",
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "rany2/edge-tts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNjYxNDY0NDc=",
    "stargazers_count": 12935,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:30:00Z",
    "source_url": "https://api.github.com/repos/rany2/edge-tts"
  }
}
```

</details>
