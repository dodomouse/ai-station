# Manifold

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[elalish/manifold](https://github.com/elalish/manifold)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2591 |
| 评估时间 / Evaluated at | 2026-12-30T04:20:55.530791Z |

## 中文

Manifold 是专注于拓扑鲁棒性的开源三维实体几何库，致力于生成并运算严格流形（Manifold，即封闭水密实体）的三角网格，广泛作为 OpenSCAD、Blender、Godot、trimesh、IFCjs 与 Babylon.js 等工具的布尔运算（CSG）和三维建模几何内核。

### 主要功能

- 保证布尔并、交、差等实体几何运算输出严格流形三角网格，消除非流形破面与边界退化问题，并支持凸包生成（`src/hull.cpp`）、有向距离场等值面提取（`src/sdf.cpp`）及自相交消除。
- 支持任意逐顶点属性插值与材质映射，兼顾 CAD/3D 打印制造与渲染场景，并通过多线程并行（oneTBB）或单线程流水线实现高速计算。
- 同时维护原生 C++ 库（`CMakeLists.txt`）、C 绑定（`bindings/c`）、PyPI Python 包 `manifold3d`（`pyproject.toml`）以及 npm JavaScript/TypeScript/WebAssembly 包 `manifold-3d`（`package.json`、`bindings/wasm`）。

### 环境要求

- Python 环境需 Python `>=3.9` 与 `numpy`，可直接安装预编译包 `pip install manifold3d`；Web/Node.js 环境可安装 `npm install manifold-3d`。
- 从源码编译 C++ 或自定义 Python 轮子需要 CMake `>=3.18`、Ninja `>=1.11`、C++ 编译器（Python 绑定另需 `nanobind` 与 `scikit-build-core`，默认自动拉取并静态链接内置 oneTBB）。

### 使用限制

- 几何表示基于离散流形三角网格而非解析 NURBS/B-Rep 曲面（不直接原生读写 STEP 参数曲面），输入布尔运算的外部网格本身需满足闭合流形条件或先行修复。
- v4.0 版本存在 API 迁移变更（仓库提供 `docs/migrating.md`），升级旧版集成代码时需核对接口差异。

### 开始使用

在 Python 参数化建模或智能体脚本中运行 `pip install manifold3d`，通过 `import manifold3d` 创建基本体并执行保证水密的布尔 CSG 运算；前端或 Node.js 应用运行 `npm install manifold-3d` 调用 WebAssembly 几何 API，C++ 工程可通过 CMake 或 vcpkg 引入。

### 收录与来源

- 近期活动：[2026-12-29 · Commit 86c9953](https://github.com/elalish/manifold/commit/86c9953505629ffa85e2db147c2842dc2f417376)（`RemoveOverlaps: Add a routine to resolve self-intersections (#2436)`）。
- Star 快照：[GitHub API](https://api.github.com/repos/elalish/manifold) 于 `2026-12-30T04:20:46.660602Z` 记录 2591 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/README.md) · [pyproject.toml](https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/pyproject.toml) · [package.json](https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/package.json) · [CMakeLists.txt](https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/CMakeLists.txt)

## English

Manifold is an open-source solid geometry library engineered for topological robustness, guaranteeing watertight manifold triangle mesh output across constructive solid geometry (CSG) boolean operations in C++, Python (`manifold3d`), and JavaScript/TypeScript/WebAssembly (`manifold-3d`).

### Features

- Guarantees manifold solid triangle mesh output across boolean CSG operations, convex hulls (`src/hull.cpp`), signed-distance-field meshing (`src/sdf.cpp`), and overlap/self-intersection resolution.
- Preserves arbitrary per-vertex properties and material mappings while accelerating mesh operations via parallelization (oneTBB) or single-threaded pipelining.
- Ships official C++ (`CMakeLists.txt`, vcpkg), C (`bindings/c`), Python (`manifold3d` on PyPI), and JS/TS/WASM (`manifold-3d` on npm) packages used across OpenSCAD, Blender, Godot, trimesh, IFCjs, and Babylon.js.

### Requirements

- Python `>=3.9` with `numpy` for `pip install manifold3d`, or a Node.js/browser WebAssembly environment for `npm install manifold-3d`.
- Building from source requires CMake `>=3.18`, Ninja `>=1.11`, and a C++ compiler (plus `nanobind` and `scikit-build-core` for Python sdist builds).

### Limitations

- Operates on tessellated manifold triangle meshes rather than analytical NURBS/B-Rep STEP surfaces, and external meshes passed into boolean operations must represent valid closed solids.
- Version 4.0 introduces breaking API updates relative to v3.x (documented in upstream's migration guide).

### Getting started

Install `pip install manifold3d` in Python (`import manifold3d`) or `npm install manifold-3d` in JavaScript/TypeScript to construct parametric primitives and run guaranteed-watertight boolean CSG operations for 3D printing, CAD, or web viewers.

### Review and sources

- Recent activity: [2026-12-29 · Commit 86c9953](https://github.com/elalish/manifold/commit/86c9953505629ffa85e2db147c2842dc2f417376) (`RemoveOverlaps: Add a routine to resolve self-intersections (#2436)`).
- Star snapshot: [GitHub API](https://api.github.com/repos/elalish/manifold) recorded 2591 stars at `2026-12-30T04:20:46.660602Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/README.md) · [pyproject.toml](https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/pyproject.toml) · [package.json](https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/package.json) · [CMakeLists.txt](https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/CMakeLists.txt)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:20:55.530791Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "manifold",
    "name": "Manifold",
    "repository": "elalish/manifold",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzI4NDY0Nzg=",
    "category": "development",
    "summary": {
      "zh-CN": "保证拓扑水密性的三维流形三角网格与布尔 CSG 实体几何内核，提供 C++/C、Python（manifold3d）与 JS/TS/WASM（manifold-3d）接口。",
      "en": "Topologically robust solid geometry library guaranteeing watertight manifold triangle meshes across boolean CSG, convex hull, and SDF operations in C++, Python (manifold3d), and JS/TS/WASM (manifold-3d)."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:20:55.530791Z",
        "en": "2026-12-30T04:20:55.530791Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过 manifold3d（Python）与 manifold-3d（JS/WASM）为编码智能体和参数化 CAD/3D 打印管线提供无破面的高速三维布尔几何运算。",
        "en": "Exposes Python (manifold3d) and JS/WASM (manifold-3d) APIs enabling coding agents and parametric CAD/3D-printing pipelines to execute guaranteed-watertight 3D boolean CSG operations."
      },
      "source_url": "https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/elalish/manifold/commit/86c9953505629ffa85e2db147c2842dc2f417376",
        "occurred_at": "2026-12-29T21:14:19Z",
        "reviewed_at": "2026-12-30T04:20:55.530791Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 86c9953：新增解决网格自相交的 RemoveOverlaps 例程（#2436）。",
          "en": "Commit 86c9953: RemoveOverlaps: Add a routine to resolve self-intersections (#2436)."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/README.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/pyproject.toml"
      },
      {
        "title": "package.json",
        "url": "https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/package.json"
      },
      {
        "title": "CMakeLists.txt",
        "url": "https://github.com/elalish/manifold/blob/86c9953505629ffa85e2db147c2842dc2f417376/CMakeLists.txt"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk",
        "python-sdk",
        "js-ts-sdk"
      ],
      "capabilities": [
        "guaranteed-manifold-boolean-csg",
        "watertight-solid-triangle-mesh-kernel",
        "sdf-and-convex-hull-mesh-generation",
        "wasm-and-python-parametric-cad-bindings"
      ],
      "inputs": [
        "3d-mesh-scene",
        "source-code"
      ],
      "outputs": [
        "3d-mesh-scene",
        "cad-step-pcb"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "browser"
      ],
      "callable_entrypoint": "import manifold3d",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "elalish/manifold",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzI4NDY0Nzg=",
    "stargazers_count": 2591,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:46.660602Z",
    "source_url": "https://api.github.com/repos/elalish/manifold"
  }
}
```

</details>
