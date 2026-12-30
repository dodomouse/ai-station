# cccl

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cccl](https://github.com/NVIDIA/cccl)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2625 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用块级归约和设备容器并行求和，对照 Thrust 验证自定义 CUDA 内核。

### 环境要求

示例环境为 CUDA C++, CUB, Thrust。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cccl/blob/3f18f3830da3be652f15ed4882cffccf7922ec3b/README.md)。

### 使用限制

块级归约需为各线程块准备临时存储，线程数要与模板参数匹配。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cccl/blob/3f18f3830da3be652f15ed4882cffccf7922ec3b/README.md#L66)，按示例准备输入和参数。入口为 `BlockReduce(temp_storage).Sum`。
2. 将自定义内核的求和结果与示例中的 Thrust 结果比对。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cccl)于 2026-12-30T14:29:20Z 记录 2625 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/cccl/commit/3f18f3830da3be652f15ed4882cffccf7922ec3b)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Reduce values in parallel with block primitives and device containers and verify a custom kernel against Thrust.

### Requirements

The example uses CUDA C++, CUB, Thrust. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cccl/blob/3f18f3830da3be652f15ed4882cffccf7922ec3b/README.md) for setup details.

### Limitations

Allocate temporary storage per block and match the thread count to the template parameter.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cccl/blob/3f18f3830da3be652f15ed4882cffccf7922ec3b/README.md#L66) to prepare the inputs and arguments for `BlockReduce(temp_storage).Sum`.
2. Compare the kernel result with the Thrust sum in the example.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cccl) snapshot at 2026-12-30T14:29:20Z recorded 2625 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/cccl/commit/3f18f3830da3be652f15ed4882cffccf7922ec3b) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "cccl",
    "name": "cccl",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cccl",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTY0MTY3NjE=",
    "category": "development",
    "summary": {
      "zh-CN": "用块级归约和设备容器并行求和，对照 Thrust 验证自定义 CUDA 内核。",
      "en": "Reduce values in parallel with block primitives and device containers and verify a custom kernel against Thrust."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用块级归约和设备容器并行求和，对照 Thrust 验证自定义 CUDA 内核。",
        "en": "Reduce values in parallel with block primitives and device containers and verify a custom kernel against Thrust."
      },
      "source_url": "https://github.com/NVIDIA/cccl/blob/3f18f3830da3be652f15ed4882cffccf7922ec3b/README.md#L66"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cccl/commit/3f18f3830da3be652f15ed4882cffccf7922ec3b",
        "occurred_at": "2026-12-30T08:38:42Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVIDIA/cccl/blob/3f18f3830da3be652f15ed4882cffccf7922ec3b/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cccl/blob/3f18f3830da3be652f15ed4882cffccf7922ec3b/README.md#L66"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cccl"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "parallel-reduction",
        "device-containers"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "BlockReduce(temp_storage).Sum",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cccl",
    "stargazers_count": 2625,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cccl",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTY0MTY3NjE=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
