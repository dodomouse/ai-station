# deepops

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/deepops](https://github.com/NVIDIA/deepops)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 1504 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用 Ansible 为多机 GPU 训练准备 Kubernetes 或 Slurm 集群，复用部署角色和配置。

### 环境要求

示例环境为 Linux, Ansible, DeepOps。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/deepops/blob/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b/README.md)。

### 使用限制

此命令会改动清单中的目标节点，仅适用于已核对主机范围的 Kubernetes 部署。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/deepops/blob/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b/docs/k8s-cluster/README.md#L89)，按示例准备输入和参数。入口为 `ansible-playbook -l k8s_cluster playbooks/k8s-cluster.yml`。
2. 在隔离环境运行最小示例，核对资源可见性与服务日志。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/deepops)于 2026-12-30T14:29:20Z 记录 1504 Star，达到 1,000 Star 的收录门槛。[2026-12-26 的提交](https://github.com/NVIDIA/deepops/commit/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Provision Kubernetes or Slurm clusters for GPU training with reusable Ansible roles and configuration.

### Requirements

The example uses Linux, Ansible, DeepOps. See the [project guide at the reviewed revision](https://github.com/NVIDIA/deepops/blob/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b/README.md) for setup details.

### Limitations

This command changes inventory hosts. Review the target list and use it only for the Kubernetes workflow.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/deepops/blob/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b/docs/k8s-cluster/README.md#L89) to prepare the inputs and arguments for `ansible-playbook -l k8s_cluster playbooks/k8s-cluster.yml`.
2. Run a minimal example in isolation and verify resource visibility and service logs.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/deepops) snapshot at 2026-12-30T14:29:20Z recorded 1504 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-26](https://github.com/NVIDIA/deepops/commit/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:50:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "deepops",
    "name": "deepops",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/deepops",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzQ3NzY5NDg=",
    "category": "operations",
    "summary": {
      "zh-CN": "用 Ansible 为多机 GPU 训练准备 Kubernetes 或 Slurm 集群，复用部署角色和配置。",
      "en": "Provision Kubernetes or Slurm clusters for GPU training with reusable Ansible roles and configuration."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:50:51Z",
        "en": "2026-12-30T14:50:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 Ansible 为多机 GPU 训练准备 Kubernetes 或 Slurm 集群，复用部署角色和配置。",
        "en": "Provision Kubernetes or Slurm clusters for GPU training with reusable Ansible roles and configuration."
      },
      "source_url": "https://github.com/NVIDIA/deepops/blob/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b/docs/k8s-cluster/README.md#L89"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/deepops/commit/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b",
        "occurred_at": "2026-12-26T12:56:40Z",
        "reviewed_at": "2026-12-30T14:50:51Z",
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
        "url": "https://github.com/NVIDIA/deepops/blob/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/deepops/blob/20f17f6e4b9d761a44418fa2f08576ef5d1a7c7b/docs/k8s-cluster/README.md#L89"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/deepops"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "gpu-cluster-provisioning",
        "scheduler-deployment"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "ansible-playbook -l k8s_cluster playbooks/k8s-cluster.yml",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/deepops",
    "stargazers_count": 1504,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/deepops",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzQ3NzY5NDg=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
