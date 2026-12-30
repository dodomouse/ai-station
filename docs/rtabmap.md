# RTAB-Map

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[introlab/rtabmap](https://github.com/introlab/rtabmap)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 4190 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:34.198939Z |

## 中文

RTAB-Map（Real-Time Appearance-Based Mapping）是由加拿大谢布鲁克大学 IntRoLab 维护的开源实时外观回环检测与三维建图（SLAM）C++ 核心库、独立桌面应用及命令行工具集，广泛用于移动机器人与 ROS / ROS 2 导航建图生态。

### 主要功能

- 提供模块化 C++ 核心库（`corelib/`、`utilite/`）、独立图形界面应用（`guilib/`、`app/`）以及配套命令行处理工具（`tools/`）与示例（`examples/`）。
- 支持跨平台构建与运行，涵盖 Linux、Windows、macOS 桌面环境、Android 与 iOS 移动端以及 Docker 容器配置（`docker/`）。
- 与 ROS 生态深度衔接，可通过二进制包 `ros-$ROS_DISTRO-rtabmap`（如 ROS 2 Humble）及配套仓库 `rtabmap_ros` 集成至机器人 SLAM 与导航流水线。

### 环境要求

- 从源码编译需要 CMake `>= 3.14`、支持 C++ 的编译工具链以及 OpenCV 等计算机视觉与三维依赖（仓库提供 `CMakeLists.txt`、`vcpkg.json` 与 Windows 依赖打包脚本）。
- 在 ROS 2 环境中部署时，除本核心库外还需安装对应发行版的 `ros-$ROS_DISTRO-rtabmap` 或编译 `rtabmap_ros` 封装包。

### 使用限制

- 本仓库为底层 C++ 库、独立客户端与命令行工具本体，ROS 1 / ROS 2 节点消息封装位于独立的 `introlab/rtabmap_ros` 仓库（且上游矩阵标注 ROS 1 Noetic 已停止生命周期维护 EOL）。
- 实际建图精度与实时帧率高度依赖传感器（相机/深度/里程计）标定质量及宿主机算力。

### 开始使用

可直接从 GitHub Releases 下载独立安装包或在 Ubuntu ROS 2 环境中安装 `ros-$ROS_DISTRO-rtabmap`；从源码构建时，使用 CMake 3.14+ 配置并编译仓库根目录 `CMakeLists.txt`，再结合官方 API 文档中的参数与命令行工具指南处理建图数据。

### 收录与来源

- 近期活动：[2026-12-22 · Commit d9af94e](https://github.com/introlab/rtabmap/commit/d9af94e189bb6b66ace541aed1c9898f058a6cf1)（`CI macOS: drop Homebrew opencv@4 jobs, build with opencv (5) (#1871)`）。
- Star 快照：[GitHub API](https://api.github.com/repos/introlab/rtabmap) 于 `2026-12-30T04:21:30.118856Z` 记录 4190 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/README.md) · [CMakeLists.txt](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/CMakeLists.txt) · [coverage-report.sh](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/coverage-report.sh) · [docs-report.sh](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/docs-report.sh)

## English

RTAB-Map (Real-Time Appearance-Based Mapping) is IntRoLab's open-source C++ library, standalone desktop application, and CLI toolset for appearance-based loop-closure detection and 3D SLAM mapping across desktop, mobile, Docker, and ROS / ROS 2 robotics stacks.

### Features

- Provides the core C++ mapping library (`corelib/`, `utilite/`), standalone desktop GUI (`guilib/`, `app/`), command-line tools (`tools/`), and C++ `examples/`.
- Builds across Linux, Windows, macOS, Android, iOS, and Docker (`docker/`).
- Integrates with ROS 1 and ROS 2 via binary packages (`ros-$ROS_DISTRO-rtabmap`, such as ROS 2 Humble) and the companion `rtabmap_ros` wrapper repository.

### Requirements

- Building from source requires CMake `>= 3.14`, a C++ compiler toolchain, and computer-vision/3D dependencies such as OpenCV (`CMakeLists.txt`, `vcpkg.json`).
- ROS 2 integration requires installing `ros-$ROS_DISTRO-rtabmap` or building the companion `rtabmap_ros` package (`ros2` branch).

### Limitations

- ROS topic/node wrappers are maintained separately in `introlab/rtabmap_ros`, and ROS 1 Noetic is marked EOL in upstream's support table.
- Mapping accuracy and real-time throughput depend on sensor calibration, lighting/texture conditions, and host hardware capability.

### Getting started

Download a pre-built release binary, install `ros-$ROS_DISTRO-rtabmap` on Ubuntu for ROS 2 workflows, or configure and build from source with CMake 3.14+ against the root `CMakeLists.txt` and consult the API parameter and CLI tool reference.

### Review and sources

- Recent activity: [2026-12-22 · Commit d9af94e](https://github.com/introlab/rtabmap/commit/d9af94e189bb6b66ace541aed1c9898f058a6cf1) (`CI macOS: drop Homebrew opencv@4 jobs, build with opencv (5) (#1871)`).
- Star snapshot: [GitHub API](https://api.github.com/repos/introlab/rtabmap) recorded 4190 stars at `2026-12-30T04:21:30.118856Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/README.md) · [CMakeLists.txt](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/CMakeLists.txt) · [coverage-report.sh](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/coverage-report.sh) · [docs-report.sh](https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/docs-report.sh)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:34.198939Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rtabmap",
    "name": "RTAB-Map",
    "repository": "introlab/rtabmap",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjg1MDExMA==",
    "category": "automation",
    "summary": {
      "zh-CN": "面向移动机器人与三维重建的实时外观回环检测与 SLAM 建图 C++ 库、独立桌面应用与 CLI 工具集，支持跨平台桌面/移动端、Docker 及 ROS 2 生态集成。",
      "en": "Real-Time Appearance-Based Mapping (RTAB-Map) C++ SLAM library, standalone desktop GUI, and CLI tools for loop-closure detection and 3D mapping across desktop, mobile, Docker, and ROS 2."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:34.198939Z",
        "en": "2026-12-30T04:21:34.198939Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为具身智能与自主移动机器人提供开源 C++ SLAM 核心库、命令行建图工具及 ROS 2 建图定位能力（仓库亦含 AGENTS.md 与 CLAUDE.md）。",
        "en": "Provides an open-source C++ SLAM core library, standalone mapping application, CLI utilities, and ROS 2 ecosystem integration for autonomous robot localization and 3D mapping."
      },
      "source_url": "https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/introlab/rtabmap/commit/d9af94e189bb6b66ace541aed1c9898f058a6cf1",
        "occurred_at": "2026-12-22T01:16:17Z",
        "reviewed_at": "2026-12-30T04:21:34.198939Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 d9af94e：更新 macOS CI 以使用 OpenCV 5 构建（#1871）。",
          "en": "Commit d9af94e: CI macOS: drop Homebrew opencv@4 jobs, build with opencv (5) (#1871)."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/README.md"
      },
      {
        "title": "CMakeLists.txt",
        "url": "https://github.com/introlab/rtabmap/blob/d9af94e189bb6b66ace541aed1c9898f058a6cf1/CMakeLists.txt"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "c-cpp-sdk",
        "desktop-app",
        "cli",
        "ros2-node"
      ],
      "capabilities": [
        "appearance-based-slam-and-mapping",
        "loop-closure-detection-cpp-library",
        "standalone-mapping-desktop-and-cli-tools",
        "ros2-robot-mapping-integration"
      ],
      "inputs": [
        "image",
        "video",
        "point-cloud",
        "sensor-telemetry"
      ],
      "outputs": [
        "point-cloud",
        "3d-mesh-scene",
        "sensor-telemetry"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "docker",
        "android",
        "ios"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "introlab/rtabmap",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjg1MDExMA==",
    "stargazers_count": 4190,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:30.118856Z",
    "source_url": "https://api.github.com/repos/introlab/rtabmap"
  }
}
```

</details>
