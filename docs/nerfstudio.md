# Nerfstudio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[nerfstudio-project/nerfstudio](https://github.com/nerfstudio-project/nerfstudio)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 12426 |
| 评估时间 / Evaluated at | 2026-12-30T04:20:55.530869Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:20:46.660602Z |

## 中文

Nerfstudio 是起源于加州大学伯克利分校 BAIR / KAIR 实验室的模块化神经辐射场（Neural Radiance Fields, NeRF）端到端开源框架（Apache-2.0 许可），通过将 NeRF 的各个组件拆解为可解释的模块化接口，简化三维场景创建、训练、测试与交互可视化的全流程。

项目结合 Python 库（`nerfstudio`）、命令行工具、基于 `tyro` 的类型化配置、COLMAP 数据解析器（`ColmapDataParser`）、Open3D / PyMeshLab 三维几何处理以及在线 Web 三维查看器（`viewer.nerf.studio`），同时提供 `Dockerfile`、`pixi.toml` 与 Colab 笔记本，便于三维重建与空间视觉工作流集成。

### 主要功能

- 模块化端到端 NeRF 架构：将场景数据解析、采样加速（`nerfacc`）、神经渲染模型训练与评估拆分为可组合模块，便于研究扩展与工程调用。
- 多源三维数据与几何处理：集成 `ColmapDataParser`（支持大图分块降内存）、`open3d`、`pymeshlab`、`av` 与 `imageio`，支持从多视角图像或视频构建三维场景表示。
- 实时 Web 查看器与容器化环境：配套浏览器端实时三维查看器（`https://viewer.nerf.studio/`），并在仓库内提供 `Dockerfile`、`pixi.toml` 与 `colab/` 演示环境。

### 环境要求

- Python **>=3.8.0**，以及支持 CUDA 与 `ninja>=1.10` 的 NVIDIA GPU 环境（用于 `nerfacc` 等神经体渲染加速算子），或直接使用仓库内置 `Dockerfile` / `pixi.toml`。
- 跨架构注意事项：`pyproject.toml` 显示 `pymeshlab` 在 `arm64`/`aarch64` 架构上未启用默认 wheel，在 Windows（`win32`）上亦有版本上限约束。

### 使用限制

- 训练与实时渲染神经辐射场强依赖 CUDA GPU 显存与编译环境；非 `x86_64` Linux 平台在部分网格导出或 COLMAP Python wheel 依赖上存在兼容限制，推荐使用官方 Docker 或 Pixi 环境。
- 仓库最近一次正式标签发布（`v1.1.5`）与主干提交间隔较长，本次复核窗口内的仓库活动由 PR 更新记录证明。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 按[官方文档](https://docs.nerf.studio)在具备 NVIDIA CUDA GPU 的主机上通过 PyPI（`pip install nerfstudio`）、`pixi.toml` 或 `Dockerfile` 安装环境（也可体验官方 Colab 笔记本）。
2. 准备带 COLMAP 位姿的多视角图像或视频数据集。
3. 调用 `nerfstudio` 训练流水线并在 `viewer.nerf.studio` Web 查看器中实时预览训练进度、相机轨迹与渲染结果。

### 收录与来源

AI 时代任务可用性已依据官方 README、`pyproject.toml`、`Dockerfile` 与官方文档站点核对。Star 为 2026-12-30T04:20:46.660602Z 的 GitHub API 快照（12426），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-27 · PR #3813](https://github.com/nerfstudio-project/nerfstudio/pull/3813)（窗口内 PR 更新活动）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月内的仓库活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件（上游采用 Apache-2.0 许可）。

- [官方 README / Official README](https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/pyproject.toml)
- [Docker 构建文件 / Dockerfile](https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/Dockerfile)
- [官方文档站点 / Documentation site](https://docs.nerf.studio)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/nerfstudio-project/nerfstudio)

## English

Nerfstudio is an Apache-2.0 licensed, modular Python framework and studio originally created at UC Berkeley's KAIR / BAIR lab that streamlines the end-to-end process of creating, training, testing, and visualizing Neural Radiance Fields (NeRFs).

By modularizing data parsers (`ColmapDataParser`), accelerated ray/volume sampling (`nerfacc`), geometry utilities (`open3d`, `pymeshlab`), typed `tyro` configurations, and a live browser 3D viewer (`viewer.nerf.studio`), it provides an extensible pipeline for multi-view 3D scene reconstruction and novel-view synthesis.

### Features

- Modular end-to-end NeRF API: decomposes NeRF pipelines into interpretable, pluggable Python components for training, evaluation, and custom model integration.
- Multi-view ingestion & 3D geometry tooling: integrates COLMAP parsing (including memory-saving image tiling), `open3d`, `pymeshlab`, `av`, and `imageio` for processing multi-view image and video captures.
- Live web viewer & reproducible setups: pairs training runs with the interactive web viewer (`https://viewer.nerf.studio/`) and ships a `Dockerfile`, `pixi.toml`, and `colab/` notebooks.

### Requirements

- Python **>=3.8.0** with an NVIDIA CUDA GPU and `ninja>=1.10` for `nerfacc` and neural rendering kernels (or Docker / Pixi setups via `Dockerfile` and `pixi.toml`).
- Architecture notes in `pyproject.toml`: `pymeshlab` wheels are excluded on `arm64`/`aarch64` and version-capped on `win32`.

### Limitations

- Requires CUDA GPU hardware for practical NeRF training and rendering; some mesh/COLMAP Python wheel dependencies have platform constraints on Windows and ARM64 hosts where Docker or Pixi is preferable.
- Latest tagged release (`v1.1.5`) predates recent community PR activity; activity within the current review window is established via pull-request updates.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Follow [`docs.nerf.studio`](https://docs.nerf.studio) to install `nerfstudio` via `pip`, `pixi.toml`, or the repository `Dockerfile` on a CUDA-enabled machine.
2. Prepare a multi-view image or video capture processed into COLMAP camera poses.
3. Train a NeRF scene with `nerfstudio` and inspect live 3D views and camera paths in `https://viewer.nerf.studio/`.

### Review and sources

The documented AI-era task usability was reviewed against the official README, `pyproject.toml`, `Dockerfile`, and documentation links. The Star snapshot at 2026-12-30T04:20:46.660602Z is 12426, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-27 · PR #3813](https://github.com/nerfstudio-project/nerfstudio/pull/3813).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion (upstream uses Apache-2.0).

- [官方 README / Official README](https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/pyproject.toml)
- [Docker 构建文件 / Dockerfile](https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/Dockerfile)
- [官方文档站点 / Documentation site](https://docs.nerf.studio)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/nerfstudio-project/nerfstudio)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:20:55.530869Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "nerfstudio",
    "name": "Nerfstudio",
    "repository": "nerfstudio-project/nerfstudio",
    "repo_node_id": "R_kgDOHbW6dg",
    "category": "media",
    "summary": {
      "zh-CN": "模块化神经辐射场（NeRF）端到端三维场景重建与新视角合成 Python 框架，集成 COLMAP 多视角数据解析、Open3D/PyMeshLab 几何处理、实时 Web 3D 查看器及 Docker/Pixi 环境。",
      "en": "Modular Python framework and studio for end-to-end Neural Radiance Field (NeRF) 3D scene reconstruction, training, and novel-view synthesis with COLMAP parsing, Open3D/PyMeshLab geometry processing, a live web 3D viewer, and Docker/Pixi support."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:20:55.530869Z",
        "en": "2026-12-30T04:20:55.530869Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为三维场景重建与空间智能流程提供模块化 NeRF 训练 Python 接口、COLMAP 数据处理、在线三维预览与容器化运行环境。",
        "en": "Provides 3D scene reconstruction and spatial AI pipelines with modular NeRF training APIs, COLMAP dataset ingestion, interactive web visualization, and containerized execution."
      },
      "source_url": "https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/nerfstudio-project/nerfstudio/pull/3813",
        "occurred_at": "2026-12-27T04:38:26Z",
        "reviewed_at": "2026-12-30T04:20:55.530869Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #3813 在复核窗口内有更新记录，仅用于证明近三个日历月内仓库活动，不代表变更已合入或实机运行验证。",
          "en": "Activity on pull request #3813 establishes repository activity within the three-calendar-month review window; it is not runtime validation or proof that a proposed change was merged."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/README.md"
      },
      {
        "title": "Python 包清单 / pyproject.toml",
        "url": "https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/pyproject.toml"
      },
      {
        "title": "Docker 构建文件 / Dockerfile",
        "url": "https://github.com/nerfstudio-project/nerfstudio/blob/50e0e3c70c775e89333256213363badbf074f29d/Dockerfile"
      },
      {
        "title": "官方文档站点 / Documentation site",
        "url": "https://docs.nerf.studio"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/nerfstudio-project/nerfstudio"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk",
        "cli",
        "web-ui",
        "docker-service"
      ],
      "capabilities": [
        "modular-neural-radiance-field-training",
        "multi-view-colmap-3d-scene-reconstruction",
        "interactive-web-3d-nerf-viewer",
        "point-cloud-and-mesh-scene-processing"
      ],
      "inputs": [
        "image",
        "video",
        "point-cloud",
        "model-weights"
      ],
      "outputs": [
        "3d-mesh-scene",
        "point-cloud",
        "video",
        "image",
        "model-weights"
      ],
      "platforms": [
        "linux",
        "windows",
        "macos",
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": "import nerfstudio",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "nerfstudio-project/nerfstudio",
    "repo_node_id": "R_kgDOHbW6dg",
    "stargazers_count": 12426,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:46.660602Z",
    "source_url": "https://api.github.com/repos/nerfstudio-project/nerfstudio"
  }
}
```

</details>
