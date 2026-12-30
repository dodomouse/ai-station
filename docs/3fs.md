# 3FS (Fire-Flyer File System)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[deepseek-ai/3FS](https://github.com/deepseek-ai/3FS)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Operations |
| 状态 / Status | 已收录 / Included |
| Star | 12221 |
| 评估时间 / Evaluated at | 2026-12-23T04:00:26.314028Z |

## 中文

Fire-Flyer File System（3FS）是面向 AI 训练与推理负载的高性能分布式文件系统，利用现代 SSD 与 RDMA 网络提供共享存储层，让分布式应用以位置无关的方式访问存储资源。README 对应 `vnext` 分支，增加了纠删码（EC）支持与直接通过 chunk API 访问存储服务的 KVCache 客户端。

它为 AI 工作负载提供数据准备、跨计算节点随机读取训练样本、大规模并行检查点以及替代 DRAM 缓存的推理 KVCache 存储，帮助 AI 训练与推理系统完成具体的数据与缓存任务。

### 主要功能

- 解耦架构结合大量 SSD 吞吐与存储节点网络带宽；采用 CRAQ（Chain Replication with Apportioned Queries）实现强一致；无状态元数据服务由事务型键值存储（如 FoundationDB）支撑，提供通用文件接口。
- 提供 FUSE 与 USRBIO（用户态 ring I/O）接口，以及无需 FUSE 挂载的原生文件系统与 blob 客户端；`vnext` 还包含 KVCache 客户端 SDK、Blob KV 客户端与 chunk engine。
- 面向数据准备、dataloaders、并行检查点写入与 KVCache 缓存；文档还包含 Python USRBIO/FUSE 绑定、WebUI、Trash CLI 与 `hf3fs_cli` 工具。

### 环境要求

- 目标主机 CPU 必需：x86_64 需 SSE4.2 与 AVX2，ARM64 需 ARMv8-A 与 LSE。
- 构建环境必需：推荐仓库自带的 Ubuntu 24.04 Docker 构建环境（`docker/Dockerfile.build-env`，含 clang-18/lld-18、CMake、Ninja、Meson、Rust 1.100.1、uv、nasm 与系统库）；原生 Ubuntu 24.04 构建需 Clang/LLVM 18、CMake 3.25+、Ninja 或 Unix Makefiles、Meson、autotools、pkg-config、Git、python3-dev、x86_64 上的 nasm 以及 Rust 1.95+（2026-12-21 文档更新了最低 Rust 版本）。
- 构建期依赖：CMake 会自动下载固定版本 Boost 1.83.0、FoundationDB 客户端包（测试构建还含 `fdbserver` 与 `fdbcli`）、libfuse 与 Apache Arrow，必要时还有 libpqxx；离线或镜像构建可传 `-DHF3FS_BOOST_URL`、`-DHF3FS_FDB_ROOT` 或 `-DHF3FS_FDB_RELEASE_URL`。开启测试与 8 并行任务的 RelWithDebInfo 完整构建约需 32 GiB 内存与 60 GiB 可用磁盘。
- 部署层级按需：生产性能依赖 SSD 与 RDMA 网络；容器化部署需单独运行匹配版本的 FoundationDB 容器（x86_64 为 7.1.11，ARM64 为 7.3.68）；Docker Compose、systemd、Grafana/ClickHouse 监控、数据放置配置与示例 demo 均属可选部署方案。

### 使用限制

- 在构建容器中产出的二进制直接在宿主机运行仍需兼容的 glibc 与系统库（匹配 Ubuntu 24.04），否则应在容器内运行或原生构建；安装前缀应避开 `/usr` 与 `/usr/local`，以免 bundled 库或 `fusermount3` 遮蔽系统包。
- 不同 `std::shuffle` 实现的二进制可能不兼容；既有集群必须沿用其 `HF3FS_SHUFFLE_METHOD`（默认 `g++10`，另有 `g++11`、`stdshuffle`），新集群选定后应保持一致。
- 组件镜像不包含 FoundationDB；集成与端到端测试可能需要 RDMA、FoundationDB、FUSE、纠删码测试库或本地 PostgreSQL 测试库，存储相关测试还需 `io_uring`，而 Docker 默认 seccomp 会阻止相关 syscall。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 克隆仓库并初始化子模块：`git submodule update --init --recursive`，按[官方 README](https://github.com/deepseek-ai/3FS/blob/vnext/README.md) 用 `docker/Dockerfile.build-env` 建立构建环境或准备原生 Ubuntu 24.04 依赖。
2. 按[构建 3FS](https://github.com/deepseek-ai/3FS/blob/vnext/README.md) 的说明配置并编译（例如 `cmake -S . -B build ...` 与 `cmake --build build -j "$jobs"`），再执行 `cmake --install build --prefix <dir>` 安装到独立前缀。
3. 按需求选择[文件系统 demo](https://github.com/deepseek-ai/3FS/blob/vnext/deploy/demo/fs/README.md)、[KVCache demo](https://github.com/deepseek-ai/3FS/blob/vnext/deploy/demo/kvcache/README.md)或 [Docker 与 Docker Compose 指南](https://github.com/deepseek-ai/3FS/blob/vnext/docker/README.md)，并参考[数据放置](https://github.com/deepseek-ai/3FS/blob/vnext/deploy/data_placement/README.md)与 [systemd 部署](https://github.com/deepseek-ai/3FS/blob/vnext/deploy/systemd/README.md)。

### 收录与来源

Star 快照 12221（2026-12-23T04:00:26.314028Z），满足总量 ≥1,000 条件；近期活动：[2026-12-21 · commit](https://github.com/deepseek-ai/3FS/commit/a17ef08a098acd5427c9179dbed7c3d82335e3f7)（docs(build): update minimum Rust version to 1.95 #510）。许可不作为准入条件。

- [Official README (vnext)](https://github.com/deepseek-ai/3FS/blob/vnext/README.md)
- [3FS Paper (PDF)](https://github.com/deepseek-ai/3FS/blob/vnext/docs/3fs_paper.pdf)
- [Docker and Docker Compose](https://github.com/deepseek-ai/3FS/blob/vnext/docker/README.md)

## English

Fire-Flyer File System (3FS) is a high-performance distributed file system designed for AI training and inference workloads. It combines modern SSDs and RDMA networks into a shared storage layer that distributed applications can access in a locality-oblivious way. The README documents the `vnext` branch, which adds erasure coding (EC) support and a dedicated KVCache client accessing the storage service directly through its chunk API.

It serves data preparation, random access to training samples across compute nodes, high-throughput parallel checkpointing, and a cost-effective KVCache alternative to DRAM-based caching, helping AI training and inference systems with concrete data and caching work.

### Features

- Disaggregated architecture combining thousands of SSDs with storage-node bandwidth; strong consistency through CRAQ (Chain Replication with Apportioned Queries); stateless metadata services backed by a transactional key-value store such as FoundationDB, with familiar file interfaces.
- FUSE and USRBIO (user-space ring-based I/O) interfaces plus native filesystem and blob clients that need no FUSE mount; `vnext` also includes a KVCache client SDK, Blob KV client, and chunk engine.
- Built for data preparation, dataloaders, parallel checkpointing, and inference KVCache; documentation also covers Python USRBIO/FUSE bindings, WebUI, Trash CLI, and `hf3fs_cli` utilities.

### Requirements

- Host CPU requirement: SSE4.2 and AVX2 on x86_64, or ARMv8-A with LSE on ARM64.
- Build environment: the reproducible Ubuntu 24.04 Docker environment in `docker/Dockerfile.build-env` is recommended (clang-18/lld-18, CMake, Ninja, Meson, Rust 1.100.1, uv, nasm, and system libraries). Native Ubuntu 24.04 builds need Clang/LLVM 18, CMake 3.25+, Ninja or Unix Makefiles, Meson, autotools, pkg-config, Git, python3-dev, nasm on x86_64, and Rust 1.95+ (minimum Rust version updated in a 2026-12-21 docs commit).
- Build-time dependencies: CMake downloads pinned Boost 1.83.0, FoundationDB client packages (`fdbserver` and `fdbcli` for test builds), libfuse, and Apache Arrow, and libpqxx if needed. Offline or mirrored builds can pass `-DHF3FS_BOOST_URL`, `-DHF3FS_FDB_ROOT`, or `-DHF3FS_FDB_RELEASE_URL`. A full RelWithDebInfo build with tests and 8 jobs needs roughly 32 GiB RAM and 60 GiB free disk.
- Deployment layers as needed: production performance relies on SSDs and RDMA; containerized deployments run a matching FoundationDB container separately (7.1.11 on x86_64, 7.3.68 on ARM64). Docker Compose, systemd, Grafana/ClickHouse monitoring, data placement, and demos are optional deployment choices.

### Limitations

- Binaries built in the build container still need compatible glibc and system libraries (matching Ubuntu 24.04) to run directly on a host; otherwise run them inside the container or build natively. Install into a dedicated prefix rather than `/usr` or `/usr/local` to avoid bundling libraries or `fusermount3` that shadow system packages.
- Binaries built with different `std::shuffle` implementations may be incompatible. Existing clusters must keep their `HF3FS_SHUFFLE_METHOD` (`g++10` by default, or `g++11` / `stdshuffle`), and new clusters should keep the chosen value for future builds.
- Component images do not include FoundationDB. Integration and end-to-end suites may require RDMA, FoundationDB, FUSE, erasure-coding test libraries, or a local PostgreSQL test database, and storage tests require `io_uring`, which Docker's default seccomp profile blocks.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Clone the repository and initialize submodules with `git submodule update --init --recursive`, then set up the build environment via `docker/Dockerfile.build-env` or native Ubuntu 24.04 prerequisites per the [Official README](https://github.com/deepseek-ai/3FS/blob/vnext/README.md).
2. Configure and build following the README (for example `cmake -S . -B build ...` and `cmake --build build -j "$jobs"`), then install with `cmake --install build --prefix <dir>` into a dedicated prefix.
3. Choose a [filesystem demo](https://github.com/deepseek-ai/3FS/blob/vnext/deploy/demo/fs/README.md), [KVCache demo](https://github.com/deepseek-ai/3FS/blob/vnext/deploy/demo/kvcache/README.md), or the [Docker and Docker Compose guide](https://github.com/deepseek-ai/3FS/blob/vnext/docker/README.md), and consult [Data Placement](https://github.com/deepseek-ai/3FS/blob/vnext/deploy/data_placement/README.md) and [systemd deployment](https://github.com/deepseek-ai/3FS/blob/vnext/deploy/systemd/README.md).

### Review and sources

Star snapshot 12221 at 2026-12-23T04:00:26.314028Z, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-21 · commit](https://github.com/deepseek-ai/3FS/commit/a17ef08a098acd5427c9179dbed7c3d82335e3f7), updating the documented minimum Rust version to 1.95 (#510). Licensing is not an admission criterion.

- [Official README (vnext)](https://github.com/deepseek-ai/3FS/blob/vnext/README.md)
- [3FS Paper (PDF)](https://github.com/deepseek-ai/3FS/blob/vnext/docs/3fs_paper.pdf)
- [Docker and Docker Compose](https://github.com/deepseek-ai/3FS/blob/vnext/docker/README.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/deepseek-ai/3FS/commit/a17ef08a098acd5427c9179dbed7c3d82335e3f7) (2026-12-21T10:01:44Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T04:00:26.314028Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "3fs",
    "name": "3FS (Fire-Flyer File System)",
    "repository": "deepseek-ai/3FS",
    "repo_node_id": "R_kgDOOAeK4Q",
    "category": "operations",
    "summary": {
      "zh-CN": "面向 AI 训练与推理的高性能分布式文件系统，提供数据准备、训练样本加载、并行检查点与推理 KVCache 存储层。",
      "en": "A high-performance distributed file system for AI training and inference, covering data preparation, dataloaders, parallel checkpointing, and inference KVCache storage."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T04:00:26.314028Z",
        "en": "2026-12-23T04:00:26.314028Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向 AI 训练与推理的高性能分布式文件系统，提供数据准备、训练样本加载、并行检查点与推理 KVCache 存储层。",
        "en": "A high-performance distributed file system for AI training and inference, covering data preparation, dataloaders, parallel checkpointing, and inference KVCache storage."
      },
      "source_url": "https://github.com/deepseek-ai/3FS/blob/vnext/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/deepseek-ai/3FS/commit/a17ef08a098acd5427c9179dbed7c3d82335e3f7",
        "occurred_at": "2026-12-21T10:01:44Z",
        "reviewed_at": "2026-12-23T04:00:26.314028Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/deepseek-ai/3FS/blob/vnext/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "cli",
        "python-sdk",
        "c-cpp-sdk",
        "web-ui"
      ],
      "capabilities": [
        "rdma-distributed-filesystem",
        "ai-dataloader-random-reads",
        "parallel-checkpoint-storage",
        "inference-kvcache-storage",
        "fuse-and-usrbio-client-io"
      ],
      "inputs": [
        "model-weights",
        "json-yaml"
      ],
      "outputs": [
        "model-weights",
        "system-metrics"
      ],
      "platforms": [
        "linux",
        "docker"
      ],
      "callable_entrypoint": "hf3fs_cli",
      "constraints": [
        "linux-only",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "deepseek-ai/3FS",
    "repo_node_id": "R_kgDOOAeK4Q",
    "stargazers_count": 12221,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T04:00:26.314028Z",
    "source_url": "https://api.github.com/repos/deepseek-ai/3FS"
  }
}
```

</details>
