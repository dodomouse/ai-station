# Godot Engine

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[godotengine/godot](https://github.com/godotengine/godot)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 123187 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:34.198759Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:30.118856Z |

## 中文

Godot Engine 是免费开源、社区驱动的跨平台 2D 与 3D 游戏及交互式图形引擎（MIT 许可，无分成与授权锁限制），由非营利组织 Godot Foundation 支持维护。

引擎在统一编辑器与模块化 C++ 运行时架构（`core`、`scene`、`servers`、`drivers`、`editor`、`modules`、`platform`）中集成了完整的 2D/3D 场景、着色器、物理与多平台一键导出工具，使开发者与编程智能体能够直接在本地生成、编辑和构建面向桌面（Linux、macOS、Windows）、移动端（Android、iOS）及 Web 浏览器的交互式 2D/3D 应用与仿真环境。

### 主要功能

- 一体化 2D 与 3D 引擎工具链：在统一编辑器与场景架构下提供 2D/3D 渲染、着色器构建、音频、场景树管理与内置类参考文档。
- 一键跨平台导出：配合官方导出模板，可将项目一键导出至 Linux、macOS、Windows、Android、iOS、Web 平台以及通过第三方支持的主机平台。
- 完全开源的模块化 C++ 架构：提供完整引擎与编辑器源码，基于 SCons（`SConstruct` 与 Python 构建脚本）支持针对任意目标平台裁剪或扩展自定义模块。

### 环境要求

- 日常项目开发可直接从官网下载对应桌面系统（Linux、macOS、Windows）的预编译编辑器与导出模板。
- 从源码编译引擎需按[官方编译文档](https://docs.godotengine.org/en/latest/engine_details/development/compiling)准备 C++ 工具链、Python（`pyproject.toml` 工具配置目标为 Python 3.10+）与 SCons 构建系统。

### 使用限制

- 导出至移动、桌面或 Web 等不同目标平台时，除编辑器本体外还需下载匹配版本的官方导出模板（export templates）；家用主机平台导出需通过上游说明的专门主机移植渠道。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 从 [Godot 官方下载页](https://godotengine.org/download) 获取预编译编辑器与导出模板，或按官方编译指南通过 SCons 从源码构建。
2. 创建或打开工程，结合[官方文档与类参考](https://docs.godotengine.org)及[官方示例库](https://github.com/godotengine/godot-demo-projects)编写场景、脚本与着色器。
3. 在编辑器中预览测试后，使用目标平台导出预设构建桌面、移动或 Web 可执行产物。

### 收录与来源

AI 时代任务可用性已依据官方 README、仓库架构与官方文档入口核对。Star 为 2026-12-30T04:21:30.118856Z 的 GitHub API 快照（123187），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-27 · commit](https://github.com/godotengine/godot/commit/b729a56c899680fdc5093270d727c5c8f31479a9)（`Merge pull request #126917 from clayjohn/remove-StaticRaycaster`，近期亦发布 [4.8-stable release](https://github.com/godotengine/godot/releases/tag/4.8-stable)）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/README.md)
- [版本信息文件 / version.py](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/version.py)
- [Python 工具配置 / pyproject.toml](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/pyproject.toml)
- [官方网站 / Official website](https://godotengine.org)
- [官方文档 / Official documentation](https://docs.godotengine.org)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/godotengine/godot)

## English

Godot Engine is a free, MIT-licensed, community-driven multi-platform 2D and 3D game engine supported by the non-profit Godot Foundation, with no royalties or proprietary runtime lock-in.

Unifying 2D/3D rendering, scene management, shaders, audio, and one-click export inside a single editor and modular C++ codebase (`core`, `scene`, `servers`, `drivers`, `editor`, `modules`, `platform`), it gives developers and coding agents an open-source engine for building interactive games, simulations, and spatial tools across desktop, mobile, and Web targets.

### Features

- Unified 2D and 3D engine & editor: provides a complete suite of scene, rendering, shader, and editor tools with built-in class reference documentation.
- Multi-platform export pipeline: exports projects to Linux, macOS, Windows, Android, iOS, and Web platforms (with console publishing paths documented on `godotengine.org/consoles`).
- Extensible MIT C++ architecture: exposes the entire engine and editor source built via SCons (`SConstruct` and Python builder modules) for custom engine builds and native module development.

### Requirements

- Prebuilt editor binaries and export templates run on Linux, macOS, and Windows (plus official builds listed on `https://godotengine.org/download`).
- Building from source requires a platform C++ compiler toolchain, Python (3.10+ targeted in `pyproject.toml`), and SCons as detailed in the [official compiling documentation](https://docs.godotengine.org/en/latest/engine_details/development/compiling).

### Limitations

- Exporting stand-alone builds to target platforms requires installing matching export templates alongside the editor; console targets require separate third-party middleware/porting workflows due to console SDK NDA constraints.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Download the official editor binary and export templates from [`godotengine.org/download`](https://godotengine.org/download), or compile from source following the [compiling guide](https://docs.godotengine.org/en/latest/engine_details/development/compiling).
2. Author 2D/3D scenes, scripts, and shaders using the [official documentation](https://docs.godotengine.org) and `godot-demo-projects`.
3. Preview the project locally and export builds for Linux, macOS, Windows, Android, iOS, or the Web.

### Review and sources

The documented AI-era task usability was reviewed against the official README, source tree layout, and documentation links. The Star snapshot at 2026-12-30T04:21:30.118856Z is 123187, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-27 · commit](https://github.com/godotengine/godot/commit/b729a56c899680fdc5093270d727c5c8f31479a9) (`Merge pull request #126917 from clayjohn/remove-StaticRaycaster`, following [release 4.8-stable](https://github.com/godotengine/godot/releases/tag/4.8-stable)).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/README.md)
- [版本信息文件 / version.py](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/version.py)
- [Python 工具配置 / pyproject.toml](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/pyproject.toml)
- [官方网站 / Official website](https://godotengine.org)
- [官方文档 / Official documentation](https://docs.godotengine.org)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/godotengine/godot)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:34.198759Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "godot",
    "name": "Godot Engine",
    "aliases": {
      "en": [
        "Godot"
      ],
      "zh-CN": [
        "Godot"
      ]
    },
    "repository": "godotengine/godot",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTYzNDk4MQ==",
    "category": "development",
    "summary": {
      "zh-CN": "MIT 开源跨平台 2D 与 3D 游戏及交互图形引擎，提供统一场景编辑器、着色器与物理渲染管线、模块化 C++ 源码以及面向 Linux、macOS、Windows、Android、iOS 与 Web 的多平台构建导出能力。",
      "en": "MIT-licensed cross-platform 2D and 3D game and interactive graphics engine featuring a unified scene editor, shader and rendering pipelines, modular C++ source, and multi-platform export to Linux, macOS, Windows, Android, iOS, and Web."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:34.198759Z",
        "en": "2026-12-30T04:21:34.198759Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为开发者与编码智能体提供免授权费、完全开源的 2D/3D 游戏世界、交互仿真及可视化工具开发引擎与跨平台构建管线。",
        "en": "Provides developers and coding agents with a royalty-free, fully open-source 2D/3D game, interactive simulation, and spatial application engine with multi-platform export."
      },
      "source_url": "https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/godotengine/godot/commit/b729a56c899680fdc5093270d727c5c8f31479a9",
        "occurred_at": "2026-12-27T14:13:44Z",
        "reviewed_at": "2026-12-30T04:21:34.198759Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并 PR #126917 移除 StaticRaycaster 的仓库提交，证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "Merge commit #126917 removing StaticRaycaster establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/README.md"
      },
      {
        "title": "版本信息文件 / version.py",
        "url": "https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/version.py"
      },
      {
        "title": "Python 工具配置 / pyproject.toml",
        "url": "https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/pyproject.toml"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://godotengine.org"
      },
      {
        "title": "官方文档 / Official documentation",
        "url": "https://docs.godotengine.org"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/godotengine/godot"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "desktop-app",
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "cross-platform-2d-and-3d-game-engine",
        "scene-tree-and-shader-rendering-pipeline",
        "multi-platform-desktop-mobile-and-web-export",
        "modular-cpp-engine-and-editor-extensibility"
      ],
      "inputs": [
        "source-code",
        "3d-mesh-scene",
        "image",
        "audio"
      ],
      "outputs": [
        "3d-mesh-scene",
        "html-css",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "android",
        "ios",
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "godotengine/godot",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTYzNDk4MQ==",
    "stargazers_count": 123187,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:30.118856Z",
    "source_url": "https://api.github.com/repos/godotengine/godot"
  }
}
```

</details>
