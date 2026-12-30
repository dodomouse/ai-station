# x-algorithm

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[xai-org/x-algorithm](https://github.com/xai-org/x-algorithm)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 35052 |
| 评估时间 / Evaluated at | 2026-12-30T13:57:30Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T13:54:05Z |

## 中文

`x-algorithm` 是 xAI 以 Apache-2.0 许可开源的 X 平台“为你推荐”（For You）信息流推荐与可见性过滤核心代码库，包含线上请求编排层（`home-mixer/`、`candidate-pipeline/`）、候选召回源（关注网络内存库 `thunder/`、双塔向量召回 `phoenix/`、社区聚类 `simclusters/`）、基于 JAX 与 Rust gRPC 服务引擎的 Phoenix Transformer 排序模型、多目标价值打分与 DPP 重排（`vm-ranker/`、`xai-value-model/`），以及内容标签与可见性规则系统（`visibility-filtering/`、`botmaker/`、`scarecrow/`、`under-the-hood/`）。

其中 `phoenix/` 目录附带完整的单机合成数据生成器（`phoenix/reference/world_snapshots.py`、`dump_gen.py`）、单卡缩小版 `nano` 训练配置（`home_direct_packed_nano` 与 `xrecsys_two_tower_nano`）以及真实 gRPC 召回—排序联调脚本（`retrieve_then_rank.py`），无需内部集群或生产数据即可在本地跑通“合成世界生成 → 双塔召回与排序训练 → gRPC 推理服务”全链路。

### 主要功能

- **双阶段双塔召回与语义 ID（Semantic ID）泛化**：`phoenix/` 检索阶段通过用户历史行为序列 Transformer 生成归一化用户向量，候选侧使用多模态向量残差量化得到的 6 层×256 码本语义 ID（`sid_codebook.py`、`sid_assign.py`）与哈希作者 ID 表示帖子，无需维护固定词表即可对新帖做相似检索。
- **候选隔离（Candidate Isolation）Transformer 多动作排序**：Phoenix 排序模型在推理时禁止同一批次候选帖互相注意力交互（仅关注观察者上下文），保证单帖得分与同批其他候选无关且可缓存；模型同时预测点赞、回复、转发、点击、停留时长及负向反馈（不感兴趣、拉黑、举报等）概率，再由 `xai-value-model/scoring.rs` 与 `vm-ranker/` 按权重融合、去偏并执行作者多样性衰减与 DPP 重排。
- **可组合 Rust 推荐流水线框架**：`candidate-pipeline/` 以 Rust 定义数据源（Source）、特征填充（Hydrator）、过滤（Filter）、打分（Scorer）、筛选（Selector）与副作用阶段并支持并行调度，`home-mixer/` 在此基础上实现完整 For You 请求链路。
- **排序与可见性解耦及标签透明度工具**：`visibility-filtering/`、`botmaker/`、`scarecrow/` 与 `safety-label-store/` 独立于排序分数决定帖子展示、折叠提示或丢弃；`under-the-hood/` 提供账号与帖子可见性标签聚合报告逻辑。
- **零外部依赖的本地合成训练与基准测试**：`phoenix/reference/` 提供确定性合成世界、会话 Parquet 导出、单卡训练入口 `train_synth.py`、检查点打包 `repack_checkpoint.py` 以及冒烟压测脚本 `xrex/inference/oss_bench/bench.py`。

### 环境要求

- **操作系统与 Python 环境**：`phoenix/pyproject.toml` 限定支持 Linux 与 macOS（`sys_platform == 'linux'` 或 `'darwin'`），要求 `Python >= 3.11`，推荐使用 `uv` 管理依赖（`JAX 0.8.1`、`dm-haiku 0.0.16`、`optax`、`orbax-checkpoint`、`grpcio`、`pyarrow` 等）。
- **Rust 与原生服务引擎**：构建本地 Rust gRPC 推理引擎（`uv sync --extra engine`，对应 `phoenix/crates/serving/xai-recsys-engine`）及编译 `home-mixer/`、`candidate-pipeline/` 等组件需安装 Rust / Cargo 工具链；Linux GPU 环境默认对接 `jax[cuda12]`（可选 `fa4` / `cupy-cuda12x` 扩展需 CUDA 12/13 GPU）。
- **多模态编码可选依赖**：若运行 `mm_encoder.py` 计算真实 v5 多模态向量而非使用合成向量，需安装 `--extra mm-encoder`（`torch >= 2.8.0`、`transformers >= 4.57.0`）并自行准备公开的 `Qwen/Qwen3-VL-Embedding-8B` 权重或推理端点。

### 使用限制

- 为防止针对性刷量或绕过风控，上游 README 明确说明部分文件未公开，包括 `grox/` 所用的具体 LLM 提示词模板（`.j2` 文件）以及部分 `botmaker-rules/` 规则。
- 仓库不包含 X 生产环境数据流、真实训练权重与内部基础设施组件（如 `xai_service_runner`、`xai_kafka`）；除 `phoenix/` 提供完整 Cargo 工作区、`pyproject.toml` 与合成数据可端到端构建运行外，其余部分服务目录仅作架构审阅与算法透明化参考，未附带独立构建部署清单。
- `phoenix/TRAINING.md` 与 `phoenix/README.md` 披露：旧版稠密优化器槽位在开源导出时替换为标准 AdamW（旗舰与 `nano` 排序配置使用的生产 Muon 配方则完整保留），且 `phoenix/reference/` 生成的合成数据仅在数据结构与协议上对齐线上系统，数值为确定性替代数据。
- `phoenix` 当前 `uv` 环境配置仅声明支持 Linux 与 macOS，未提供原生 Windows 配置。
- 本次为文档复核，未安装或运行上游项目。所引提交与拉取请求仅证明复核窗口内仓库存在维护活动，不代表运行验证。许可不作为本次准入条件。

### 开始使用

1. 克隆仓库并进入 `phoenix/` 目录，安装 Python 依赖（如需编译本地 Rust gRPC 服务引擎可附加 `--extra engine`）：
   ```sh
   git clone https://github.com/xai-org/x-algorithm.git
   cd x-algorithm/phoenix
   uv sync
   ```
2. 运行无需预置数据与权重的推理栈冒烟自检，或生成确定性合成索引与用户会话数据：
   ```sh
   uv run python xrex/inference/oss_bench/bench.py --smoke --service_type ranking
   uv run python reference/world_snapshots.py --out ./synth_index --seed 20260721
   export PHOENIX_INDEX_BASE=./synth_index
   uv run python reference/dump_gen.py --out ./synth_dump --seed 20260721 \
     --num-rows 12288 --partitions 4 --rows-per-file 1024 \
     --sid ./synth_index/sid_snapshot/post_sid_v5_256x6.parquet --self-check
   ```
3. 在合成数据上训练 `nano` 排序与双塔召回模型，随后按 `phoenix/QUICKSTART.md` 启动本地 SID、召回与排序服务并调用 `retrieve_then_rank.py` 联调：
   ```sh
   uv run python reference/train_synth.py --data ./synth_dump --steps 6 --out "$PWD/checkpoints"
   uv run python reference/train_synth.py --config xrecsys_two_tower_nano_offline_kafka_dump \
     --data ./synth_dump --steps 6 --out "$PWD/checkpoints"
   ```

### 收录与来源

AI 任务用途已依据上游根 `README.md`、`phoenix/README.md`、`phoenix/reference/README.md` 与 `phoenix/pyproject.toml` 核对。Star 为 2026-12-30T13:54:05Z 的 GitHub API 快照（35052），满足总量 ≥ 1,000 条件。

近期活动：[2026-12-24 · commit](https://github.com/xai-org/x-algorithm/commit/303c941ad2758d42e51c1224782d25782e9dcdb6)（`Open-source X Recommendation Algorithm`）及 [2026-12-29 · PR #334](https://github.com/xai-org/x-algorithm/pull/334)。

本次为文档复核，未安装或运行上游项目。所引提交与 PR 仅作为窗口内活动证据，不代表实机运行验证。许可不作为本次准入条件（仓库采用 Apache-2.0 许可）。

- [官方主文档 / Official README](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/README.md)
- [Phoenix 推荐系统文档 / Phoenix README (`phoenix/README.md`)](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/README.md)
- [合成数据与训练参考 / Phoenix Reference README (`phoenix/reference/README.md`)](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/reference/README.md)
- [Python 构建清单 / Phoenix `pyproject.toml`](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/pyproject.toml)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/xai-org/x-algorithm)

## English

`x-algorithm` is xAI's Apache-2.0 open-source codebase powering the **For You** recommendation feed and post visibility filtering on X. It brings together the Rust feed orchestration pipeline (`home-mixer/` and `candidate-pipeline/`), in-network and out-of-network candidate sources (`thunder/`, `phoenix/` two-tower retrieval, `simclusters/`), the JAX + Rust gRPC Phoenix transformer ranking stack, multi-action value scoring and DPP reranking (`vm-ranker/`, `xai-value-model/`), and visibility-filtering and label-transparency systems (`visibility-filtering/`, `botmaker/`, `scarecrow/`, `under-the-hood/`).

Inside `phoenix/`, the repository includes deterministic synthetic world and session generators (`phoenix/reference/world_snapshots.py`, `dump_gen.py`), single-GPU `nano` presets (`home_direct_packed_nano` and `xrecsys_two_tower_nano`), and gRPC serving drivers (`retrieve_then_rank.py`), allowing developers and agents to generate data, train retrieval and ranking checkpoints, and test the gRPC serving contract locally without proprietary feeds or cluster infrastructure.

### Features

- **Two-tower retrieval with Semantic IDs**: Encodes user engagement sequences with a transformer user tower while representing candidate posts with 6×256 residual-quantized Semantic IDs (`sid_codebook.py`, `sid_assign.py`) derived from multimodal embeddings plus hashed author IDs for vocabulary-free generalization to new posts.
- **Candidate-isolated transformer multi-action ranking**: Prevents candidate posts from attending to one another during ranking inference so scores remain batch-invariant and cacheable; predicts probabilities and continuous values across engagement, click, dwell-time, and negative-feedback actions combined via `xai-value-model/scoring.rs` and `vm-ranker/`.
- **Composable Rust recommendation pipeline**: `candidate-pipeline/` defines parallelizable `source`, `hydrator`, `filter`, `scorer`, `selector`, and `side effect` traits used by `home-mixer/` to assemble timeline requests.
- **Decoupled visibility filtering and label reporting**: `visibility-filtering/`, `botmaker/`, `scarecrow/`, and `safety-label-store/` evaluate account and post safety/compliance labels independently of ranking order, paired with `under-the-hood/` aggregation logic.
- **Self-contained synthetic training and gRPC benchmark harness**: `phoenix/reference/` generates Parquet snapshots and training dumps matching production schemas, trains nano checkpoints via `train_synth.py`, repacks artifacts via `repack_checkpoint.py`, and smoke-tests serving via `xrex/inference/oss_bench/bench.py`.

### Requirements

- **OS and Python toolchain**: `phoenix/pyproject.toml` targets Linux and macOS (`sys_platform == 'linux'` or `'darwin'`) with `Python >= 3.11` and `uv` (`JAX 0.8.1`, `dm-haiku 0.0.16`, `optax`, `orbax-checkpoint`, `grpcio`, `pyarrow`).
- **Rust toolchain and optional CUDA acceleration**: Building the local Rust gRPC serving engine (`uv sync --extra engine`, `phoenix/crates/serving/xai-recsys-engine`) and inspecting or compiling Rust crates requires Rust/Cargo; Linux GPU training and serving use `jax[cuda12]` (with optional `fa4` / `cupy-cuda12x` extras for CUDA 12/13 GPUs).
- **Optional multimodal encoder weights**: Running `mm_encoder.py` for real v5 embeddings instead of synthetic vectors requires `--extra mm-encoder` (`torch >= 2.8.0`, `transformers >= 4.57.0`) and external `Qwen/Qwen3-VL-Embedding-8B` weights or an SGLang endpoint.

### Limitations

- To reduce anti-abuse gaming risk, the upstream README notes that specific `grox/` Jinja2 LLM prompts and a subset of `botmaker-rules/` rules are omitted from the public repository.
- Live X data streams, trained production checkpoints, and internal service wrappers (such as `xai_service_runner` and `xai_kafka`) are not shipped; while `phoenix/` includes full build manifests and synthetic data for end-to-end execution, several surrounding services do not include standalone build or deployment manifests.
- As documented in `phoenix/README.md` and `TRAINING.md`, legacy dense-optimizer configs substitute standard AdamW for an internal variant (the flagship and `nano` Muon ranking recipe ships intact), and `phoenix/reference/` synthetic artifacts contain deterministic stand-in values rather than production distributions.
- `phoenix` declares `uv` environments only for Linux and macOS (no native Windows environment target).
- This is a documentation review; the upstream software was not installed or run. Cited commits and pull requests establish activity within the review window, not runtime validation. Licensing is not an admission criterion.

### Getting started

1. Clone the repository, enter `phoenix/`, and sync the Python environment (append `--extra engine` to compile the local Rust gRPC serving engine):
   ```sh
   git clone https://github.com/xai-org/x-algorithm.git
   cd x-algorithm/phoenix
   uv sync
   ```
2. Run a zero-data serving smoke test, or generate deterministic synthetic snapshots and user-session training dumps:
   ```sh
   uv run python xrex/inference/oss_bench/bench.py --smoke --service_type ranking
   uv run python reference/world_snapshots.py --out ./synth_index --seed 20260721
   export PHOENIX_INDEX_BASE=./synth_index
   uv run python reference/dump_gen.py --out ./synth_dump --seed 20260721 \
     --num-rows 12288 --partitions 4 --rows-per-file 1024 \
     --sid ./synth_index/sid_snapshot/post_sid_v5_256x6.parquet --self-check
   ```
3. Train the `nano` ranking and two-tower retrieval models on the synthetic dump, then follow `phoenix/QUICKSTART.md` to launch the gRPC servers and run `retrieve_then_rank.py`:
   ```sh
   uv run python reference/train_synth.py --data ./synth_dump --steps 6 --out "$PWD/checkpoints"
   uv run python reference/train_synth.py --config xrecsys_two_tower_nano_offline_kafka_dump \
     --data ./synth_dump --steps 6 --out "$PWD/checkpoints"
   ```

### Review and sources

The documented AI task use was reviewed against the root `README.md`, `phoenix/README.md`, `phoenix/reference/README.md`, and `phoenix/pyproject.toml`. The Star snapshot at 2026-12-30T13:54:05Z records 35052 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-24 · commit](https://github.com/xai-org/x-algorithm/commit/303c941ad2758d42e51c1224782d25782e9dcdb6) (`Open-source X Recommendation Algorithm`) and [2026-12-29 · PR #334](https://github.com/xai-org/x-algorithm/pull/334).

This is a documentation review; the upstream software was not installed or run. The cited commit and pull request establish activity within the review window, not runtime validation. Licensing is not an admission criterion (Apache-2.0 licensed).

- [官方主文档 / Official README](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/README.md)
- [Phoenix 推荐系统文档 / Phoenix README (`phoenix/README.md`)](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/README.md)
- [合成数据与训练参考 / Phoenix Reference README (`phoenix/reference/README.md`)](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/reference/README.md)
- [Python 构建清单 / Phoenix `pyproject.toml`](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/pyproject.toml)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/xai-org/x-algorithm)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T13:57:30Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "x-algorithm",
    "name": "x-algorithm",
    "aliases": {
      "zh-CN": [
        "X 推荐算法",
        "X For You 推荐算法",
        "Phoenix 推荐系统"
      ],
      "en": [
        "X For You Feed Algorithm",
        "X Recommendation Algorithm",
        "Phoenix Recommendation System"
      ]
    },
    "repository": "xai-org/x-algorithm",
    "repo_node_id": "R_kgDOQ9Inng",
    "category": "ai",
    "summary": {
      "zh-CN": "xAI 开源的 X 平台 For You 信息流推荐与可见性过滤系统，含 Rust 候选编排流水线及支持本地合成数据单卡训练与 gRPC 推理的 JAX Phoenix 双塔召回与 Transformer 排序模型。",
      "en": "xAI's open-source X For You feed recommendation and visibility-filtering codebase, featuring Rust candidate pipelines and the JAX/Rust Phoenix two-tower retrieval and candidate-isolated transformer ranking stack with synthetic data and single-GPU nano training."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T13:57:30Z",
        "en": "2026-12-30T13:57:30Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供生产级 JAX 双塔语义 ID 召回与候选隔离 Transformer 多动作排序模型、合成世界数据生成器、单卡 nano 训练脚本及 Rust gRPC 推荐服务流水线，可直接用于推荐检索建模、训练实验与架构审计。",
        "en": "Provides the JAX two-tower Semantic-ID retrieval and candidate-isolated transformer multi-action ranking models, synthetic dataset generators, single-GPU nano training launchers, and Rust gRPC serving pipelines for recommendation modeling and experimentation."
      },
      "source_url": "https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/xai-org/x-algorithm/commit/303c941ad2758d42e51c1224782d25782e9dcdb6",
        "occurred_at": "2026-12-24T08:15:14Z",
        "reviewed_at": "2026-12-30T13:57:30Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的仓库提交，证明近 3 个日历月复核窗口内存在维护活动；不代表实机运行验证。",
          "en": "A specific GitHub commit establishes repository activity within the three-calendar-month review window; it does not constitute runtime validation."
        }
      },
      {
        "type": "pr",
        "url": "https://github.com/xai-org/x-algorithm/pull/334",
        "occurred_at": "2026-12-29T16:47:52Z",
        "reviewed_at": "2026-12-30T13:57:30Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "复核窗口内公开可追溯的拉取请求活动；不代表实机运行验证。",
          "en": "A traceable pull request within the three-calendar-month review window; it does not constitute runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方主文档 / Official README",
        "url": "https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/README.md"
      },
      {
        "title": "Phoenix 推荐系统文档 / Phoenix README (phoenix/README.md)",
        "url": "https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/README.md"
      },
      {
        "title": "合成数据与训练参考 / Phoenix Reference README (phoenix/reference/README.md)",
        "url": "https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/reference/README.md"
      },
      {
        "title": "Python 构建清单 / Phoenix pyproject.toml",
        "url": "https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/pyproject.toml"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/xai-org/x-algorithm"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "python-sdk",
        "rust-crate",
        "grpc-api",
        "cli"
      ],
      "capabilities": [
        "two-tower-semantic-id-candidate-retrieval",
        "candidate-isolated-transformer-feed-ranking",
        "multi-action-engagement-probability-scoring",
        "composable-rust-recommendation-pipeline",
        "synthetic-session-generation-and-nano-training",
        "post-visibility-filtering-and-safety-labeling"
      ],
      "inputs": [
        "sql-tabular-data",
        "vector-embedding",
        "model-weights",
        "json-yaml"
      ],
      "outputs": [
        "model-weights",
        "vector-embedding",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "macos",
        "cuda-gpu"
      ],
      "callable_entrypoint": "uv run python reference/train_synth.py --data ./synth_dump --steps 6 --out ./checkpoints",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "xai-org/x-algorithm",
    "repo_node_id": "R_kgDOQ9Inng",
    "stargazers_count": 35052,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T13:54:05Z",
    "source_url": "https://api.github.com/repos/xai-org/x-algorithm"
  }
}
```

</details>
