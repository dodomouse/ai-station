# LibrePCB

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[LibrePCB/LibrePCB](https://github.com/LibrePCB/LibrePCB)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3114 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:03.572625Z |

## 中文

LibrePCB 是跨平台开源电子设计自动化（EDA）套件，支持在 Windows、Linux 与 macOS 上进行原理图绘制、元器件库管理与印制电路板（PCB）设计，并提供版本化纯文本工程格式与开发容器镜像。

### 主要功能

- 提供从元器件库管理、原理图绘制到印制电路板（PCB）布局设计的完整跨平台桌面 EDA 工作流。
- 工程采用结构化文件格式（当前主版本格式 `LIBREPCB_FILE_FORMAT_VERSION "2"`），便于结合 Git 版本控制与脚本/编码智能体（仓库根目录含 `AGENTS.md`、`apps/`、`libs/`、`rpc/`）检查和协作。
- 提供官方多平台稳定版安装包以及预装编译依赖的 `librepcb/librepcb-dev` Docker 镜像。

### 环境要求

- 日常电路设计可直接从官网下载对应 Windows、Linux 或 macOS 的正式发行版，无需本地编译。
- 从源码构建需要支持 C++20 的编译器（g++、MinGW 或 Clang）、Rust `>= 1.95`（GNU 工具链）、Qt `>= 6.2`（含 `qtimageformats` 插件）、CMake `>= 3.22`、OpenSSL，以及可选的 OpenCASCADE（OCCT/OCE）和 OpenGL GLU。

### 使用限制

- 上游明确警告 `master` 分支始终处于不稳定开发状态（如 `2.1.2-unstable`），可能损坏工作区、元件库或正式工程；生产与实际打板设计应安装正式稳定版。
- EDA 工具检查仅反映软件设计规则与结构，不能替代硬件实测电气与制造良率验证。

### 开始使用

生产设计请按官方下载页与快速入门教程安装正式版 LibrePCB 创建并导出 PCB 工程；二次开发或构建测试可拉取 `librepcb/librepcb-dev` Docker 镜像或按 `CMakeLists.txt` 配置本地 CMake + Qt6 + Rust 构建环境。

### 收录与来源

- 近期活动：[2026-12-29 · Commit 02653ba](https://github.com/LibrePCB/LibrePCB/commit/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa)（`Fix console warnings caused by unresolved TODO`）。
- Star 快照：[GitHub API](https://api.github.com/repos/LibrePCB/LibrePCB) 于 `2026-12-30T04:01:31.798481Z` 记录 3114 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/LibrePCB/LibrePCB/blob/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa/README.md) · [CMakeLists.txt](https://github.com/LibrePCB/LibrePCB/blob/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa/CMakeLists.txt)

## English

LibrePCB is a free, cross-platform open-source Electronic Design Automation (EDA) suite for schematic capture, library management, and printed circuit board (PCB) design on Windows, Linux, and macOS.

### Features

- Provides an integrated cross-platform EDA workflow covering component libraries, electronic schematics, and PCB layout.
- Uses a versioned project file format (`LIBREPCB_FILE_FORMAT_VERSION "2"` in `CMakeLists.txt`) well suited for Git version control and inspection alongside its C++20/Rust/Qt codebase (`apps/`, `libs/`, `rpc/`, `AGENTS.md`).
- Offers official stable installers across major desktop platforms as well as pre-built `librepcb/librepcb-dev` Docker images for reproducible builds and CI.

### Requirements

- End users can install official stable binary releases on Windows, Linux, or macOS directly from `librepcb.org`.
- Compiling from source requires a C++20 compiler (g++, MinGW, or Clang), Rust `>= 1.95` (GNU), Qt `>= 6.2` (with the `qtimageformats` runtime plugin), CMake `>= 3.22`, OpenSSL, and optional OpenCASCADE (OCCT/OCE) and GLU libraries.

### Limitations

- Upstream warns that the `master` branch tracks unstable development builds (`2.1.2-unstable`) that can break workspaces, libraries, or projects; productive hardware work should use official tagged releases.
- Software EDA workflows do not substitute for physical electrical testing or fabrication DFM sign-off.

### Getting started

Install an official release from `librepcb.org/download/` and follow the quickstart tutorial to create schematics and PCBs, or use the `librepcb/librepcb-dev` Docker image and CMake 3.22+ to build and test from source.

### Review and sources

- Recent activity: [2026-12-29 · Commit 02653ba](https://github.com/LibrePCB/LibrePCB/commit/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa) (`Fix console warnings caused by unresolved TODO`).
- Star snapshot: [GitHub API](https://api.github.com/repos/LibrePCB/LibrePCB) recorded 3114 stars at `2026-12-30T04:01:31.798481Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/LibrePCB/LibrePCB/blob/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa/README.md) · [CMakeLists.txt](https://github.com/LibrePCB/LibrePCB/blob/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa/CMakeLists.txt)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:03.572625Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "librepcb",
    "name": "LibrePCB",
    "repository": "LibrePCB/LibrePCB",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzczNTc1NQ==",
    "category": "development",
    "summary": {
      "zh-CN": "跨平台开源电子设计自动化（EDA）套件，支持 Windows、Linux 与 macOS 上的原理图绘制、元件库管理与版本化 PCB 电路板设计。",
      "en": "Cross-platform open-source EDA suite for electronic schematic capture, component library management, and version-control-friendly PCB layout across Windows, Linux, and macOS."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:03.572625Z",
        "en": "2026-12-30T04:02:03.572625Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在硬件与嵌入式开发工作流中提供开源跨平台原理图与 PCB 设计能力，并采用结构化版本文件格式便于与编码智能体及 Git 流程协作。",
        "en": "Supports open-source cross-platform schematic and PCB hardware design with structured, versioned project files suitable for Git and coding-agent assisted hardware workflows."
      },
      "source_url": "https://github.com/LibrePCB/LibrePCB/blob/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/LibrePCB/LibrePCB/commit/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa",
        "occurred_at": "2026-12-29T08:38:00Z",
        "reviewed_at": "2026-12-30T04:02:03.572625Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 02653ba：修复未解决 TODO 触发的控制台警告。",
          "en": "Commit 02653ba: Fix console warnings caused by unresolved TODO."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/LibrePCB/LibrePCB/blob/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa/README.md"
      },
      {
        "title": "CMakeLists.txt",
        "url": "https://github.com/LibrePCB/LibrePCB/blob/02653ba7b4c7f8fb1f7474d0fa7c36ef4e945ffa/CMakeLists.txt"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "desktop-app"
      ],
      "capabilities": [
        "electronic-schematic-capture",
        "pcb-layout-and-routing",
        "component-library-management",
        "versioned-eda-project-design"
      ],
      "inputs": [
        "cad-step-pcb"
      ],
      "outputs": [
        "cad-step-pcb"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "docker"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "LibrePCB/LibrePCB",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzczNTc1NQ==",
    "stargazers_count": 3114,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:31.798481Z",
    "source_url": "https://api.github.com/repos/LibrePCB/LibrePCB"
  }
}
```

</details>
