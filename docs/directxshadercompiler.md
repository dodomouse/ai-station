# DirectXShaderCompiler

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/DirectXShaderCompiler](https://github.com/microsoft/DirectXShaderCompiler)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3730 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

编译 HLSL 着色器，为 DirectX 或 Vulkan 生成二进制程序。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/DirectXShaderCompiler/blob/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956/README.md)了解命令行。
- **输入与输出**　源代码 → 二进制文件

### 环境要求

示例使用 HLSL + DirectX Shader Compiler。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`DirectX Shader Compiler`](https://github.com/microsoft/DirectXShaderCompiler/blob/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956/README.md#L1) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/DirectXShaderCompiler) 在 2026-12-30T14:30:51Z 记录了 3730 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-19T00:09:24Z · commit](https://github.com/microsoft/DirectXShaderCompiler/commit/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956)。

本次为文档复核，未安装或运行上游项目。

## English

Compile HLSL shaders and emit binaries for DirectX or Vulkan.

### Features

- [Upstream reference](https://github.com/microsoft/DirectXShaderCompiler/blob/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956/README.md) · CLI
- **Inputs and outputs**　code → binaries

### Requirements

The example uses HLSL + DirectX Shader Compiler.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`DirectX Shader Compiler`](https://github.com/microsoft/DirectXShaderCompiler/blob/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956/README.md#L1) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/DirectXShaderCompiler) recorded 3730 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-19T00:09:24Z](https://github.com/microsoft/DirectXShaderCompiler/commit/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956).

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
    "id": "directxshadercompiler",
    "name": "DirectXShaderCompiler",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/DirectXShaderCompiler",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3NTc4Nzk2Ng==",
    "category": "development",
    "summary": {
      "zh-CN": "编译 HLSL 着色器，为 DirectX 或 Vulkan 生成二进制程序。",
      "en": "Compile HLSL shaders and emit binaries for DirectX or Vulkan."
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
        "zh-CN": "编译 HLSL 着色器，为 DirectX 或 Vulkan 生成二进制程序。上游示例或接入说明见 DirectX Shader Compiler。",
        "en": "Compile HLSL shaders and emit binaries for DirectX or Vulkan. See DirectX Shader Compiler in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/DirectXShaderCompiler/blob/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956/README.md#L1"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/DirectXShaderCompiler/commit/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956",
        "occurred_at": "2026-12-19T00:09:24Z",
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
        "url": "https://github.com/microsoft/DirectXShaderCompiler/blob/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/DirectXShaderCompiler/blob/9c9779de3d7a60f9ff6bf7e3fdc566dd32de8956/README.md#L1"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/DirectXShaderCompiler"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "compile-hlsl-shaders-emit-binaries-directx-or-vulkan",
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
    "full_name": "microsoft/DirectXShaderCompiler",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3NTc4Nzk2Ng==",
    "stargazers_count": 3730,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/DirectXShaderCompiler"
  }
}
```

</details>
