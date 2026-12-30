# draco

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/draco](https://github.com/google/draco)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 7609 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

压缩三维网格和点云，生成便于传输的 Draco 文件。

### 主要功能

- 可从[上游文档](https://github.com/google/draco/blob/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21/README.md)了解命令行、C/C++接口。
- **输入与输出**　三维场景 / 点云 → 二进制文件

### 环境要求

示例使用 C++ + Draco。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`./draco_encoder -i testdata/bun_zipper.ply -o out.drc`](https://github.com/google/draco/blob/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21/README.md#L304) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/draco) 在 2026-12-30T14:29:23Z 记录了 7609 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-16T19:45:46Z · commit](https://github.com/google/draco/commit/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21)。

本次为文档复核，未安装或运行上游项目。

## English

Compress meshes and point clouds into portable Draco files.

### Features

- [Upstream reference](https://github.com/google/draco/blob/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21/README.md) · CLI, C/C++ SDK
- **Inputs and outputs**　3D scenes / point clouds → binaries

### Requirements

The example uses C++ + Draco.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`./draco_encoder -i testdata/bun_zipper.ply -o out.drc`](https://github.com/google/draco/blob/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21/README.md#L304) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/draco) recorded 7609 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-16T19:45:46Z](https://github.com/google/draco/commit/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "draco",
    "name": "draco",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/draco",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3NTY2MjM4Nw==",
    "category": "media",
    "summary": {
      "zh-CN": "压缩三维网格和点云，生成便于传输的 Draco 文件。",
      "en": "Compress meshes and point clouds into portable Draco files."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "压缩三维网格和点云，生成便于传输的 Draco 文件。上游示例或接入说明见 ./draco_encoder -i testdata/bun_zipper.ply -o out.drc。",
        "en": "Compress meshes and point clouds into portable Draco files. See ./draco_encoder -i testdata/bun_zipper.ply -o out.drc in the upstream reference."
      },
      "source_url": "https://github.com/google/draco/blob/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21/README.md#L304"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/draco/commit/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21",
        "occurred_at": "2026-11-16T19:45:46Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/draco/blob/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/draco/blob/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21/README.md#L304"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/draco"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "compress-meshes-point-clouds-portable-draco-files",
        "graphics-processing"
      ],
      "inputs": [
        "3d-mesh-scene",
        "point-cloud"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "./draco_encoder -i testdata/bun_zipper.ply -o out.drc"
    }
  },
  "snapshot": {
    "full_name": "google/draco",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3NTY2MjM4Nw==",
    "stargazers_count": 7609,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/draco"
  }
}
```

</details>
