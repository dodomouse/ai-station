# ManimGL (3b1b/manim)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[3b1b/manim](https://github.com/3b1b/manim)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 98147 |
| 评估时间 / Evaluated at | 2026-12-25T07:28:00Z |

## 中文

ManimGL（`3b1b/manim`）是由 3Blue1Brown 作者 Grant Sanderson 创建并维护的开源 OpenGL 加速程序化动画引擎，用于精确生成数学与科学讲解视频。

它支持 Codex、Gemini 等编程智能体直接完成本地动画制作工作流：智能体生成 Python 场景代码后，通过 `manimgl example_scenes.py OpeningManimExample -w`（或 `manim-render`）免费在本地将场景渲染为视频文件或末帧图像，也可配置 `custom_config.yml` 控制输出路径与分辨率。

### 主要功能

- OpenGL 加速渲染：基于 OpenGL 实时预览与渲染复杂矢量、3D 与数学动画场景。
- 命令行输出控制：支持 `manimgl` 与 `manim-render` 入口；常用参数包括 `-w` 写入视频文件、`-o` 写入并打开、`-s` / `-so` 输出并预览末帧图像、`-n <number>` 跳至第 n 段动画、`-f` 全屏预览。
- 独立配置体系：可通过项目或工作目录中的 `custom_config.yml` 自定义输出目录、素材/音频查找路径、默认样式与视频质量。
- 完整实战参考：配套仓库 `3b1b/videos` 公开了 3Blue1Brown 视频场景代码，另有官方文档及中文社区文档可供查阅。

### 环境要求

- Python `3.10` 或更高版本，安装包名为 `manimgl`（`pip install manimgl`，而非 `manim` 或 `manimlib`）。
- 必需系统依赖：FFmpeg 与 OpenGL；Linux 还需 Pango 及其开发头文件（如 `libpango1.0-dev`）；Apple Silicon（ARM）macOS 需安装 `pkg-config` 与 `cairo`。
- 可选依赖：LaTeX（用于渲染数学公式，如 Ubuntu 的 `texlive-science` / `texlive-fonts-extra` / `texlive-latex-extra`，Windows 的 MiKTeX，或 macOS 的 MacTeX / BasicTeX）。

### 使用限制

- 与 Manim Community（`ManimCommunity/manim`）API 和安装方式均不兼容，官方 README 警告不可混用两个版本的安装指令。
- 依赖 OpenGL 图形环境；无头服务器或缺少 GPU/OpenGL 上下文的环境可能需要额外虚拟显示配置。
- `3b1b/videos` 中较早期的视频脚本可能与最新版 `manimgl` 不完全兼容。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 安装 Python 3.10+、FFmpeg、OpenGL（Linux 另装 Pango 开发头文件，需公式时安装 LaTeX）。
2. 执行 `pip install manimgl` 安装（或克隆仓库后在目录中执行 `pip install -e .`）。
3. 运行 `manimgl example_scenes.py OpeningManimExample -w` 将示例场景写入本地视频文件（去掉 `-w` 可在交互窗口中实时预览）。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-25T07:23:20Z 的快照，数值 98147，达到总量 ≥1,000 条件。近期活动：[2026-12-21 · issue](https://github.com/3b1b/manim/issues/2571)。本次为文档复核，未安装或运行上游项目；该 issue 仅证明窗口内活动，不代表运行验证。许可不作为准入条件（仓库采用 MIT 许可）。

- [Official README](https://github.com/3b1b/manim/blob/master/README.md)
- [Official Documentation](https://3b1b.github.io/manim/)
- [3b1b Video Code Repository](https://github.com/3b1b/videos)

## English

ManimGL (`3b1b/manim`) is the OpenGL-accelerated programmatic animation engine created and maintained by Grant Sanderson for 3Blue1Brown explanatory math videos.

It enables Codex, Gemini, and other coding agents to run free local animation workflows: an agent writes Python scene code and invokes `manimgl example_scenes.py OpeningManimExample -w` (or `manim-render`) to export video files or final-frame images locally, with output paths and quality configured via `custom_config.yml`.

### Features

- OpenGL-accelerated rendering: interactive preview and hardware-accelerated rendering for programmatic 2D/3D math and explainer animations.
- CLI rendering flags: runnable via `manimgl` or `manim-render` with flags including `-w` (write to file), `-o` (write and open), `-s` / `-so` (skip to / save final frame), `-n <number>` (jump to the nth animation), and `-f` (fullscreen window).
- Custom configuration: customize output directories, image/sound asset paths, defaults, and quality through `custom_config.yml` in the working directory.
- Reference ecosystem: pairs with the public `3b1b/videos` code repository, official docs, and community documentation.

### Requirements

- Python `3.10` or higher, installed via `pip install manimgl` (the package name is `manimgl`, not `manim` or `manimlib`).
- Required system dependencies: FFmpeg and OpenGL; Linux also requires Pango and its development headers (`libpango1.0-dev`), and ARM macOS requires `pkg-config` and `cairo`.
- Optional dependency: LaTeX (MiKTeX on Windows, MacTeX/BasicTeX on macOS, or lightweight TeX Live packages on Linux) for TeX formula rendering.

### Limitations

- API and installation are incompatible with Manim Community (`ManimCommunity/manim`); the official README warns against mixing setup instructions across the two editions.
- Requires OpenGL support; headless environments without an OpenGL context may need extra display configuration.
- Older scene scripts in `3b1b/videos` may not be compatible with the latest version of `manimgl`.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install Python 3.10+, FFmpeg, and OpenGL prerequisites (plus Pango headers on Linux, and LaTeX if needed).
2. Install the package with `pip install manimgl` (or clone the repo and run `pip install -e .`).
3. Run `manimgl example_scenes.py OpeningManimExample -w` to render the example scene to a local video file (omit `-w` for live window playback).

### Review and sources

The documented AI task use was reviewed against the official README. The Star snapshot at 2026-12-25T07:23:20Z is 98147, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-21 · issue](https://github.com/3b1b/manim/issues/2571). This is a documentation review; the upstream software was not installed or run. The cited issue establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (MIT licensed).

- [Official README](https://github.com/3b1b/manim/blob/master/README.md)
- [Official Documentation](https://3b1b.github.io/manim/)
- [3b1b Video Code Repository](https://github.com/3b1b/videos)

## Review evidence

本次依据 GitHub 官方文档与仓库元信息复核，未安装或运行上游项目。

Reviewed against official GitHub documentation and repository metadata; upstream software was not installed or run.

- [GitHub activity](https://github.com/3b1b/manim/issues/2571) (2026-12-21T09:11:43Z)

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
    "id": "manimgl",
    "name": "ManimGL (3b1b/manim)",
    "repository": "3b1b/manim",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjY4OTg2Mw==",
    "category": "media",
    "summary": {
      "zh-CN": "3Blue1Brown 创建的开源 OpenGL 加速 Python 程序化动画引擎，通过 manimgl CLI 支持实时交互预览与本地数学讲解视频渲染。",
      "en": "OpenGL-accelerated Python programmatic animation engine created by 3Blue1Brown for real-time interactive preview and local video rendering via the manimgl CLI."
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
        "zh-CN": "免费开源的本地 OpenGL 程序化动画引擎，Codex/Gemini 可编写 Python 场景并直接调用 `manimgl example_scenes.py OpeningManimExample -w` 渲染数学与科学讲解视频。",
        "en": "Free open-source local OpenGL programmatic animation engine that Codex and Gemini can drive directly by generating Python scenes and running `manimgl example_scenes.py OpeningManimExample -w`."
      },
      "source_url": "https://github.com/3b1b/manim/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/3b1b/manim/issues/2571",
        "occurred_at": "2026-12-21T09:11:43Z",
        "reviewed_at": "2026-12-25T07:28:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体 issue，证明近三个日历月评估窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API issue establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/3b1b/manim/blob/master/README.md"
      },
      {
        "title": "Official Documentation",
        "url": "https://3b1b.github.io/manim/"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "opengl-accelerated-math-animation",
        "interactive-scene-preview",
        "3d-vector-formula-choreography",
        "local-video-frame-rendering"
      ],
      "inputs": [
        "source-code",
        "json-yaml"
      ],
      "outputs": [
        "video",
        "image"
      ],
      "platforms": [
        "linux",
        "macos",
        "apple-silicon",
        "windows"
      ],
      "callable_entrypoint": "manimgl example_scenes.py OpeningManimExample -w",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "3b1b/manim",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjY4OTg2Mw==",
    "stargazers_count": 98147,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:20Z",
    "source_url": "https://api.github.com/repos/3b1b/manim"
  }
}
```

</details>
