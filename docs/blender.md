# Blender

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[blender/blender](https://github.com/blender/blender)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 24283 |
| 评估时间 / Evaluated at | 2026-12-25T07:28:00Z |

## 中文

Blender 是免费开源的全流程 3D/2D 动画、建模、绑定、仿真、渲染、合成、运动追踪与视频剪辑套件，支持 Linux、macOS 和 Windows。

对 Codex、Gemini 等编程智能体而言，Blender 具备可直接脚本化调用的无头命令行接口与内置 `bpy` Python API：智能体可编写 Python 脚本程序化构建场景、关键帧、材质、相机与序列剪辑，再执行 `blender -b -P script.py` 或 `blender -b scene.blend -a` 在本地免费批量渲染动画与视频。

### 主要功能

- 全管线 3D/2D 创作与视频剪辑：涵盖建模、骨骼绑定、3D 动画与 2D 蜡笔动画、物理仿真、渲染、节点合成、运动追踪及非编视频序列器（VSE）。
- 无头命令行批渲染：原生支持 `-b` / `--background` 后台无界面模式，配合 `-a` / `--render-anim` 渲染完整动画、`-f` / `--render-frame` 渲染指定帧以及 `-S` / `--scene` 指定场景。
- 内置 `bpy` Python 自动化：通过 `-P` / `--python <script.py>`、`--python-expr` 在无头模式下执行 Python 脚本，完整操控对象、动画曲线、灯光、渲染引擎与输出编码参数。
- 插件扩展生态：支持从本地 `.py` 或 `.zip` 安装 Add-on，扩展资产导入导出、程序化生成与管线集成。

### 环境要求

- 支持 Linux、macOS 与 Windows，官方提供免编译二进制发行包（含内置 Python 运行时与标准 Add-on）。
- 命令行调用需将 `blender` 可执行文件加入 `PATH`（或使用应用包内完整路径）。
- 高分辨率光线追踪或复杂仿真渲染建议使用独立 GPU 与充足内存；从源码构建详见官方构建手册。

### 使用限制

- 完整套件与 `bpy` API 体积和学习面较大，不同大版本间部分 Python API 存在变更，智能体脚本需注意匹配目标 Blender 版本。
- 复杂 3D 场景渲染耗费较多 CPU/GPU 算力与磁盘空间，无头服务器使用 GPU 渲染时需正确配置驱动与渲染后端。
- GitHub 仓库为 Blender 官方代码镜像，日常代码评审与缺陷追踪主要位于 `projects.blender.org`。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 从 [blender.org](https://www.blender.org) 下载对应平台的发行包并解压或安装，确认终端可执行 `blender --version`。
2. 编写使用 `bpy` 创建场景并配置渲染参数的脚本 `script.py`，执行 `blender -b -P script.py` 在后台生成或渲染输出。
3. 对已有 `.blend` 工程文件，运行 `blender -b scene.blend -a` 无头渲染全部动画帧。

### 收录与来源

AI 任务用途已依据官方 README、`release/text/readme.html` 与 `source/creator/creator_args.cc` 核对。Star 为 2026-12-25T07:23:17Z 的快照，数值 24283，达到总量 ≥1,000 条件。近期活动：[2026-12-24 · commit](https://github.com/blender/blender/commit/5087d6fa7c838975ab2b2cad161d607fe94ca187)。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件（整体采用 GNU GPL v3）。

- [Official README](https://github.com/blender/blender/blob/main/README.md)
- [Blender Reference Manual](https://docs.blender.org/manual/en/latest/index.html)
- [CLI Arguments Source](https://github.com/blender/blender/blob/main/source/creator/creator_args.cc)
- [Main Website](https://www.blender.org)

## English

Blender is a free and open-source creation suite covering the full 3D/2D pipeline—modeling, rigging, animation, simulation, rendering, compositing, motion tracking, and video editing—across Linux, macOS, and Windows.

For coding agents such as Codex and Gemini, Blender is directly automatable offline via its headless CLI and bundled `bpy` Python API: agents can write Python scripts to build scenes, keyframes, materials, cameras, and video sequences, then invoke `blender -b -P script.py` or `blender -b scene.blend -a` to render locally at zero API cost.

### Features

- End-to-end 3D/2D and video pipeline: modeling, rigging, 3D and 2D animation, simulation, rendering, compositing, motion tracking, and video editing.
- Headless CLI batch rendering: native `-b` / `--background` mode combined with `-a` / `--render-anim`, `--render-frame`, `-S` / `--scene`, and frame-range flags.
- Bundled `bpy` Python automation: execute scripts via `-P` / `--python <script.py>` or `--python-expr` to programmatically construct scenes, animate properties, and control render outputs.
- Add-on extensibility: supports `.py` and `.zip` add-ons for custom formats, procedural tools, and pipeline integration.

### Requirements

- Available for Linux, macOS, and Windows via prebuilt packages that bundle the Blender application, embedded Python runtime, and add-ons.
- Add the `blender` binary to `PATH` (or invoke it by absolute path) for CLI automation.
- Heavy ray-traced or simulation renders benefit from a dedicated GPU and ample memory; building from source is documented in the official developer handbook.

### Limitations

- Large API surface: `bpy` APIs can change across major releases, so agent-generated scripts should target the installed Blender version.
- Complex 3D renders require substantial CPU/GPU time and disk space; GPU rendering on headless servers requires appropriate driver configuration.
- The GitHub repository mirrors upstream development; primary code review and issue tracking live at `projects.blender.org`.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Download and install Blender for your OS from [blender.org](https://www.blender.org) and confirm `blender` is callable from the shell.
2. Write a `bpy` script (`script.py`) to build or configure a scene and run `blender -b -P script.py` headlessly.
3. To render an existing `.blend` animation in background mode, run `blender -b scene.blend -a`.

### Review and sources

The documented AI task use was reviewed against the official README, `release/text/readme.html`, and `source/creator/creator_args.cc`. The Star snapshot at 2026-12-25T07:23:17Z is 24283, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-24 · commit](https://github.com/blender/blender/commit/5087d6fa7c838975ab2b2cad161d607fe94ca187). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (GNU GPL v3).

- [Official README](https://github.com/blender/blender/blob/main/README.md)
- [Blender Reference Manual](https://docs.blender.org/manual/en/latest/index.html)
- [CLI Arguments Source](https://github.com/blender/blender/blob/main/source/creator/creator_args.cc)
- [Main Website](https://www.blender.org)

## Review evidence

本次依据 GitHub 官方文档与仓库源码核对，未安装或运行上游项目。

Reviewed against official GitHub documentation and repository source; upstream software was not installed or run.

- [GitHub activity](https://github.com/blender/blender/commit/5087d6fa7c838975ab2b2cad161d607fe94ca187) (2026-12-24T22:41:14Z)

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
    "id": "blender",
    "name": "Blender",
    "repository": "blender/blender",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTM5MTY4OTY=",
    "category": "media",
    "summary": {
      "zh-CN": "免费开源 3D/2D 动画、建模与视频剪辑套件，支持无头 CLI（blender -b -P）与 bpy Python API 脚本自动化渲染。",
      "en": "Free open-source 3D/2D animation, modeling, and video editing suite directly automatable via headless CLI (`blender -b -P`) and the `bpy` Python API."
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
        "zh-CN": "免费开源的本地 3D/2D 动画与视频渲染引擎，Codex/Gemini 可编写 `bpy` Python 脚本并通过无头命令 `blender -b -P script.py` 或 `blender -b scene.blend -a` 自动化生成与渲染视频。",
        "en": "Free open-source local 3D/2D animation and video engine that Codex and Gemini can automate directly with `bpy` Python scripts via headless commands `blender -b -P script.py` and `blender -b scene.blend -a`."
      },
      "source_url": "https://github.com/blender/blender/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/blender/blender/commit/5087d6fa7c838975ab2b2cad161d607fe94ca187",
        "occurred_at": "2026-12-24T22:41:14Z",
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
        "url": "https://github.com/blender/blender/blob/main/README.md"
      },
      {
        "title": "Blender Reference Manual",
        "url": "https://docs.blender.org/manual/en/latest/index.html"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "desktop-app",
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "headless-3d-animation-and-frame-rendering",
        "bpy-python-scene-and-mesh-automation",
        "rigging-physics-and-grease-pencil-2d",
        "nonlinear-video-sequence-editing",
        "cycles-and-eevee-rendering-pipeline"
      ],
      "inputs": [
        "3d-mesh-scene",
        "source-code",
        "image",
        "video"
      ],
      "outputs": [
        "3d-mesh-scene",
        "image",
        "video"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "cross-platform"
      ],
      "callable_entrypoint": "blender -b -P script.py",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "blender/blender",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTM5MTY4OTY=",
    "stargazers_count": 24283,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:17Z",
    "source_url": "https://api.github.com/repos/blender/blender"
  }
}
```

</details>
