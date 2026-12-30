# MMKV

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/MMKV](https://github.com/Tencent/MMKV)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 18784 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

在移动应用中按键保存用户偏好与工具状态，以对应类型读取数据。

### 环境要求

示例环境为 Android, MMKV 2.x。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/MMKV/blob/1d8877f8d3ea4cd010d42a561319f92a9958ec95/README.md)。

### 使用限制

2.x 仅支持 64 位架构，Android API 21 和 22 需用旧版。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/MMKV/blob/1d8877f8d3ea4cd010d42a561319f92a9958ec95/README.md#L68)，按示例准备输入和参数。入口为 `MMKV.initialize`。
2. 写入一条临时记录，按相同键或条件回读，比较值与数据类型。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/MMKV)于 2026-12-30T14:29:14Z 记录 18784 Star，达到 1,000 Star 的收录门槛。[2026-12-17 的提交](https://github.com/Tencent/MMKV/commit/1d8877f8d3ea4cd010d42a561319f92a9958ec95)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Persist app preferences and tool state as typed key-value pairs on mobile devices.

### Requirements

The example uses Android, MMKV 2.x. See the [project guide at the reviewed revision](https://github.com/Tencent/MMKV/blob/1d8877f8d3ea4cd010d42a561319f92a9958ec95/README.md) for setup details.

### Limitations

Version 2.x requires 64-bit hardware. Android API levels 21 and 22 need an older release.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/MMKV/blob/1d8877f8d3ea4cd010d42a561319f92a9958ec95/README.md#L68) to prepare the inputs and arguments for `MMKV.initialize`.
2. Write a temporary record and read it back with the same key or predicate. Compare both value and type.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/MMKV) snapshot at 2026-12-30T14:29:14Z recorded 18784 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-17](https://github.com/Tencent/MMKV/commit/1d8877f8d3ea4cd010d42a561319f92a9958ec95) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "mmkv",
    "name": "MMKV",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/MMKV",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDkxMTE4MTM=",
    "category": "data",
    "summary": {
      "zh-CN": "在移动应用中按键保存用户偏好与工具状态，以对应类型读取数据。",
      "en": "Persist app preferences and tool state as typed key-value pairs on mobile devices."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在移动应用中按键保存用户偏好与工具状态，以对应类型读取数据。",
        "en": "Persist app preferences and tool state as typed key-value pairs on mobile devices."
      },
      "source_url": "https://github.com/Tencent/MMKV/blob/1d8877f8d3ea4cd010d42a561319f92a9958ec95/README.md#L68"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/MMKV/commit/1d8877f8d3ea4cd010d42a561319f92a9958ec95",
        "occurred_at": "2026-12-17T07:30:13Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent/MMKV/blob/1d8877f8d3ea4cd010d42a561319f92a9958ec95/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/MMKV/blob/1d8877f8d3ea4cd010d42a561319f92a9958ec95/README.md#L68"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/MMKV"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "mobile-key-value-storage",
        "typed-values"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "android",
        "ios"
      ],
      "callable_entrypoint": "MMKV.initialize",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/MMKV",
    "stargazers_count": 18784,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/MMKV",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDkxMTE4MTM=",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
