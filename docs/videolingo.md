# VideoLingo

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Huanshere/VideoLingo](https://github.com/Huanshere/VideoLingo)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 19876 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:34.198862Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:30.118856Z |

## 中文

给外语教程做双语字幕时，VideoLingo 可以从视频或音频生成原文和译文 SRT。手头已有 SRT 时，可直接翻译，省去语音识别。视频还可导出带字幕或配音的版本。

### 主要功能

默认用 Qwen3-ASR 转写、Qwen3-ForcedAligner 逐词对齐，再按长度限制切分字幕。可提供术语表统一译名，选择直译或进一步润色。配音可选 GPT-SoVITS、Edge TTS 等后端。

### 环境要求

Windows、macOS 和 Linux 均可从源码启动。准备 uv、Python 3.12 和 FFmpeg。翻译需配置支持结构化 JSON 的 OpenAI 兼容服务地址、密钥和模型。运行 `uv run start.py` 可在 Streamlit 侧栏设置，HTTP 服务读取 `config.yaml`。

### 使用限制

本地 API 一次只执行一个操作，所有任务共用 `output/`。仅有音频或 SRT 时只能制作字幕。混合语言、噪声和数字可能影响时间戳，配音也不会自动为每位说话人分配独立音色。

### 开始使用

1. 在项目根目录配置 `config.yaml`，运行 `uv run start.py --api`，打开 `http://localhost:8000/docs`。
2. 确保 `output/` 为空或尚未创建。向 `POST /input` 提交 `{"source":"/data/lesson.mp4"}`，换成服务所在机器上 `output/` 之外的实际路径。
3. 用 `GET /status` 确认准备成功且 `active` 为 `false`，再向 `POST /run` 提交 `{"stage":"subtitles","target_language":"Chinese"}`。
4. 完成后查看状态中的 `files`，用 `GET /files/src.srt` 和 `GET /files/trans.srt` 下载原文和译文，抽查术语与时间轴。

### 收录与来源

[2026-12-30 · Commit 5cf054c](https://github.com/Huanshere/VideoLingo/commit/5cf054c879d53431dba5fff35efcb20aee99ded2) · 该提交合并了 VideoLingo 的 PR #680。 [GitHub API](https://api.github.com/repos/Huanshere/VideoLingo) 在 2026-12-30T04:21:30.118856Z 记录了 19876 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。X 链接仅记录发现渠道。

[README.md](https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/README.md) · [api.py](https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/api.py) · [Dockerfile](https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/Dockerfile)

[X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top)

## English

VideoLingo can turn a narrated tutorial into separate source and translated SRT tracks. An existing SRT file can go straight to translation. Video inputs also support subtitled or dubbed video exports.

### Features

The default pipeline transcribes with Qwen3-ASR, aligns words with Qwen3-ForcedAligner and splits captions to a length limit. Supply a glossary for consistent terminology and optionally refine the direct translation. Dubbing backends include GPT-SoVITS and Edge TTS.

### Requirements

The source install supports Windows, macOS and Linux. Prepare uv, Python 3.12 and FFmpeg. Translation needs an OpenAI-compatible endpoint, API key and model capable of returning structured JSON. Run `uv run start.py` to configure the Streamlit sidebar. The HTTP service reads `config.yaml`.

### Limitations

The local API runs one operation at a time in a shared `output/` directory. Audio and SRT inputs support subtitles only. Check word timing around language switches, noise and numbers. Dubbing does not automatically assign a distinct voice to each speaker.

### Getting started

1. Configure `config.yaml` in the repository root, run `uv run start.py --api` and open `http://localhost:8000/docs`.
2. Start with an empty or absent `output/` directory. Send `{"source":"/data/lesson.mp4"}` to `POST /input`, substituting a real path on the server outside `output/`.
3. Once `GET /status` shows successful preparation with `active` set to `false`, send `{"stage":"subtitles","target_language":"Chinese"}` to `POST /run`.
4. When processing finishes, check `files` in the status response. Retrieve both tracks with `GET /files/src.srt` and `GET /files/trans.srt` and spot-check terminology and timing.

### Review and sources

[2026-12-30 · Commit 5cf054c](https://github.com/Huanshere/VideoLingo/commit/5cf054c879d53431dba5fff35efcb20aee99ded2) · The commit merged VideoLingo PR #680. The [GitHub API](https://api.github.com/repos/Huanshere/VideoLingo) snapshot at 2026-12-30T04:21:30.118856Z recorded 19876 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. The X links record discovery only.

[README.md](https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/README.md) · [api.py](https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/api.py) · [Dockerfile](https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/Dockerfile)

[X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:34.198862Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "videolingo",
    "name": "VideoLingo",
    "repository": "Huanshere/VideoLingo",
    "repo_node_id": "R_kgDOMhXC4g",
    "category": "media",
    "summary": {
      "zh-CN": "通过 Streamlit 或本地 HTTP API 转写视频和音频，按词对齐、分段并翻译 SRT 字幕，还可为视频合成配音。",
      "en": "Streamlit and local HTTP API for word-level transcription of video and audio, subtitle segmentation, SRT translation and optional video dubbing."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:34.198862Z",
        "en": "2026-12-30T04:21:34.198862Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可通过 HTTP API 提交讲解视频，用 Qwen3-ASR 和强制对齐生成带时间戳的字幕，再用语言模型翻译并下载原文和译文 SRT。",
        "en": "An agent can submit a tutorial video over HTTP, use Qwen3-ASR and forced alignment to time the speech, then retrieve source and translated SRT files after language model translation."
      },
      "source_url": "https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/api.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Huanshere/VideoLingo/commit/5cf054c879d53431dba5fff35efcb20aee99ded2",
        "occurred_at": "2026-12-30T03:42:23Z",
        "reviewed_at": "2026-12-30T04:21:34.198862Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交合并了 VideoLingo 的 PR #680。",
          "en": "The commit merged VideoLingo PR #680."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/README.md"
      },
      {
        "title": "api.py",
        "url": "https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/api.py"
      },
      {
        "title": "Dockerfile",
        "url": "https://github.com/Huanshere/VideoLingo/blob/5cf054c879d53431dba5fff35efcb20aee99ded2/Dockerfile"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Huanshere/VideoLingo"
      },
      {
        "title": "X 发现渠道 / Discovery on X 1",
        "url": "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 2",
        "url": "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 3",
        "url": "https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 4",
        "url": "https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "web-ui",
        "http-api",
        "docker-service"
      ],
      "capabilities": [
        "speech-to-text",
        "word-level-forced-alignment",
        "subtitle-segmentation",
        "srt-translation",
        "terminology-guided-translation",
        "video-dubbing"
      ],
      "inputs": [
        "video",
        "audio",
        "subtitle-srt",
        "url-webpage"
      ],
      "outputs": [
        "subtitle-srt",
        "video"
      ],
      "platforms": [
        "windows",
        "macos",
        "apple-silicon",
        "linux",
        "browser",
        "docker",
        "cuda-gpu"
      ],
      "callable_entrypoint": "uv run start.py --api",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "Huanshere/VideoLingo",
    "repo_node_id": "R_kgDOMhXC4g",
    "stargazers_count": 19876,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:30.118856Z",
    "source_url": "https://api.github.com/repos/Huanshere/VideoLingo"
  }
}
```

</details>
