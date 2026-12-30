# Genesis World

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Genesis-Embodied-AI/genesis-world](https://github.com/Genesis-Embodied-AI/genesis-world)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 30578 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

`examples/tutorials/control_your_robot.py` 在仿真中控制 Franka 机械臂，逐步输出关节控制力和实际受力，可用来检查控制策略。

### 主要功能

可组合多种物理求解器，批量运行不同环境，模拟深度相机、激光雷达和触觉传感器。

### 环境要求

使用 Python 3.12 至 3.14，先安装匹配平台的 PyTorch。机械臂示例使用 CPU，并打开图形窗口。

### 使用限制

无显示环境需调整示例的可视化设置。可选 IPC 求解器依赖 pyuipc 和 NVIDIA GPU，Nyx 渲染器需单独安装。

### 开始使用

在源码目录运行 `pip install -e ".[dev]"`，再执行 `python examples/tutorials/control_your_robot.py`。观察位置、速度和力控制切换时终端中的数值。

### 收录与来源

[2026-12-28 · Commit 4fd12e8](https://github.com/Genesis-Embodied-AI/genesis-world/commit/4fd12e8d9eab9045bdd16d2df628e204b01bfef2) · 修复刚体场景中梯度计算无法编译的问题。 [GitHub API](https://api.github.com/repos/Genesis-Embodied-AI/genesis-world) 在 2026-12-29T08:41:03Z 记录了 30578 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/Genesis-Embodied-AI/genesis-world/blob/4fd12e8d9eab9045bdd16d2df628e204b01bfef2/README.md) · [Robot control example](https://github.com/Genesis-Embodied-AI/genesis-world/blob/4fd12e8d9eab9045bdd16d2df628e204b01bfef2/examples/tutorials/control_your_robot.py)

## English

Run `examples/tutorials/control_your_robot.py` to inspect a simulated Franka arm’s commanded and measured joint forces at each step when testing a controller.

### Features

Combine physics solvers, run batches of environments and simulate depth cameras, lidar and tactile sensors.

### Requirements

Use Python 3.12–3.14 and install PyTorch for your platform first. The arm example runs on the CPU and opens a viewer.

### Limitations

Headless runs require changes to the example’s viewer settings. The optional IPC solver needs pyuipc and an NVIDIA GPU. Nyx is installed separately.

### Getting started

Run `pip install -e ".[dev]"` in the source directory, then `python examples/tutorials/control_your_robot.py`. Watch the reported forces as the example switches between position, velocity and force control.

### Review and sources

[2026-12-28 · Commit 4fd12e8](https://github.com/Genesis-Embodied-AI/genesis-world/commit/4fd12e8d9eab9045bdd16d2df628e204b01bfef2) · Fixed a compilation failure in gradient computation for rigid scenes. The [GitHub API](https://api.github.com/repos/Genesis-Embodied-AI/genesis-world) snapshot at 2026-12-29T08:41:03Z recorded 30578 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/Genesis-Embodied-AI/genesis-world/blob/4fd12e8d9eab9045bdd16d2df628e204b01bfef2/README.md) · [Robot control example](https://github.com/Genesis-Embodied-AI/genesis-world/blob/4fd12e8d9eab9045bdd16d2df628e204b01bfef2/examples/tutorials/control_your_robot.py)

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
    "id": "genesis",
    "name": "Genesis World",
    "repository": "Genesis-Embodied-AI/genesis-world",
    "repo_node_id": "R_kgDOKnOxWA",
    "category": "ai",
    "summary": {
      "zh-CN": "基于 Python 的具身智能与多物理求解器仿真引擎，支持刚体、布料与流体交互、批量并行环境，以及深度相机、激光雷达与触觉传感器模拟。",
      "en": "Python physics and embodied-AI simulator combining rigid-body, cloth, and fluid solvers with batched robot environments and simulated depth, lidar, and tactile sensors."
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
        "zh-CN": "`examples/tutorials/control_your_robot.py` 在仿真中控制 Franka 机械臂，逐步输出关节控制力和实际受力，可用来检查控制策略。",
        "en": "Run `examples/tutorials/control_your_robot.py` to inspect a simulated Franka arm’s commanded and measured joint forces at each step when testing a controller."
      },
      "source_url": "https://github.com/Genesis-Embodied-AI/genesis-world/blob/4fd12e8d9eab9045bdd16d2df628e204b01bfef2/examples/tutorials/control_your_robot.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Genesis-Embodied-AI/genesis-world/commit/4fd12e8d9eab9045bdd16d2df628e204b01bfef2",
        "occurred_at": "2026-12-28T23:42:48Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复刚体场景中梯度计算无法编译的问题。",
          "en": "Fixed a compilation failure in gradient computation for rigid scenes."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/Genesis-Embodied-AI/genesis-world/blob/4fd12e8d9eab9045bdd16d2df628e204b01bfef2/README.md"
      },
      {
        "title": "Robot control example",
        "url": "https://github.com/Genesis-Embodied-AI/genesis-world/blob/4fd12e8d9eab9045bdd16d2df628e204b01bfef2/examples/tutorials/control_your_robot.py"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "multi-solver-physics-simulation",
        "rigid-cloth-fluid-dynamics",
        "batched-robot-environments",
        "simulated-depth-lidar-tactile-sensors",
        "joint-force-control-inspection"
      ],
      "inputs": [
        "source-code",
        "3d-mesh-scene"
      ],
      "outputs": [
        "sensor-telemetry",
        "3d-mesh-scene",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "cuda-gpu"
      ],
      "callable_entrypoint": "python examples/tutorials/control_your_robot.py",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Genesis-Embodied-AI/genesis-world",
    "repo_node_id": "R_kgDOKnOxWA",
    "stargazers_count": 30578,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:41:03Z",
    "source_url": "https://api.github.com/repos/Genesis-Embodied-AI/genesis-world"
  }
}
```

</details>
