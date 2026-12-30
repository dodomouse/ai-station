# Material Maker

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[RodZill4/material-maker](https://github.com/RodZill4/material-maker)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 6860 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:25.392243Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:02:20.008674Z |

## 中文

Material Maker 是基于 Godot Engine 构建的开源程序化纹理制作（procedural texture authoring）与 3D 模型表面绘制桌面工具（MIT 许可）。

它利用 Godot 的 `GraphEdit` 节点图界面将材质与画笔表示为相互连接的程序化节点，使游戏开发者与 AI 辅助 3D 资产管线能够在本地创建可复用程序化贴图并对 3D 模型进行直接绘制，无需订阅专有商业材质软件。

### 主要功能

- 节点图程序化纹理生成：通过互联节点定义材质生成逻辑，实时预览并导出游戏引擎与 3D 渲染器所需的纹理贴图。
- 3D 模型交互绘制：支持基于节点化自定义画笔直接在导入的 3D 模型表面绘制纹理。
- 跨平台开源工程与多渠道安装：完整开源 Godot 工程（含 `project.godot`、`material_maker/`、`parse_args.gd`、`start.gd`），支持 Windows（Scoop、Chocolatey）、macOS（Homebrew）及 itch.io / Steam 发行包，并支持在首选项中安装社区中文翻译文件。

### 环境要求

- 支持 Windows、macOS 与 Linux 桌面环境（可直接安装官方预构建桌面版）。
- 若直接从源码运行或二次开发，需配置与仓库 `project.godot` 匹配的 Godot Engine 编辑器/运行时环境。

### 使用限制

- 以交互式桌面节点图与 3D 绘制界面为主，官方 README 未单独声明面向外部大模型调用的原生 MCP 服务或独立 HTTP API（若智能体需无头操作，需基于 Godot 工程与 `parse_args.gd` 自行核对或封装）。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在 macOS 上执行 `brew install material-maker`，或在 Windows 上通过 Scoop（`scoop bucket add extras && scoop install material-maker`）/ Chocolatey（`choco install material-maker`）安装，也可从 itch.io 或 GitHub Releases 下载发行版。
2. 启动 Material Maker（如需中文界面，可在 `Preferences` 对话框点击 `Install` 安装中文翻译 CSV）。
3. 按[官方用户手册](https://rodzill4.github.io/material-maker/doc/)在节点图中连接程序化纹理节点，或导入 3D 模型进行表面绘制并导出贴图资源。

### 收录与来源

AI 时代任务可用性已依据官方 README、仓库 Godot 工程文件与官方手册链接核对。Star 为 2026-12-30T04:02:20.008674Z 的 GitHub API 快照（6860），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-24 · commit](https://github.com/RodZill4/material-maker/commit/bc8ed144edba4229d50913ad485664b7bc40b6af)（迁移全局菜单管理器方法的仓库提交，近期亦发布 [1.8 release](https://github.com/RodZill4/material-maker/releases/tag/1.8)）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/README.md)
- [参数解析脚本 / parse_args.gd](https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/parse_args.gd)
- [启动脚本 / start.gd](https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/start.gd)
- [官方用户手册 / User manual](https://rodzill4.github.io/material-maker/doc/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/RodZill4/material-maker)

## English

Material Maker is an MIT-licensed procedural texture authoring and 3D model painting desktop application built on the Godot Engine.

Its user interface uses Godot's `GraphEdit` system to describe materials, textures, and brushes as interconnected procedural nodes, giving game developers and AI-assisted 3D asset workflows an open-source local tool for authoring PBR textures and painting 3D meshes without proprietary subscriptions.

### Features

- Node-based procedural texture authoring: constructs reusable procedural materials and brushes by connecting visual graph nodes.
- Direct 3D model painting: paints 3D meshes interactively using node-authored procedural brushes.
- Open Godot project and cross-platform packages: ships full GDScript/Godot source (`project.godot`, `material_maker/`, `parse_args.gd`, `start.gd`) alongside installers via Homebrew (`brew install material-maker` on macOS), Scoop and Chocolatey on Windows, itch.io, Steam, and GitHub Releases.

### Requirements

- Desktop graphics environment on Windows, macOS, or Linux for prebuilt releases.
- A compatible Godot Engine build when opening, modifying, or exporting the `project.godot` source tree directly.

### Limitations

- Primarily an interactive desktop GUI application; the upstream README does not document a built-in MCP server or REST API (programmatic or CLI automation requires inspecting `parse_args.gd` and the user manual directly).
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install Material Maker via Homebrew on macOS (`brew install material-maker`), Scoop (`scoop bucket add extras && scoop install material-maker`) or Chocolatey (`choco install material-maker`) on Windows, or download a release binary.
2. Launch the application and optionally install localization files from the **Preferences** dialog.
3. Follow the [user manual](https://rodzill4.github.io/material-maker/doc/) to connect procedural texture nodes or import a 3D model for painting and texture export.

### Review and sources

The documented AI-era task usability was reviewed against the official README, Godot project structure, and user manual links. The Star snapshot at 2026-12-30T04:02:20.008674Z is 6860, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-24 · commit](https://github.com/RodZill4/material-maker/commit/bc8ed144edba4229d50913ad485664b7bc40b6af) (menu manager DisplayServer migration commit, following [release 1.8](https://github.com/RodZill4/material-maker/releases/tag/1.8)).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/README.md)
- [参数解析脚本 / parse_args.gd](https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/parse_args.gd)
- [启动脚本 / start.gd](https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/start.gd)
- [官方用户手册 / User manual](https://rodzill4.github.io/material-maker/doc/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/RodZill4/material-maker)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:25.392243Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "material-maker",
    "name": "Material Maker",
    "repository": "RodZill4/material-maker",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDE5MDU5MjA=",
    "category": "media",
    "summary": {
      "zh-CN": "基于 Godot Engine 的开源节点图程序化纹理制作与 3D 模型表面绘制桌面工具，通过互联程序化节点编排材质贴图与自定义画笔，服务于游戏与 3D 资产制作管线。",
      "en": "MIT-licensed Godot-based desktop application for node-graph procedural texture authoring and interactive 3D model painting, enabling local PBR material and brush creation for game and 3D asset pipelines."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:25.392243Z",
        "en": "2026-12-30T04:02:25.392243Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为游戏开发与 AI 生成 3D 网格后处理工作流提供本地开源的节点式程序化纹理合成与 3D 模型表面绘制能力。",
        "en": "Provides game developers and AI-generated 3D mesh post-processing workflows with an open-source local node-graph tool for procedural texture synthesis and 3D surface painting."
      },
      "source_url": "https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/RodZill4/material-maker/commit/bc8ed144edba4229d50913ad485664b7bc40b6af",
        "occurred_at": "2026-12-24T11:38:51Z",
        "reviewed_at": "2026-12-30T04:02:25.392243Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "迁移全局菜单管理器 DisplayServer 方法的仓库提交，证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "Commit migrating DisplayServer methods for the global menu manager establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/README.md"
      },
      {
        "title": "参数解析脚本 / parse_args.gd",
        "url": "https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/parse_args.gd"
      },
      {
        "title": "启动脚本 / start.gd",
        "url": "https://github.com/RodZill4/material-maker/blob/bc8ed144edba4229d50913ad485664b7bc40b6af/start.gd"
      },
      {
        "title": "官方用户手册 / User manual",
        "url": "https://rodzill4.github.io/material-maker/doc/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/RodZill4/material-maker"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "desktop-app"
      ],
      "capabilities": [
        "node-based-procedural-texture-authoring",
        "3d-model-surface-and-brush-painting",
        "godot-graphedit-material-graph-editing"
      ],
      "inputs": [
        "3d-mesh-scene",
        "image",
        "json-yaml"
      ],
      "outputs": [
        "image",
        "3d-mesh-scene"
      ],
      "platforms": [
        "windows",
        "macos",
        "linux",
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "RodZill4/material-maker",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDE5MDU5MjA=",
    "stargazers_count": 6860,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:20.008674Z",
    "source_url": "https://api.github.com/repos/RodZill4/material-maker"
  }
}
```

</details>
