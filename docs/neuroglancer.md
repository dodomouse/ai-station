# neuroglancer

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/neuroglancer](https://github.com/google/neuroglancer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1604 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在浏览器查看大型体数据，通过 Python 集成控制切片与标注。

### 主要功能

- 可从[上游文档](https://github.com/google/neuroglancer/blob/7785746bf23bd05438b27b76a4efe7be4909235c/README.md)了解Web界面、Python接口。
- **输入与输出**　三维场景 → 图像

### 环境要求

示例使用 WebGL + Neuroglancer。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`python/README.md`](https://github.com/google/neuroglancer/blob/7785746bf23bd05438b27b76a4efe7be4909235c/README.md#L32) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/neuroglancer) 在 2026-12-30T14:30:46Z 记录了 1604 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T17:53:07Z · commit](https://github.com/google/neuroglancer/commit/7785746bf23bd05438b27b76a4efe7be4909235c)。

本次为文档复核，未安装或运行上游项目。

## English

View volumetric data in browsers and control slices and annotations from Python.

### Features

- [Upstream reference](https://github.com/google/neuroglancer/blob/7785746bf23bd05438b27b76a4efe7be4909235c/README.md) · web UI, Python SDK
- **Inputs and outputs**　3D scenes → images

### Requirements

The example uses WebGL + Neuroglancer.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`python/README.md`](https://github.com/google/neuroglancer/blob/7785746bf23bd05438b27b76a4efe7be4909235c/README.md#L32) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/neuroglancer) recorded 1604 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T17:53:07Z](https://github.com/google/neuroglancer/commit/7785746bf23bd05438b27b76a4efe7be4909235c).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "neuroglancer",
    "name": "neuroglancer",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/neuroglancer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTc5ODM1NQ==",
    "category": "media",
    "summary": {
      "zh-CN": "在浏览器查看大型体数据，通过 Python 集成控制切片与标注。",
      "en": "View volumetric data in browsers and control slices and annotations from Python."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在浏览器查看大型体数据，通过 Python 集成控制切片与标注。上游示例或接入说明见 python/README.md。",
        "en": "View volumetric data in browsers and control slices and annotations from Python. See python/README.md in the upstream reference."
      },
      "source_url": "https://github.com/google/neuroglancer/blob/7785746bf23bd05438b27b76a4efe7be4909235c/README.md#L32"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/neuroglancer/commit/7785746bf23bd05438b27b76a4efe7be4909235c",
        "occurred_at": "2026-12-21T17:53:07Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/neuroglancer/blob/7785746bf23bd05438b27b76a4efe7be4909235c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/neuroglancer/blob/7785746bf23bd05438b27b76a4efe7be4909235c/README.md#L32"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/neuroglancer"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "web-ui",
        "python-sdk"
      ],
      "capabilities": [
        "view-volumetric-data-browsers-control-slices-annotations-python",
        "graphics-processing"
      ],
      "inputs": [
        "3d-mesh-scene"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/neuroglancer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTc5ODM1NQ==",
    "stargazers_count": 1604,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/neuroglancer"
  }
}
```

</details>
