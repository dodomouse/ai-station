# k8s-device-plugin

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/k8s-device-plugin](https://github.com/NVIDIA/k8s-device-plugin)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 3956 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

让 Kubernetes 发现节点上的 GPU，并向容器工作负载分配设备资源。

### 环境要求

示例环境为 Kubernetes, Helm, NVIDIA Container Toolkit。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/k8s-device-plugin/blob/c1969123a5d3b48578b2f624871eed5b0a2273a3/README.md)。

### 使用限制

节点需预先安装驱动与兼容容器运行时，先注册 nvdp Helm 仓库。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/k8s-device-plugin/blob/c1969123a5d3b48578b2f624871eed5b0a2273a3/README.md#L708)，按示例准备输入和参数。入口为 `helm upgrade -i nvdp nvdp/nvidia-device-plugin`。
2. 在隔离环境运行最小示例，核对资源可见性与服务日志。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/k8s-device-plugin)于 2026-12-30T14:29:20Z 记录 3956 Star，达到 1,000 Star 的收录门槛。[2026-12-18 的提交](https://github.com/NVIDIA/k8s-device-plugin/commit/c1969123a5d3b48578b2f624871eed5b0a2273a3)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Advertise GPU resources in Kubernetes and allocate devices to container workloads.

### Requirements

The example uses Kubernetes, Helm, NVIDIA Container Toolkit. See the [project guide at the reviewed revision](https://github.com/NVIDIA/k8s-device-plugin/blob/c1969123a5d3b48578b2f624871eed5b0a2273a3/README.md) for setup details.

### Limitations

Prepare node drivers and a compatible container runtime and register the nvdp Helm repository.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/k8s-device-plugin/blob/c1969123a5d3b48578b2f624871eed5b0a2273a3/README.md#L708) to prepare the inputs and arguments for `helm upgrade -i nvdp nvdp/nvidia-device-plugin`.
2. Run a minimal example in isolation and verify resource visibility and service logs.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/k8s-device-plugin) snapshot at 2026-12-30T14:29:20Z recorded 3956 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-18](https://github.com/NVIDIA/k8s-device-plugin/commit/c1969123a5d3b48578b2f624871eed5b0a2273a3) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "k8s-device-plugin",
    "name": "k8s-device-plugin",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/k8s-device-plugin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDY0NzM2MTM=",
    "category": "operations",
    "summary": {
      "zh-CN": "让 Kubernetes 发现节点上的 GPU，并向容器工作负载分配设备资源。",
      "en": "Advertise GPU resources in Kubernetes and allocate devices to container workloads."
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
        "zh-CN": "让 Kubernetes 发现节点上的 GPU，并向容器工作负载分配设备资源。",
        "en": "Advertise GPU resources in Kubernetes and allocate devices to container workloads."
      },
      "source_url": "https://github.com/NVIDIA/k8s-device-plugin/blob/c1969123a5d3b48578b2f624871eed5b0a2273a3/README.md#L708"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/k8s-device-plugin/commit/c1969123a5d3b48578b2f624871eed5b0a2273a3",
        "occurred_at": "2026-12-18T17:57:27Z",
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
        "url": "https://github.com/NVIDIA/k8s-device-plugin/blob/c1969123a5d3b48578b2f624871eed5b0a2273a3/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/k8s-device-plugin/blob/c1969123a5d3b48578b2f624871eed5b0a2273a3/README.md#L708"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/k8s-device-plugin"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "kubernetes-gpu-scheduling",
        "device-discovery"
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
      "callable_entrypoint": "helm upgrade -i nvdp nvdp/nvidia-device-plugin",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/k8s-device-plugin",
    "stargazers_count": 3956,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/k8s-device-plugin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDY0NzM2MTM=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
