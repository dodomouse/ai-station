# OpenVLA

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[openvla/openvla](https://github.com/openvla/openvla)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 7455 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:30.937748Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:23.594087Z |

## 中文

OpenVLA 是面向通用机器人操作（robotic manipulation）的开源视觉-语言-动作（Vision-Language-Action, VLA）模型及训练微调代码库（MIT 许可），构建于 Prismatic VLMs 之上，提供可直接通过 Hugging Face `transformers` 加载的预训练模型（如 `openvla/openvla-7b`）与可扩展训练脚本。

项目原生支持 RLDS 格式的任意数据集混合（含 Open X-Embodiment 数据集），借助 PyTorch FSDP 与 Flash-Attention 支持从 1B 扩展至 34B 参数规模训练，并内置全参数、部分参数与 LoRA 微调及部署评测脚本（`vla-scripts/train.py`、`vla-scripts/finetune.py`、`vla-scripts/deploy.py`）。

### 主要功能

- 轻量级 Hugging Face 推理入口：仅需最小依赖（`requirements-min.txt`）即可通过 `AutoProcessor.from_pretrained("openvla/openvla-7b", trust_remote_code=True)` 与 `AutoModelForVision2Seq` 在 CUDA GPU 上执行零样本指令跟随推理。
- RLDS 与 Open X-Embodiment 训练支持：原生兼容 RLDS 数据管道与多源机器人数据集混合从头训练 VLA（`vla-scripts/train.py`）。
- 多种微调与评测配方：内置全量、部分与 LoRA 微调脚本（`vla-scripts/finetune.py`）、部署入口（`vla-scripts/deploy.py`），并提供 BridgeData V2 WidowX 实机评测与 LIBERO 仿真基准复现指南。

### 环境要求

- Python **>=3.8**（官方 README 徽标推荐 Python 3.10 与 PyTorch 2.2.0）。
- 支持 `bfloat16` 的 NVIDIA CUDA GPU（如 `cuda:0`）；启用 `attn_implementation="flash_attention_2"` 及大规模 FSDP 训练需在可编辑安装后按文档安装兼容的 `flash_attn`。

### 使用限制

- Hugging Face 快速加载需开启 `trust_remote_code=True`，执行前应确认模型仓库来源可信；大规模全参数训练与微调对多卡 CUDA 显存有较高要求。
- 仓库默认分支最近一次提交较早（2025-03），本次窗口内活跃度由社区 PR 活动证明（衍生高速微调方案 OFT 等亦在关联站点发布）。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 若仅需推理，安装 `requirements-min.txt` 列出的最小依赖（`torch`、`transformers`、`timm`、`tokenizers` 等）；若需训练或微调，克隆仓库并以可编辑模式安装 `openvla` 及 `flash_attn`。
2. 在 Python 中使用 `AutoProcessor` 与 `AutoModelForVision2Seq` 加载 `openvla/openvla-7b`（`torch.bfloat16`）并移至 `cuda:0`。
3. 传入相机图像与自然语言操作指令生成机器人动作，或使用 `vla-scripts/finetune.py` 在自定义 RLDS / LIBERO 数据上执行 LoRA 微调。

### 收录与来源

AI 时代任务可用性已依据官方 README、`pyproject.toml` 与 `vla-scripts/` 代码结构核对。Star 为 2026-12-30T04:00:23.594087Z 的 GitHub API 快照（7455），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-29 · PR #362](https://github.com/openvla/openvla/pull/362)（窗口内 PR 更新活动）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月内的仓库活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/pyproject.toml)
- [微调脚本 / vla-scripts/finetune.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/vla-scripts/finetune.py)
- [部署脚本 / vla-scripts/deploy.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/vla-scripts/deploy.py)
- [项目主页 / Project website](https://openvla.github.io/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/openvla/openvla)

## English

OpenVLA is an MIT-licensed open-source Vision-Language-Action (VLA) model and training/fine-tuning codebase for generalist robotic manipulation, built on Prismatic VLMs and paired with pretrained checkpoints such as `openvla/openvla-7b` on Hugging Face.

It offers lightweight zero-shot inference via Hugging Face `transformers` AutoClasses alongside PyTorch FSDP and Flash-Attention scripts (`vla-scripts/train.py`, `vla-scripts/finetune.py`, `vla-scripts/deploy.py`) for training 1B–34B VLA models on arbitrary RLDS mixtures including the Open X-Embodiment dataset.

### Features

- Minimal-dependency `transformers` inference: loads `openvla/openvla-7b` directly via `AutoProcessor` and `AutoModelForVision2Seq` (`requirements-min.txt`) for zero-shot robotic instruction following.
- Scalable RLDS and Open X-Embodiment training: natively ingests RLDS dataset mixtures and scales from 1B to 34B parameters using PyTorch FSDP and Flash-Attention (`vla-scripts/train.py`).
- Built-in fine-tuning and evaluation workflows: supports full, partial, and LoRA fine-tuning (`vla-scripts/finetune.py`), policy deployment (`vla-scripts/deploy.py`), BridgeData V2 WidowX robot evaluations, and LIBERO simulation benchmark reproduction.

### Requirements

- Python **>=3.8** (README targets Python 3.10 and PyTorch 2.2.0).
- An NVIDIA CUDA GPU supporting `torch.bfloat16`; optional `flash_attention_2` acceleration and FSDP training require installing `flash_attn` after editable package setup.

### Limitations

- Loading via `transformers` AutoClasses requires `trust_remote_code=True`; verify checkpoint provenance before running in sensitive environments.
- While main-branch commits date to March 2025, repository activity within the review window is established via pull-request activity (and newer recipes such as OFT are linked externally).
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install minimal inference dependencies from `requirements-min.txt`, or clone the repository and perform an editable install plus `flash_attn` for fine-tuning/training.
2. Load `AutoProcessor.from_pretrained("openvla/openvla-7b", trust_remote_code=True)` and `AutoModelForVision2Seq.from_pretrained("openvla/openvla-7b", torch_dtype=torch.bfloat16, trust_remote_code=True).to("cuda:0")`.
3. Pass robot camera images and natural-language task prompts to predict manipulation actions, or fine-tune on custom demonstrations with `vla-scripts/finetune.py`.

### Review and sources

The documented AI-era task usability was reviewed against the official README, `pyproject.toml`, and `vla-scripts/` entrypoints. The Star snapshot at 2026-12-30T04:00:23.594087Z is 7455, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · PR #362](https://github.com/openvla/openvla/pull/362).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/pyproject.toml)
- [微调脚本 / vla-scripts/finetune.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/vla-scripts/finetune.py)
- [部署脚本 / vla-scripts/deploy.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/vla-scripts/deploy.py)
- [项目主页 / Project website](https://openvla.github.io/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/openvla/openvla)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:30.937748Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openvla",
    "name": "OpenVLA",
    "repository": "openvla/openvla",
    "repo_node_id": "R_kgDOMJHWyQ",
    "category": "ai",
    "summary": {
      "zh-CN": "开源通用机器人操作视觉-语言-动作（VLA）模型与 PyTorch FSDP 训练微调框架，支持通过 Hugging Face transformers 加载 openvla-7b 推理，以及在 RLDS / Open X-Embodiment 数据集上进行 LoRA 与全参数微调。",
      "en": "Open-source Vision-Language-Action (VLA) robotic manipulation model and PyTorch FSDP codebase supporting Hugging Face transformers inference (openvla-7b), LoRA/full fine-tuning, and RLDS/Open X-Embodiment training."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:30.937748Z",
        "en": "2026-12-30T04:00:30.937748Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供可通过 transformers AutoClasses 直接调用的 7B 机器人 VLA 模型以及面向 RLDS 数据集的 LoRA 微调、部署和 LIBERO 评测脚本。",
        "en": "Provides a transformers-compatible 7B VLA robotic manipulation model alongside RLDS training, LoRA fine-tuning, deployment, and LIBERO evaluation scripts."
      },
      "source_url": "https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/openvla/openvla/pull/362",
        "occurred_at": "2026-12-29T16:26:58Z",
        "reviewed_at": "2026-12-30T04:00:30.937748Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #362 在复核窗口内有更新记录，仅用于证明近三个日历月内仓库活动，不代表变更已合入或实机运行验证。",
          "en": "Activity on pull request #362 establishes repository activity within the three-calendar-month review window; it is not runtime validation or proof that a proposed change was merged."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md"
      },
      {
        "title": "Python 包清单 / pyproject.toml",
        "url": "https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/pyproject.toml"
      },
      {
        "title": "微调脚本 / vla-scripts/finetune.py",
        "url": "https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/vla-scripts/finetune.py"
      },
      {
        "title": "部署脚本 / vla-scripts/deploy.py",
        "url": "https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/vla-scripts/deploy.py"
      },
      {
        "title": "项目主页 / Project website",
        "url": "https://openvla.github.io/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/openvla/openvla"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "vision-language-action-robot-manipulation",
        "rlds-and-open-x-embodiment-vla-training",
        "lora-and-fsdp-vla-finetuning",
        "transformers-autoprocessor-vla-inference"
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
        "cross-platform"
      ],
      "callable_entrypoint": "AutoModelForVision2Seq.from_pretrained(\"openvla/openvla-7b\", trust_remote_code=True)",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "openvla/openvla",
    "repo_node_id": "R_kgDOMJHWyQ",
    "stargazers_count": 7455,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:23.594087Z",
    "source_url": "https://api.github.com/repos/openvla/openvla"
  }
}
```

</details>
