# libnvidia-container

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/libnvidia-container](https://github.com/NVIDIA/libnvidia-container)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 1142 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

为 Linux 容器运行时配置 NVIDIA 设备与驱动库，按需提供 GPU 计算能力。

### 环境要求

示例环境为 GNU/Linux, libnvidia-container-tools。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/libnvidia-container/blob/ae551ac1b6996c1449d88501ca12f7b1ab23769c/README.md)。

### 使用限制

低层配置示例涉及挂载和设备权限，需使用隔离的容器根目录。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/libnvidia-container/blob/ae551ac1b6996c1449d88501ca12f7b1ab23769c/README.md#L68)，按示例准备输入和参数。入口为 `nvidia-container-cli`。
2. 在隔离环境运行最小示例，核对资源可见性与服务日志。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/libnvidia-container)于 2026-12-30T14:29:20Z 记录 1142 Star，达到 1,000 Star 的收录门槛。[2026-12-13 的提交](https://github.com/NVIDIA/libnvidia-container/commit/ae551ac1b6996c1449d88501ca12f7b1ab23769c)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Configure NVIDIA devices and driver libraries for GPU workloads in Linux containers.

### Requirements

The example uses GNU/Linux, libnvidia-container-tools. See the [project guide at the reviewed revision](https://github.com/NVIDIA/libnvidia-container/blob/ae551ac1b6996c1449d88501ca12f7b1ab23769c/README.md) for setup details.

### Limitations

The low-level example changes mounts and device access. Use an isolated container root.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/libnvidia-container/blob/ae551ac1b6996c1449d88501ca12f7b1ab23769c/README.md#L68) to prepare the inputs and arguments for `nvidia-container-cli`.
2. Run a minimal example in isolation and verify resource visibility and service logs.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/libnvidia-container) snapshot at 2026-12-30T14:29:20Z recorded 1142 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-13](https://github.com/NVIDIA/libnvidia-container/commit/ae551ac1b6996c1449d88501ca12f7b1ab23769c) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:52:12Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "libnvidia-container",
    "name": "libnvidia-container",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/libnvidia-container",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4ODMxMTE5Nw==",
    "category": "operations",
    "summary": {
      "zh-CN": "为 Linux 容器运行时配置 NVIDIA 设备与驱动库，按需提供 GPU 计算能力。",
      "en": "Configure NVIDIA devices and driver libraries for GPU workloads in Linux containers."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:52:12Z",
        "en": "2026-12-30T14:52:12Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 Linux 容器运行时配置 NVIDIA 设备与驱动库，按需提供 GPU 计算能力。",
        "en": "Configure NVIDIA devices and driver libraries for GPU workloads in Linux containers."
      },
      "source_url": "https://github.com/NVIDIA/libnvidia-container/blob/ae551ac1b6996c1449d88501ca12f7b1ab23769c/README.md#L68"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/libnvidia-container/commit/ae551ac1b6996c1449d88501ca12f7b1ab23769c",
        "occurred_at": "2026-12-13T17:52:04Z",
        "reviewed_at": "2026-12-30T14:52:12Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/NVIDIA/libnvidia-container/blob/ae551ac1b6996c1449d88501ca12f7b1ab23769c/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/libnvidia-container/blob/ae551ac1b6996c1449d88501ca12f7b1ab23769c/README.md#L68"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/libnvidia-container"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "gpu-device-exposure",
        "container-library"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "nvidia-container-cli",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/libnvidia-container",
    "stargazers_count": 1142,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/libnvidia-container",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4ODMxMTE5Nw==",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
