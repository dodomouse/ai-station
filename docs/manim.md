# Manim Community

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ManimCommunity/manim](https://github.com/ManimCommunity/manim)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 44864 |
| 评估时间 / Evaluated at | 2026-12-25T07:28:00Z |

## 中文

Manim Community（ManimCE）是社区维护的开源 Python 程序化数学与讲解动画引擎，源自 3Blue1Brown 创建的 `3b1b/manim`，提供更稳定的 API、持续维护的文档以及免费本地渲染能力。

它适合 Codex、Gemini 等编程智能体直接调用以完成讲解动画与技术演示视频生成任务：智能体编写包含 `Scene` 子类的 Python 脚本，再通过 `manim -ql example.py SquareToCircle` 等 CLI 命令在本地离线渲染视频或末帧图像，无需云端付费 API。

### 主要功能

- Python 程序化动画：以 `Scene` 子类与 `construct()` 方法编排几何图形、坐标轴、文本、公式与过渡动画（如 `Create`、`Transform`、`FadeOut`）。
- 命令行本地渲染：通过 `manim -p -ql example.py SquareToCircle` 或无预览的 `manim -ql example.py SquareToCircle` 渲染视频；支持 `-s` 仅输出末帧、`-n <number>` 跳至第 n 段动画、`-f` 打开输出目录等参数。
- Jupyter 集成：内置 `%%manim` IPython magic，可在 JupyterLab / Jupyter Notebook 中交互式编写并预览场景。
- 官方容器镜像：社区维护 Docker 镜像 `manimcommunity/manim`，方便在隔离环境或 CI 中复现渲染。
- 社区文档与示例库：提供 ReadTheDocs 官方文档、安装指南、`example_scenes` 示例目录以及官方画廊。

### 环境要求

- Python `>=3.11`（据仓库 `pyproject.toml`）。
- 需按操作系统先安装系统依赖（如渲染与音视频依赖，详见官方安装文档）；如需渲染 TeX/LaTeX 数学公式，需额外安装 LaTeX 发行版（可选）。
- 支持使用 Docker 镜像 `manimcommunity/manim` 运行，开发维护推荐使用 `uv`。

### 使用限制

- 与 `3b1b/manim`（ManimGL）属于不同分支与独立安装包，官方 README 明确提示不可混用两者的安装步骤或指令，API 亦存在差异。
- 官方 README 提示项目正处于较大重构期，期间通常不接受新增功能 PR，且贡献指南可能变动较快。
- 本地安装需先配置系统级依赖；渲染复杂 LaTeX 公式时需安装相应 TeX 宏包。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 按[官方安装文档](https://docs.manim.community/en/stable/installation.html)安装系统依赖与 `manim` 包，或拉取 `manimcommunity/manim` Docker 镜像。
2. 编写包含 `Scene` 子类的脚本（如 `example.py` 中的 `SquareToCircle`）。
3. 在终端执行 `manim -ql example.py SquareToCircle` 进行快速本地渲染（加上 `-p` 可渲染后自动调用系统播放器预览）。

### 收录与来源

AI 任务用途已依据官方 README 与 `pyproject.toml` 核对。Star 为 2026-12-25T07:23:17Z 的快照，数值 44864，达到总量 ≥1,000 条件。近期活动：[2026-12-25 · commit](https://github.com/ManimCommunity/manim/commit/bbb0c588da6d185e93b6753de929f03030abc0a3)。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件（仓库采用双 MIT 许可）。

- [Official README](https://github.com/ManimCommunity/manim/blob/main/README.md)
- [Official Documentation](https://docs.manim.community/)
- [Installation Guide](https://docs.manim.community/en/stable/installation.html)
- [Docker Image](https://hub.docker.com/r/manimcommunity/manim)

## English

Manim Community (ManimCE) is the community-maintained, free and open-source Python programmatic animation engine for explanatory math and technical videos. Forked from 3Blue1Brown's `3b1b/manim`, it emphasizes active maintenance, documentation, and local offline rendering.

It is directly usable by coding agents such as Codex and Gemini for animation and explainer-video tasks: an agent writes a Python `Scene` script and invokes the CLI (for example `manim -ql example.py SquareToCircle`) to render video or final-frame images locally with no paid cloud API.

### Features

- Programmatic Python scenes: define `Scene` subclasses and `construct()` methods to animate shapes, graphs, text, equations, and transitions such as `Create`, `Transform`, and `FadeOut`.
- Local CLI rendering: render with `manim -p -ql example.py SquareToCircle` (or headless without `-p`); useful flags include `-ql` for fast low-quality drafts, `-s` for the final frame, `-n <number>` to skip to the nth animation, and `-f` to open the output folder.
- Jupyter integration: ships with the `%%manim` IPython magic for rendering inside JupyterLab and classic Jupyter notebooks.
- Official Docker image: community-maintained `manimcommunity/manim` container image for reproducible environments.
- Documentation and gallery: official ReadTheDocs documentation, repository `example_scenes`, and an online examples gallery.

### Requirements

- Python `>=3.11` (per repository `pyproject.toml`).
- Operating-system prerequisites must be installed first per the official installation guide; LaTeX is optional and only needed when rendering TeX formulas.
- Optionally runnable via the `manimcommunity/manim` Docker image; repository development workflows use `uv`.

### Limitations

- Separate codebase and package from `3b1b/manim` (ManimGL); the official README cautions against mixing installation instructions between the two editions, and APIs differ.
- The README notes that Manim is undergoing a major refactor during which new-feature contributions are generally not accepted.
- Local setup requires OS-level dependencies prior to installation, and TeX scenes require a LaTeX distribution.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Follow the [official installation guide](https://docs.manim.community/en/stable/installation.html) to install prerequisites and `manim`, or use the `manimcommunity/manim` Docker image.
2. Create a Python script such as `example.py` defining a `Scene` subclass (for example `SquareToCircle`).
3. Run `manim -ql example.py SquareToCircle` in the terminal for local rendering (add `-p` to preview automatically when finished).

### Review and sources

The documented AI task use was reviewed against the official README and `pyproject.toml`. The Star snapshot at 2026-12-25T07:23:17Z is 44864, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-25 · commit](https://github.com/ManimCommunity/manim/commit/bbb0c588da6d185e93b6753de929f03030abc0a3). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (MIT licensed).

- [Official README](https://github.com/ManimCommunity/manim/blob/main/README.md)
- [Official Documentation](https://docs.manim.community/)
- [Installation Guide](https://docs.manim.community/en/stable/installation.html)
- [Docker Image](https://hub.docker.com/r/manimcommunity/manim)

## Review evidence

本次依据 GitHub 官方文档与仓库元信息复核，未安装或运行上游项目。

Reviewed against official GitHub documentation and repository metadata; upstream software was not installed or run.

- [GitHub activity](https://github.com/ManimCommunity/manim/commit/bbb0c588da6d185e93b6753de929f03030abc0a3) (2026-12-25T03:31:30Z)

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
    "id": "manim",
    "name": "Manim Community",
    "repository": "ManimCommunity/manim",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjUxMjI0Nzg=",
    "category": "media",
    "summary": {
      "zh-CN": "社区维护的开源 Python 程序化数学与讲解动画引擎，可通过 manim CLI 与 Scene 脚本在本地免费渲染视频或静帧。",
      "en": "Community-maintained open-source Python programmatic math and explainer animation engine with free local video and still-frame rendering via the manim CLI."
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
        "zh-CN": "免费开源的本地 Python 动画引擎，Codex/Gemini 等智能体可直接生成 Scene 脚本并调用 `manim -ql example.py SquareToCircle` 渲染数学与讲解视频。",
        "en": "Free open-source local Python animation engine that coding agents such as Codex and Gemini can drive directly by writing Scene scripts and invoking `manim -ql example.py SquareToCircle`."
      },
      "source_url": "https://github.com/ManimCommunity/manim/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ManimCommunity/manim/commit/bbb0c588da6d185e93b6753de929f03030abc0a3",
        "occurred_at": "2026-12-25T03:31:30Z",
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
        "url": "https://github.com/ManimCommunity/manim/blob/main/README.md"
      },
      {
        "title": "Official Documentation",
        "url": "https://docs.manim.community/"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "python-sdk",
        "docker-service"
      ],
      "capabilities": [
        "programmatic-math-animation",
        "latex-formula-rendering",
        "python-scene-choreography",
        "local-mp4-still-export",
        "jupyter-magic-preview"
      ],
      "inputs": [
        "source-code",
        "text"
      ],
      "outputs": [
        "video",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "docker"
      ],
      "callable_entrypoint": "manim -ql example.py SquareToCircle",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ManimCommunity/manim",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNjUxMjI0Nzg=",
    "stargazers_count": 44864,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:17Z",
    "source_url": "https://api.github.com/repos/ManimCommunity/manim"
  }
}
```

</details>
