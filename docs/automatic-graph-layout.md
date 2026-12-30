# automatic-graph-layout

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/automatic-graph-layout](https://github.com/microsoft/automatic-graph-layout)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1503 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

自动计算图节点位置和边路由，生成关系图布局。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/automatic-graph-layout/blob/06178b7a9909ba97481a9d2a0def486c1f4b250f/README.md)了解技术资料。
- **输入与输出**　源代码 → 图像

### 环境要求

示例使用 .NET + MSAGL。

### 使用限制

节点尺寸会影响布局，绘制前应提供与显示控件一致的尺寸。

### 开始使用

1. 参照 [`AutomaticGraphLayout.dll`](https://github.com/microsoft/automatic-graph-layout/blob/06178b7a9909ba97481a9d2a0def486c1f4b250f/README.md#L14) 核对所需文件和配置。
2. 创建三个节点和两条边，检查自动布局生成的位置与连线路径。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/automatic-graph-layout) 在 2026-12-30T14:30:51Z 记录了 1503 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-27T19:55:14Z · commit](https://github.com/microsoft/automatic-graph-layout/commit/06178b7a9909ba97481a9d2a0def486c1f4b250f)。

本次为文档复核，未安装或运行上游项目。

## English

Compute node positions and route edges to lay out relationship graphs.

### Features

- [Upstream reference](https://github.com/microsoft/automatic-graph-layout/blob/06178b7a9909ba97481a9d2a0def486c1f4b250f/README.md) · documentation
- **Inputs and outputs**　code → images

### Requirements

The example uses .NET + MSAGL.

### Limitations

Node dimensions affect layout. Supply sizes consistent with the rendering control.

### Getting started

1. Open the upstream instructions at [`AutomaticGraphLayout.dll`](https://github.com/microsoft/automatic-graph-layout/blob/06178b7a9909ba97481a9d2a0def486c1f4b250f/README.md#L14) and check the settings for that revision.
2. Create three nodes and two edges and check positions and routing.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/automatic-graph-layout) recorded 1503 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-27T19:55:14Z](https://github.com/microsoft/automatic-graph-layout/commit/06178b7a9909ba97481a9d2a0def486c1f4b250f).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "automatic-graph-layout",
    "name": "automatic-graph-layout",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/automatic-graph-layout",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTE4NTc3NQ==",
    "category": "data",
    "summary": {
      "zh-CN": "自动计算图节点位置和边路由，生成关系图布局。",
      "en": "Compute node positions and route edges to lay out relationship graphs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "自动计算图节点位置和边路由，生成关系图布局。上游示例或接入说明见 AutomaticGraphLayout.dll。",
        "en": "Compute node positions and route edges to lay out relationship graphs. See AutomaticGraphLayout.dll in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/automatic-graph-layout/blob/06178b7a9909ba97481a9d2a0def486c1f4b250f/README.md#L14"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/automatic-graph-layout/commit/06178b7a9909ba97481a9d2a0def486c1f4b250f",
        "occurred_at": "2026-10-27T19:55:14Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/automatic-graph-layout/blob/06178b7a9909ba97481a9d2a0def486c1f4b250f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/automatic-graph-layout/blob/06178b7a9909ba97481a9d2a0def486c1f4b250f/README.md#L14"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/automatic-graph-layout"
      }
    ],
    "ai_profile": {
      "subdomain": "diagrams-visualization",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "compute-node-positions-route-edges-lay-out-relationship-graphs",
        "data-visualization"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "windows"
      ],
      "constraints": [
        "windows-only"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/automatic-graph-layout",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTE4NTc3NQ==",
    "stargazers_count": 1503,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/automatic-graph-layout"
  }
}
```

</details>
