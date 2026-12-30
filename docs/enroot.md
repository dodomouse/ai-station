# enroot

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/enroot](https://github.com/NVIDIA/enroot)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 1136 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

导入容器镜像并启动用户态运行环境，复用训练依赖和计算工具。

### 环境要求

示例环境为 Linux, Enroot。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/enroot/blob/0bb38105c81234e25ae51029924fe50dbea6a055/README.md)。

### 使用限制

先导入镜像并创建同名容器，宿主机要支持用户与挂载命名空间。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/enroot/blob/0bb38105c81234e25ae51029924fe50dbea6a055/README.md#L17)，按示例准备输入和参数。入口为 `enroot start ubuntu`。
2. 在镜像内查看发行版和挂载目录，退出后核对宿主机环境。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/enroot)于 2026-12-30T14:29:20Z 记录 1136 Star，达到 1,000 Star 的收录门槛。[2026-10-21 的提交](https://github.com/NVIDIA/enroot/commit/0bb38105c81234e25ae51029924fe50dbea6a055)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Import images and start user-space containers to reuse training dependencies and compute tools.

### Requirements

The example uses Linux, Enroot. See the [project guide at the reviewed revision](https://github.com/NVIDIA/enroot/blob/0bb38105c81234e25ae51029924fe50dbea6a055/README.md) for setup details.

### Limitations

Import the image and create the named container first. The host must support user and mount namespaces.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/enroot/blob/0bb38105c81234e25ae51029924fe50dbea6a055/README.md#L17) to prepare the inputs and arguments for `enroot start ubuntu`.
2. Check the distribution and mounts inside the image and inspect the host environment after exit.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/enroot) snapshot at 2026-12-30T14:29:20Z recorded 1136 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-21](https://github.com/NVIDIA/enroot/commit/0bb38105c81234e25ae51029924fe50dbea6a055) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "enroot",
    "name": "enroot",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/enroot",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTM1MDk4OTY=",
    "category": "operations",
    "summary": {
      "zh-CN": "导入容器镜像并启动用户态运行环境，复用训练依赖和计算工具。",
      "en": "Import images and start user-space containers to reuse training dependencies and compute tools."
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
        "zh-CN": "导入容器镜像并启动用户态运行环境，复用训练依赖和计算工具。",
        "en": "Import images and start user-space containers to reuse training dependencies and compute tools."
      },
      "source_url": "https://github.com/NVIDIA/enroot/blob/0bb38105c81234e25ae51029924fe50dbea6a055/README.md#L17"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/enroot/commit/0bb38105c81234e25ae51029924fe50dbea6a055",
        "occurred_at": "2026-10-21T17:02:32Z",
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
        "url": "https://github.com/NVIDIA/enroot/blob/0bb38105c81234e25ae51029924fe50dbea6a055/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/enroot/blob/0bb38105c81234e25ae51029924fe50dbea6a055/README.md#L17"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/enroot"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "container-image-import",
        "unprivileged-execution"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "enroot start ubuntu",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/enroot",
    "stargazers_count": 1136,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/enroot",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTM1MDk4OTY=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
