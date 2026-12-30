# Rapier

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[dimforge/rapier](https://github.com/dimforge/rapier)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6636 |
| 评估时间 / Evaluated at | 2026-12-30T04:20:55.530865Z |

## 中文

Rapier 是 Dimforge 以 Rust 编写的高性能开源 2D 与 3D 物理仿真引擎系列（`rapier2d`、`rapier3d` 及双精度 `-f64` 变体），面向游戏、三维动画与机器人仿真，并提供 URDF/MJCF 加载器以及 C/C++、Python、JavaScript/TypeScript 和 Bevy 多语言绑定。

### 主要功能

- 默认开启 SIMD 批处理约束求解与接触流形计算（单指令并行处理 4 个接触流形，无 SIMD 目标自动回退标量实现），并支持通过 `parallel` 特性开启 Rayon 多线程物理步进。
- 工作区内置机器人与三维资产扩展 Crate：`rapier3d-urdf`、`rapier3d-mjcf`、`mjcf-rs` 与 `rapier3d-meshloader`。
- `bindings/` 目录提供 C ABI/C++（`rapier2d-ffi`、`rapier3d-ffi`）、Python（`rapier-py-3d`）、TypeScript/JavaScript 及 Bevy 引擎插件（`bevy_rapier`）集成示例。

### 环境要求

- 纯 Rust 核心库与示例需要标准 Rust / Cargo 工具链；在异构核心 CPU（如 Apple Silicon 或 Intel 大小核）上开启 `parallel` 时，建议配合 `PhysicsPipeline::set_dedicated_thread_pool(None)` 仅绑定性能核线程池。
- 构建 Python 绑定（`rapier-py-3d`）需额外准备 Python 与 PyO3 构建环境并显式指定 `-p` 包名；C ABI 与 Web/TypeScript 绑定分别需要对应的原生编译或前端构建工具。

### 使用限制

- 根目录默认 `cargo build` / `cargo test` 仅构建纯 Rust 工作区成员，不会自动编译 Python 或 C FFI 绑定。
- 在大小核混合架构 CPU 上若开启多线程但未限制能效核线程，屏障同步阶段可能受最慢核心拖累。

### 开始使用

在 Rust 项目的 `Cargo.toml` 中添加 `rapier2d` 或 `rapier3d`（按需启用 `features = ["parallel"]`），或克隆本仓库运行 `cargo run --release --bin all_examples2` 与 `cargo run --release --bin all_examples3` 交互体验 2D/3D 物理测试台。

### 收录与来源

- 近期活动：[2026-12-30 · PR #1126](https://github.com/dimforge/rapier/pull/1126) 在评估窗口内有更新记录；另有 [2026-10-10 · Commit 475caa3](https://github.com/dimforge/rapier/commit/475caa3ff4646fd9a796b67d14116256f4962bc7)（`Release bevy_rapier v0.37.0 (#1036)`）。
- Star 快照：[GitHub API](https://api.github.com/repos/dimforge/rapier) 于 `2026-12-30T04:20:46.660602Z` 记录 6636 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。

[README](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/README.md) · [Cargo.toml](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/Cargo.toml) · [run-ci-checks.sh](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/run-ci-checks.sh)

## English

Rapier is Dimforge's high-performance 2D and 3D Rust physics engine suite (`rapier2d`, `rapier3d`, `rapier2d-f64`, `rapier3d-f64`) for games, animation, and robotics simulation, complete with URDF/MJCF loaders and C/C++, Python, JavaScript/TypeScript, and Bevy bindings.

### Features

- Uses always-on SIMD-batched constraint solving and contact processing (4 contact manifolds per instruction with automatic scalar fallback), plus optional Rayon multithreading via the `parallel` Cargo feature.
- Includes dedicated crates for robotics and 3D assets: `rapier3d-urdf`, `rapier3d-mjcf`, `mjcf-rs`, and `rapier3d-meshloader`.
- Provides cross-language bindings and testbeds under `bindings/` for C/C++ FFI, Python (`rapier-py-3d`), TypeScript/JavaScript, and Bevy (`bevy_rapier2d`, `bevy_rapier3d`).

### Requirements

- A standard Rust/Cargo toolchain builds all pure-Rust crates and interactive testbeds; on heterogeneous CPUs (Apple Silicon or Intel hybrid), upstream recommends `PhysicsPipeline::set_dedicated_thread_pool(None)` when `parallel` is enabled.
- Building `rapier-py-3d` or C ABI crates from source requires a Python/PyO3 or C/C++ toolchain with explicit Cargo `-p` package targets.

### Limitations

- Running bare `cargo build` or `cargo test` at the workspace root exercises only pure-Rust default members and skips Python and C FFI binding crates.
- Multithreaded barrier-paced solver stages on hybrid CPUs can bottleneck on efficiency cores unless restricted to a performance-core thread pool.

### Getting started

Add `rapier2d` or `rapier3d` to your `Cargo.toml` (optionally with `features = ["parallel"]`), or clone the repository and run `cargo run --release --bin all_examples2` and `cargo run --release --bin all_examples3` to explore the 2D and 3D simulation demos.

### Review and sources

- Recent activity: [2026-12-30 · PR #1126](https://github.com/dimforge/rapier/pull/1126) recorded activity within the review window, alongside [2026-10-10 · Commit 475caa3](https://github.com/dimforge/rapier/commit/475caa3ff4646fd9a796b67d14116256f4962bc7) (`Release bevy_rapier v0.37.0 (#1036)`).
- Star snapshot: [GitHub API](https://api.github.com/repos/dimforge/rapier) recorded 6636 stars at `2026-12-30T04:20:46.660602Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue.

[README](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/README.md) · [Cargo.toml](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/Cargo.toml) · [run-ci-checks.sh](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/run-ci-checks.sh)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:20:55.530865Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rapier",
    "name": "Rapier",
    "repository": "dimforge/rapier",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTAzMTIxMDM=",
    "category": "development",
    "summary": {
      "zh-CN": "基于 Rust 的高性能 2D/3D 刚体物理引擎（含双精度与 URDF/MJCF 机器人模型加载），提供 Rust、C/C++、Python、JS/TS 与 Bevy 绑定。",
      "en": "High-performance 2D and 3D Rust physics engines (f32/f64) with SIMD/multithreaded solving, URDF and MJCF robotics loaders, and C/C++, Python, JS/TS, and Bevy bindings."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:20:55.530865Z",
        "en": "2026-12-30T04:20:55.530865Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为机器人仿真（支持 URDF 与 MJCF）、三维动画和游戏工作流提供可从 Rust、Python、C/C++ 与 TypeScript 调用的高速物理仿真内核。",
        "en": "Provides a high-speed 2D/3D rigid-body physics engine with URDF/MJCF loaders callable from Rust, Python, C/C++, and TypeScript for robotics simulation and interactive 3D scenes."
      },
      "source_url": "https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/dimforge/rapier/pull/1126",
        "occurred_at": "2026-12-30T00:54:25Z",
        "reviewed_at": "2026-12-30T04:20:55.530865Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #1126 在近三个月评估窗口内（2026-12-30）有更新活动记录；仅用于证明仓库活跃度，不代表变更已合并。",
          "en": "Pull request #1126 recorded activity within the three-month review window on 2026-12-30; establishes repository activity only, not a merged change."
        }
      },
      {
        "type": "commit",
        "url": "https://github.com/dimforge/rapier/commit/475caa3ff4646fd9a796b67d14116256f4962bc7",
        "occurred_at": "2026-10-10T12:08:56Z",
        "reviewed_at": "2026-12-30T04:20:55.530865Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 475caa3：发布 bevy_rapier v0.37.0（#1036）。",
          "en": "Commit 475caa3: Release bevy_rapier v0.37.0 (#1036)."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/README.md"
      },
      {
        "title": "Cargo.toml",
        "url": "https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/Cargo.toml"
      },
      {
        "title": "run-ci-checks.sh",
        "url": "https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/run-ci-checks.sh"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "rust-crate",
        "c-cpp-sdk",
        "python-sdk",
        "js-ts-sdk"
      ],
      "capabilities": [
        "rigid-body-2d-and-3d-physics-simulation",
        "simd-and-multithreaded-constraint-solving",
        "urdf-and-mjcf-robotics-scene-loading",
        "cross-language-rust-c-python-js-physics-bindings"
      ],
      "inputs": [
        "3d-mesh-scene",
        "source-code"
      ],
      "outputs": [
        "3d-mesh-scene",
        "sensor-telemetry"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "apple-silicon",
        "browser"
      ],
      "callable_entrypoint": "cargo run --release --bin all_examples3",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "dimforge/rapier",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTAzMTIxMDM=",
    "stargazers_count": 6636,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:46.660602Z",
    "source_url": "https://api.github.com/repos/dimforge/rapier"
  }
}
```

</details>
