# Diffusion Policy

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[real-stanford/diffusion_policy](https://github.com/real-stanford/diffusion_policy)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4796 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:25.392220Z |

## 中文

Diffusion Policy 是基于动作扩散（Action Diffusion）的视觉运动机器人策略学习框架，支持从低维状态或相机图像示范数据训练多模态连续控制策略，并提供仿真基准评测与真实机械臂部署脚本。

### 主要功能

- 将机器人视觉运动策略建模为条件去噪扩散过程，原生支持低维状态（`low_dim`）与视觉图像（`image`）两类观测输入（如 `image_pusht_diffusion_policy_cnn.yaml`）。
- 提供完整的训练、评估、多轮指标汇总与分布式调度入口：`train.py`、`eval.py`、`demo_pusht.py`、`ray_train_multirun.py` 与 `multirun_metrics.py`。
- 包含面向真实机械臂的遥操作采集与评估脚本 `demo_real_robot.py` 与 `eval_real_robot.py`，以及公开托管的实验配置、日志和检查点。

### 环境要求

- 复现仿真基准需要配备 NVIDIA GPU 的 Linux 主机、MuJoCo 渲染系统库（如 Ubuntu 下的 `libosmesa6-dev`、`libgl1-mesa-glx`、`libglfw3`、`patchelf`），并通过 Mambaforge 或 Conda 创建环境（`mamba env create -f conda_environment.yaml`）。
- 实机 Push-T 部署使用 `conda_environment_real.yaml`，需配合支持 RTDE 接口的 UR5-CB3/UR5e 机械臂、RealSense D415 相机及 3Dconnexion SpaceMouse。

### 使用限制

- `conda_environment_macos.yaml` 仅供 macOS 本地开发调试使用，不支持完整仿真基准评测。
- 实机控制脚本与特定硬件通信协议（UR RTDE、RealSense）紧耦合，迁移至其他机械臂时需适配底层接口与安全限位。

### 开始使用

在 Linux + GPU 环境中执行 `mamba env create -f conda_environment.yaml` 并激活环境后，可通过 `demo_pusht.py` 体验 Push-T 任务，或结合 YAML 配置文件运行 `train.py` 与 `eval.py` 训练和评估扩散策略。

### 收录与来源

- 近期活动：[2026-12-29 · PR #192](https://github.com/real-stanford/diffusion_policy/pull/192) 在评估窗口内有更新记录。
- Star 快照：[GitHub API](https://api.github.com/repos/real-stanford/diffusion_policy) 于 `2026-12-30T04:02:20.008674Z` 记录 4796 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。

[README](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/README.md) · [setup.py](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/setup.py) · [train.py](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/train.py) · [eval.py](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/eval.py) · [demo_pusht.py](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/demo_pusht.py)

## English

Diffusion Policy is a PyTorch framework for visuomotor robot policy learning via conditional action diffusion, supporting both low-dimensional state and camera-image observations across simulation benchmarks and real-robot hardware.

### Features

- Formulates robot action generation as conditional denoising diffusion over low-dimensional state (`low_dim`) or RGB camera (`image`) inputs.
- Provides training, evaluation, Push-T demo, Ray multi-run execution, and metric aggregation scripts (`train.py`, `eval.py`, `demo_pusht.py`, `ray_train_multirun.py`, `multirun_metrics.py`).
- Includes real-robot data collection and evaluation entrypoints (`demo_real_robot.py`, `eval_real_robot.py`) alongside downloadable paper configs, logs, and checkpoints.

### Requirements

- Simulation benchmarks require Linux with an NVIDIA GPU, MuJoCo OpenGL dependencies (`libosmesa6-dev`, `libgl1-mesa-glx`, `libglfw3`, `patchelf`), and the Conda/Mamba environment in `conda_environment.yaml`.
- Real-robot Push-T deployment uses `conda_environment_real.yaml` with a UR5-CB3/UR5e arm (RTDE enabled), RealSense D415 cameras, and a 3Dconnexion SpaceMouse.

### Limitations

- `conda_environment_macos.yaml` is restricted to macOS development and does not provide full simulation benchmark support.
- Real-world scripts target the UR5 RTDE and RealSense hardware stack and require adaptation and safety checks for other robot platforms.

### Getting started

Create the environment on Linux with `mamba env create -f conda_environment.yaml`, activate it, and run `demo_pusht.py` or invoke `train.py` / `eval.py` with a configuration such as `image_pusht_diffusion_policy_cnn.yaml`.

### Review and sources

- Recent activity: [2026-12-29 · PR #192](https://github.com/real-stanford/diffusion_policy/pull/192) recorded activity within the three-month review window.
- Star snapshot: [GitHub API](https://api.github.com/repos/real-stanford/diffusion_policy) recorded 4796 stars at `2026-12-30T04:02:20.008674Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue.

[README](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/README.md) · [setup.py](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/setup.py) · [train.py](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/train.py) · [eval.py](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/eval.py) · [demo_pusht.py](https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/demo_pusht.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:25.392220Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "diffusion-policy",
    "name": "Diffusion Policy",
    "repository": "real-stanford/diffusion_policy",
    "repo_node_id": "R_kgDOJGpCJw",
    "category": "ai",
    "summary": {
      "zh-CN": "基于条件动作扩散的视觉运动机器人策略学习库（diffusion_policy），支持状态与图像输入的模仿学习训练、MuJoCo 仿真评测及 UR5 实机控制。",
      "en": "PyTorch visuomotor robot policy learning library (diffusion_policy) using conditional action diffusion for state/image imitation learning, MuJoCo benchmarks, and UR5 real-robot deployment."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:25.392220Z",
        "en": "2026-12-30T04:02:25.392220Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供可复用的动作扩散机器人策略包与训练评测脚本（train.py、eval.py、demo_pusht.py），用于具身操作模仿学习。",
        "en": "Provides reusable action-diffusion visuomotor policy modules and training/evaluation entrypoints (train.py, eval.py, demo_pusht.py) for robotic manipulation."
      },
      "source_url": "https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/real-stanford/diffusion_policy/pull/192",
        "occurred_at": "2026-12-29T18:36:59Z",
        "reviewed_at": "2026-12-30T04:02:25.392220Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #192 在近三个月评估窗口内（2026-12-29）有更新活动记录；仅用于证明仓库活跃度，不代表变更已合并。",
          "en": "Pull request #192 recorded activity within the three-month review window on 2026-12-29; establishes repository activity only, not a merged change."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/README.md"
      },
      {
        "title": "setup.py",
        "url": "https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/setup.py"
      },
      {
        "title": "demo_pusht.py",
        "url": "https://github.com/real-stanford/diffusion_policy/blob/5ba07ac6661db573af695b419a7947ecb704690f/demo_pusht.py"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "action-diffusion-visuomotor-policy-learning",
        "multimodal-robot-demonstration-imitation",
        "mujoco-pusht-simulation-evaluation",
        "ur5-rtde-real-robot-deployment"
      ],
      "inputs": [
        "image",
        "sensor-telemetry",
        "json-yaml",
        "model-weights"
      ],
      "outputs": [
        "sensor-telemetry",
        "model-weights"
      ],
      "platforms": [
        "linux",
        "macos",
        "cuda-gpu"
      ],
      "callable_entrypoint": "import diffusion_policy",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "real-stanford/diffusion_policy",
    "repo_node_id": "R_kgDOJGpCJw",
    "stargazers_count": 4796,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:20.008674Z",
    "source_url": "https://api.github.com/repos/real-stanford/diffusion_policy"
  }
}
```

</details>
