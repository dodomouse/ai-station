# PX4 Autopilot

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PX4/PX4-Autopilot](https://github.com/PX4/PX4-Autopilot)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 13361 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

开发者可用 `make px4_sitl gz_x500` 启动软件在环仿真，为机器人感知算法提供虚拟飞行器和可重复的测试场景。

### 主要功能

uORB 在模块间传递消息，DDS 可连接 ROS 2。仿真支持多种机型和传感器，可结合日志分析状态变化。

### 环境要求

源码示例需要完整子模块、PX4 开发工具链和兼容的 Gazebo。可在 Ubuntu 开发环境中运行。

### 使用限制

仿真速度受处理器和图形性能影响。模拟传感器输出不能验证实体硬件的精度。

### 开始使用

按开发指南准备工具链并递归克隆源码，在仓库根目录运行 `make px4_sitl gz_x500`。检查 Gazebo 中的 X500 模型和 PX4 控制台启动状态，无需连接飞控板。

### 收录与来源

[2026-12-28 · Commit 24e09cf](https://github.com/PX4/PX4-Autopilot/commit/24e09cf8a2cb710d6de7c30a10911fcdc08ff775) · 为 Zenoh 增加按话题设置发布频率的选项。 [GitHub API](https://api.github.com/repos/PX4/PX4-Autopilot) 在 2026-12-29T08:41:01Z 记录了 13361 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/README.md) · [Gazebo simulation](https://docs.px4.io/main/en/sim_gazebo_gz/)

## English

Developers can launch software-in-the-loop simulation with `make px4_sitl gz_x500` to test robotics perception algorithms with a virtual vehicle in repeatable scenes.

### Features

uORB carries messages between modules and DDS connects to ROS 2. Simulation supports multiple vehicle and sensor models, with logs for analyzing state changes.

### Requirements

The source example requires all submodules, the PX4 development toolchain and a compatible Gazebo installation. Ubuntu supports this workflow.

### Limitations

CPU and graphics performance limit simulation speed. Simulated readings cannot validate physical sensor accuracy.

### Getting started

Set up the toolchain and clone the repository recursively. Run `make px4_sitl gz_x500` at the repository root and inspect the X500 model in Gazebo and startup messages in the PX4 console. No flight controller board is needed.

### Review and sources

[2026-12-28 · Commit 24e09cf](https://github.com/PX4/PX4-Autopilot/commit/24e09cf8a2cb710d6de7c30a10911fcdc08ff775) · Added per-topic publication rate settings for Zenoh. The [GitHub API](https://api.github.com/repos/PX4/PX4-Autopilot) snapshot at 2026-12-29T08:41:01Z recorded 13361 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/README.md) · [Gazebo simulation](https://docs.px4.io/main/en/sim_gazebo_gz/)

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
    "id": "px4-autopilot",
    "name": "PX4 Autopilot",
    "repository": "PX4/PX4-Autopilot",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1Mjk4Nzkw",
    "category": "automation",
    "summary": {
      "zh-CN": "开源无人机与无人车飞控系统，具备 uORB 通信、DDS/ROS 2 桥接、飞行日志分析及 make px4_sitl Gazebo 软件在环仿真。",
      "en": "Open-source flight-control autopilot stack with uORB messaging, DDS-to-ROS 2 connectivity, flight telemetry logging, and make px4_sitl Gazebo vehicle simulation."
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
        "zh-CN": "开发者可用 `make px4_sitl gz_x500` 启动软件在环仿真，为机器人感知算法提供虚拟飞行器和可重复的测试场景。",
        "en": "Developers can launch software-in-the-loop simulation with `make px4_sitl gz_x500` to test robotics perception algorithms with a virtual vehicle in repeatable scenes."
      },
      "source_url": "https://docs.px4.io/main/en/sim_gazebo_gz/"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PX4/PX4-Autopilot/commit/24e09cf8a2cb710d6de7c30a10911fcdc08ff775",
        "occurred_at": "2026-12-28T10:23:05Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "为 Zenoh 增加按话题设置发布频率的选项。",
          "en": "Added per-topic publication rate settings for Zenoh."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/PX4/PX4-Autopilot/blob/24e09cf8a2cb710d6de7c30a10911fcdc08ff775/README.md"
      },
      {
        "title": "Gazebo simulation",
        "url": "https://docs.px4.io/main/en/sim_gazebo_gz/"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "cli",
        "c-cpp-sdk",
        "ros2-node"
      ],
      "capabilities": [
        "drone-flight-control",
        "sitl-gazebo-simulation",
        "uorb-dds-ros2-messaging",
        "flight-telemetry-logging"
      ],
      "inputs": [
        "sensor-telemetry",
        "source-code"
      ],
      "outputs": [
        "sensor-telemetry",
        "firmware-binary"
      ],
      "platforms": [
        "linux",
        "embedded-mcu"
      ],
      "callable_entrypoint": "make px4_sitl gz_x500",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "PX4/PX4-Autopilot",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1Mjk4Nzkw",
    "stargazers_count": 13361,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:41:01Z",
    "source_url": "https://api.github.com/repos/PX4/PX4-Autopilot"
  }
}
```

</details>
