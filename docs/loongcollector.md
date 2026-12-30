# loongcollector

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/loongcollector](https://github.com/alibaba/loongcollector)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 2230 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

汇集应用日志、指标和追踪记录，用插件过滤并转发推理服务的运行数据。

### 环境要求

示例环境为 Docker, Go 1.26.12+, Make。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/loongcollector/blob/c0d83b721b6bab406860643dbf1b608fe6f7fc1c/README.md)。

### 使用限制

构建镜像后还要选定采集路径与输出插件，只挂载允许采集的目录。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/loongcollector/blob/c0d83b721b6bab406860643dbf1b608fe6f7fc1c/README.md#L148)，按示例准备输入和参数。入口为 `make docker`。
2. 检查镜像构建结果，用测试日志核对采集时间和目标端记录。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/loongcollector)于 2026-12-30T14:29:16Z 记录 2230 Star，达到 1,000 Star 的收录门槛。[2026-12-18 的提交](https://github.com/alibaba/loongcollector/commit/c0d83b721b6bab406860643dbf1b608fe6f7fc1c)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Collect logs, metrics and traces and forward filtered inference telemetry through plugins.

### Requirements

The example uses Docker, Go 1.26.12+, Make. See the [project guide at the reviewed revision](https://github.com/alibaba/loongcollector/blob/c0d83b721b6bab406860643dbf1b608fe6f7fc1c/README.md) for setup details.

### Limitations

Choose input paths and an output plugin after building. Mount only directories approved for collection.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/loongcollector/blob/c0d83b721b6bab406860643dbf1b608fe6f7fc1c/README.md#L148) to prepare the inputs and arguments for `make docker`.
2. Check the image build and compare timestamps in test logs with records at the destination.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/loongcollector) snapshot at 2026-12-30T14:29:16Z recorded 2230 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-18](https://github.com/alibaba/loongcollector/commit/c0d83b721b6bab406860643dbf1b608fe6f7fc1c) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "loongcollector",
    "name": "loongcollector",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/loongcollector",
    "repo_node_id": "R_kgDOGWD29Q",
    "category": "operations",
    "summary": {
      "zh-CN": "汇集应用日志、指标和追踪记录，用插件过滤并转发推理服务的运行数据。",
      "en": "Collect logs, metrics and traces and forward filtered inference telemetry through plugins."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "汇集应用日志、指标和追踪记录，用插件过滤并转发推理服务的运行数据。",
        "en": "Collect logs, metrics and traces and forward filtered inference telemetry through plugins."
      },
      "source_url": "https://github.com/alibaba/loongcollector/blob/c0d83b721b6bab406860643dbf1b608fe6f7fc1c/README.md#L148"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/loongcollector/commit/c0d83b721b6bab406860643dbf1b608fe6f7fc1c",
        "occurred_at": "2026-12-18T03:17:20Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/alibaba/loongcollector/blob/c0d83b721b6bab406860643dbf1b608fe6f7fc1c/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/loongcollector/blob/c0d83b721b6bab406860643dbf1b608fe6f7fc1c/README.md#L148"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/loongcollector"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "docker-service"
      ],
      "capabilities": [
        "telemetry-collection",
        "log-processing"
      ],
      "inputs": [
        "system-metrics"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "docker"
      ],
      "callable_entrypoint": "make docker",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/loongcollector",
    "stargazers_count": 2230,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/loongcollector",
    "repo_node_id": "R_kgDOGWD29Q",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
