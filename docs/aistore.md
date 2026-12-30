# aistore

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/aistore](https://github.com/NVIDIA/aistore)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1989 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

面向训练数据集存储对象和分片，按对象名读取文件、归档成员或指定字节范围。

### 环境要求

示例环境为 AIStore, AIS CLI。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/aistore/blob/68b447bd7685794a88c7315ca00f028eb1648f09/README.md)。

### 使用限制

需要可访问的 AIS 集群和存储桶，读取远程对象还取决于对应的后端权限。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/aistore/blob/68b447bd7685794a88c7315ca00f028eb1648f09/docs/cli/object.md#L66)，按示例准备输入和参数。入口为 `ais get`。
2. 先读回一个已知对象，核对长度和内容，再测试批量读取。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/aistore)于 2026-12-30T14:29:20Z 记录 1989 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/aistore/commit/68b447bd7685794a88c7315ca00f028eb1648f09)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Store training data as objects and shards and retrieve files, archive members or byte ranges by key.

### Requirements

The example uses AIStore, AIS CLI. See the [project guide at the reviewed revision](https://github.com/NVIDIA/aistore/blob/68b447bd7685794a88c7315ca00f028eb1648f09/README.md) for setup details.

### Limitations

Use a reachable AIS cluster and bucket. Remote objects also require access to the backing store.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/aistore/blob/68b447bd7685794a88c7315ca00f028eb1648f09/docs/cli/object.md#L66) to prepare the inputs and arguments for `ais get`.
2. Read back one known object and check its length and contents before testing batch reads.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/aistore) snapshot at 2026-12-30T14:29:20Z recorded 1989 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/aistore/commit/68b447bd7685794a88c7315ca00f028eb1648f09) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "aistore",
    "name": "aistore",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/aistore",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTQxODU0Mzc=",
    "category": "data",
    "summary": {
      "zh-CN": "面向训练数据集存储对象和分片，按对象名读取文件、归档成员或指定字节范围。",
      "en": "Store training data as objects and shards and retrieve files, archive members or byte ranges by key."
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
        "zh-CN": "面向训练数据集存储对象和分片，按对象名读取文件、归档成员或指定字节范围。",
        "en": "Store training data as objects and shards and retrieve files, archive members or byte ranges by key."
      },
      "source_url": "https://github.com/NVIDIA/aistore/blob/68b447bd7685794a88c7315ca00f028eb1648f09/docs/cli/object.md#L66"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/aistore/commit/68b447bd7685794a88c7315ca00f028eb1648f09",
        "occurred_at": "2026-12-30T00:36:42Z",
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
        "url": "https://github.com/NVIDIA/aistore/blob/68b447bd7685794a88c7315ca00f028eb1648f09/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/aistore/blob/68b447bd7685794a88c7315ca00f028eb1648f09/docs/cli/object.md#L66"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/aistore"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "object-retrieval",
        "dataset-sharding"
      ],
      "inputs": [
        "url-webpage"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "ais get",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/aistore",
    "stargazers_count": 1989,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/aistore",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTQxODU0Mzc=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
