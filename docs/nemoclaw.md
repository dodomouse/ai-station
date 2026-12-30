# NemoClaw

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/NemoClaw](https://github.com/NVIDIA/NemoClaw)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 23353 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用 YAML 声明智能体沙箱、模型端点与运行策略，在部署前检查变更计划。

### 环境要求

示例环境为 Docker, NemoClaw Agent Configs。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/NemoClaw/blob/fdd887ab0deb0bf83cedee2a24ea709f432d0fec/README.md)。

### 使用限制

需准备部署文件与状态目录，v0 用户应在独立环境评估新配置。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/NemoClaw/blob/fdd887ab0deb0bf83cedee2a24ea709f432d0fec/examples/README.md#L65)，按示例准备输入和参数。入口为 `nemoclaw plan`。
2. 从单智能体配置开始，检查计划中的镜像、模型端点与挂载目录，无需实际部署。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/NemoClaw)于 2026-12-30T14:29:20Z 记录 23353 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/NemoClaw/commit/fdd887ab0deb0bf83cedee2a24ea709f432d0fec)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Declare sandboxed agents, model endpoints and policies in YAML and preview deployment changes.

### Requirements

The example uses Docker, NemoClaw Agent Configs. See the [project guide at the reviewed revision](https://github.com/NVIDIA/NemoClaw/blob/fdd887ab0deb0bf83cedee2a24ea709f432d0fec/README.md) for setup details.

### Limitations

Provide a deployment file and state directory. Evaluate the new configuration separately from v0 deployments.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/NemoClaw/blob/fdd887ab0deb0bf83cedee2a24ea709f432d0fec/examples/README.md#L65) to prepare the inputs and arguments for `nemoclaw plan`.
2. Start with one agent and inspect images, model endpoints and mounts in the plan before deploying.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/NemoClaw) snapshot at 2026-12-30T14:29:20Z recorded 23353 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/NemoClaw/commit/fdd887ab0deb0bf83cedee2a24ea709f432d0fec) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "nemoclaw",
    "name": "NemoClaw",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/NemoClaw",
    "repo_node_id": "R_kgDORnw8lA",
    "category": "operations",
    "summary": {
      "zh-CN": "用 YAML 声明智能体沙箱、模型端点与运行策略，在部署前检查变更计划。",
      "en": "Declare sandboxed agents, model endpoints and policies in YAML and preview deployment changes."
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
        "zh-CN": "用 YAML 声明智能体沙箱、模型端点与运行策略，在部署前检查变更计划。",
        "en": "Declare sandboxed agents, model endpoints and policies in YAML and preview deployment changes."
      },
      "source_url": "https://github.com/NVIDIA/NemoClaw/blob/fdd887ab0deb0bf83cedee2a24ea709f432d0fec/examples/README.md#L65"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/NemoClaw/commit/fdd887ab0deb0bf83cedee2a24ea709f432d0fec",
        "occurred_at": "2026-12-30T10:13:55Z",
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
        "url": "https://github.com/NVIDIA/NemoClaw/blob/fdd887ab0deb0bf83cedee2a24ea709f432d0fec/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/NemoClaw/blob/fdd887ab0deb0bf83cedee2a24ea709f432d0fec/examples/README.md#L65"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/NemoClaw"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "agent-sandboxing",
        "deployment-planning"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "docker"
      ],
      "callable_entrypoint": "nemoclaw plan",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/NemoClaw",
    "stargazers_count": 23353,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/NemoClaw",
    "repo_node_id": "R_kgDORnw8lA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
