# FFmpeg

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 70393 |
| 评估时间 / Evaluated at | 2026-12-25T07:28:00Z |

## 中文

FFmpeg 是开源的多媒体核心库与命令行工具集，用于处理音频、视频、字幕及相关元数据，涵盖编解码器（`libavcodec`）、封装与协议（`libavformat`）、滤镜图（`libavfilter`）、缩放与色彩转换（`libswscale`）以及音频重采样混音（`libswresample`）。

它为 Codex、Gemini 等 AI 智能体提供免费、本地、高吞吐的命令行音视频渲染与合成引擎：智能体可直接通过 Shell 调用 `ffmpeg`、`ffprobe` 与 `ffplay`，完成视频转码、复杂滤镜图合成、图像序列转视频渲染、字幕烧录以及旁白配音与视频轨封装，无需外部云渲染服务。

### 主要功能

- 命令行多媒体工具链：提供 `ffmpeg`（转换、剪辑、滤镜与推流）、`ffprobe`（媒体流与元数据检测）和 `ffplay`（轻量播放器），以及 `aviocat`、`ismindex`、`qt-faststart` 等辅助工具。
- 滤镜图与画面合成：通过 `libavfilter` 构建有向滤镜图，实现缩放、裁剪、画中画叠加、转场、字幕烧录与音频混音。
- 帧序列与动画渲染：支持将程序或 AI 生成的 PNG/JPEG 序列帧按指定帧率与像素格式直接编码封装为 MP4、WebM 等成片，并与 TTS 配音轨混流。
- 完整底层库集合：包含 `libavcodec`、`libavformat`、`libavutil`、`libavfilter`、`libavdevice`、`libswresample` 与 `libswscale`，也是 MoviePy、MLT、PyAV 等上层工具的共同底层引擎。
- 离线文档与代码样例：仓库内置 `doc/` 离线文档与 `doc/examples` C 语言调用样例，配合官网与 Trac Wiki 提供完整参数参考。

### 环境要求

- 可通过各平台包管理器或预编译二进制直接安装 `ffmpeg`/`ffprobe`/`ffplay`。
- 从源码构建需执行 `./configure`、`make`（要求 GNU Make 3.81 及以上版本）和 `make install`，支持在源码目录外执行 out-of-tree 构建。
- 跨平台支持 Linux、macOS 与 Windows。

### 使用限制

- 官方 `INSTALL.md` 明确提示：非系统内置第三方依赖（如 `libx264`、`libvpx` 等编码器）在源码默认配置下处于禁用状态，因此可用编解码器与滤镜取决于具体构建配置。
- FFmpeg 命令行参数与滤镜图语法较复杂，复杂非线性时间轴编辑通常需要借助上层脚本或框架（如 MoviePy、MLT）编排。
- 官方 README 指出 GitHub PR 不参与评审并会被忽略，补丁需提交至 Forgejo 或 `ffmpeg-devel` 邮件列表。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 使用系统包管理器安装 FFmpeg，或克隆仓库后按 `INSTALL.md` 执行 `./configure`、`make` 与 `make install` 编译安装。
2. 用 `ffprobe` 检查输入素材编码、分辨率与时长：

```bash
ffprobe -hide_banner input.mp4
```

3. 用 `ffmpeg` 将序列帧与配音轨合成为 MP4（编码器名称需与当前构建匹配）：

```bash
ffmpeg -framerate 30 -i frames/frame_%04d.png -i voiceover.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest output.mp4
```

### 收录与来源

AI 任务用途已依据官方 README 与 `INSTALL.md` 核对。Star 为 2026-12-25T07:23:18Z 的快照，数值 70393，达到总量 ≥1,000 条件。近期活动：[2026-12-25 · commit](https://github.com/FFmpeg/FFmpeg/commit/efe92f047577106c636ad4eb62b2814ac41f32f2)。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/FFmpeg/FFmpeg/blob/master/README.md)
- [Install instructions (INSTALL.md)](https://github.com/FFmpeg/FFmpeg/blob/master/INSTALL.md)
- [FFmpeg CLI documentation](https://ffmpeg.org/ffmpeg.html)
- [FFprobe documentation](https://ffmpeg.org/ffprobe.html)

## English

FFmpeg is the foundational open-source collection of multimedia libraries and command-line tools for processing audio, video, subtitles, and metadata, encompassing codecs (`libavcodec`), container formats and protocols (`libavformat`), filtergraphs (`libavfilter`), scaling and color conversion (`libswscale`), and audio resampling/mixing (`libswresample`).

It gives AI agents such as Codex and Gemini a free, local, high-throughput CLI multimedia engine: agents can invoke `ffmpeg`, `ffprobe`, and `ffplay` directly from the shell to run transcoding, complex filtergraphs, frame-sequence-to-video rendering, subtitle burn-in, and voiceover/video muxing without external cloud rendering services.

### Features

- Core CLI toolchain: provides `ffmpeg` for conversion, editing, filtering, and streaming, `ffprobe` for inspecting streams and metadata, `ffplay` as a minimalistic player, plus small tools such as `aviocat`, `ismindex`, and `qt-faststart`.
- Directed filtergraphs: uses `libavfilter` to chain scaling, cropping, overlays, transitions, subtitle burn-in, and audio mixing in a single pipeline.
- Frame-sequence and animation encoding: encodes programmatically generated PNG/JPEG frame sequences into MP4 or WebM videos and muxes synthesized voiceover or music tracks.
- Shared multimedia libraries: ships `libavcodec`, `libavformat`, `libavutil`, `libavfilter`, `libavdevice`, `libswresample`, and `libswscale`, powering higher-level engines like MoviePy, MLT, and PyAV.
- Offline docs and examples: includes offline documentation in `doc/` and C coding examples in `doc/examples`, alongside the main website and Trac wiki.

### Requirements

- Prebuilt `ffmpeg`, `ffprobe`, and `ffplay` binaries can be installed via standard OS package managers across Linux, macOS, and Windows.
- Building from source requires `./configure`, `make` (GNU Make 3.81 or later), and `make install`, supporting out-of-tree builds.

### Limitations

- `INSTALL.md` explicitly notes that non-system third-party dependencies (such as `libx264` and `libvpx`) are disabled by default when building from source, so available encoders and filters depend on build configuration.
- Complex multi-track timelines can be verbose to author directly in raw filtergraph syntax and are often orchestrated via higher-level scripts or frameworks.
- The README notes that GitHub pull requests are not part of the project review process and will be ignored; patches go to Forgejo or the `ffmpeg-devel` mailing list.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install FFmpeg via your OS package manager, or build from source following `INSTALL.md` (`./configure`, `make`, `make install`).
2. Inspect input media streams and metadata with `ffprobe`:

```bash
ffprobe -hide_banner input.mp4
```

3. Render a frame sequence with a voiceover track into an MP4 using `ffmpeg` (encoder availability depends on your FFmpeg build):

```bash
ffmpeg -framerate 30 -i frames/frame_%04d.png -i voiceover.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest output.mp4
```

### Review and sources

The documented AI task use was reviewed against the official README and `INSTALL.md`. The Star snapshot at 2026-12-25T07:23:18Z is 70393, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-25 · commit](https://github.com/FFmpeg/FFmpeg/commit/efe92f047577106c636ad4eb62b2814ac41f32f2). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/FFmpeg/FFmpeg/blob/master/README.md)
- [Install instructions (INSTALL.md)](https://github.com/FFmpeg/FFmpeg/blob/master/INSTALL.md)
- [FFmpeg CLI documentation](https://ffmpeg.org/ffmpeg.html)
- [FFprobe documentation](https://ffmpeg.org/ffprobe.html)

## Review evidence

本次依据 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/FFmpeg/FFmpeg/commit/efe92f047577106c636ad4eb62b2814ac41f32f2) (2026-12-25T06:16:03Z)
- [Official README](https://github.com/FFmpeg/FFmpeg/blob/master/README.md)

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
    "id": "ffmpeg",
    "name": "FFmpeg",
    "repository": "FFmpeg/FFmpeg",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjE0NDEw",
    "category": "media",
    "summary": {
      "zh-CN": "开源多媒体命令行引擎（ffmpeg/ffprobe/ffplay）与底层 C 音视频库，支持转码、滤镜图合成、序列帧编码、字幕烧录与配音混流。",
      "en": "Open-source multimedia CLI (ffmpeg, ffprobe, ffplay) and C libraries for transcoding, filtergraphs, frame-sequence video encoding, subtitle burn-in, and A/V muxing."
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
        "zh-CN": "为 Codex、Gemini 等 AI 智能体提供免费本地命令行多媒体渲染与处理底座，可直接调用 ffmpeg、ffprobe、ffplay 完成转码、滤镜图合成、序列帧转视频渲染、字幕烧录与配音混流。",
        "en": "Provides a free local CLI multimedia engine that AI agents like Codex and Gemini can invoke directly via ffmpeg, ffprobe, and ffplay for transcoding, filtergraphs, frame-sequence-to-video rendering, subtitle burn-in, and voiceover/video muxing."
      },
      "source_url": "https://github.com/FFmpeg/FFmpeg/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/FFmpeg/FFmpeg/commit/efe92f047577106c636ad4eb62b2814ac41f32f2",
        "occurred_at": "2026-12-25T06:16:03Z",
        "reviewed_at": "2026-12-25T07:28:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体提交活动，证明近 3 个日历月复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API commit establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/FFmpeg/FFmpeg/blob/master/README.md"
      },
      {
        "title": "Install instructions (INSTALL.md)",
        "url": "https://github.com/FFmpeg/FFmpeg/blob/master/INSTALL.md"
      },
      {
        "title": "FFmpeg CLI documentation",
        "url": "https://ffmpeg.org/ffmpeg.html"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "audio-video-transcoding",
        "filtergraph-compositing",
        "frame-sequence-video-encoding",
        "subtitle-burn-in",
        "media-stream-probing",
        "audio-resampling-muxing"
      ],
      "inputs": [
        "video",
        "audio",
        "image",
        "subtitle-srt"
      ],
      "outputs": [
        "video",
        "audio",
        "image",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "ffprobe -hide_banner input.mp4",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "FFmpeg/FFmpeg",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjE0NDEw",
    "stargazers_count": 70393,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:18Z",
    "source_url": "https://api.github.com/repos/FFmpeg/FFmpeg"
  }
}
```

</details>
