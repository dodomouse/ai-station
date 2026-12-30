# MLT Framework

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[mltframework/mlt](https://github.com/mltframework/mlt)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1905 |
| 评估时间 / Evaluated at | 2026-12-25T07:28:00Z |

## 中文

MLT Framework 是一个开源的多媒体时间轴与视频编辑框架，提供核心引擎与 `melt` 命令行工具，支持在命令行或 XML 工程中编排多轨音视频、滤镜、转场、留白与输出消费者（consumer）。

它帮助 Codex、Gemini 等 AI 智能体完成免费、本地化的脚本式多轨时间轴装配与渲染任务：智能体既可以直接生成并执行 `melt` 命令（如 `melt a.mp4 b.mp4 -consumer avformat:out.mp4`），也可以生成可复现的 MLT XML 时间轴工程，由 `melt` 批量渲染成最终成片。

### 主要功能

- `melt` 命令行编排：支持按顺序拼接多个素材（producer），并通过 `-audio-track`、`-blank`、`-join`、`-filter`、`-attach`、`-attach-track`、`-attach-clip` 等参数在命令行组装多轨音视频工程。
- 滤镜与转场体系：可将滤镜挂载到单个片段、轨道或全局输出，配合转场实现多轨混合、画面叠加与音频处理。
- 可插拔 Consumer 输出：通过 `-consumer` 指定输出目标，结合 `avformat` 模块直接将时间轴编码导出为 MP4 等常见封装格式，或输出到预览/XML 目标。
- 标准 CMake 构建与容器化开发：提供 CMake/Ninja 离线构建流程、`ctest` 测试入口以及标准 `.devcontainer` 开发环境配置。

### 环境要求

- 可通过系统包管理器安装预编译 MLT 与 `melt`，或使用 CMake（可选 Ninja）在独立 `build/` 目录中从源码构建安装（见官方 README）。
- 导出封装音视频文件（如 `-consumer avformat:out.mp4`）需要启用并安装 MLT 的 `avformat`（FFmpeg）模块。
- 若使用仓库提供的 Dev Container，需安装 Docker 或 Podman 及支持 `.devcontainer` 的 IDE。

### 使用限制

- 使用 `-consumer avformat:...` 编码输出依赖 `avformat` 模块；若构建时未启用该模块或缺少对应 FFmpeg 编码器，将无法直接导出目标格式。
- 官方 README 指出，仓库自带 Dev Container 默认运行在受限无头模式，音频默认路由至 `dummy` 驱动且 GPU 加速可能受限于软件渲染；启用真实音频或 DRI 硬件加速需额外配置并会降低容器隔离性。
- Linux 从源码安装到非默认前缀后，可能需要执行 `sudo ldconfig` 刷新共享库缓存。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 通过系统包管理器安装 MLT，或按官方 README 从源码构建安装：

```bash
mkdir -p build && cd build
cmake ..
cmake --build .
sudo cmake --install .
```

2. 使用 `melt` 命令行拼接视频并通过 `avformat` consumer 渲染输出（需已启用 `avformat` 模块）：

```bash
melt a.mp4 b.mp4 -consumer avformat:out.mp4
```

3. 运行 `melt -help` 查看本机可用的轨道、滤镜、producer 与 consumer 选项，或参阅官方文档编写 MLT XML 工程。

### 收录与来源

AI 任务用途已依据官方 README 与 `docs/melt.1` 手册页核对。Star 为 2026-12-25T07:23:18Z 的快照，数值 1905，达到总量 ≥1,000 条件。近期活动：[2026-12-24 · commit](https://github.com/mltframework/mlt/commit/e414c537e33b979a705c2df06e611e7b28dd9d10)。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/mltframework/mlt/blob/master/README.md)
- [melt manual page (docs/melt.1)](https://github.com/mltframework/mlt/blob/master/docs/melt.1)
- [MLT documentation](https://www.mltframework.org/docs/)
- [MLT install guide](https://mltframework.org/docs/install/)

## English

MLT Framework is an open-source multimedia timeline framework designed for video editing, pairing a modular engine with the `melt` CLI to author, play, and encode multitrack audio/video compositions with filters, transitions, and consumers.

It helps AI agents such as Codex and Gemini execute free, local scripted multitrack video assembly and rendering: agents can generate reproducible MLT XML timelines or invoke `melt` directly from the shell (for example, `melt a.mp4 b.mp4 -consumer avformat:out.mp4`) to assemble clips, voiceover tracks, filters, and transitions into final videos.

### Features

- Scriptable `melt` CLI: sequences producers and builds multitrack compositions via CLI flags including `-audio-track`, `-blank`, `-join`, `-filter`, `-attach`, `-attach-track`, and `-attach-clip`.
- Filters and transitions: attaches filters at clip, cut, track, or output scope alongside transitions for multitrack compositing and audio/video processing.
- Pluggable consumers: renders timelines to media files using `-consumer avformat:...` (when the `avformat` module is built), XML output, or playback sinks.
- CMake build and Dev Container setup: supports out-of-tree CMake/Ninja builds, `ctest` verification via `setenv`, and a standardized `.devcontainer` workflow.

### Requirements

- Install prebuilt MLT / `melt` packages via your OS package manager, or build from source out-of-tree with CMake (optionally Ninja) as documented in the README.
- Encoding video/audio files via `-consumer avformat:...` requires MLT's `avformat` (FFmpeg-backed) module.
- Using the repository's Dev Container requires Docker or Podman and a Dev Container-compatible IDE.

### Limitations

- File rendering with `-consumer avformat:...` requires the `avformat` module and the corresponding FFmpeg codecs to be enabled in the MLT build.
- The README notes that the repository's Dev Container defaults to restricted headless mode (`SDL_AUDIODRIVER=dummy`, software rendering); enabling host GPU/audio access requires `--privileged` and reduces container isolation.
- On some Linux systems, installing from source to a custom prefix requires running `sudo ldconfig` to refresh the shared library cache.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install MLT via your OS package manager, or build and install from source following the README:

```bash
mkdir -p build && cd build
cmake ..
cmake --build .
sudo cmake --install .
```

2. Assemble and render clips from the command line using `melt` (requires the `avformat` module):

```bash
melt a.mp4 b.mp4 -consumer avformat:out.mp4
```

3. Run `melt -help` or consult the MLT documentation for multitrack flags, filters, transitions, and MLT XML authoring.

### Review and sources

The documented AI task use was reviewed against the official README and `docs/melt.1`. The Star snapshot at 2026-12-25T07:23:18Z is 1905, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-24 · commit](https://github.com/mltframework/mlt/commit/e414c537e33b979a705c2df06e611e7b28dd9d10). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/mltframework/mlt/blob/master/README.md)
- [melt manual page (docs/melt.1)](https://github.com/mltframework/mlt/blob/master/docs/melt.1)
- [MLT documentation](https://www.mltframework.org/docs/)
- [MLT install guide](https://mltframework.org/docs/install/)

## Review evidence

本次依据 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/mltframework/mlt/commit/e414c537e33b979a705c2df06e611e7b28dd9d10) (2026-12-24T18:44:16Z)
- [Official README](https://github.com/mltframework/mlt/blob/master/README.md)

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
    "id": "mlt",
    "name": "MLT Framework",
    "repository": "mltframework/mlt",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDE5MDUy",
    "category": "media",
    "summary": {
      "zh-CN": "开源多媒体时间轴框架与 melt 命令行工具，支持脚本化多轨音视频拼接、转场、滤镜及可复现的 XML/CLI 渲染导出。",
      "en": "Open-source C/C++ multimedia timeline framework and melt CLI for scripted multi-track video/audio assembly, transitions, filters, and reproducible XML/CLI rendering."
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
        "zh-CN": "为 Codex、Gemini 等 AI 智能体提供免费本地多轨时间轴装配与渲染入口，可直接调用 melt CLI（如 melt a.mp4 b.mp4 -consumer avformat:out.mp4）或生成 MLT XML 工程完成多轨剪辑、滤镜与转场渲染。",
        "en": "Gives AI agents like Codex and Gemini a free local scripted multitrack timeline assembly and rendering workflow via the melt CLI (e.g., melt a.mp4 b.mp4 -consumer avformat:out.mp4) and MLT XML projects for multi-track editing, filters, and transitions."
      },
      "source_url": "https://github.com/mltframework/mlt/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/mltframework/mlt/commit/e414c537e33b979a705c2df06e611e7b28dd9d10",
        "occurred_at": "2026-12-24T18:44:16Z",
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
        "url": "https://github.com/mltframework/mlt/blob/master/README.md"
      },
      {
        "title": "melt manual page (docs/melt.1)",
        "url": "https://github.com/mltframework/mlt/blob/master/docs/melt.1"
      },
      {
        "title": "MLT documentation",
        "url": "https://www.mltframework.org/docs/"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "multi-track-video-timeline-editing",
        "melt-cli-avformat-rendering",
        "mlt-xml-project-assembly",
        "audio-video-filters-transitions"
      ],
      "inputs": [
        "video",
        "audio",
        "image",
        "text"
      ],
      "outputs": [
        "video",
        "audio"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "melt a.mp4 b.mp4 -consumer avformat:out.mp4",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "mltframework/mlt",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDE5MDUy",
    "stargazers_count": 1905,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:18Z",
    "source_url": "https://api.github.com/repos/mltframework/mlt"
  }
}
```

</details>
