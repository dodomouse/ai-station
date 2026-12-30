# openpi

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Physical-Intelligence/openpi](https://github.com/Physical-Intelligence/openpi)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 15123 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:17.980311Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:02:05.567509Z |

## 中文

`openpi` 是 Physical Intelligence 团队开源的具身智能机器人视觉-语言-动作（Vision-Language-Action, VLA）模型与软件仓库（代码采用 Apache-2.0 许可，同时包含 `LICENSE_GEMMA.txt` 条款），提供在 10,000+ 小时机器人数据上预训练的基础检查点、推理包与微调流水线。

仓库包含三类核心 VLA 模型（流匹配模型 `π₀`、基于 FAST 动作分词器的自回归模型 `π₀-FAST`，以及提升开放世界泛化能力的 `π₀.₅`），支持 JAX/Flax 与 PyTorch、客户端包 `openpi-client` 以及面向 ALOHA、DROID 等机器人数据集的 LoRA 与全参数微调。

### 主要功能

- 三类预训练 VLA 模型：涵盖 `π₀`（flow-based VLA）、`π₀-FAST`（autoregressive VLA）与 `π₀.₅`（采用 knowledge insulation 训练，当前仓库支持其 flow matching 头的训练与推理）。
- 推理与客户端软件包：同时提供核心包 `openpi`（`src/openpi`）与轻量客户端 `openpi-client`（`packages/openpi-client`），支持开箱推理与跨进程策略通信。
- 灵活的机器人数据微调：内置 LoRA 微调、全量微调以及在完整 DROID 数据集上训练 VLA（含空闲帧过滤与 LeRobot 依赖集成）的示例与配置。
- 多卡并行与 Docker 支持：支持通过 `fsdp_devices` 配置单机多卡模型并行以降低单卡显存占用，并提供 Docker 安装方案。

### 环境要求

- 操作系统：官方仅在 **Ubuntu 22.04** 上测试，暂不支持其他操作系统（或使用官方 Docker 配置）。
- Python **>=3.11**，依赖通过 `uv` 管理（同步时需设置 `GIT_LFS_SKIP_SMUDGE=1` 以拉取 LeRobot 依赖，并初始化 Git 子模块）。
- NVIDIA CUDA GPU 显存要求：单卡推理需 **> 8 GB**（如 RTX 4090），LoRA 微调需 **> 22.5 GB**（如 RTX 4090），全参数微调需 **> 70 GB**（如 A100 80GB / H100）。

### 使用限制

- 当前训练脚本仅支持单机单卡或单机多卡（`fsdp_devices`），尚不支持多节点（multi-node）分布式训练。
- 上游明确提示基础模型主要针对其自有机器人平台研发，迁移至 ALOHA、DROID 或其他自定义硬件构型时需实验调优，不保证所有迁移尝试直接成功。
- 仓库同时附带 `LICENSE`（Apache-2.0）与 `LICENSE_GEMMA.txt`，使用相关骨干权重前应核对对应模型条款。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 使用 `git clone --recurse-submodules https://github.com/Physical-Intelligence/openpi.git` 克隆仓库及子模块。
2. 安装 `uv`，在仓库根目录执行 `GIT_LFS_SKIP_SMUDGE=1 uv sync` 与 `GIT_LFS_SKIP_SMUDGE=1 uv pip install -e .`（或按仓库 Docker 文档构建容器）。
3. 在 Python 中加载 `openpi` / `openpi_client` 及官方预训练检查点执行推理，或参照 `examples/` 配置自有数据集进行 LoRA / 全参数微调。

### 收录与来源

AI 时代任务可用性已依据官方 README、`pyproject.toml` 与源码目录核对。Star 为 2026-12-30T04:02:05.567509Z 的 GitHub API 快照（15123），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-29 · PR #1128](https://github.com/Physical-Intelligence/openpi/pull/1128)（窗口内 PR 更新活动）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月内的仓库活动证据，不代表变更已合并或问题已解决。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/pyproject.toml)
- [核心包入口 / src/openpi/__init__.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/__init__.py)
- [客户端包入口 / openpi_client](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/packages/openpi-client/src/openpi_client/__init__.py)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Physical-Intelligence/openpi)

## English

`openpi` is Physical Intelligence's open-source repository of Vision-Language-Action (VLA) robotics models and Python packages (Apache-2.0 code license alongside `LICENSE_GEMMA.txt`), providing base checkpoints pretrained on 10,000+ hours of robot data together with inference and fine-tuning pipelines.

It includes three VLA model families—flow-based `π₀`, autoregressive `π₀-FAST` (built on the FAST action tokenizer), and `π₀.₅` for open-world generalization—with JAX/Flax and PyTorch support, an `openpi-client` package, and recipes for adapting policies to platforms such as ALOHA and DROID.

### Features

- Pretrained VLA model families: ships `π₀`, `π₀-FAST`, and `π₀.₅` (currently supporting the flow-matching head for both `π₀.₅` training and inference).
- Modular Python packages: provides the core `openpi` library (`src/openpi`, including `pi0`, `vit`, and `lora` modules) and `openpi-client` (`packages/openpi-client`).
- Fine-tuning and DROID pipeline: supports out-of-the-box inference, LoRA fine-tuning, full fine-tuning, and full DROID dataset VLA training with idle-frame filtering.
- Single-node model parallelism and Docker: reduces per-GPU memory via `fsdp_devices` and provides Docker setup instructions as an alternative to host installation.

### Requirements

- Operating system: tested on **Ubuntu 22.04** (upstream states other operating systems are not currently supported natively; Docker is available).
- Python **>=3.11** managed via `uv` (`GIT_LFS_SKIP_SMUDGE=1 uv sync`), plus initialized Git submodules (`--recurse-submodules`).
- NVIDIA GPU VRAM: **> 8 GB** for inference, **> 22.5 GB** for LoRA fine-tuning (e.g., RTX 4090), and **> 70 GB** for full fine-tuning (e.g., A100 80GB or H100).

### Limitations

- The training script supports single-GPU and single-node multi-GPU (`fsdp_devices`) runs, and does not yet support multi-node training.
- Base checkpoints were developed for Physical Intelligence's robots; adapting them to third-party embodiments such as ALOHA or DROID is experimental and not guaranteed to succeed in every setup.
- Check both `LICENSE` (Apache-2.0) and `LICENSE_GEMMA.txt` for backbone component terms; licensing does not determine catalog admission.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Clone with submodules via `git clone --recurse-submodules https://github.com/Physical-Intelligence/openpi.git`.
2. Install `uv` and run `GIT_LFS_SKIP_SMUDGE=1 uv sync` followed by `GIT_LFS_SKIP_SMUDGE=1 uv pip install -e .` (or use the Docker setup).
3. Import `openpi` / `openpi_client` to run base checkpoints or follow the platform examples under `examples/` to fine-tune on custom robot demonstrations.

### Review and sources

The documented AI-era task usability was reviewed against the official README, `pyproject.toml`, and package structure. The Star snapshot at 2026-12-30T04:02:05.567509Z is 15123, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · PR #1128](https://github.com/Physical-Intelligence/openpi/pull/1128).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/pyproject.toml)
- [核心包入口 / src/openpi/__init__.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/__init__.py)
- [客户端包入口 / openpi_client](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/packages/openpi-client/src/openpi_client/__init__.py)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Physical-Intelligence/openpi)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:17.980311Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openpi",
    "name": "openpi",
    "repository": "Physical-Intelligence/openpi",
    "repo_node_id": "R_kgDONDnnXg",
    "category": "ai",
    "summary": {
      "zh-CN": "Physical Intelligence 开源的具身机器人视觉-语言-动作（VLA）模型库（含 π₀、π₀-FAST 与 π₀.₅），支持 JAX/PyTorch 策略推理、openpi-client 客户端及 DROID/LeRobot 数据集的 LoRA 与全量微调。",
      "en": "Physical Intelligence's open-source Vision-Language-Action (VLA) robotics model library (pi0, pi0-FAST, and pi0.5) supporting JAX/PyTorch policy inference, openpi-client communication, and LoRA or full fine-tuning on DROID and LeRobot datasets."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:17.980311Z",
        "en": "2026-12-30T04:02:17.980311Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供预训练 VLA 具身机器人模型权重、openpi/openpi-client Python 包及 LoRA/全量微调训练流水线，将图像与语言指令映射为机器人控制动作。",
        "en": "Provides pretrained VLA robotics checkpoints, openpi/openpi-client Python packages, and LoRA/full fine-tuning pipelines that map camera observations and language prompts to robot control actions."
      },
      "source_url": "https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/Physical-Intelligence/openpi/pull/1128",
        "occurred_at": "2026-12-29T19:59:08Z",
        "reviewed_at": "2026-12-30T04:02:17.980311Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #1128 在复核窗口内有更新记录，仅用于证明近三个日历月内仓库活动，不代表变更已合入或实机运行验证。",
          "en": "Activity on pull request #1128 establishes repository activity within the three-calendar-month review window; it is not runtime validation or proof that a proposed change was merged."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md"
      },
      {
        "title": "Python 包清单 / pyproject.toml",
        "url": "https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/pyproject.toml"
      },
      {
        "title": "核心包入口 / src/openpi/__init__.py",
        "url": "https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/__init__.py"
      },
      {
        "title": "客户端包入口 / openpi_client",
        "url": "https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/packages/openpi-client/src/openpi_client/__init__.py"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/Physical-Intelligence/openpi"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "docker-service"
      ],
      "capabilities": [
        "vision-language-action-robot-inference",
        "flow-matching-and-fast-token-vla-models",
        "lora-and-full-vla-finetuning",
        "droid-and-lerobot-dataset-training"
      ],
      "inputs": [
        "image",
        "natural-language-prompt",
        "sensor-telemetry",
        "model-weights"
      ],
      "outputs": [
        "sensor-telemetry",
        "model-weights"
      ],
      "platforms": [
        "linux",
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": "import openpi",
      "constraints": [
        "requires-gpu",
        "linux-only",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Physical-Intelligence/openpi",
    "repo_node_id": "R_kgDONDnnXg",
    "stargazers_count": 15123,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:05.567509Z",
    "source_url": "https://api.github.com/repos/Physical-Intelligence/openpi"
  }
}
```

</details>
