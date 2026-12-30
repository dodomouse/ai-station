# nvidia-container-toolkit

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/nvidia-container-toolkit](https://github.com/NVIDIA/nvidia-container-toolkit)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 4698 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

为容器引擎接入 NVIDIA 运行时，预览 GPU 工作负载所需的配置变更。

### 环境要求

示例环境为 Linux, NVIDIA Container Toolkit, Docker。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/nvidia-container-toolkit/blob/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b/README.md)。

### 使用限制

宿主机需要 NVIDIA 驱动，预览模式不会将配置写入磁盘。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/nvidia-container-toolkit/blob/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b/cmd/nvidia-ctk/runtime/configure/configure.go#L104)，按示例准备输入和参数。入口为 `nvidia-ctk runtime configure --dry-run`。
2. 审阅预览中的目标引擎和配置路径，确认与容器服务一致。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/nvidia-container-toolkit)于 2026-12-30T14:29:20Z 记录 4698 Star，达到 1,000 Star 的收录门槛。[2026-12-16 的提交](https://github.com/NVIDIA/nvidia-container-toolkit/commit/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Integrate the NVIDIA runtime with container engines and preview configuration changes for GPU workloads.

### Requirements

The example uses Linux, NVIDIA Container Toolkit, Docker. See the [project guide at the reviewed revision](https://github.com/NVIDIA/nvidia-container-toolkit/blob/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b/README.md) for setup details.

### Limitations

Install the host NVIDIA driver. Dry-run mode leaves runtime configuration files unchanged.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/nvidia-container-toolkit/blob/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b/cmd/nvidia-ctk/runtime/configure/configure.go#L104) to prepare the inputs and arguments for `nvidia-ctk runtime configure --dry-run`.
2. Check that the preview targets the correct engine and configuration path.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/nvidia-container-toolkit) snapshot at 2026-12-30T14:29:20Z recorded 4698 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-16](https://github.com/NVIDIA/nvidia-container-toolkit/commit/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "nvidia-container-toolkit",
    "name": "nvidia-container-toolkit",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/nvidia-container-toolkit",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjE3NzgzNjg=",
    "category": "operations",
    "summary": {
      "zh-CN": "为容器引擎接入 NVIDIA 运行时，预览 GPU 工作负载所需的配置变更。",
      "en": "Integrate the NVIDIA runtime with container engines and preview configuration changes for GPU workloads."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:50Z",
        "en": "2026-12-30T14:46:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为容器引擎接入 NVIDIA 运行时，预览 GPU 工作负载所需的配置变更。",
        "en": "Integrate the NVIDIA runtime with container engines and preview configuration changes for GPU workloads."
      },
      "source_url": "https://github.com/NVIDIA/nvidia-container-toolkit/blob/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b/cmd/nvidia-ctk/runtime/configure/configure.go#L104"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/nvidia-container-toolkit/commit/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b",
        "occurred_at": "2026-12-16T23:25:50Z",
        "reviewed_at": "2026-12-30T14:46:50Z",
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
        "url": "https://github.com/NVIDIA/nvidia-container-toolkit/blob/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/nvidia-container-toolkit/blob/ff29e97a55e63ee3a8ac2775ef43ad0e7147f90b/cmd/nvidia-ctk/runtime/configure/configure.go#L104"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/nvidia-container-toolkit"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "gpu-container-runtime",
        "runtime-configuration"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "nvidia-ctk runtime configure --dry-run",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/nvidia-container-toolkit",
    "stargazers_count": 4698,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/nvidia-container-toolkit",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjE3NzgzNjg=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
