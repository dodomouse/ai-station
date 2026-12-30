# gpu-operator

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/gpu-operator](https://github.com/NVIDIA/gpu-operator)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 3024 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

由 Kubernetes 控制器协调 GPU 驱动、设备插件和运行时的部署。

### 环境要求

示例环境为 Kubernetes, Helm, nvidia/gpu-operator。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/gpu-operator/blob/e54aec53e2fce0e8958866ec5e282b8e6ded45b5/README.md)。

### 使用限制

需先核对集群前提并添加 NVIDIA Helm 仓库，安装指令还需指定图表名。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/gpu-operator/blob/e54aec53e2fce0e8958866ec5e282b8e6ded45b5/README.md#L35)，按示例准备输入和参数。入口为 `helm install --wait --generate-name`。
2. 在隔离环境运行最小示例，核对资源可见性与服务日志。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/gpu-operator)于 2026-12-30T14:29:20Z 记录 3024 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/gpu-operator/commit/e54aec53e2fce0e8958866ec5e282b8e6ded45b5)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Coordinate GPU driver, runtime and device plugin deployments through a Kubernetes operator.

### Requirements

The example uses Kubernetes, Helm, nvidia/gpu-operator. See the [project guide at the reviewed revision](https://github.com/NVIDIA/gpu-operator/blob/e54aec53e2fce0e8958866ec5e282b8e6ded45b5/README.md) for setup details.

### Limitations

Verify cluster prerequisites and register the NVIDIA Helm repository. Append the chart name to the installation command.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/gpu-operator/blob/e54aec53e2fce0e8958866ec5e282b8e6ded45b5/README.md#L35) to prepare the inputs and arguments for `helm install --wait --generate-name`.
2. Run a minimal example in isolation and verify resource visibility and service logs.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/gpu-operator) snapshot at 2026-12-30T14:29:20Z recorded 3024 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/gpu-operator/commit/e54aec53e2fce0e8958866ec5e282b8e6ded45b5) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gpu-operator",
    "name": "gpu-operator",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/gpu-operator",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzI4MDM2NTU=",
    "category": "operations",
    "summary": {
      "zh-CN": "由 Kubernetes 控制器协调 GPU 驱动、设备插件和运行时的部署。",
      "en": "Coordinate GPU driver, runtime and device plugin deployments through a Kubernetes operator."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "由 Kubernetes 控制器协调 GPU 驱动、设备插件和运行时的部署。",
        "en": "Coordinate GPU driver, runtime and device plugin deployments through a Kubernetes operator."
      },
      "source_url": "https://github.com/NVIDIA/gpu-operator/blob/e54aec53e2fce0e8958866ec5e282b8e6ded45b5/README.md#L35"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/gpu-operator/commit/e54aec53e2fce0e8958866ec5e282b8e6ded45b5",
        "occurred_at": "2026-12-30T03:34:39Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVIDIA/gpu-operator/blob/e54aec53e2fce0e8958866ec5e282b8e6ded45b5/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/gpu-operator/blob/e54aec53e2fce0e8958866ec5e282b8e6ded45b5/README.md#L35"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/gpu-operator"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "cluster-gpu-provisioning",
        "driver-management"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "helm install --wait --generate-name",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/gpu-operator",
    "stargazers_count": 3024,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/gpu-operator",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzI4MDM2NTU=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
