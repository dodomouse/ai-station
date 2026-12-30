# cuda-tile

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cuda-tile](https://github.com/NVIDIA/cuda-tile)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1073 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用 MLIR 表示分块 GPU 运算，验证 CUDA Tile 方言和二进制格式的转换。

### 环境要求

示例环境为 CMake, Ninja, LLVM, MLIR。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cuda-tile/blob/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7/README.md)。

### 使用限制

LLVM 接口变化会影响构建，需按版本表配对具体修订。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cuda-tile/blob/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7/README.md#L65)，按示例准备输入和参数。入口为 `cmake --build build --target check-cuda-tile`。
2. 检查测试结果并对照版本表排除 LLVM 接口不匹配。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cuda-tile)于 2026-12-30T14:29:20Z 记录 1073 Star，达到 1,000 Star 的收录门槛。[2026-12-02 的提交](https://github.com/NVIDIA/cuda-tile/commit/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Represent tiled GPU operations in MLIR and test conversions between the CUDA Tile dialect and its binary format.

### Requirements

The example uses CMake, Ninja, LLVM, MLIR. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cuda-tile/blob/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7/README.md) for setup details.

### Limitations

LLVM interface changes affect the build. Pair revisions using the compatibility table.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cuda-tile/blob/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7/README.md#L65) to prepare the inputs and arguments for `cmake --build build --target check-cuda-tile`.
2. Inspect test results and use the compatibility table to rule out LLVM interface mismatches.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cuda-tile) snapshot at 2026-12-30T14:29:20Z recorded 1073 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-02](https://github.com/NVIDIA/cuda-tile/commit/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "cuda-tile",
    "name": "cuda-tile",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cuda-tile",
    "repo_node_id": "R_kgDOQP9QDQ",
    "category": "development",
    "summary": {
      "zh-CN": "用 MLIR 表示分块 GPU 运算，验证 CUDA Tile 方言和二进制格式的转换。",
      "en": "Represent tiled GPU operations in MLIR and test conversions between the CUDA Tile dialect and its binary format."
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
        "zh-CN": "用 MLIR 表示分块 GPU 运算，验证 CUDA Tile 方言和二进制格式的转换。",
        "en": "Represent tiled GPU operations in MLIR and test conversions between the CUDA Tile dialect and its binary format."
      },
      "source_url": "https://github.com/NVIDIA/cuda-tile/blob/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7/README.md#L65"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cuda-tile/commit/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7",
        "occurred_at": "2026-12-02T18:10:42Z",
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
        "url": "https://github.com/NVIDIA/cuda-tile/blob/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cuda-tile/blob/5c968ec85981ef5d2786eb2e75109d8f4d26cdc7/README.md#L65"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cuda-tile"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk",
        "cli"
      ],
      "capabilities": [
        "compiler-ir",
        "tile-optimization"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "cmake --build build --target check-cuda-tile",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cuda-tile",
    "stargazers_count": 1073,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cuda-tile",
    "repo_node_id": "R_kgDOQP9QDQ",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
