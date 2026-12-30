# shaderc

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/shaderc](https://github.com/google/shaderc)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2219 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

从命令行或库编译 GLSL 与 HLSL，生成 SPIR-V 字节码。

### 主要功能

- 可从[上游文档](https://github.com/google/shaderc/blob/3a6c74a0bd91523d55f9b7a134a5e87a353743c1/README.md)了解命令行、C/C++接口。
- **输入与输出**　源代码 → 二进制文件

### 环境要求

示例使用 Vulkan SDK + shaderc。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`glslc`](https://github.com/google/shaderc/blob/3a6c74a0bd91523d55f9b7a134a5e87a353743c1/README.md#L6) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/shaderc) 在 2026-12-30T14:30:46Z 记录了 2219 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T19:06:20Z · commit](https://github.com/google/shaderc/commit/3a6c74a0bd91523d55f9b7a134a5e87a353743c1)。

本次为文档复核，未安装或运行上游项目。

## English

Compile GLSL and HLSL shaders into SPIR-V through a CLI or library.

### Features

- [Upstream reference](https://github.com/google/shaderc/blob/3a6c74a0bd91523d55f9b7a134a5e87a353743c1/README.md) · CLI, C/C++ SDK
- **Inputs and outputs**　code → binaries

### Requirements

The example uses Vulkan SDK + shaderc.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`glslc`](https://github.com/google/shaderc/blob/3a6c74a0bd91523d55f9b7a134a5e87a353743c1/README.md#L6) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/shaderc) recorded 2219 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T19:06:20Z](https://github.com/google/shaderc/commit/3a6c74a0bd91523d55f9b7a134a5e87a353743c1).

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
    "id": "shaderc",
    "name": "shaderc",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/shaderc",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDI3NzEzMw==",
    "category": "development",
    "summary": {
      "zh-CN": "从命令行或库编译 GLSL 与 HLSL，生成 SPIR-V 字节码。",
      "en": "Compile GLSL and HLSL shaders into SPIR-V through a CLI or library."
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
        "zh-CN": "从命令行或库编译 GLSL 与 HLSL，生成 SPIR-V 字节码。上游示例或接入说明见 glslc。",
        "en": "Compile GLSL and HLSL shaders into SPIR-V through a CLI or library. See glslc in the upstream reference."
      },
      "source_url": "https://github.com/google/shaderc/blob/3a6c74a0bd91523d55f9b7a134a5e87a353743c1/README.md#L6"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/shaderc/commit/3a6c74a0bd91523d55f9b7a134a5e87a353743c1",
        "occurred_at": "2026-12-22T19:06:20Z",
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
        "url": "https://github.com/google/shaderc/blob/3a6c74a0bd91523d55f9b7a134a5e87a353743c1/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/shaderc/blob/3a6c74a0bd91523d55f9b7a134a5e87a353743c1/README.md#L6"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/shaderc"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "compile-glsl-hlsl-shaders-spir-v-through-cli-or-library",
        "developer-tooling"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/shaderc",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDI3NzEzMw==",
    "stargazers_count": 2219,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/shaderc"
  }
}
```

</details>
