# NVIDIA PhysicsNeMo

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/physicsnemo](https://github.com/NVIDIA/physicsnemo)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3857 |
| 评估时间 / Evaluated at | 2026-12-19T04:00:24.825468Z |

## 中文

NVIDIA PhysicsNeMo 是面向物理机器学习、科学机器学习与科学工程 AI 的开源 PyTorch 框架，提供可复用库组件与端到端训练配方。

它帮助 AI 研发：以可组合的架构、层、算子与数据变换构建物理 AI 模型，帮助完成空气动力学、天气、半导体、结构力学、地球物理、医疗等领域的建模任务。

### 主要功能

- PyTorch 原生且可组合：可单独使用完整架构、层、数值算子或数据变换，无需替换现有 PyTorch 工作流。
- 面向科学表示：支持规则网格、网格、点云、图与嵌套物理场并保留其结构。
- 扩展单个样本：用 `ShardTensor` 域并行将高分辨率样本拆分到多 GPU，配合 DDP 或 FSDP2。
- 模型家族：FNO/DPOT、MeshGraphNet/VFGN、Transolver/FLARE、GeoTransolver、DoMINO、FIGConvNet、GLOBE、AeroJEPA（实验性）、AFNO、GraphCast、Pangu-Weather/FengWu、DLWP、Diffusion U-Nets/DiT、TopoDiff 等。
- 生态组件：PhysicsNeMo Curator（科学数据 ETL）、PhysicsNeMo CFD（推理与设计）、Earth2Studio（天气气候）、ALCHEMI Toolkit（原子模拟）。

### 环境要求

- 必需：Python 与 PyTorch，通过 pip 安装 `nvidia-physicsnemo`（README 示例为 CUDA 13 使用 `nvidia-physicsnemo[cu13]`）。
- 安装选项：CUDA 12、基础安装、可选特性或源码安装须查阅 README 指向的安装选项；基础 pip 安装不自动包含全部可选特性。
- 可选：各 examples 的额外依赖；多 GPU 或高分辨率样本需要 `ShardTensor` 域并行配合 DDP/FSDP2；按数据表示选择相应模型家族。README 未列出具体 Python 版本号，不在此假定。

### 使用限制

- README 在本次输入中被截断，完整安装矩阵与全部 API 须以官方文档为准。
- 部分模型标注为 experimental（如 AeroJEPA，API 可能变化）。
- 配方需按自身数据、几何、物理与部署约束适配；本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 按 README 安装，`pip install "nvidia-physicsnemo[cu13]"`；CUDA 12、基础或可选安装见[安装选项](https://github.com/NVIDIA/physicsnemo/blob/main/README.md)。
2. 从[示例目录](https://github.com/NVIDIA/physicsnemo/blob/main/examples/README.md)选择一个配方，按自身数据与几何适配。
3. 按数据表示选择模型家族（网格、图、点云等），需要多 GPU 时启用域并行；模型 API 见[模型目录](https://docs.nvidia.com/physicsnemo/latest/physicsnemo/api_models.html)。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-19T04:00:24.825468Z 的快照，总 Star 达到 ≥1000 条件。

近期活动：[2026-12-19 · commit](https://github.com/NVIDIA/physicsnemo/commit/c34108443f3bb5f491d4e4d587606cfcb1ad3322)，将 GLOBE 旧导入路径测试移至 test/experimental/models，位于复核窗口内。

本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

- [Official README](https://github.com/NVIDIA/physicsnemo/blob/main/README.md)

## English

NVIDIA PhysicsNeMo is an open-source PyTorch framework for physics machine learning, scientific machine learning, and AI for science and engineering, with reusable library components and end-to-end training recipes.

It helps AI R&D by providing composable architectures, layers, operators, and data transforms to build physics AI models for domains such as aerodynamics, weather, semiconductors, structural mechanics, geophysics, and healthcare.

### Features

- PyTorch-native and composable: use a full architecture, layer, numerical operator, or data transform without replacing an existing PyTorch workflow.
- Built for scientific representations: regular grids, meshes, point clouds, graphs, and nested physical fields while preserving structure.
- Scales the sample itself: `ShardTensor` domain parallelism splits a high-resolution sample across GPUs alongside DDP or FSDP2.
- Model families: FNO/DPOT, MeshGraphNet/VFGN, Transolver/FLARE, GeoTransolver, DoMINO, FIGConvNet, GLOBE, AeroJEPA (experimental), AFNO, GraphCast, Pangu-Weather/FengWu, DLWP, Diffusion U-Nets/DiT, TopoDiff, and more.
- Ecosystem: PhysicsNeMo Curator (scientific data ETL), PhysicsNeMo CFD (inference and design), Earth2Studio (weather and climate), and ALCHEMI Toolkit (atomistic simulation).

### Requirements

- Required: Python and PyTorch, installed via pip (`nvidia-physicsnemo`; the README example uses `nvidia-physicsnemo[cu13]` for CUDA 13).
- Installation options: CUDA 12, a basic install, optional features, or source setup require the installation options referenced in the README; a basic pip install does not automatically include all optional features.
- Optional: extra dependencies per example; multi-GPU or high-resolution samples require `ShardTensor` domain parallelism with DDP/FSDP2; choose a model family by data representation. The README does not state a specific Python version, so none is assumed.

### Limitations

- The README is truncated in this input; the full installation matrix and APIs must be checked against official documentation.
- Some models are marked experimental (e.g. AeroJEPA, API may change).
- Recipes must be adapted to your data, geometry, physics, and deployment constraints; this is a documentation review and the upstream project was not installed or run.

### Getting started

1. Install per README with `pip install "nvidia-physicsnemo[cu13]"`; see the [installation options](https://github.com/NVIDIA/physicsnemo/blob/main/README.md) for CUDA 12, basic, or optional installs.
2. Pick a recipe from the [examples catalog](https://github.com/NVIDIA/physicsnemo/blob/main/examples/README.md) and adapt it to your data and geometry.
3. Choose a model family by data representation (grid, graph, point cloud, etc.), enable domain parallelism for multi-GPU use, and consult the [model catalog](https://docs.nvidia.com/physicsnemo/latest/physicsnemo/api_models.html).

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-19T04:00:24.825468Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-19 · commit](https://github.com/NVIDIA/physicsnemo/commit/c34108443f3bb5f491d4e4d587606cfcb1ad3322), moving GLOBE legacy import path tests to test/experimental/models, within the review window.

This is a documentation review; the upstream project was not installed or run. Licensing is not an admission criterion.

- [Official README](https://github.com/NVIDIA/physicsnemo/blob/main/README.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/NVIDIA/physicsnemo/commit/c34108443f3bb5f491d4e4d587606cfcb1ad3322) (2026-12-19T00:14:13Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-19T04:00:24.825468Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "nvidia-physicsnemo",
    "name": "NVIDIA PhysicsNeMo",
    "repository": "NVIDIA/physicsnemo",
    "repo_node_id": "R_kgDOI2RmUA",
    "category": "ai",
    "summary": {
      "zh-CN": "NVIDIA 开源的 PyTorch 物理 AI 与科学机器学习框架，提供 FNO、MeshGraphNet 等神经算子、多卡域并行与训练配方。",
      "en": "NVIDIA's PyTorch physics-AI and scientific-ML library offering neural operators (FNO, MeshGraphNet, GraphCast), ShardTensor multi-GPU parallelism, and recipes."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-19T04:00:24.825468Z",
        "en": "2026-12-19T04:00:24.825468Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "基于 PyTorch 的物理 AI 与科学机器学习框架，提供可复用组件与端到端训练配方，帮助构建和训练物理 AI 模型。",
        "en": "A PyTorch framework for physics AI and scientific ML with reusable components and end-to-end training recipes."
      },
      "source_url": "https://github.com/NVIDIA/physicsnemo/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/physicsnemo/commit/c34108443f3bb5f491d4e4d587606cfcb1ad3322",
        "occurred_at": "2026-12-19T00:14:13Z",
        "reviewed_at": "2026-12-19T04:00:24.825468Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/NVIDIA/physicsnemo/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "scientific-ml-neural-operators",
        "mesh-pointcloud-graph-pde-modeling",
        "shardtensor-multi-gpu-parallelism",
        "cfd-weather-physics-training-recipes"
      ],
      "inputs": [
        "3d-mesh-scene",
        "point-cloud",
        "sensor-telemetry",
        "model-weights"
      ],
      "outputs": [
        "model-weights",
        "sensor-telemetry"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/physicsnemo",
    "repo_node_id": "R_kgDOI2RmUA",
    "stargazers_count": 3857,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-19T04:00:24.825468Z",
    "source_url": "https://api.github.com/repos/NVIDIA/physicsnemo"
  }
}
```

</details>
