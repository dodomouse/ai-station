# MoveIt 2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[moveit/moveit2](https://github.com/moveit/moveit2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 2189 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

抓取任务可通过 `move_group` 请求从当前关节状态到目标姿态的运动计划，并在 RViz 中预览轨迹。

### 主要功能

结合运动学求解、关节约束和场景碰撞检测，可比较多个候选目标的可达性。

### 环境要求

需匹配的 ROS 2 与 MoveIt 2 版本、机器人配置包和 RViz。示例另需 `moveit2_tutorials` 工作区。

### 使用限制

规划器只能考虑场景中已建模的障碍物和约束。主分支可能包含不兼容改动。

### 开始使用

加载教程工作区后运行 `ros2 launch moveit2_tutorials demo.launch.py`。在 RViz 中拖动末端目标，在 Planning 页点击 Plan，检查模拟机械臂的轨迹。

### 收录与来源

[2026-12-24 · Commit 93e077c](https://github.com/moveit/moveit2/commit/93e077cff05639ada919116809d93aaf7d2e6e5d) · 恢复 Jazzy 教程源码构建镜像并修正 CMake 参数引号。 [GitHub API](https://api.github.com/repos/moveit/moveit2) 在 2026-12-29T08:41:00Z 记录了 2189 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/moveit/moveit2/blob/93e077cff05639ada919116809d93aaf7d2e6e5d/README.md) · [RViz quick start](https://moveit.picknik.ai/main/doc/tutorials/quickstart_in_rviz/quickstart_in_rviz_tutorial.html)

## English

A grasping application can request a plan through `move_group` from the current joint state to a target pose and preview the trajectory in RViz.

### Features

Combine kinematics, joint constraints and scene collision checks to compare the reachability of candidate goals.

### Requirements

Use compatible ROS 2 and MoveIt 2 versions, a robot configuration package and RViz. The example also needs the `moveit2_tutorials` workspace.

### Limitations

The planner accounts only for modeled obstacles and constraints. The main branch may introduce breaking changes.

### Getting started

Source the tutorial workspace and run `ros2 launch moveit2_tutorials demo.launch.py`. Drag the end-effector goal in RViz and select Plan on the Planning tab to inspect the simulated arm trajectory.

### Review and sources

[2026-12-24 · Commit 93e077c](https://github.com/moveit/moveit2/commit/93e077cff05639ada919116809d93aaf7d2e6e5d) · Restored the Jazzy tutorial source image and corrected CMake argument quoting. The [GitHub API](https://api.github.com/repos/moveit/moveit2) snapshot at 2026-12-29T08:41:00Z recorded 2189 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/moveit/moveit2/blob/93e077cff05639ada919116809d93aaf7d2e6e5d/README.md) · [RViz quick start](https://moveit.picknik.ai/main/doc/tutorials/quickstart_in_rviz/quickstart_in_rviz_tutorial.html)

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
    "id": "moveit2",
    "name": "MoveIt 2",
    "repository": "moveit/moveit2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzA4OTMzOTM=",
    "category": "automation",
    "summary": {
      "zh-CN": "面向 ROS 2 机械臂的运动规划框架（move_group），结合运动学求解、关节约束与三维场景碰撞检测生成抓取及避障轨迹并支持 RViz 预览。",
      "en": "ROS 2 robotic manipulation framework (move_group) combining kinematics solvers, joint constraints, and 3D collision checking to plan and preview arm trajectories in RViz."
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
        "zh-CN": "抓取任务可通过 `move_group` 请求从当前关节状态到目标姿态的运动计划，并在 RViz 中预览轨迹。",
        "en": "A grasping application can request a plan through `move_group` from the current joint state to a target pose and preview the trajectory in RViz."
      },
      "source_url": "https://moveit.picknik.ai/main/doc/tutorials/quickstart_in_rviz/quickstart_in_rviz_tutorial.html"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/moveit/moveit2/commit/93e077cff05639ada919116809d93aaf7d2e6e5d",
        "occurred_at": "2026-12-24T14:02:25Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "恢复 Jazzy 教程源码构建镜像并修正 CMake 参数引号。",
          "en": "Restored the Jazzy tutorial source image and corrected CMake argument quoting."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/moveit/moveit2/blob/93e077cff05639ada919116809d93aaf7d2e6e5d/README.md"
      },
      {
        "title": "RViz quick start",
        "url": "https://moveit.picknik.ai/main/doc/tutorials/quickstart_in_rviz/quickstart_in_rviz_tutorial.html"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "ros2-node",
        "c-cpp-sdk",
        "python-sdk"
      ],
      "capabilities": [
        "ros2-arm-motion-planning",
        "inverse-kinematics-solving",
        "3d-scene-collision-checking",
        "rviz-trajectory-preview"
      ],
      "inputs": [
        "3d-mesh-scene",
        "sensor-telemetry",
        "json-yaml"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "linux",
        "docker"
      ],
      "callable_entrypoint": "ros2 launch moveit2_tutorials demo.launch.py",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "moveit/moveit2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzA4OTMzOTM=",
    "stargazers_count": 2189,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:41:00Z",
    "source_url": "https://api.github.com/repos/moveit/moveit2"
  }
}
```

</details>
