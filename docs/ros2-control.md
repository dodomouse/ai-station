# ros2_control

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ros-controls/ros2_control](https://github.com/ros-controls/ros2_control)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 1111 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

仿真测试脚本可用 `ros2 control list_controllers` 检查控制器状态，确认运动规划程序所需的控制器是否已激活。

### 主要功能

控制器管理器负责加载、配置和切换控制器。硬件插件提供状态和指令接口，便于替换机器人模型。

### 环境要求

示例使用 ROS 2 Jazzy、ros2_control、ros2_controllers 和单独安装的 `ros2_control_demo_example_1`。

### 使用限制

控制器配置需与机器人描述中的关节名称和接口匹配。模拟硬件无法验证真实执行器的响应。

### 开始使用

运行 `ros2 launch ros2_control_demo_example_1 rrbot.launch.py`。在加载了相同环境的另一终端运行 `ros2 control list_controllers`，检查关节状态广播器和位置控制器是否均为 active。

### 收录与来源

[2026-12-28 · Commit de15874](https://github.com/ros-controls/ros2_control/commit/de1587458fb5526200b6f8d713e3703c29bb1e46) · 将参数库的运行时依赖切换至 generate_parameter_library_runtime_cpp。 [GitHub API](https://api.github.com/repos/ros-controls/ros2_control) 在 2026-12-29T08:40:53Z 记录了 1111 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/ros-controls/ros2_control/blob/de1587458fb5526200b6f8d713e3703c29bb1e46/README.md) · [RRBot demo for Jazzy](https://github.com/ros-controls/ros2_control_demos/blob/jazzy/example_1/doc/userdoc.rst)

## English

Simulation tests can run `ros2 control list_controllers` to check whether the controllers needed by a motion planner are active.

### Features

The controller manager loads, configures and switches controllers. Hardware plugins expose state and command interfaces for different robot models.

### Requirements

The example uses ROS 2 Jazzy, ros2_control, ros2_controllers and the separate `ros2_control_demo_example_1` package.

### Limitations

Controller settings must match the joint names and interfaces in the robot description. Mock hardware cannot verify physical actuator response.

### Getting started

Run `ros2 launch ros2_control_demo_example_1 rrbot.launch.py`. In another terminal with the same environment, run `ros2 control list_controllers` and check that the joint state broadcaster and position controller are both active.

### Review and sources

[2026-12-28 · Commit de15874](https://github.com/ros-controls/ros2_control/commit/de1587458fb5526200b6f8d713e3703c29bb1e46) · Switched the runtime dependency to generate_parameter_library_runtime_cpp. The [GitHub API](https://api.github.com/repos/ros-controls/ros2_control) snapshot at 2026-12-29T08:40:53Z recorded 1111 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/ros-controls/ros2_control/blob/de1587458fb5526200b6f8d713e3703c29bb1e46/README.md) · [RRBot demo for Jazzy](https://github.com/ros-controls/ros2_control_demos/blob/jazzy/example_1/doc/userdoc.rst)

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
    "id": "ros2-control",
    "name": "ros2_control",
    "repository": "ros-controls/ros2_control",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDI5NzE3Mjk=",
    "category": "automation",
    "summary": {
      "zh-CN": "ROS 2 实时机器人控制框架，提供 C++ 硬件抽象插件与 ros2 control 命令行，统一加载切换控制器并管理关节状态与指令接口。",
      "en": "ROS 2 real-time robot control framework, C++ hardware-interface plugins, and ros2 control CLI for loading, switching, and inspecting joint state and command controllers."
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
        "zh-CN": "仿真测试脚本可用 `ros2 control list_controllers` 检查控制器状态，确认运动规划程序所需的控制器是否已激活。",
        "en": "Simulation tests can run `ros2 control list_controllers` to check whether the controllers needed by a motion planner are active."
      },
      "source_url": "https://github.com/ros-controls/ros2_control_demos/blob/jazzy/example_1/doc/userdoc.rst"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ros-controls/ros2_control/commit/de1587458fb5526200b6f8d713e3703c29bb1e46",
        "occurred_at": "2026-12-28T22:40:56Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "将参数库的运行时依赖切换至 generate_parameter_library_runtime_cpp。",
          "en": "Switched the runtime dependency to generate_parameter_library_runtime_cpp."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/ros-controls/ros2_control/blob/de1587458fb5526200b6f8d713e3703c29bb1e46/README.md"
      },
      {
        "title": "RRBot demo for Jazzy",
        "url": "https://github.com/ros-controls/ros2_control_demos/blob/jazzy/example_1/doc/userdoc.rst"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "ros2-node",
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "robot-controller-lifecycle",
        "hardware-abstraction-interfaces",
        "joint-state-broadcaster",
        "motion-control-switching"
      ],
      "inputs": [
        "sensor-telemetry",
        "json-yaml"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "ros2 control list_controllers",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ros-controls/ros2_control",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDI5NzE3Mjk=",
    "stargazers_count": 1111,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:53Z",
    "source_url": "https://api.github.com/repos/ros-controls/ros2_control"
  }
}
```

</details>
