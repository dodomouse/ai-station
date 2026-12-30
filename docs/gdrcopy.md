# gdrcopy

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/gdrcopy](https://github.com/NVIDIA/gdrcopy)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1455 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

从 CPU 访问映射后的 GPU 缓冲区，测量不同块大小下的双向拷贝性能。

### 环境要求

示例环境为 Linux, CUDA, GDRCopy。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/gdrcopy/blob/0d85ee38d696495592c1d589ab42e021d35cda61/README.md)。

### 使用限制

需要兼容的驱动和内存映射支持，CPU 与显卡的 NUMA 拓扑会影响结果。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/gdrcopy/blob/0d85ee38d696495592c1d589ab42e021d35cda61/README.md#L39)，按示例准备输入和参数。入口为 `gdrcopy_copybw`。
2. 固定输入规模预热测试，记录耗时与吞吐量，再逐步增大输入。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/gdrcopy)于 2026-12-30T14:29:20Z 记录 1455 Star，达到 1,000 Star 的收录门槛。[2026-11-17 的提交](https://github.com/NVIDIA/gdrcopy/commit/0d85ee38d696495592c1d589ab42e021d35cda61)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Access mapped GPU buffers from the CPU and benchmark bidirectional copies across block sizes.

### Requirements

The example uses Linux, CUDA, GDRCopy. See the [project guide at the reviewed revision](https://github.com/NVIDIA/gdrcopy/blob/0d85ee38d696495592c1d589ab42e021d35cda61/README.md) for setup details.

### Limitations

Check driver and mapping support. CPU and GPU placement across NUMA nodes can affect results.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/gdrcopy/blob/0d85ee38d696495592c1d589ab42e021d35cda61/README.md#L39) to prepare the inputs and arguments for `gdrcopy_copybw`.
2. Warm up with a fixed input size and record time and throughput before increasing the workload.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/gdrcopy) snapshot at 2026-12-30T14:29:20Z recorded 1455 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-17](https://github.com/NVIDIA/gdrcopy/commit/0d85ee38d696495592c1d589ab42e021d35cda61) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "gdrcopy",
    "name": "gdrcopy",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/gdrcopy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzczNDIxOQ==",
    "category": "development",
    "summary": {
      "zh-CN": "从 CPU 访问映射后的 GPU 缓冲区，测量不同块大小下的双向拷贝性能。",
      "en": "Access mapped GPU buffers from the CPU and benchmark bidirectional copies across block sizes."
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
        "zh-CN": "从 CPU 访问映射后的 GPU 缓冲区，测量不同块大小下的双向拷贝性能。",
        "en": "Access mapped GPU buffers from the CPU and benchmark bidirectional copies across block sizes."
      },
      "source_url": "https://github.com/NVIDIA/gdrcopy/blob/0d85ee38d696495592c1d589ab42e021d35cda61/README.md#L39"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/gdrcopy/commit/0d85ee38d696495592c1d589ab42e021d35cda61",
        "occurred_at": "2026-11-17T02:14:10Z",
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
        "url": "https://github.com/NVIDIA/gdrcopy/blob/0d85ee38d696495592c1d589ab42e021d35cda61/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/gdrcopy/blob/0d85ee38d696495592c1d589ab42e021d35cda61/README.md#L39"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/gdrcopy"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk",
        "cli"
      ],
      "capabilities": [
        "gpu-memory-copy",
        "transfer-benchmarking"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "gdrcopy_copybw",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/gdrcopy",
    "stargazers_count": 1455,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/gdrcopy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzczNDIxOQ==",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
