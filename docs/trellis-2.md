# TRELLIS.2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 14204 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:03.572713Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:31.798481Z |

## 中文

TRELLIS.2 是微软开源的 40 亿参数（4B）大型 3D 生成模型（MIT 许可），专注于高保真单图转 3D（image-to-3D）与形状条件纹理生成，利用“无场”（field-free）稀疏体素结构 **O-Voxel** 与 16 倍空间下采样的稀疏 3D VAE 生成具有复杂拓扑与完整 PBR 材质的 3D 资产。

仓库提供 Python 推理与纹理脚本（`example.py`、`example_texturing.py`）、交互式演示应用（`app.py`、`app_texturing.py`）、训练入口（`train.py`）与数据处理工具包（`data_toolkit`），供开发者与智能体在 3D 重建和数字资产管线中直接调用。

### 主要功能

- 高分辨率 3D 资产生成：支持 `512³`、`1024³` 与 `1536³` 体素分辨率生成带纹理 3D 资产（官方 H100 测试耗时分别约 3 秒、17 秒与 60 秒）。
- 任意复杂拓扑建模：O-Voxel 表示突破等值面场限制，原生支持开放曲面（如衣物、树叶）、非流形几何以及内部封闭结构。
- 完整 PBR 材质属性：建模基础色（Base Color）、粗糙度（Roughness）、金属度（Metallic）与不透明度（Opacity），支持逼真渲染与透明材质，并单独提供基于已知形状的纹理生成推理代码（`example_texturing.py`、`app_texturing.py`）。
- 免渲染快速网格互转：无需渲染与迭代优化，即可在带纹理网格（Textured Mesh）与 O-Voxel 之间快速转换。

### 环境要求

- 操作系统：上游当前仅在 **Linux** 上完成测试。
- 硬件：必须配备 **至少 24 GB 显存** 的 NVIDIA GPU（官方已在 NVIDIA A100 与 H100 上验证）。
- 软件依赖：Python **>= 3.8**，推荐使用 Conda 管理环境（默认配置 PyTorch 2.6.0 与 CUDA Toolkit **12.4**），默认使用 `flash-attn` 注意力后端（不支持 `flash-attn` 的旧架构显卡需改配兼容后端）。

### 使用限制

- 硬件与平台门槛较高：仅验证支持 Linux 与 ≥24 GB 显存的 NVIDIA GPU，克隆仓库时必须附带 `--recursive` 初始化 `o-voxel` 等子模块并编译 CUDA 扩展。
- 预训练 4B 权重托管于 Hugging Face（`microsoft/TRELLIS.2-4B`），本地运行前需单独下载。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在具备 ≥24 GB 显存 NVIDIA GPU 的 Linux 主机上执行 `git clone -b main https://github.com/microsoft/TRELLIS.2.git --recursive` 并进入目录。
2. 确认 `CUDA_HOME` 指向所需 CUDA Toolkit（推荐 12.4），运行仓库内的 `setup.sh`（如加 `--new-env` 创建 `trellis2` Conda 环境）安装依赖。
3. 运行 `python example.py` 或 `python example_texturing.py` 执行图像转 3D 与纹理生成推理，或启动 `python app.py` 打开交互界面。

### 收录与来源

AI 时代任务可用性已依据官方 README、仓库脚本及 Hugging Face / 论文链接核对。Star 为 2026-12-30T04:01:31.798481Z 的 GitHub API 快照（14204），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-21 · PR #217](https://github.com/microsoft/TRELLIS.2/pull/217)（窗口内 PR 更新活动）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月内的仓库活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/README.md)
- [图像转 3D 示例 / example.py](https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/example.py)
- [纹理生成示例 / example_texturing.py](https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/example_texturing.py)
- [交互应用入口 / app.py](https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/app.py)
- [项目主页 / Project page](https://microsoft.github.io/TRELLIS.2)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/microsoft/TRELLIS.2)

## English

TRELLIS.2 is Microsoft's MIT-licensed 4B-parameter 3D generative model for high-fidelity image-to-3D generation and shape-conditioned texturing, built on a field-free sparse voxel representation called **O-Voxel** and a 16× spatially downsampled Sparse 3D VAE.

The repository includes Python inference and texturing scripts (`example.py`, `example_texturing.py`), interactive web demos (`app.py`, `app_texturing.py`), training code (`train.py`), and `data_toolkit` utilities for producing textured 3D meshes with full PBR materials.

### Features

- High-resolution 3D generation: synthesizes textured 3D assets at `512³`, `1024³`, and `1536³` resolutions using vanilla DiTs (~3s, ~17s, and ~60s respectively on an NVIDIA H100).
- Arbitrary topology handling: O-Voxel models open surfaces (such as clothing and leaves), non-manifold geometry, and internal enclosed structures without lossy iso-surface conversion.
- Full PBR material synthesis: generates Base Color, Roughness, Metallic, and Opacity channels—including transparency—and provides dedicated shape-conditioned texture generation (`example_texturing.py`, `app_texturing.py`).
- Rendering-free mesh conversion: converts between textured meshes and O-Voxel representations without multi-view rendering or per-asset optimization loops.

### Requirements

- Operating system: currently tested only on **Linux**.
- Hardware: an NVIDIA GPU with **at least 24 GB VRAM** (verified upstream on NVIDIA A100 and H100 GPUs).
- Software: Python **>= 3.8**, Conda (recommended), CUDA Toolkit (**12.4** recommended, needed to compile native extensions), and PyTorch 2.6.0 with `flash-attn` by default.

### Limitations

- Linux-only verified setup requiring ≥24 GB NVIDIA VRAM, recursive submodule cloning (`--recursive` for `o-voxel`), and local CUDA extension compilation.
- Pretrained 4B weights (`microsoft/TRELLIS.2-4B`) must be downloaded from Hugging Face before local execution.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Clone recursively on a Linux CUDA workstation: `git clone -b main https://github.com/microsoft/TRELLIS.2.git --recursive && cd TRELLIS.2`.
2. Ensure `CUDA_HOME` matches your CUDA Toolkit (12.4 recommended) and run `setup.sh` to create/populate the environment.
3. Run `python example.py` or `python example_texturing.py` for scripted inference, or `python app.py` for the interactive demo UI.

### Review and sources

The documented AI-era task usability was reviewed against the official README, repository scripts, and model links. The Star snapshot at 2026-12-30T04:01:31.798481Z is 14204, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-21 · PR #217](https://github.com/microsoft/TRELLIS.2/pull/217).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/README.md)
- [图像转 3D 示例 / example.py](https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/example.py)
- [纹理生成示例 / example_texturing.py](https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/example_texturing.py)
- [交互应用入口 / app.py](https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/app.py)
- [项目主页 / Project page](https://microsoft.github.io/TRELLIS.2)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/microsoft/TRELLIS.2)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:03.572713Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "trellis-2",
    "name": "TRELLIS.2",
    "repository": "microsoft/TRELLIS.2",
    "repo_node_id": "R_kgDOQdV8Sw",
    "category": "media",
    "summary": {
      "zh-CN": "微软开源的 4B 参数图像转 3D 与网格纹理生成模型，基于 O-Voxel 稀疏体素表示生成支持任意复杂拓扑与完整 PBR 材质（颜色/粗糙度/金属度/透明度）的高分辨率 3D 资产。",
      "en": "Microsoft's 4B-parameter image-to-3D and shape-conditioned texturing model using O-Voxel sparse structured latents to generate arbitrary-topology 3D meshes with full PBR materials (base color, roughness, metallic, opacity) via Python scripts and web UI."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:03.572713Z",
        "en": "2026-12-30T04:02:03.572713Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供单张图像转高保真带 PBR 材质 3D 网格及已知网格纹理合成的 Python 推理代码、Web 交互应用与训练流水线。",
        "en": "Provides Python inference scripts, interactive web apps, and training code for single-image-to-3D asset generation and PBR texture synthesis."
      },
      "source_url": "https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/microsoft/TRELLIS.2/pull/217",
        "occurred_at": "2026-12-21T13:24:04Z",
        "reviewed_at": "2026-12-30T04:02:03.572713Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #217 在复核窗口内有更新记录，仅用于证明近三个日历月内仓库活动，不代表变更已合入或实机运行验证。",
          "en": "Activity on pull request #217 establishes repository activity within the three-calendar-month review window; it is not runtime validation or proof that a proposed change was merged."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/README.md"
      },
      {
        "title": "图像转 3D 示例 / example.py",
        "url": "https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/example.py"
      },
      {
        "title": "纹理生成示例 / example_texturing.py",
        "url": "https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/example_texturing.py"
      },
      {
        "title": "交互应用入口 / app.py",
        "url": "https://github.com/microsoft/TRELLIS.2/blob/75fbf0183001ed9876c8dbb35de6b68552ee08bd/app.py"
      },
      {
        "title": "项目主页 / Project page",
        "url": "https://microsoft.github.io/TRELLIS.2"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/TRELLIS.2"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk",
        "web-ui",
        "cli"
      ],
      "capabilities": [
        "image-to-3d-asset-generation",
        "o-voxel-sparse-structured-latent-modeling",
        "pbr-material-and-shape-conditioned-texturing",
        "arbitrary-topology-mesh-conversion"
      ],
      "inputs": [
        "image",
        "3d-mesh-scene",
        "model-weights"
      ],
      "outputs": [
        "3d-mesh-scene",
        "model-weights"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "python example.py",
      "constraints": [
        "requires-gpu",
        "linux-only",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "microsoft/TRELLIS.2",
    "repo_node_id": "R_kgDOQdV8Sw",
    "stargazers_count": 14204,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:31.798481Z",
    "source_url": "https://api.github.com/repos/microsoft/TRELLIS.2"
  }
}
```

</details>
