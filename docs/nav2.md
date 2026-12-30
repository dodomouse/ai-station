# Nav2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ros-navigation/navigation2](https://github.com/ros-navigation/navigation2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 5275 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

任务智能体可通过 `NavigateToPose` 动作提交目标位姿，读取导航反馈和最终状态，再决定下一步任务。

### 主要功能

行为树协调路径规划、局部控制和恢复行为，代价地图描述障碍物及可通行区域。

### 环境要求

示例使用 ROS 2 Jazzy、Navigation2、nav2_bringup、nav2_minimal_tb3_sim、Gazebo 和 RViz。

### 使用限制

初始定位、坐标变换和机器人轮廓会影响路径可行性。更换底盘时需调整示例配置。

### 开始使用

运行 `ros2 launch nav2_bringup tb3_simulation_launch.py headless:=False`。在 RViz 中设置模拟机器人的初始位姿，再选择地图上的空闲目标点，观察路径和导航反馈。

### 收录与来源

[2026-12-28 · Commit 3a47c07](https://github.com/ros-navigation/navigation2/commit/3a47c075142c66cc95c06a6119201e89439ff700) · 修复航点拍照插件的保存失败处理和多级目录创建。 [GitHub API](https://api.github.com/repos/ros-navigation/navigation2) 在 2026-12-29T08:41:00Z 记录了 5275 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/ros-navigation/navigation2/blob/3a47c075142c66cc95c06a6119201e89439ff700/README.md) · [Jazzy simulation launch](https://github.com/ros-navigation/navigation2/blob/jazzy/nav2_bringup/launch/tb3_simulation_launch.py) · [NavigateToPose action](https://github.com/ros-navigation/navigation2/blob/jazzy/nav2_msgs/action/NavigateToPose.action)

## English

A task agent can send a goal through the `NavigateToPose` action and use navigation feedback and the final result to choose its next task.

### Features

Behavior trees coordinate path planning, local control and recovery. Costmaps represent obstacles and traversable space.

### Requirements

The example uses ROS 2 Jazzy, Navigation2, nav2_bringup, nav2_minimal_tb3_sim, Gazebo and RViz.

### Limitations

Initial localization, frame transforms and the robot footprint affect path feasibility. Adapt the example configuration for a different base.

### Getting started

Run `ros2 launch nav2_bringup tb3_simulation_launch.py headless:=False`. Set the simulated robot’s initial pose in RViz, choose a goal in free space and inspect the path and navigation feedback.

### Review and sources

[2026-12-28 · Commit 3a47c07](https://github.com/ros-navigation/navigation2/commit/3a47c075142c66cc95c06a6119201e89439ff700) · Fixed save error handling and nested directory creation in PhotoAtWaypoint. The [GitHub API](https://api.github.com/repos/ros-navigation/navigation2) snapshot at 2026-12-29T08:41:00Z recorded 5275 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/ros-navigation/navigation2/blob/3a47c075142c66cc95c06a6119201e89439ff700/README.md) · [Jazzy simulation launch](https://github.com/ros-navigation/navigation2/blob/jazzy/nav2_bringup/launch/tb3_simulation_launch.py) · [NavigateToPose action](https://github.com/ros-navigation/navigation2/blob/jazzy/nav2_msgs/action/NavigateToPose.action)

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
    "id": "nav2",
    "name": "Nav2",
    "repository": "ros-navigation/navigation2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzUzNjM0MDA=",
    "category": "automation",
    "summary": {
      "zh-CN": "面向 ROS 2 移动机器人的导航框架（Navigation2），通过行为树与代价地图协同全局路径规划、局部避障控制与恢复行为。",
      "en": "ROS 2 mobile robot navigation framework (Navigation2 / NavigateToPose) coordinating costmaps, global/local path planners, obstacle avoidance, and behavior-tree recovery."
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
        "zh-CN": "任务智能体可通过 `NavigateToPose` 动作提交目标位姿，读取导航反馈和最终状态，再决定下一步任务。",
        "en": "A task agent can send a goal through the `NavigateToPose` action and use navigation feedback and the final result to choose its next task."
      },
      "source_url": "https://github.com/ros-navigation/navigation2/blob/jazzy/nav2_bringup/launch/tb3_simulation_launch.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ros-navigation/navigation2/commit/3a47c075142c66cc95c06a6119201e89439ff700",
        "occurred_at": "2026-12-28T18:32:06Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复航点拍照插件的保存失败处理和多级目录创建。",
          "en": "Fixed save error handling and nested directory creation in PhotoAtWaypoint."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/ros-navigation/navigation2/blob/3a47c075142c66cc95c06a6119201e89439ff700/README.md"
      },
      {
        "title": "Jazzy simulation launch",
        "url": "https://github.com/ros-navigation/navigation2/blob/jazzy/nav2_bringup/launch/tb3_simulation_launch.py"
      },
      {
        "title": "NavigateToPose action",
        "url": "https://github.com/ros-navigation/navigation2/blob/jazzy/nav2_msgs/action/NavigateToPose.action"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "ros2-node",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "ros2-mobile-robot-navigation",
        "behavior-tree-task-coordination",
        "costmap-obstacle-avoidance",
        "global-and-local-path-planning"
      ],
      "inputs": [
        "sensor-telemetry",
        "point-cloud",
        "json-yaml"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "linux",
        "docker"
      ],
      "callable_entrypoint": "ros2 launch nav2_bringup tb3_simulation_launch.py headless:=False",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ros-navigation/navigation2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzUzNjM0MDA=",
    "stargazers_count": 5275,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:41:00Z",
    "source_url": "https://api.github.com/repos/ros-navigation/navigation2"
  }
}
```

</details>
