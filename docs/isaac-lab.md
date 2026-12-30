# Isaac Lab

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[isaac-sim/IsaacLab](https://github.com/isaac-sim/IsaacLab)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 8996 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

用 `notebooks/training.ipynb` 训练四足机器人 ANYmal-D 在保持平衡的同时跟踪速度指令，比较训练初期和最终策略的录像。

### 主要功能

可配置观测、动作、奖励和终止条件，模拟相机、惯性测量单元和接触传感器，支持强化学习和模仿学习。

### 环境要求

步行训练示例使用 Python 3.12、支持 CUDA 的 NVIDIA GPU 和 JupyterLab。示例采用 Newton 物理后端。

### 使用限制

上游说明 Colab 免费 GPU 环境无法运行该示例。若切换到 Isaac Sim，须核对对应版本，本次复核的主分支面向 Isaac Sim 6.3。

### 开始使用

在源码根目录运行 `uv run --extra video --extra tetrahedralization --with jupyterlab --with wurlitzer jupyter lab notebooks/`。打开 training.ipynb，依次运行 PPO 训练和回放单元，查看 logs 和 videos 目录。

### 收录与来源

[2026-12-29 · Commit 9ac1da9](https://github.com/isaac-sim/IsaacLab/commit/9ac1da9d12192428ccf6f27a22f057e5aa812655) · 切换 Isaac Sim 的 Docker 基础镜像。 [GitHub API](https://api.github.com/repos/isaac-sim/IsaacLab) 在 2026-12-29T08:41:02Z 记录了 8996 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/README.md) · [Walking policy tutorial](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/notebooks/training.ipynb)

## English

Use `notebooks/training.ipynb` to train ANYmal-D to follow velocity commands while balancing, then compare recordings of the early and final policies.

### Features

Configure observations, actions, rewards and termination rules. Simulated cameras, IMUs and contact sensors support reinforcement and imitation learning.

### Requirements

The walking tutorial uses Python 3.12, an NVIDIA CUDA GPU and JupyterLab with the Newton physics backend.

### Limitations

The notebook exceeds the free Colab GPU runtime’s capacity. If switching to Isaac Sim, check compatibility. The reviewed branch targets Isaac Sim 6.3.

### Getting started

From the source root, run `uv run --extra video --extra tetrahedralization --with jupyterlab --with wurlitzer jupyter lab notebooks/`. Open training.ipynb, run the PPO training and replay cells, then inspect logs and videos.

### Review and sources

[2026-12-29 · Commit 9ac1da9](https://github.com/isaac-sim/IsaacLab/commit/9ac1da9d12192428ccf6f27a22f057e5aa812655) · Changed the Isaac Sim Docker base image. The [GitHub API](https://api.github.com/repos/isaac-sim/IsaacLab) snapshot at 2026-12-29T08:41:02Z recorded 8996 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/README.md) · [Walking policy tutorial](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/notebooks/training.ipynb)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T08:44:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "isaac-lab",
    "name": "Isaac Lab",
    "repository": "isaac-sim/IsaacLab",
    "repo_node_id": "R_kgDOIcxRJA",
    "category": "ai",
    "summary": {
      "zh-CN": "基于 Isaac Sim 与 Newton 物理后端的 GPU 机器人学习 Python 框架，模拟相机、IMU 与接触传感器训练强化学习与模仿策略。",
      "en": "GPU-accelerated Python robot-learning framework on Isaac Sim and Newton physics for RL and imitation policy training with simulated cameras, IMUs, and contact sensors."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T08:44:51Z",
        "en": "2026-12-29T08:44:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 `notebooks/training.ipynb` 训练四足机器人 ANYmal-D 在保持平衡的同时跟踪速度指令，比较训练初期和最终策略的录像。",
        "en": "Use `notebooks/training.ipynb` to train ANYmal-D to follow velocity commands while balancing, then compare recordings of the early and final policies."
      },
      "source_url": "https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/notebooks/training.ipynb"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/isaac-sim/IsaacLab/commit/9ac1da9d12192428ccf6f27a22f057e5aa812655",
        "occurred_at": "2026-12-29T06:38:34Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "切换 Isaac Sim 的 Docker 基础镜像。",
          "en": "Changed the Isaac Sim Docker base image."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/README.md"
      },
      {
        "title": "Walking policy tutorial",
        "url": "https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/notebooks/training.ipynb"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "docker-service"
      ],
      "capabilities": [
        "gpu-accelerated-robot-rl-training",
        "imitation-learning-policy-evaluation",
        "simulated-camera-imu-contact-sensors",
        "isaac-sim-newton-physics-environments"
      ],
      "inputs": [
        "source-code",
        "3d-mesh-scene",
        "model-weights"
      ],
      "outputs": [
        "model-weights",
        "video",
        "sensor-telemetry"
      ],
      "platforms": [
        "linux",
        "windows",
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "isaac-sim/IsaacLab",
    "repo_node_id": "R_kgDOIcxRJA",
    "stargazers_count": 8996,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:41:02Z",
    "source_url": "https://api.github.com/repos/isaac-sim/IsaacLab"
  }
}
```

</details>
