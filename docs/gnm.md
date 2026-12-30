# GNM

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/GNM](https://github.com/google/GNM)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 8367 |
| 评估时间 / Evaluated at | 2026-12-23T04:00:08.922024Z |

## 中文

GNM（Generative aNthropometric Model and Ecosystem）是参数化 3D 人体模型与感知生态，用于计算机视觉、计算机图形学和生成式 AI 中的人体几何与外观表示。当前开源部分包括 GNM Shape（GNM Head 与预览版 GNM Body）以及 GNM Head Prediction 单目推理与拟合套件。

它帮助 AI 项目生成可控的人体与头部 3D 网格，并从无约束 RGB 图像或单目视频拟合出带表情的 3D 头部网格。

### 主要功能

- GNM Head：头部与面部几何统计模型，可控制皮肤、眼球、牙齿与舌头，并支持语义参数采样。
- GNM Body（预览）：统一的人体、头部与手部几何，解耦骨骼与软组织身份、面部表情和关节姿态。
- GNM Shape 提供 NumPy、JAX、PyTorch 与 TensorFlow 多框架后端。
- GNM Head Prediction：将无约束 RGB 图像与单目视频转换为富有表情的 3D GNM Head 网格，并提供网格、工作室与 OpenXR 角色可视化示例。

### 环境要求

- 基础必需：Python 3.12+（官方测试 3.12 与 3.13），建议先创建独立虚拟环境；完整生态安装为克隆仓库后执行 `pip install -e ".[all]"`，也可按各子包 README 单独安装。
- 仅 GNM Prediction 渲染所需运行时前提：默认 Mitsuba 的 Dr.Jit `llvm_ad_rgb` CPU 后端需要 LLVM。Linux 通常自动使用系统 LLVM，精简或无头容器需安装 LLVM ≥ 15（如 `libllvm18`）；macOS 需 Homebrew LLVM 并设置 `DRJIT_LIBLLVM_PATH`；Windows 需 conda-forge 的 `libllvm-c19` 或官方 LLVM 安装并设置 `DRJIT_LIBLLVM_PATH`。若传入 `device=RenderDevice.GPU` 并使用 NVIDIA CUDA GPU，可不走 CPU LLVM 后端。
- 仅视频示例需要：`ffmpeg` 在 PATH 中（`mediapy` 视频 I/O）。
- 可选：使用 `GNMRemoteSource.KAGGLE` 加载检查点时需 `pip install kagglehub`。

### 使用限制

- GNM Body 为预览版；路线图中的其他统计模型与感知组件尚未全部发布。
- 基础 pip 安装不包含系统级 LLVM 或 FFmpeg，渲染与视频工作流需按操作系统另行配置；无 NVIDIA CUDA GPU 时 Dr.Jit 默认使用 CPU LLVM 后端。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 创建并激活 Python 3.12 虚拟环境，克隆仓库并执行 `pip install -e ".[all]"` 安装完整生态。
2. 按所选操作系统配置 LLVM（或在 NVIDIA CUDA GPU 上指定 `RenderDevice.GPU`），再按 [GNM Shape README](https://github.com/google/GNM/blob/main/gnm/shape/README.md) 及 [GNM Head](https://github.com/google/GNM/blob/main/gnm/shape/README_HEAD.md)、[GNM Body](https://github.com/google/GNM/blob/main/gnm/shape/README_BODY.md) 指南试用参数化模型。
3. 需要单目图像或视频拟合时，按 [GNM Head Prediction README](https://github.com/google/GNM/blob/main/gnm/prediction/README.md) 运行推理与优化；视频示例需先把 `ffmpeg` 加入 PATH。

### 收录与来源

Star 快照 8367（2026-12-23T04:00:08.922024Z），满足总量 ≥1,000 条件；近期活动：[2026-12-21 · commit](https://github.com/google/GNM/commit/69a73d4e70c0daacdb2af9e71cc8e52260868781)（拆分 GNM Shape README 为 Head 与 Body 指南并同步 GIF）。许可不作为准入条件。

- [Official README](https://github.com/google/GNM/blob/main/README.md)
- [Project Webpage](https://google.github.io/GNM/)
- [GNM Shape](https://github.com/google/GNM/blob/main/gnm/shape/README.md)
- [GNM Head Prediction](https://github.com/google/GNM/blob/main/gnm/prediction/README.md)

## English

GNM (Generative aNthropometric Model and Ecosystem) is a parametric 3D human model and perception ecosystem for representing human geometry and appearance in computer vision, computer graphics, and generative AI. The open-source release currently includes GNM Shape (GNM Head and a preview of GNM Body) and GNM Head Prediction, a monocular inference and fitting suite.

It helps AI projects generate controllable 3D human and head meshes and fit expressive 3D GNM Head meshes from unconstrained RGB images or monocular video.

### Features

- GNM Head: statistical head and face geometry with controllable skin, eyeballs, teeth, and tongue, plus semantic parameter sampling.
- GNM Body (Preview): unified full body, head, and hands geometry with decoupled skeletal and soft-tissue identity, facial expressions, and articulated pose.
- GNM Shape supports NumPy, JAX, PyTorch, and TensorFlow backends.
- GNM Head Prediction converts unconstrained RGB images and monocular video into expressive 3D GNM Head meshes, with mesh, studio, and OpenXR avatar visualization examples.

### Requirements

- Base requirement: Python 3.12+ (tested with 3.12 and 3.13) in a clean virtual environment. Install the full ecosystem with `pip install -e ".[all]"` after cloning, or install individual components via their package READMEs.
- Runtime prerequisite for GNM Prediction rendering only: Mitsuba's default Dr.Jit `llvm_ad_rgb` CPU backend requires LLVM. Linux usually picks up system LLVM automatically; minimal or headless containers need packaged LLVM >= 15 (for example `libllvm18`). macOS needs Homebrew LLVM with `DRJIT_LIBLLVM_PATH` set; Windows needs conda-forge `libllvm-c19` or the official LLVM installer with `DRJIT_LIBLLVM_PATH` set. Passing `device=RenderDevice.GPU` on an NVIDIA CUDA GPU avoids the CPU LLVM backend.
- Video examples only: `ffmpeg` on PATH for `mediapy` video I/O.
- Optional: `pip install kagglehub` to load checkpoints with `GNMRemoteSource.KAGGLE`.

### Limitations

- GNM Body is a preview; other statistical models and perception components on the roadmap are not yet released.
- The base pip install does not include system LLVM or FFmpeg, which rendering and video workflows require per operating system; without an NVIDIA CUDA GPU, Dr.Jit defaults to the CPU LLVM backend.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Create and activate a Python 3.12 virtual environment, clone the repository, and run `pip install -e ".[all]"` for the full ecosystem.
2. Configure LLVM for your OS (or specify `RenderDevice.GPU` on an NVIDIA CUDA GPU), then try the parametric models using [GNM Shape](https://github.com/google/GNM/blob/main/gnm/shape/README.md), [GNM Head](https://github.com/google/GNM/blob/main/gnm/shape/README_HEAD.md), and [GNM Body](https://github.com/google/GNM/blob/main/gnm/shape/README_BODY.md) guides.
3. For monocular image or video fitting, follow [GNM Head Prediction](https://github.com/google/GNM/blob/main/gnm/prediction/README.md); add `ffmpeg` to PATH before running video examples.

### Review and sources

Star snapshot 8367 at 2026-12-23T04:00:08.922024Z, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-21 · commit](https://github.com/google/GNM/commit/69a73d4e70c0daacdb2af9e71cc8e52260868781), splitting the GNM Shape README into Head and Body guides with synced GIFs. Licensing is not an admission criterion.

- [Official README](https://github.com/google/GNM/blob/main/README.md)
- [Project Webpage](https://google.github.io/GNM/)
- [GNM Shape](https://github.com/google/GNM/blob/main/gnm/shape/README.md)
- [GNM Head Prediction](https://github.com/google/GNM/blob/main/gnm/prediction/README.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/google/GNM/commit/69a73d4e70c0daacdb2af9e71cc8e52260868781) (2026-12-21T22:17:48Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T04:00:08.922024Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gnm",
    "name": "GNM",
    "repository": "google/GNM",
    "repo_node_id": "R_kgDORujw8g",
    "category": "media",
    "summary": {
      "zh-CN": "Google 开源的参数化 3D 人体与头部统计模型（支持 NumPy/JAX/PyTorch/TF）及单目图像/视频到带表情 3D 头部网格的推理拟合套件。",
      "en": "Python parametric 3D human statistical models (GNM Head and Body across NumPy, JAX, PyTorch, and TensorFlow) plus monocular image/video-to-3D head mesh fitting."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T04:00:08.922024Z",
        "en": "2026-12-23T04:00:08.922024Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "参数化 3D 人体统计模型与单目图像/视频到 3D 头部网格的推理拟合套件，用于计算机视觉与生成式 AI 的人体几何重建。",
        "en": "Parametric 3D human statistical models and a monocular image/video to 3D head mesh inference and fitting suite for computer vision and generative AI."
      },
      "source_url": "https://github.com/google/GNM/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/GNM/commit/69a73d4e70c0daacdb2af9e71cc8e52260868781",
        "occurred_at": "2026-12-21T22:17:48Z",
        "reviewed_at": "2026-12-23T04:00:08.922024Z",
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
        "url": "https://github.com/google/GNM/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "parametric-3d-human-modeling",
        "monocular-3d-head-mesh-fitting",
        "facial-expression-pose-disentanglement",
        "multi-backend-numpy-jax-pytorch-tf"
      ],
      "inputs": [
        "image",
        "video",
        "model-weights"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "cuda-gpu"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "google/GNM",
    "repo_node_id": "R_kgDORujw8g",
    "stargazers_count": 8367,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T04:00:08.922024Z",
    "source_url": "https://api.github.com/repos/google/GNM"
  }
}
```

</details>
