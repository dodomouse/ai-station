# MoviePy

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Zulko/moviepy](https://github.com/Zulko/moviepy)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 15417 |
| 评估时间 / Evaluated at | 2026-12-25T07:28:00Z |

## 中文

MoviePy 是一个用于视频编辑与合成的开源 Python 库，支持剪切、拼接、标题与字幕叠加、非线性合成、自定义帧级特效以及音视频混音，并在底层通过 FFmpeg 读写常见音视频格式与 GIF。

它帮助 Codex、Gemini 等 AI 智能体完成免费、本地化的代码驱动视频制作任务：智能体可以直接编写并运行 Python 脚本，调用 v2 API（如 `VideoFileClip`、`TextClip`、`CompositeVideoClip` 与 `write_videofile`）完成镜头裁剪、配音/音轨合成、字幕叠加并导出 MP4/WebM/GIF，无需付费云端渲染接口。

### 主要功能

- 代码化非线编：支持视频剪辑（`subclipped`）、拼接、画中画或透明通道叠加（`CompositeVideoClip`）以及音量缩放（`with_volume_scaled`）等操作。
- 像素级自定义特效：底层将视频帧、图像与音频转换为 NumPy 数组，便于用少量 Python 代码编写自定义视频或音频特效，并内置多组视频/音频效果模块。
- 标题与音频合成：提供 `TextClip` 生成自定义字体与样式的标题字幕，并支持将旁白或背景音轨与视频剪辑合成导出。
- 多格式读写：基于 FFmpeg（通过 `imageio_ffmpeg` 或自定义 FFmpeg 路径）读写常见音视频格式及 GIF，跨平台运行于 Windows、macOS 与 Linux。
- Python v2 API：自 v2.0 起统一由顶层 `moviepy` 导入（如 `from moviepy import VideoFileClip, TextClip, CompositeVideoClip`），方便智能体生成简洁脚本。

### 环境要求

- Python 3.9 及以上版本，支持 Windows、macOS 与 Linux。
- `pyproject.toml` 声明的核心依赖包括 `imageio`、`imageio_ffmpeg`、`numpy`、`pillow`、`opencv-python-headless`、`decorator`、`proglog` 与 `python-dotenv`。
- 通过 `pip install moviepy` 即可安装；如需自定义 FFmpeg 或预览依赖，参见官方安装文档。

### 使用限制

- 官方 README 明确说明：由于需要在 Python/NumPy 层面进行较重的帧数据导入导出，MoviePy 的渲染速度通常慢于直接调用 FFmpeg。
- v2.0 引入了重大破坏性变更（例如移除旧版 `moviepy.editor` 导入路径并调整方法命名），v1 已不再维护；编写或由智能体生成脚本时需遵循 v2 API。
- README 标注维护者精力有限（Maintainers wanted），部分问题响应周期可能不稳定。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 安装依赖：运行 `pip install moviepy`（开发环境可克隆仓库后运行 `pip install -e .`）。
2. 编写 Python 脚本（示例来自官方 README）：

```python
from moviepy import VideoFileClip, TextClip, CompositeVideoClip

clip = (
    VideoFileClip("input.mp4")
    .subclipped(10, 20)
    .with_volume_scaled(0.8)
)
txt_clip = TextClip(
    font="Arial.ttf",
    text="Hello there!",
    font_size=70,
    color="white",
).with_duration(10).with_position("center")

final_video = CompositeVideoClip([clip, txt_clip])
final_video.write_videofile("result.mp4")
```

3. 直接执行脚本即可在本地生成最终视频文件；如需从 v1 迁移，参见官方 v2 升级指南。

### 收录与来源

AI 任务用途已依据官方 README 与 `pyproject.toml` 核对。Star 为 2026-12-25T07:23:18Z 的快照，数值 15417，达到总量 ≥1,000 条件。近期活动：[2026-12-21 · issue](https://github.com/Zulko/moviepy/issues/2632)。本次为文档复核，未安装或运行上游项目；该议题仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/Zulko/moviepy/blob/master/README.md)
- [Project metadata (pyproject.toml)](https://github.com/Zulko/moviepy/blob/master/pyproject.toml)
- [Online documentation](https://zulko.github.io/moviepy/)
- [Updating to v2 guide](https://zulko.github.io/moviepy/getting_started/updating_to_v2.html)

## English

MoviePy is an open-source Python library for programmatic video editing and compositing, covering cuts, concatenations, title and subtitle overlays, non-linear compositing, custom frame-level effects, and audio-video mixing, backed by FFmpeg for reading and writing common audio/video formats and GIFs.

It helps AI agents such as Codex and Gemini complete free, local code-driven video production tasks: agents can write and run Python scripts using the v2 API (`VideoFileClip`, `TextClip`, `CompositeVideoClip`, and `write_videofile`) to trim clips, overlay titles/subtitles, merge voiceovers or audio tracks, and export MP4/WebM/GIF files without paid cloud rendering APIs.

### Features

- Programmatic non-linear editing: supports clipping (`subclipped`), concatenation, side-by-side or transparency compositing (`CompositeVideoClip`), and volume adjustment (`with_volume_scaled`).
- Pixel-level custom effects: decodes video frames, images, and audio into NumPy arrays so custom video/audio effects can be written in a few lines of Python alongside built-in effect modules.
- Titles and audio mixing: renders styled titles/captions via `TextClip` and combines voiceover or music tracks with video timelines before export.
- Broad format I/O: powered by FFmpeg (via `imageio_ffmpeg` or a custom FFmpeg binary) to read and write common audio/video formats including GIF on Windows, macOS, and Linux.
- Python v2 API: exports core classes directly from top-level `moviepy` (e.g., `from moviepy import VideoFileClip, TextClip, CompositeVideoClip`), keeping agent-generated scripts concise.

### Requirements

- Python 3.9+ on Windows, macOS, or Linux.
- Core dependencies declared in `pyproject.toml`: `imageio`, `imageio_ffmpeg`, `numpy`, `pillow`, `opencv-python-headless`, `decorator`, `proglog`, and `python-dotenv`.
- Install via `pip install moviepy`; see the official installation docs for custom FFmpeg binaries or preview extras.

### Limitations

- The official README notes that MoviePy is slower than invoking FFmpeg directly because of heavier Python/NumPy frame import and export overhead.
- Version 2.0 introduced major breaking changes (such as replacing legacy `moviepy.editor` imports and renaming methods), and v1 is no longer maintained; agents and users must target the v2 API.
- The README notes limited maintainer bandwidth ("Maintainers wanted"), so issue turnaround can vary.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install with `pip install moviepy` (or clone the repository and run `pip install -e .` for development).
2. Create a Python script using the v2 API (adapted from the official README):

```python
from moviepy import VideoFileClip, TextClip, CompositeVideoClip

clip = (
    VideoFileClip("input.mp4")
    .subclipped(10, 20)
    .with_volume_scaled(0.8)
)
txt_clip = TextClip(
    font="Arial.ttf",
    text="Hello there!",
    font_size=70,
    color="white",
).with_duration(10).with_position("center")

final_video = CompositeVideoClip([clip, txt_clip])
final_video.write_videofile("result.mp4")
```

3. Run the script locally to render the output video; consult the official v2 migration guide if updating legacy v1 code.

### Review and sources

The documented AI task use was reviewed against the official README and `pyproject.toml`. The Star snapshot at 2026-12-25T07:23:18Z is 15417, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-21 · issue](https://github.com/Zulko/moviepy/issues/2632). This is a documentation review; the upstream software was not installed or run. The cited issue establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/Zulko/moviepy/blob/master/README.md)
- [Project metadata (pyproject.toml)](https://github.com/Zulko/moviepy/blob/master/pyproject.toml)
- [Online documentation](https://zulko.github.io/moviepy/)
- [Updating to v2 guide](https://zulko.github.io/moviepy/getting_started/updating_to_v2.html)

## Review evidence

本次依据 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/Zulko/moviepy/issues/2632) (2026-12-21T09:03:00Z)
- [Official README](https://github.com/Zulko/moviepy/blob/master/README.md)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:28:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "moviepy",
    "name": "MoviePy",
    "repository": "Zulko/moviepy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjA1MjYzMA==",
    "category": "media",
    "summary": {
      "zh-CN": "基于 FFmpeg 的开源 Python 视频编辑与合成库，支持智能体通过 v2 API 编写脚本完成剪辑、字幕标题与音视频配音合成导出。",
      "en": "FFmpeg-backed Python library for programmatic video editing, compositing, titles, subtitles, and voiceover/audio-video merging via the v2 API."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:28:00Z",
        "en": "2026-12-25T07:28:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 Codex、Gemini 等 AI 智能体提供免费本地代码化视频合成能力，可直接调用 Python v2 API（VideoFileClip、TextClip、CompositeVideoClip 与 write_videofile）完成剪辑、字幕与配音合成并导出 MP4/WebM/GIF。",
        "en": "Enables AI agents like Codex and Gemini to run free local programmatic video editing and compositing workflows directly via the Python v2 API (VideoFileClip, TextClip, CompositeVideoClip, and write_videofile) for cuts, titles, subtitles, and voiceover/audio-video merging."
      },
      "source_url": "https://github.com/Zulko/moviepy/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/Zulko/moviepy/issues/2632",
        "occurred_at": "2026-12-21T09:03:00Z",
        "reviewed_at": "2026-12-25T07:28:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体议题活动，证明近 3 个日历月复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API issue activity establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/Zulko/moviepy/blob/master/README.md"
      },
      {
        "title": "Project metadata (pyproject.toml)",
        "url": "https://github.com/Zulko/moviepy/blob/master/pyproject.toml"
      },
      {
        "title": "Online documentation",
        "url": "https://zulko.github.io/moviepy/"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "programmatic-video-cutting-splicing",
        "multi-layer-video-compositing",
        "title-and-subtitle-overlay",
        "audio-voiceover-track-mixing",
        "numpy-frame-level-effects"
      ],
      "inputs": [
        "video",
        "audio",
        "image",
        "text"
      ],
      "outputs": [
        "video",
        "image",
        "audio"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "from moviepy import VideoFileClip, TextClip, CompositeVideoClip",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Zulko/moviepy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjA1MjYzMA==",
    "stargazers_count": 15417,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:18Z",
    "source_url": "https://api.github.com/repos/Zulko/moviepy"
  }
}
```

</details>
