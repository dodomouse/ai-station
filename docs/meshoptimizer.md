# meshoptimizer

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[zeux/meshoptimizer](https://github.com/zeux/meshoptimizer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 9768 |
| 评估时间 / Evaluated at | 2026-12-30T04:20:55.530858Z |

## 中文

meshoptimizer 是面向 GPU 渲染管线与三维资产压缩的开源三角网格优化库，提供 C/C++ 接口、JavaScript 包以及 `gltfpack` 命令行工具，用于缩减三维模型体积、降低面数复杂度并提升顶点与索引阶段渲染性能。

### 主要功能

- 提供完整的网格渲染优化流水线算法：顶点去重与索引生成、顶点缓存优化、过度绘制（Overdraw）优化、顶点拉取（Vertex Fetch）优化、顶点量化、索引/Meshlet 编码过滤及阴影索引生成。
- 包含网格简化（Simplification）、重网格化（Remeshing）、簇划分与单头文件连续细节层次库 `demo/clusterlod.h`。
- 随库发布命令行工具 `gltfpack`（原生二进制与 npm 包），可对 glTF/GLB 三维资产自动执行批处理网格优化与压缩。

### 环境要求

- C/C++ 集成仅需包含 C 兼容头文件 `src/meshoptimizer.h` 并编译所需 `src/*.cpp`（支持 CMake 3.5+、vcpkg、Conan 及主流 Linux/BSD 发行版软件源）。
- JavaScript/Node.js 环境可通过 npm 安装 `meshoptimizer` 或 `gltfpack`；若在 `gltfpack` 中启用纹理压缩，建议使用链接了 Basis Universal 与 `libwebp` 的原生二进制版本。

### 使用限制

- 绝大多数优化算法假定输入为无冗余顶点的三角形索引网格，未建立索引或含重复顶点的原始网格须先调用索引生成/重索引步骤。
- npm 分发的 `gltfpack` 相比原生编译二进制运行效率较低，且不包含完整的原生纹理压缩支持。

### 开始使用

命令行处理 glTF 资产可直接从 Releases 下载原生 `gltfpack`（或通过 npm 安装 `gltfpack`）对模型执行自动化压缩；在 C/C++ 工程中通过 CMake 引入仓库并 `#include "meshoptimizer.h"`，按“索引生成 → 顶点缓存 → 过度绘制 → 顶点拉取 → 量化/编码”的顺序处理网格缓冲区。

### 收录与来源

- 近期活动：[2026-12-29 · Commit f2b5da2](https://github.com/zeux/meshoptimizer/commit/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce)（`Merge pull request #1122 from zeux/foliage`）。
- Star 快照：[GitHub API](https://api.github.com/repos/zeux/meshoptimizer) 于 `2026-12-30T04:20:46.660602Z` 记录 9768 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/README.md) · [CMakeLists.txt](https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/CMakeLists.txt) · [gltf/cli.js](https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/gltf/cli.js) · [js/index.js](https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/js/index.js)

## English

meshoptimizer is a C/C++ and JavaScript triangle mesh optimization library—bundled with the `gltfpack` CLI and `clusterlod.h`—that reduces 3D mesh complexity and storage size while accelerating GPU vertex, index, and meshlet rendering stages.

### Features

- Implements an end-to-end GPU mesh optimization pipeline covering indexing, vertex cache optimization, overdraw reduction, vertex fetch reordering, vertex quantization, index/meshlet codecs, and shadow indexing.
- Includes mesh simplification, remeshing, spatial ordering, and the single-header `demo/clusterlod.h` library for clustered continuous level of detail (LOD).
- Distributes `gltfpack` as a native binary and npm CLI tool to automatically optimize and compress glTF scenes.

### Requirements

- Builds on major C++ compilers with zero external runtime dependencies via CMake 3.5+ (`CMakeLists.txt`), direct `src/*.cpp` inclusion, vcpkg, Conan, or Linux/BSD system packages.
- JavaScript workflows use the `meshoptimizer` or `gltfpack` npm packages; full texture compression in `gltfpack` requires native binaries built with Basis Universal and `libwebp`.

### Limitations

- Core algorithms operate on indexed triangle buffers without duplicate vertices, so unindexed raw geometry must be indexed first.
- The npm WebAssembly build of `gltfpack` is slower than native release binaries and lacks native texture compression.

### Getting started

Use `gltfpack` from GitHub Releases (or npm) to batch-optimize glTF assets from the command line, or add `meshoptimizer` via CMake and `#include "meshoptimizer.h"` to run indexing, cache/fetch optimization, simplification, and compression in C/C++.

### Review and sources

- Recent activity: [2026-12-29 · Commit f2b5da2](https://github.com/zeux/meshoptimizer/commit/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce) (`Merge pull request #1122 from zeux/foliage`).
- Star snapshot: [GitHub API](https://api.github.com/repos/zeux/meshoptimizer) recorded 9768 stars at `2026-12-30T04:20:46.660602Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/README.md) · [CMakeLists.txt](https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/CMakeLists.txt) · [gltf/cli.js](https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/gltf/cli.js) · [js/index.js](https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/js/index.js)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:20:55.530858Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "meshoptimizer",
    "name": "meshoptimizer",
    "repository": "zeux/meshoptimizer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2Nzc2ODMyNQ==",
    "category": "development",
    "summary": {
      "zh-CN": "三维三角网格 GPU 渲染优化与压缩库（C/C++、JS）及 gltfpack 命令行工具，支持网格简化、LOD、顶点缓存优化、量化与 glTF 自动压缩。",
      "en": "C/C++ and JavaScript 3D triangle mesh optimization library and gltfpack CLI for mesh simplification, clustered LOD, GPU vertex/index cache tuning, quantization, and glTF compression."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:20:55.530858Z",
        "en": "2026-12-30T04:20:55.530858Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为文生 3D/图生 3D、WebGL 与仿真管线提供可脚本化调用的 gltfpack CLI 与 C/C++/JS 网格减面、量化和压缩能力。",
        "en": "Provides scriptable gltfpack CLI and C/C++/JS mesh simplification, quantization, and compression routines for generative 3D, WebGL, and simulation asset pipelines."
      },
      "source_url": "https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/zeux/meshoptimizer/commit/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce",
        "occurred_at": "2026-12-29T15:39:00Z",
        "reviewed_at": "2026-12-30T04:20:55.530858Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 f2b5da2：合入植被网格优化相关 PR #1122。",
          "en": "Commit f2b5da2: Merge pull request #1122 from zeux/foliage."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/README.md"
      },
      {
        "title": "CMakeLists.txt",
        "url": "https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/CMakeLists.txt"
      },
      {
        "title": "gltf/cli.js",
        "url": "https://github.com/zeux/meshoptimizer/blob/f2b5da2c1fbc763a63f273c0f26fcf7e99e974ce/gltf/cli.js"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk",
        "js-ts-sdk",
        "cli"
      ],
      "capabilities": [
        "gpu-vertex-cache-and-overdraw-optimization",
        "triangle-mesh-simplification-and-lod",
        "vertex-quantization-and-meshlet-compression",
        "automated-gltf-packing-cli"
      ],
      "inputs": [
        "3d-mesh-scene"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "browser"
      ],
      "callable_entrypoint": "gltfpack",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "zeux/meshoptimizer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2Nzc2ODMyNQ==",
    "stargazers_count": 9768,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:46.660602Z",
    "source_url": "https://api.github.com/repos/zeux/meshoptimizer"
  }
}
```

</details>
