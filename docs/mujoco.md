# MuJoCo

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/mujoco](https://github.com/google-deepmind/mujoco)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 19383 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

用 Python 的 `mujoco.mj_step` 推进仿真，记录每一步的关节位置和速度，比较不同控制策略下的运动。

### 主要功能

可从 MJCF 文件加载机器人模型，通过 C 或 Python 接口设置控制输入、读取状态，并用交互式查看器观察运动。

### 环境要求

Python 绑定要求 Python 3.11 及以上，安装包已包含仿真引擎。下例另需仓库中的人形机器人模型。

### 使用限制

仿真会原地更新状态数组。记录历史轨迹时应保存 `d.qpos.copy()`，否则多个时间点可能引用同一块内存。

### 开始使用

运行 `pip install mujoco`，在仓库根目录启动 Python，依次执行 `import mujoco`、`m = mujoco.MjModel.from_xml_path("model/humanoid/humanoid.xml")`、`d = mujoco.MjData(m)` 和 `mujoco.mj_step(m, d, nstep=20)`，查看 `d.time` 和 `d.qpos`。

### 收录与来源

[2026-12-29 · Commit 17aaf93](https://github.com/google-deepmind/mujoco/commit/17aaf9377f7ccaf6ccda1d9dbabe5712335be290) · 整理发行包示例，补充 macOS 链接和 CMake 说明。 [GitHub API](https://api.github.com/repos/google-deepmind/mujoco) 在 2026-12-29T08:41:01Z 记录了 19383 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/README.md) · [Python API](https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/doc/python.rst) · [Humanoid model](https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/model/humanoid/humanoid.xml)

## English

Advance the simulation with `mujoco.mj_step` and record joint positions and velocities at each step to compare control policies.

### Features

Load robots from MJCF files, set control inputs and read state through C or Python, and inspect motion in an interactive viewer.

### Requirements

The bindings require Python 3.11+ and include the simulation engine. The example also needs the repository’s humanoid model.

### Limitations

Simulation updates arrays in place. Store `d.qpos.copy()` when logging trajectories so that successive samples do not share the same memory.

### Getting started

Run `pip install mujoco` and start Python in the repository root. Run `import mujoco`, `m = mujoco.MjModel.from_xml_path("model/humanoid/humanoid.xml")`, `d = mujoco.MjData(m)` and `mujoco.mj_step(m, d, nstep=20)`. Inspect `d.time` and `d.qpos`.

### Review and sources

[2026-12-29 · Commit 17aaf93](https://github.com/google-deepmind/mujoco/commit/17aaf9377f7ccaf6ccda1d9dbabe5712335be290) · Reorganized release samples, added macOS symlinks and documented CMake. The [GitHub API](https://api.github.com/repos/google-deepmind/mujoco) snapshot at 2026-12-29T08:41:01Z recorded 19383 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/README.md) · [Python API](https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/doc/python.rst) · [Humanoid model](https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/model/humanoid/humanoid.xml)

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
    "id": "mujoco",
    "name": "MuJoCo",
    "repository": "google-deepmind/mujoco",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDA1MDExMzY=",
    "category": "ai",
    "summary": {
      "zh-CN": "支持 C 与 Python 接口（mujoco.mj_step）及交互查看器的多关节接触动力学物理仿真引擎，用于机器人建模、控制策略测试与强化学习轨迹生成。",
      "en": "General-purpose C and Python physics engine (mujoco.mj_step) and interactive viewer simulating articulated multi-joint dynamics and contact for robotics, control, and RL."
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
        "zh-CN": "用 Python 的 `mujoco.mj_step` 推进仿真，记录每一步的关节位置和速度，比较不同控制策略下的运动。",
        "en": "Advance the simulation with `mujoco.mj_step` and record joint positions and velocities at each step to compare control policies."
      },
      "source_url": "https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/doc/python.rst"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/mujoco/commit/17aaf9377f7ccaf6ccda1d9dbabe5712335be290",
        "occurred_at": "2026-12-29T08:27:12Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "整理发行包示例，补充 macOS 链接和 CMake 说明。",
          "en": "Reorganized release samples, added macOS symlinks and documented CMake."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/README.md"
      },
      {
        "title": "Python API",
        "url": "https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/doc/python.rst"
      },
      {
        "title": "Humanoid model",
        "url": "https://github.com/google-deepmind/mujoco/blob/17aaf9377f7ccaf6ccda1d9dbabe5712335be290/model/humanoid/humanoid.xml"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk",
        "desktop-app"
      ],
      "capabilities": [
        "articulated-rigid-body-dynamics",
        "contact-physics-simulation",
        "mjcf-robot-model-loading",
        "control-policy-trajectory-rollout"
      ],
      "inputs": [
        "3d-mesh-scene",
        "sensor-telemetry",
        "source-code"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "import mujoco",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/mujoco",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDA1MDExMzY=",
    "stargazers_count": 19383,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:41:01Z",
    "source_url": "https://api.github.com/repos/google-deepmind/mujoco"
  }
}
```

</details>
