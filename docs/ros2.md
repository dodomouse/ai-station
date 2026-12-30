# ROS 2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ros2/ros2](https://github.com/ros2/ros2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6559 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

本仓库的 `ros2.repos` 列出构建 ROS 2 所需的源码仓库和版本。开发者可用 `vcs import` 拉取源码，构建供机器人智能体收发消息的运行环境。

### 主要功能

节点可通过话题传输传感器数据，通过服务发起请求，用动作接口跟踪长时间任务的进度。

### 环境要求

示例采用 Ubuntu 24.04、ROS 2 Jazzy、vcstool、rosdep 和 colcon。按官方源码安装指南配置构建工具和依赖。

### 使用限制

仅克隆主仓库不会安装各组件。清单中部分条目指向可变分支，复现实验时应记录实际提交。

### 开始使用

在新工作区创建 src 目录，运行 `vcs import --input https://raw.githubusercontent.com/ros2/ros2/jazzy/ros2.repos src`。按指南安装依赖并构建后，在两个终端分别加载 `install/local_setup.bash`，运行 `ros2 run demo_nodes_cpp talker` 和 `ros2 run demo_nodes_py listener`，检查消息是否送达。

### 收录与来源

[2026-12-12 · Commit f248de1](https://github.com/ros2/ros2/commit/f248de1fd1c3c2d1807057793df975748bb24e7c) · 将 Cyclone DDS 更新至 releases/11.1.x 分支。 [GitHub API](https://api.github.com/repos/ros2/ros2) 在 2026-12-29T08:41:00Z 记录了 6559 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/ros2/ros2/blob/f248de1fd1c3c2d1807057793df975748bb24e7c/README.md) · [Jazzy source manifest](https://github.com/ros2/ros2/blob/jazzy/ros2.repos) · [Ubuntu source build](https://docs.ros.org/en/jazzy/Installation/Alternatives/Ubuntu-Development-Setup.html)

## English

The `ros2.repos` manifest lists source repositories and revisions for ROS 2. Developers can fetch them with `vcs import` and build a runtime for exchanging messages between robotics agents.

### Features

Nodes stream sensor data over topics, issue requests through services and track longer tasks through actions.

### Requirements

The example uses Ubuntu 24.04, ROS 2 Jazzy, vcstool, rosdep and colcon. Follow the source installation guide to prepare build tools and dependencies.

### Limitations

Cloning the main repository alone leaves the components uninstalled. Some manifest entries track moving branches, so record resolved commits for reproducible experiments.

### Getting started

Create src in a new workspace and run `vcs import --input https://raw.githubusercontent.com/ros2/ros2/jazzy/ros2.repos src`. Install dependencies and build as documented. Source `install/local_setup.bash` in two terminals, run `ros2 run demo_nodes_cpp talker` in one and `ros2 run demo_nodes_py listener` in the other, then check message delivery.

### Review and sources

[2026-12-12 · Commit f248de1](https://github.com/ros2/ros2/commit/f248de1fd1c3c2d1807057793df975748bb24e7c) · Updated Cyclone DDS to the releases/11.1.x branch. The [GitHub API](https://api.github.com/repos/ros2/ros2) snapshot at 2026-12-29T08:41:00Z recorded 6559 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/ros2/ros2/blob/f248de1fd1c3c2d1807057793df975748bb24e7c/README.md) · [Jazzy source manifest](https://github.com/ros2/ros2/blob/jazzy/ros2.repos) · [Ubuntu source build](https://docs.ros.org/en/jazzy/Installation/Alternatives/Ubuntu-Development-Setup.html)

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
    "id": "ros2",
    "name": "ROS 2",
    "repository": "ros2/ros2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTI4NTk0Mg==",
    "category": "development",
    "summary": {
      "zh-CN": "ROS 2 机器人中间件源码清单与分布式运行时，通过 DDS 话题、服务和动作接口连接 C++ 与 Python 的感知、规划和控制节点。",
      "en": "ROS 2 robotics middleware source manifest and distributed runtime connecting C++ and Python perception, planning, and control nodes via DDS topics, services, and actions."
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
        "zh-CN": "本仓库的 `ros2.repos` 列出构建 ROS 2 所需的源码仓库和版本。开发者可用 `vcs import` 拉取源码，构建供机器人智能体收发消息的运行环境。",
        "en": "The `ros2.repos` manifest lists source repositories and revisions for ROS 2. Developers can fetch them with `vcs import` and build a runtime for exchanging messages between robotics agents."
      },
      "source_url": "https://github.com/ros2/ros2/blob/jazzy/ros2.repos"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ros2/ros2/commit/f248de1fd1c3c2d1807057793df975748bb24e7c",
        "occurred_at": "2026-12-12T20:20:13Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "将 Cyclone DDS 更新至 releases/11.1.x 分支。",
          "en": "Updated Cyclone DDS to the releases/11.1.x branch."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/ros2/ros2/blob/f248de1fd1c3c2d1807057793df975748bb24e7c/README.md"
      },
      {
        "title": "Jazzy source manifest",
        "url": "https://github.com/ros2/ros2/blob/jazzy/ros2.repos"
      },
      {
        "title": "Ubuntu source build",
        "url": "https://docs.ros.org/en/jazzy/Installation/Alternatives/Ubuntu-Development-Setup.html"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "ros2-node",
        "cli",
        "c-cpp-sdk",
        "python-sdk"
      ],
      "capabilities": [
        "dds-pubsub-robotics-messaging",
        "robotics-service-action-rpc",
        "multi-repo-workspace-build",
        "distributed-node-orchestration"
      ],
      "inputs": [
        "sensor-telemetry",
        "source-code",
        "json-yaml"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "linux",
        "cross-platform"
      ],
      "callable_entrypoint": "ros2 run",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ros2/ros2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTI4NTk0Mg==",
    "stargazers_count": 6559,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:41:00Z",
    "source_url": "https://api.github.com/repos/ros2/ros2"
  }
}
```

</details>
