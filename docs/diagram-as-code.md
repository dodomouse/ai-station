# diagram-as-code

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/diagram-as-code](https://github.com/awslabs/diagram-as-code)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1602 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

把 YAML 基础设施定义渲染成 AWS 架构图，导出 PNG 图片。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/diagram-as-code/blob/8df0cb8d139d8a148c992a940492f678d242416a/README.md)了解命令行。
- **输入与输出**　JSON/YAML → 图像

### 环境要求

示例使用 Go + awsdac。

### 使用限制

图中资源由输入文件定义，需要与实际部署核对。

### 开始使用

1. 参照 [`awsdac examples/alb-ec2.yaml`](https://github.com/awslabs/diagram-as-code/blob/8df0cb8d139d8a148c992a940492f678d242416a/README.md#L60) 核对所需文件和配置。
2. 将示例 YAML 渲染成图片，检查负载均衡器和实例之间的连接。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/diagram-as-code) 在 2026-12-30T14:29:18Z 记录了 1602 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-04T04:04:25Z · commit](https://github.com/awslabs/diagram-as-code/commit/8df0cb8d139d8a148c992a940492f678d242416a)。

本次为文档复核，未安装或运行上游项目。

## English

Render AWS architecture diagrams from YAML and export PNG images.

### Features

- [Upstream reference](https://github.com/awslabs/diagram-as-code/blob/8df0cb8d139d8a148c992a940492f678d242416a/README.md) · CLI
- **Inputs and outputs**　JSON/YAML → images

### Requirements

The example uses Go + awsdac.

### Limitations

Resources come from the input file. Compare the diagram with the actual deployment.

### Getting started

1. Open the upstream instructions at [`awsdac examples/alb-ec2.yaml`](https://github.com/awslabs/diagram-as-code/blob/8df0cb8d139d8a148c992a940492f678d242416a/README.md#L60) and check the settings for that revision.
2. Render the sample YAML and verify connections between the load balancer and instances.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/diagram-as-code) recorded 1602 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-04T04:04:25Z](https://github.com/awslabs/diagram-as-code/commit/8df0cb8d139d8a148c992a940492f678d242416a).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "diagram-as-code",
    "name": "diagram-as-code",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/diagram-as-code",
    "repo_node_id": "R_kgDOLVtCRA",
    "category": "data",
    "summary": {
      "zh-CN": "把 YAML 基础设施定义渲染成 AWS 架构图，导出 PNG 图片。",
      "en": "Render AWS architecture diagrams from YAML and export PNG images."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把 YAML 基础设施定义渲染成 AWS 架构图，导出 PNG 图片。上游示例或接入说明见 awsdac examples/alb-ec2.yaml。",
        "en": "Render AWS architecture diagrams from YAML and export PNG images. See awsdac examples/alb-ec2.yaml in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/diagram-as-code/blob/8df0cb8d139d8a148c992a940492f678d242416a/README.md#L60"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/diagram-as-code/commit/8df0cb8d139d8a148c992a940492f678d242416a",
        "occurred_at": "2026-12-04T04:04:25Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/awslabs/diagram-as-code/blob/8df0cb8d139d8a148c992a940492f678d242416a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/diagram-as-code/blob/8df0cb8d139d8a148c992a940492f678d242416a/README.md#L60"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/diagram-as-code"
      }
    ],
    "ai_profile": {
      "subdomain": "diagrams-visualization",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "render-aws-architecture-diagrams-yaml-export-png-images",
        "data-visualization"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "awsdac examples/alb-ec2.yaml"
    }
  },
  "snapshot": {
    "full_name": "awslabs/diagram-as-code",
    "repo_node_id": "R_kgDOLVtCRA",
    "stargazers_count": 1602,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/diagram-as-code"
  }
}
```

</details>
