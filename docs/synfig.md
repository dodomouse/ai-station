# Synfig Studio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[synfig/synfig](https://github.com/synfig/synfig)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2582 |
| 评估时间 / Evaluated at | 2026-12-25T07:28:00Z |

## 中文

Synfig Studio 是免费开源的 2D 矢量与位图补间动画软件及渲染引擎，支持 Windows、Linux 和 macOS，可在无需逐帧手绘的情况下制作分辨率无关的 2D 动画。

它支持 Codex、Gemini 等编程智能体直接驱动本地 2D 动画渲染流程：其原生 `.sif`（纯 XML）与 `.sifz`（gzip 压缩 XML）场景文件可由智能体以代码程序化生成或修改，再通过无头渲染器 `synfig` CLI（例如 `synfig -t gif scene.sifz`）免费离线输出序列帧、GIF 或视频。

### 主要功能

- 矢量与补间动画引擎：支持几何、渐变、滤镜、扭曲、变换、分形等多种图层，具备空间与时间分辨率无关特性及高动态范围图像支持。
- 文本化 XML 场景格式：`.sif` / `.sifz` 基于 XML 结构描述图层、参数与关键帧，便于版本管理及由脚本或智能体程序化生成与批处理修改。
- 无头 CLI 渲染器（`synfig-core`）：通过 `synfig` 命令行工具的 `-t` / `--target` 指定输出目标模块（默认 PNG），将 `.sif` / `.sifz` 离线转换为位图序列、GIF 或视频。
- 多格式目标模块：据 `synfig-core/README`，输出目标涵盖 PNG、JPEG、GIF、BMP、PPM、OpenEXR、DV、ffmpeg、libavcodec、imagemagick、yuv420p、MNG 等。

### 环境要求

- 支持 Windows、Linux 与 macOS，可通过官方预编译安装包或从源码构建安装。
- 使用命令行渲染需安装含 `synfig` CLI 渲染器的发行包（`synfig-core`），且所选输出格式（如 `gif`、`ffmpeg`、`libavcodec`、`imagemagick`）需要环境中具备对应的目标输出模块或编解码依赖。

### 使用限制

- 不同构建包或平台默认启用的目标输出模块可能存在差异，使用 `-t` 指定视频或 GIF 目标前需确认对应目标模块可用。
- 直接手工编写复杂 `.sif` XML 场景门槛高于高层 DSL，通常适合由智能体生成模板化矢量动画或在 Synfig Studio 中制作基础模板后由脚本批量改写参数再渲染。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 按[官方安装文档](https://synfig.readthedocs.io/en/latest/installation.html)安装 Synfig Studio 软件包（包含 `synfig` CLI 渲染器）。
2. 在 Synfig Studio 中创建场景或由脚本/智能体生成 `.sif` / `.sifz` XML 场景文件。
3. 在终端执行 `synfig -t gif scene.sifz`（或使用默认 PNG 序列及其他可用目标模块）进行无头本地渲染。

### 收录与来源

AI 任务用途已依据官方 README、`synfig-core/README` 与 `synfig-core/src/tool/optionsprocessor.cpp` 核对。Star 为 2026-12-25T07:23:17Z 的快照，数值 2582，达到总量 ≥1,000 条件。近期活动：[2026-12-25 · commit](https://github.com/synfig/synfig/commit/8978b603fb0ed9825b0885f71da37d483aa3f86b)。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件（采用 GNU GPL v3.0）。

- [Official README](https://github.com/synfig/synfig/blob/master/README.md)
- [synfig-core Renderer README](https://github.com/synfig/synfig/blob/master/synfig-core/README)
- [Installation Guide](https://synfig.readthedocs.io/en/latest/installation.html)
- [Official Website](https://synfig.org/)

## English

Synfig Studio is a free and open-source 2D vector and bitmap tweening animation suite and renderer for Windows, Linux, and macOS, designed to produce resolution-independent 2D animation without frame-by-frame hand drawing.

It allows Codex, Gemini, and other coding agents to automate local 2D animation pipelines: scene files use XML-based `.sif` (or gzip-compressed `.sifz`) files that agents can generate or edit programmatically, then render headlessly with the `synfig` CLI (for example `synfig -t gif scene.sifz`) at zero API cost.

### Features

- Vector tweening engine: supports geometric, gradient, filter, distortion, transformation, and fractal layers with spatial/temporal resolution independence and HDR image support.
- Programmatic XML scene format: `.sif` and `.sifz` files describe layers, parameters, and keyframes in XML, enabling version control and automated scene generation or templating by coding agents.
- Headless CLI renderer (`synfig-core`): converts `.sif`/`.sifz` scenes to raster images or videos from the command line using `-t` / `--target` (defaulting to PNG).
- Multiple output target modules: `synfig-core/README` lists PNG, JPEG, GIF, BMP, PPM, DV, OpenEXR, ffmpeg, libavcodec, imagemagick, yuv420p, and MNG targets.

### Requirements

- Available for Windows, Linux, and macOS via prebuilt packages or source builds.
- CLI automation requires the `synfig` renderer binary (`synfig-core`) and the target output modules/codecs needed for chosen formats (such as `gif`, `ffmpeg`, `libavcodec`, or `imagemagick`).

### Limitations

- Available output target modules depend on how the package was built and which system codec libraries are installed; confirm target availability before calling `-t <module>`.
- Authoring complex `.sif` XML from scratch is verbose compared with higher-level animation DSLs; it works best for generated vector graphics or scripted edits on base templates.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install Synfig Studio (including the `synfig` CLI renderer) using the [official installation instructions](https://synfig.readthedocs.io/en/latest/installation.html).
2. Create or programmatically generate a `.sif` or `.sifz` XML animation scene file.
3. Run `synfig -t gif scene.sifz` (or omit `-t` for PNG frames, or choose another installed target module) to render headlessly on the local machine.

### Review and sources

The documented AI task use was reviewed against the official README, `synfig-core/README`, and `synfig-core/src/tool/optionsprocessor.cpp`. The Star snapshot at 2026-12-25T07:23:17Z is 2582, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-25 · commit](https://github.com/synfig/synfig/commit/8978b603fb0ed9825b0885f71da37d483aa3f86b). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (GNU GPL v3.0).

- [Official README](https://github.com/synfig/synfig/blob/master/README.md)
- [synfig-core Renderer README](https://github.com/synfig/synfig/blob/master/synfig-core/README)
- [Installation Guide](https://synfig.readthedocs.io/en/latest/installation.html)
- [Official Website](https://synfig.org/)

## Review evidence

本次依据 GitHub 官方文档与仓库源码核对，未安装或运行上游项目。

Reviewed against official GitHub documentation and repository source; upstream software was not installed or run.

- [GitHub activity](https://github.com/synfig/synfig/commit/8978b603fb0ed9825b0885f71da37d483aa3f86b) (2026-12-25T03:34:46Z)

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
    "id": "synfig",
    "name": "Synfig Studio",
    "repository": "synfig/synfig",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjkxOTY3",
    "category": "media",
    "summary": {
      "zh-CN": "开源 2D 矢量与补间动画引擎，支持以 XML 场景文件（.sif/.sifz）配合 synfig 无头 CLI 批量渲染动画。",
      "en": "Open-source 2D vector and tweening animation studio and headless synfig CLI renderer turning XML .sif/.sifz scene files into PNG sequences, GIFs, and video."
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
        "zh-CN": "免费开源的本地 2D 矢量补间动画引擎，Codex/Gemini 可程序化生成或修改 `.sif`/`.sifz` XML 场景并直接调用 `synfig -t gif scene.sifz` 等 CLI 命令无头渲染动画。",
        "en": "Free open-source local 2D vector tweening engine that Codex and Gemini can drive by generating or editing `.sif`/`.sifz` XML scenes and running headless CLI commands such as `synfig -t gif scene.sifz`."
      },
      "source_url": "https://github.com/synfig/synfig/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/synfig/synfig/commit/8978b603fb0ed9825b0885f71da37d483aa3f86b",
        "occurred_at": "2026-12-25T03:34:46Z",
        "reviewed_at": "2026-12-25T07:28:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体提交，证明近三个日历月评估窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API commit establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/synfig/synfig/blob/master/README.md"
      },
      {
        "title": "synfig-core Renderer README",
        "url": "https://github.com/synfig/synfig/blob/master/synfig-core/README"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "desktop-app",
        "cli"
      ],
      "capabilities": [
        "2d-vector-tweening-animation",
        "xml-sif-programmatic-scenes",
        "headless-cli-animation-rendering",
        "multi-format-frame-video-export"
      ],
      "inputs": [
        "text",
        "image",
        "svg-diagram"
      ],
      "outputs": [
        "video",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "synfig -t gif",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "synfig/synfig",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjkxOTY3",
    "stargazers_count": 2582,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:17Z",
    "source_url": "https://api.github.com/repos/synfig/synfig"
  }
}
```

</details>
